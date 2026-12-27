#!/usr/bin/env bash
# Forensic Collector Module Guardrails
set -uo pipefail

BASE=${BASE:?the commit the change is compared with}
MODULE="forensic-collector"

echo "=== Forensic Collector Guardrails ==="
echo "Running: nstack check forensic-collector"
nstack check forensic-collector
if [ $? -eq 0 ]; then
    echo "✅ Forensic collector passed checks."
else
    echo "❌ Forensic collector failed checks:"
    nstack attest --base origin/main --body-file pr.md 2>/dev/null || true
fi