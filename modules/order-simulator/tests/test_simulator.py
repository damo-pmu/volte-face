"""Test suite for order-simulator module.

Uses importlib to load simulator.py from src/ without importing as a package,
matching the wallet-session test pattern.
"""
import importlib.util
import os

import pytest


def _load_simulator_module():
    src_path = os.path.join(
        os.path.dirname(__file__), '..', 'src', 'simulator.py'
    )
    spec = importlib.util.spec_from_file_location('order_simulator_src', src_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_simulate_trades():
    sim = _load_simulator_module()
    sim_ = sim.OrderSimulator(seed=42)
    trades = sim_.simulate_trades('BTC/USDT', num_trades=3)
    assert len(trades) == 3
    for trade in trades:
        assert 'timestamp' in trade
        assert trade['pair'] == 'BTC/USDT'
        assert trade['side'] in ('up', 'down')
        assert trade['size'] > 0
        assert trade['price'] > 0


def test_whale_activity():
    sim = _load_simulator_module()
    sim_ = sim.OrderSimulator(seed=42)
    whales = sim_.whale_activity('ETH/USDT', num_whales=2)
    assert len(whales) == 2
    for whale in whales:
        assert 'timestamp' in whale
        assert whale['pair'] == 'ETH/USDT'
        assert whale['wallet'] in ('Whale1', 'Whale2')
        assert whale['side'] in ('buy', 'sell')
        assert whale['size'] > 0
        assert whale['price'] > 0


def test_invalid_pair():
    sim = _load_simulator_module()
    sim_ = sim.OrderSimulator(seed=42)
    with pytest.raises(ValueError, match='unknown pair'):
        sim_.simulate_trades('INVALID/USDT', num_trades=1)


def test_price_impact_changes():
    sim = _load_simulator_module()
    sim_ = sim.OrderSimulator(seed=42)
    initial = sim_.last_price['BTC/USDT']
    sim_.simulate_trades('BTC/USDT', num_trades=10)
    final = sim_.last_price['BTC/USDT']
    assert final != initial


def test_whale_activity_beyond_whale_count():
    sim = _load_simulator_module()
    sim_ = sim.OrderSimulator(seed=42)
    whales = sim_.whale_activity('BTC/USDT', num_whales=3)
    assert len(whales) == 2
    for whale in whales:
        assert 'timestamp' in whale
        assert whale['pair'] == 'BTC/USDT'
        assert whale['wallet'] in ('Whale1', 'Whale2')
        assert whale['side'] in ('buy', 'sell')
        assert whale['size'] > 0
        assert whale['price'] > 0


if __name__ == "__main__":
    test_simulate_trades()
    test_whale_activity()
    test_invalid_pair()
    test_price_impact_changes()
    test_whale_activity_multiple()
    print("All tests passed!")
