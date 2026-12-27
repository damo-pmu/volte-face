#!/usr/bin/env bash
# App Module Tests
set -uo pipefail

MODULE="app"

echo "=== App Test Suite ==="
cd "$(dirname "$0")"
source ../../../venv/bin/activate

python3 << 'EOF'
import os, sys

required_files = [
    'app/main.py',
    'app/data_generator.py',
]
for f in required_files:
    if not os.path.isfile(f):
        print(f"❌ Missing: {f}")
        sys.exit(1)
    print(f"  ✅ {f}")

print("\n✅ All app tests passed.")
EOF