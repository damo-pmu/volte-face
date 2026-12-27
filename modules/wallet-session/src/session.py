# Synthetic wallet session: connect/disconnect simulation.

import random
import datetime
from typing import Dict, List

CRYPTO_PAIRS = ['BTC/USDT', 'ETH/USDT', 'SOL/USDT']


class WalletSessionSimulator:
    """Simulates a wallet session as a UI placeholder."""

    def __init__(self):
        self.sessions: Dict[str, Dict] = {}

    def simulate_connect(self, address: str) -> Dict:
        """Simulate a wallet connect event."""
        if address is None:
            address = random.choice([
                '0x1111111111111111111111111111111111111111',
                '0x2222222222222222222222222222222222222222',
                '0x3333333333333333333333333333333333333333',
            ])
        session_id = datetime.datetime.now().isoformat()
        result = {
            "session_id": session_id,
            "address": address,
            "network": "simulation",
            "status": "connected",
            "labeled_as": "simulation_only",
        }
        self.sessions[session_id] = result
        return result

    def simulate_disconnect(self, session_id: str) -> Dict:
        """Simulate a wallet disconnect event."""
        result = {
            "session_id": session_id,
            "status": "disconnected",
            "labeled_as": "simulation_only",
        }
        self.sessions.pop(session_id, None)
        return result

    def list_sessions(self) -> List[Dict]:
        """Return all active sessions."""
        return list(self.sessions.values())