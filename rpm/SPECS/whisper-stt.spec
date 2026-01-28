Name:           whisper-stt
Version:        1.0.0
Release:        1%{?dist}
Summary:        Speech-to-Text widget usando Whisper AI

License:        MIT
URL:            https://github.com/openai/whisper

BuildArch:      noarch
Requires:       python3
Requires:       python3-gobject
Requires:       gtk3
Requires:       libappindicator-gtk3
Requires:       libnotify
Requires:       ffmpeg

%description
Widget de Speech-to-Text para Linux usando Whisper AI.
Pressione Super+Shift+W para abrir, fale, e o texto será copiado para o clipboard.

Dependências adicionais (instalar via pip):
  pip install openai-whisper

%install
mkdir -p %{buildroot}/usr/bin
mkdir -p %{buildroot}/usr/share/applications

install -m 755 %{_sourcedir}/whisper-stt.py %{buildroot}/usr/bin/whisper-stt
install -m 755 %{_sourcedir}/whisper-stt-setup-shortcut %{buildroot}/usr/bin/whisper-stt-setup-shortcut
install -m 644 %{_sourcedir}/whisper-stt.desktop %{buildroot}/usr/share/applications/whisper-stt.desktop

%files
/usr/bin/whisper-stt
/usr/bin/whisper-stt-setup-shortcut
/usr/share/applications/whisper-stt.desktop

%post
echo ""
echo "=============================================="
echo "  Whisper STT instalado com sucesso!"
echo "=============================================="
echo ""
echo "IMPORTANTE: Instale o Whisper AI:"
echo "  pip install openai-whisper"
echo ""
echo "Para configurar o atalho Super+Shift+W, execute:"
echo "  whisper-stt-setup-shortcut"
echo ""
echo "Ou configure manualmente em Configurações > Teclado > Atalhos"
echo "  Comando: /usr/bin/whisper-stt"
echo ""

%changelog
* $(date "+%a %b %d %Y") Whisper STT <whisper@localhost> - 1.0.0-1
- Versão inicial
