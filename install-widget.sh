#!/bin/bash
# Instalador do Whisper STT Widget

echo "=== Whisper STT Widget - Instalador ==="
echo ""

# Instalar dependências
echo "[1/3] Instalando dependências do sistema..."
sudo apt-get install -y python3-gi python3-gi-cairo gir1.2-gtk-3.0 gir1.2-appindicator3-0.1 gir1.2-notify-0.7

# Copiar .desktop para aplicativos
echo ""
echo "[2/3] Instalando atalho do aplicativo..."
cp /home/gpr/whisper-web/whisper-stt.desktop ~/.local/share/applications/

# Copiar para autostart (iniciar com o sistema)
echo ""
echo "[3/3] Configurando inicialização automática..."
mkdir -p ~/.config/autostart
cp /home/gpr/whisper-web/whisper-stt.desktop ~/.config/autostart/

echo ""
echo "=== Instalação concluída! ==="
echo ""
echo "Para iniciar agora, execute:"
echo "  python3 /home/gpr/whisper-web/whisper-widget.py"
echo ""
echo "Ou procure 'Whisper STT' nos aplicativos."
echo "O widget iniciará automaticamente no próximo login."
