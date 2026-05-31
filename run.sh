#!/usr/bin/env bash
# Run the app using ONLY the project virtual environment.
set -euo pipefail
cd "$(dirname "$0")"

VENV=".venv"
PY="$VENV/bin/python"

if [[ ! -x "$PY" ]]; then
  echo "No project venv found. Run ./setup.sh first." >&2
  exit 1
fi

if [[ $# -eq 0 ]]; then
  exec "$PY" app.py
fi

exec "$PY" -m emotion_detector.cli "$@"
