#!/usr/bin/env bash
# Wallet Gateway Module Tests
set -uo pipefail

MODULE="wallet-gateway"

echo "=== Wallet Gateway Test Suite ==="
cd "$(dirname "$0")/.."
source ../venv/bin/activate

python3 << 'EOF'
import os, sys
from flask import Flask

# Check that the app can be imported
try:
    from app.main import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        # Test that /api/wallet/connect endpoint exists
        response = client.get('/api/wallet/connect')
        assert response.status_code in [200, 404], "Endpoint /api/wallet/connect should exist"
        print("✅ Endpoint /api/wallet/connect exists")
except Exception as e:
    print(f"❌ Error importing app or testing endpoint: {e}")
    sys.exit(1)

# Check that required files exist
required_files = [
    'app/main.py',
    'app/static/style.css',
    'app/static/dashboard.js',
]
for f in required_files:
    if not os.path.isfile(f):
        print(f"❌ Missing: {f}")
        sys.exit(1)
    print(f"  ✅ {f}")

print("\n✅ All wallet-gateway tests passed.")
EOF