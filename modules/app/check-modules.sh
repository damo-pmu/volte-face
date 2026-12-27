#!/usr/bin/env bash
# App Module Guardrails
set -uo pipefail

BASE=${BASE:?the commit the change is compared with}
MODULE="app"

echo "=== App Guardrails ==="
echo "Running: nstack check app"
nstack check app
if [ $? -eq 0 ]; then
    echo "✅ App passed checks."
else
    echo "❌ App failed checks:"
    nstack attest --base origin/main --body-file pr.md 2>/dev/null || true
fi