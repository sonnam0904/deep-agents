#!/bin/bash
# Script để chạy Deep Agent CLI với Python 3.11

# Kiểm tra Python 3.11
if ! command -v python3.11 &> /dev/null; then
    echo "Python 3.11 không tìm thấy!"
    echo "Vui lòng cài đặt Python 3.11:"
    echo "  sudo apt install python3.11"
    exit 1
fi

# Chạy main.py với Python 3.11
python3.11 main.py "$@"

