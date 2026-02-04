#!/bin/bash
set -e

if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate
echo "Installing dependencies..."
pip install mcp requests

echo "Setup complete!"
echo "To run manually: source .venv/bin/activate && python server.py"
