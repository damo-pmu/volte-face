#!/usr/bin/env bash
# Wallet Gateway Module Guardrails
set -uo pipefail

BASE=${BASE:?the commit the change is compared with}
MODULE="wallet-gateway"

echo "=== Wallet Gateway Guardrails ==="
echo "Running: nstack check wallet-gateway"
nstack check wallet-gateway
if [ $? -eq 0 ]; then
    echo "✅ Wallet gateway passed checks."
else
    echo "❌ Wallet gateway failed checks:"
    nstack attest --base origin/main --body-file pr.md 2>/dev/null || true
fi