#!/usr/bin/env bash
# Market Generator Module Runner
# Runs the Flask dev server for market data
set -uo pipefail

MODULE="market-generator"

echo "=== Market Generator Runner ==="
echo "Starting Flask dev server on port 5000..."
cd "$(dirname "$0")"
source ../../../venv/bin/activate
export FLASK_APP=app/main.py
flask run --host=0.0.0.0 --port=5000