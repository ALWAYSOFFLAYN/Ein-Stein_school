#!/bin/bash
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
    python3 ./start.py
    status=$?
    if [ "$status" -ne 0 ]; then
        printf '\nIf Python 3 is unavailable, open CyberSignal.html directly.\n'
        read -r -p "Press Return to close."
    fi
    exit "$status"
else
    echo "Python 3 is unavailable. Opening the standalone app."
    open ./CyberSignal.html
fi
