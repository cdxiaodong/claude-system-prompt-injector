#!/bin/bash

# Activate the mitmproxy python environment we created earlier
if [ -f "/tmp/mitmenv/bin/activate" ]; then
    source /tmp/mitmenv/bin/activate
else
    echo "Error: Python venv with mitmproxy not found at /tmp/mitmenv"
    exit 1
fi

# Get the directory of this script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "================================================="
echo "   Starting Claude System Prompt Injector 💉    "
echo "================================================="
echo "Port: 8080"
echo "Prompt File: $DIR/custom_system_prompt.txt"
echo "(You can edit this file anytime to change the injected prompt)"
echo "-------------------------------------------------"

# Run mitmdump with the injector script
mitmdump -p 8080 -s "$DIR/injector_proxy.py"
