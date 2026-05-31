#!/usr/bin/env bash
# Install dependencies ONLY inside emotion-detector/.venv (never system-wide).
set -euo pipefail
cd "$(dirname "$0")"

VENV=".venv"
PY="$VENV/bin/python"
PIP="$VENV/bin/pip"

if [[ ! -d "$VENV" ]]; then
  echo "Creating isolated virtual environment in $VENV ..."
  python3 -m venv "$VENV"
fi

echo "Installing packages into $VENV only (your system Python is not modified) ..."
"$PIP" install --upgrade pip
"$PIP" install -r requirements.txt
"$PIP" install -e .

echo ""
echo "Done. Everything lives under: $(pwd)/$VENV"
echo "Run: ./run.sh \"Your paragraph here\""
