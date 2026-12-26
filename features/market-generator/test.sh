#!/usr/bin/env bash
# Market Generator Module Tests
set -uo pipefail

MODULE="market-generator"

echo "=== Market Generator Test Suite ==="
cd "$(dirname "$0")/.."
source ../venv/bin/activate

python3 << 'EOF'
import sys, json
sys.path.insert(0, '.')
from data_generator import DataService, MarketGenerator, CRYPTO_PAIRS

ds = DataService()
gen = ds.generator

print("Testing get_crypto_data...")
for pair in CRYPTO_PAIRS:
    result = gen.get_crypto_data(pair)
    assert 'pair' in result and 'price_history' in result and 'volume_history' in result, f"Missing keys for {pair}"
    print(f"  {pair}: OK ({len(result['price_history'])} days)")

print("\nTesting get_index_change...")
idx = gen.get_index_change('US', days=7)
assert -100 <= idx <= 100, f"Index change out of range: {idx}"
print(f"  US index (7d): {idx}%")

print("\nTesting get_fake_transactions...")
txs = ds.get_fake_transactions()
assert len(txs) >= 10, "Expected at least 10 transactions"
print(f"  Transactions: {len(txs)}")

print("\n✅ All tests passed.")
EOF