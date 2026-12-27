#!/usr/bin/env bash
# Forensic Collector Module Tests
set -uo pipefail

MODULE="forensic-collector"

echo "=== Forensic Collector Test Suite ==="
cd "$(dirname "$0")/.."
source ../venv/bin/activate

python3 << 'EOF'
import os, sys
import sqlite3

# Check that the database file exists
db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'forensic.db')
if not os.path.isfile(db_path):
    print("❌ Database file not found at:", db_path)
    sys.exit(1)
print(f"  ✅ Database file exists: {db_path}")

# Check that required tables exist
conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
expected_tables = ['interactions', 'wallet_connections', 'injection_attempts']
for table in expected_tables:
    if table not in [t[0] for t in cursor.fetchall()]:
        print(f"❌ Missing table: {table}")
        sys.exit(1)
    print(f"  ✅ Table {table} exists")
conn.close()

print("\n✅ All forensic-collector tests passed.")
EOF