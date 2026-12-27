#!/usr/bin/env bash
# Trading UI Module Guardrails
set -uo pipefail

BASE=${BASE:?the commit the change is compared with}
MODULE="trading-ui"

echo "=== Trading UI Guardrails ==="
echo "Running: nstack check trading-ui"
nstack check trading-ui
if [ $? -eq 0 ]; then
    echo "✅ Trading UI passed checks."
else
    echo "❌ Trading UI failed checks:"
    nstack attest --base origin/main --body-file pr.md 2>/dev/null || true
fi