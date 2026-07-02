#!/bin/bash
# setup_email.sh — Setup email IMAP environment

echo "=========================================="
echo "  Email IMAP Setup"
echo "=========================================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[-] Python3 not found. Please install Python 3.8+"
    exit 1
fi

echo "[*] Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "[*] Creating config file..."
if [ ! -f config.ini ]; then
    cp config.ini.example config.ini
    echo "[+] config.ini created from template"
else
    echo "[!] config.ini already exists, skipping"
fi

echo ""
echo "[*] Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Edit config.ini with your email credentials"
echo "  2. Run: python basic_imap.py"
echo "  3. Or: python fetch_otp.py"
echo ""
