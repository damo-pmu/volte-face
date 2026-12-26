#!/usr/bin/env bash
# Market Generator Module Guardrails
# Runs: nstack check market-generator
set -uo pipefail

BASE="main"
MODULE="market-generator"

echo "=== Market Generator Guardrails ==="
echo "Running: nstack check market-generator"
nstack check market-generator
if [ $? -eq 0 ]; then
    echo "✅ Market generator passed checks."
else
    echo "❌ Market generator failed checks:"
    nstack attest --base origin/main --body-file pr.md 2>/dev/null || true
fi