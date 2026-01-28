#!/bin/bash
# Script para construir o RPM do Whisper STT

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Construindo Whisper STT RPM ==="
echo ""

# Verificar se rpmbuild está instalado
if ! command -v rpmbuild &> /dev/null; then
    echo "rpmbuild não encontrado. Instale com:"
    echo "  Fedora/RHEL: sudo dnf install rpm-build"
    echo "  Ubuntu/Debian: sudo apt install rpm"
    exit 1
fi

# Corrigir data no spec
DATE=$(date "+%a %b %d %Y")
sed -i "s/\$(date \"+%a %b %d %Y\")/$DATE/" SPECS/whisper-stt.spec

# Construir RPM
rpmbuild --define "_topdir $SCRIPT_DIR" -bb SPECS/whisper-stt.spec

echo ""
echo "=== RPM criado com sucesso! ==="
echo ""
echo "Arquivo: $SCRIPT_DIR/RPMS/noarch/whisper-stt-1.0.0-1.noarch.rpm"
echo ""
echo "Para instalar:"
echo "  sudo rpm -i RPMS/noarch/whisper-stt-1.0.0-1.noarch.rpm"
echo ""
