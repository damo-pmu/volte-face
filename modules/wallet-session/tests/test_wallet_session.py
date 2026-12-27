"""Test: wallet-session module simulates connect/disconnect events."""

import importlib.util
import os

import pytest


def _load_session_module():
    src_path = os.path.join(
        os.path.dirname(__file__), '..', 'src', 'session.py'
    )
    spec = importlib.util.spec_from_file_location('wallet_session_src', src_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_wallet_connect():
    session_mod = _load_session_module()
    sim = session_mod.WalletSessionSimulator()
    result = sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    assert result["status"] == "connected"
    assert result["labeled_as"] == "simulation_only"
    assert "session_id" in result


def test_wallet_disconnect():
    session_mod = _load_session_module()
    sim = session_mod.WalletSessionSimulator()
    connect_result = sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    disconnect_result = sim.simulate_disconnect(connect_result["session_id"])
    assert disconnect_result["status"] == "disconnected"


def test_list_sessions():
    session_mod = _load_session_module()
    sim = session_mod.WalletSessionSimulator()
    sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    sessions = sim.list_sessions()
    assert len(sessions) == 1
    assert sessions[0]["status"] == "connected"