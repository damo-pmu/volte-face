#!/usr/bin/env bash
# Forensic Collector Module Runner
set -uo pipefail

MODULE="forensic-collector"

echo "=== Forensic Collector Runner ==="
echo "Starting Flask dev server on port 5000 for the forensic collector..."
cd "$(dirname "$0")"
source ../../../venv/bin/activate
export FLASK_APP=app/main.py
flask run --host=0.0.0.0 --port=5000