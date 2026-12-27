"""Test: wallet-session module simulates connect/disconnect events."""

from modules.wallet_session.src.session import WalletSessionSimulator


def test_wallet_connect():
    sim = WalletSessionSimulator()
    result = sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    assert result["status"] == "connected"
    assert result["labeled_as"] == "simulation_only"
    assert "session_id" in result


def test_wallet_disconnect():
    sim = WalletSessionSimulator()
    connect_result = sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    disconnect_result = sim.simulate_disconnect(connect_result["session_id"])
    assert disconnect_result["status"] == "disconnected"


def test_list_sessions():
    sim = WalletSessionSimulator()
    sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    sessions = sim.list_sessions()
    assert len(sessions) == 1
    assert sessions[0]["status"] == "connected"