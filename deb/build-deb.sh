#!/bin/bash
# Script para construir o pacote DEB do Whisper STT

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"
BUILD_DIR="$SCRIPT_DIR/whisper-stt_1.0.0-1"

echo "=== Construindo Whisper STT DEB ==="

# Limpar build anterior
rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR/DEBIAN"
mkdir -p "$BUILD_DIR/usr/bin"
mkdir -p "$BUILD_DIR/usr/share/applications"
mkdir -p "$BUILD_DIR/usr/share/doc/whisper-stt"

# Copiar arquivos de controle
cp "$SCRIPT_DIR/template/DEBIAN/control" "$BUILD_DIR/DEBIAN/"
cp "$SCRIPT_DIR/template/DEBIAN/postinst" "$BUILD_DIR/DEBIAN/"
chmod 755 "$BUILD_DIR/DEBIAN/postinst"

# Copiar arquivos do programa
cp "$ROOT_DIR/rpm/SOURCES/whisper-stt.py" "$BUILD_DIR/usr/bin/whisper-stt"
cp "$ROOT_DIR/rpm/SOURCES/whisper-stt-setup-shortcut" "$BUILD_DIR/usr/bin/"
cp "$ROOT_DIR/rpm/SOURCES/whisper-stt.desktop" "$BUILD_DIR/usr/share/applications/"
cp "$ROOT_DIR/rpm/README.md" "$BUILD_DIR/usr/share/doc/whisper-stt/"
chmod 755 "$BUILD_DIR/usr/bin/"*

# Construir pacote
dpkg-deb --build "$BUILD_DIR"

echo ""
echo "=== Pacote criado: $BUILD_DIR.deb ==="
