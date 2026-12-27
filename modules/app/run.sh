#!/usr/bin/env bash
# App Module Runner
set -uo pipefail

MODULE="app"

echo "=== App Runner ==="
echo "Starting Flask dev server on port 5000..."
cd "$(dirname "$0")"
source ../../../venv/bin/activate
export FLASK_APP=app/main.py
flask run --host=0.0.0.0 --port=5000