# Whisper STT - Speech-to-Text Widget para Linux

Widget flutuante para transcrição de áudio usando Whisper AI.

## Dependências do Sistema

### Fedora/RHEL/CentOS
```bash
sudo dnf install python3 python3-gobject gtk3 libappindicator-gtk3 libnotify ffmpeg
```

### Ubuntu/Debian
```bash
sudo apt install python3 python3-gi python3-gi-cairo gir1.2-gtk-3.0 gir1.2-appindicator3-0.1 gir1.2-notify-0.7 ffmpeg
```

### Arch Linux
```bash
sudo pacman -S python python-gobject gtk3 libappindicator-gtk3 libnotify ffmpeg
```

## Instalação do Whisper AI

```bash
pip install openai-whisper
```

**Nota:** O Whisper requer PyTorch. Se não estiver instalado, será baixado automaticamente.

## Instalação do RPM

```bash
sudo rpm -i whisper-stt-1.0.0-1.noarch.rpm
```

Ou com dnf:
```bash
sudo dnf install whisper-stt-1.0.0-1.noarch.rpm
```

## Configuração do Atalho

Após instalar, execute:
```bash
whisper-stt-setup-shortcut
```

Ou configure manualmente:
- **Comando:** `/usr/bin/whisper-stt`
- **Atalho:** `Super+Shift+W` (ou outro de sua preferência)

## Como Usar

1. Pressione `Super+Shift+W`
2. A janela abre e começa a gravar automaticamente
3. Fale o que deseja transcrever (suporta português e inglês misturados)
4. Clique na janela (ou pressione Enter/Espaço) para parar
5. O texto é transcrito e copiado para o clipboard
6. Cole com `Ctrl+V` onde quiser

## Teclas

- **Clique / Enter / Espaço**: Parar gravação e transcrever
- **ESC**: Cancelar e fechar

## Solução de Problemas

### "Whisper não encontrado"
Instale o Whisper:
```bash
pip install openai-whisper
```

### Sem áudio / Erro de gravação
Verifique se o PulseAudio está funcionando:
```bash
pactl info
```

### Transcrição lenta
O modelo "base" é usado por padrão. Para alterar, edite `/usr/bin/whisper-stt` e mude `--model base` para:
- `tiny` - Mais rápido, menos preciso
- `small` - Equilíbrio
- `medium` - Mais preciso, mais lento
- `large` - Máxima precisão, requer mais recursos
