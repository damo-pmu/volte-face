#!/usr/bin/env bash
# Wallet Gateway Module Runner
set -uo pipefail

MODULE="wallet-gateway"

echo "=== Wallet Gateway Runner ==="
echo "Starting Flask dev server on port 5000 for the wallet gateway..."
cd "$(dirname "$0")"
source ../../../venv/bin/activate
export FLASK_APP=app/main.py
flask run --host=0.0.0.0 --port=5000