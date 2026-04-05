#!/bin/bash
echo "Bark Bash CLI Active (Linux/macOS)"

# Detect Python
if command -v python3 >/dev/null 2>&1; then
    PYTHON=python3
elif command -v python >/dev/null 2>&1; then
    PYTHON=python
else
    echo "Python is required!"
    exit 1
fi

# Interactive loop
while true; do
    read -p "bark> " input
    if [[ "$input" == "exit" ]]; then
        break
    fi
    $PYTHON bark.py "$input"
done
