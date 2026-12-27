#!/usr/bin/env bash
# Trading UI Module Tests
set -uo pipefail

MODULE="trading-ui"

echo "=== Trading UI Test Suite ==="
cd "$(dirname "$0")/.."
source ../venv/bin/activate

python3 << 'EOF'
import os, sys

# Check that the frontend files exist
files = [
    'app/templates/index.html',
    'app/static/style.css',
    'app/static/dashboard.js',
]
for f in files:
    if not os.path.isfile(f):
        print(f"❌ Missing: {f}")
        sys.exit(1)
    print(f"  ✅ {f}")

# Check the HTML contains expected sections
with open('app/templates/index.html') as f:
    html = f.read()
for section in ['Market', 'Order Book', 'Transactions', 'Wallet']:
    if section.lower() not in html.lower():
        print(f"❌ Missing section in HTML: {section}")
        sys.exit(1)
    print(f"  ✅ Section '{section}' present")

print("\n✅ All trading-ui tests passed.")
EOF