#!/data/data/com.termux/files/usr/bin/bash

echo "Installing Requirements... Please Wait Ko!"
pkg update -y && pkg upgrade -y
pkg install python -y
pkg install iptables -y

# လိုအပ်တဲ့ permissions တွေ ပေးတာပါ
chmod +x ko_game

echo "=========================================="
echo "    INSTALLATION COMPLETE - READY TO RUN"
echo "=========================================="
echo "Run Tool: ./ko_game"
echo "=========================================="
