#!/usr/bin/env bash
# Trading UI Module Runner
set -uo pipefail

MODULE="trading-ui"

echo "=== Trading UI Runner ==="
echo "Starting Flask dev server on port 3000 for the trading UI..."
cd "$(dirname "$0")"
source ../../../venv/bin/activate
export FLASK_APP=app/main.py
flask run --host=0.0.0.0 --port=3000