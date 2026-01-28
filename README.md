# Whisper STT

Widget flutuante de Speech-to-Text para Linux usando [Whisper AI](https://github.com/openai/whisper).

## Funcionalidades

- Atalho de teclado `Super+Shift+W` para ativar
- Gravação automática ao abrir
- Transcrição com Whisper AI (suporta múltiplos idiomas)
- Copia automaticamente para o clipboard
- Interface mínima e não-intrusiva

## Instalação

### Ubuntu/Debian

```bash
# Instalar o pacote
sudo apt install ./whisper-stt_1.0.0-1.deb

# Instalar Whisper AI
pip install openai-whisper

# Configurar atalho de teclado
whisper-stt-setup-shortcut
```

### Manual

```bash
# Dependências
sudo apt install python3 python3-gi python3-gi-cairo \
    gir1.2-gtk-3.0 gir1.2-appindicator3-0.1 gir1.2-notify-0.7 ffmpeg

# Whisper AI
pip install openai-whisper

# Executar
python3 whisper-widget.py
```

## Como Usar

1. Pressione `Super+Shift+W`
2. Fale (gravação começa automaticamente)
3. Clique na janela ou pressione `Enter` para parar
4. Texto é copiado para o clipboard
5. Cole com `Ctrl+V`

### Teclas

| Tecla | Ação |
|-------|------|
| Clique / Enter / Espaço | Parar e transcrever |
| ESC | Cancelar |

## Build

### Pacote DEB

```bash
cd deb
dpkg-deb --build whisper-stt_1.0.0-1
```

### Pacote RPM

```bash
cd rpm
./build-rpm.sh
```

## Estrutura

```
whisper-web/
├── whisper-widget.py      # Script principal
├── app.py                 # Versão web (Flask)
├── templates/
│   └── index.html         # Interface web
├── deb/                   # Pacote Debian
└── rpm/                   # Pacote RPM
```

## Licença

MIT
