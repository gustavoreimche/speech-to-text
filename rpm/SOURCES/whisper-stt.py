#!/usr/bin/env python3
"""
Whisper Speech-to-Text - Janela flutuante
Abre, grava, transcreve, copia para clipboard e fecha automaticamente
"""

import gi
gi.require_version('Gtk', '3.0')
gi.require_version('Gdk', '3.0')

from gi.repository import Gtk, Gdk, GLib
import threading
import tempfile
import subprocess
import os
import shutil


def find_whisper():
    """Encontra o executável do whisper"""
    # Tentar encontrar no PATH
    whisper_path = shutil.which("whisper")
    if whisper_path:
        return whisper_path

    # Locais comuns
    common_paths = [
        os.path.expanduser("~/.local/bin/whisper"),
        "/usr/local/bin/whisper",
        "/usr/bin/whisper",
    ]

    # Verificar mise/pyenv/etc
    home = os.path.expanduser("~")
    for d in [".local/share/mise/installs/python", ".pyenv/versions"]:
        base = os.path.join(home, d)
        if os.path.exists(base):
            for version in os.listdir(base):
                path = os.path.join(base, version, "bin", "whisper")
                if os.path.exists(path):
                    common_paths.insert(0, path)

    for path in common_paths:
        if os.path.exists(path):
            return path

    return None


WHISPER_CMD = find_whisper()


class WhisperPopup(Gtk.Window):
    def __init__(self):
        super().__init__(title="Whisper")

        if not WHISPER_CMD:
            self.show_error("Whisper não encontrado!\nInstale com: pip install openai-whisper")
            return

        self.set_default_size(250, 100)
        self.set_keep_above(True)
        self.set_decorated(False)
        self.set_resizable(False)
        self.set_position(Gtk.WindowPosition.CENTER)

        # Estado
        self.is_recording = False
        self.record_process = None
        self.temp_file = None

        # Layout
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        vbox.set_margin_top(15)
        vbox.set_margin_bottom(15)
        vbox.set_margin_start(15)
        vbox.set_margin_end(15)
        self.add(vbox)

        # Ícone/Status
        self.icon_label = Gtk.Label()
        self.icon_label.set_markup('<span font="40">🎤</span>')
        vbox.pack_start(self.icon_label, True, True, 0)

        # Texto de status
        self.status_label = Gtk.Label(label="Clique para parar")
        vbox.pack_start(self.status_label, True, True, 0)

        # CSS
        self.apply_css()

        # Eventos
        self.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        self.connect("button-press-event", self.on_click)
        self.connect("destroy", Gtk.main_quit)
        self.connect("key-press-event", self.on_key)

        self.show_all()

        # Iniciar gravação automaticamente
        GLib.timeout_add(500, self.start_recording)

    def show_error(self, message):
        dialog = Gtk.MessageDialog(
            transient_for=self,
            flags=0,
            message_type=Gtk.MessageType.ERROR,
            buttons=Gtk.ButtonsType.OK,
            text=message
        )
        dialog.run()
        dialog.destroy()
        Gtk.main_quit()

    def apply_css(self):
        css = b"""
        window {
            background-color: #1a1a2e;
            border-radius: 15px;
            border: 2px solid #e74c3c;
        }
        label {
            color: #ffffff;
        }
        """
        style_provider = Gtk.CssProvider()
        style_provider.load_from_data(css)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    def on_click(self, widget, event):
        if self.is_recording:
            self.stop_recording()

    def on_key(self, widget, event):
        if event.keyval == Gdk.KEY_Escape:
            self.cancel()
        elif event.keyval in (Gdk.KEY_Return, Gdk.KEY_space):
            if self.is_recording:
                self.stop_recording()

    def cancel(self):
        if self.record_process:
            self.record_process.terminate()
        if self.temp_file and os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)
        Gtk.main_quit()

    def start_recording(self):
        self.is_recording = True
        self.icon_label.set_markup('<span font="40">🔴</span>')
        self.status_label.set_text("Gravando... (clique para parar)")

        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        self.temp_file.close()

        self.record_process = subprocess.Popen([
            "ffmpeg", "-y",
            "-f", "pulse",
            "-i", "default",
            "-ac", "1",
            "-ar", "16000",
            self.temp_file.name
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        return False

    def stop_recording(self):
        self.is_recording = False
        self.icon_label.set_markup('<span font="40">⏳</span>')
        self.status_label.set_text("Transcrevendo...")

        if self.record_process:
            self.record_process.terminate()
            self.record_process.wait()
            self.record_process = None

        thread = threading.Thread(target=self.transcribe)
        thread.daemon = True
        thread.start()

    def transcribe(self):
        try:
            subprocess.run([
                WHISPER_CMD,
                self.temp_file.name,
                "--model", "base",
                "--output_format", "txt",
                "--output_dir", "/tmp"
            ], capture_output=True, text=True, timeout=120)

            txt_file = self.temp_file.name.replace(".wav", ".txt")
            text = ""
            if os.path.exists(txt_file):
                with open(txt_file, "r") as f:
                    text = f.read().strip()
                os.remove(txt_file)

            GLib.idle_add(self.on_done, text)
        except Exception as e:
            GLib.idle_add(self.on_error, str(e))
        finally:
            if self.temp_file and os.path.exists(self.temp_file.name):
                os.remove(self.temp_file.name)

    def on_done(self, text):
        if text:
            clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
            clipboard.set_text(text, -1)
            clipboard.store()

            self.icon_label.set_markup('<span font="40">✓</span>')
            self.status_label.set_text("Copiado!")
            GLib.timeout_add(500, Gtk.main_quit)
        else:
            self.icon_label.set_markup('<span font="40">⚠</span>')
            self.status_label.set_text("Nenhum texto detectado")
            GLib.timeout_add(1500, Gtk.main_quit)

    def on_error(self, error):
        self.icon_label.set_markup('<span font="40">❌</span>')
        self.status_label.set_text(f"Erro: {error}")
        GLib.timeout_add(2000, Gtk.main_quit)


def main():
    win = WhisperPopup()
    Gtk.main()


if __name__ == "__main__":
    main()
