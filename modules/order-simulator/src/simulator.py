# Synthetic order simulation: trades, whale activity and price impact.
# All data is simulated; no on-chain interaction.

import random
import datetime
from typing import Dict, List


CRYPTO_PAIRS = ['BTC/USDT', 'ETH/USDT', 'SOL/USDT', 'XRP/USDT', 'DOGE/USDT']

WHALES = [
    {'address': '0x1111111111111111111111111111111111111111', 'name': 'Whale1'},
    {'address': '0x2222222222222222222222222222222222222222', 'name': 'Whale2'},
]


class OrderSimulator:
    """Simulates trades for major crypto pairs."""

    def __init__(self, seed: int = 42):
        self.seed = seed
        self.last_price = {p: 50000.0 for p in CRYPTO_PAIRS}
        self.trades: List[Dict] = []

    def simulate_trades(self, pair: str, num_trades: int = 10) -> List[Dict]:
        """Generate a burst of simulated trades for a pair.

        Each trade moves the simulated price; the cumulative effect is
        observable as price impact from the initial base price.
        """
        if pair not in self.last_price:
            raise ValueError(f'unknown pair {pair}')

        events = []
        base_price = self.last_price[pair]
        price = base_price
        for i in range(num_trades):
            direction = random.choice(['up', 'down'])
            size = random.uniform(1, 5)
            price *= (1 + size * random.uniform(0.001, 0.005) * (1 if direction == 'up' else -1))
            events.append({
                'timestamp': datetime.datetime.now().isoformat(),
                'pair': pair,
                'side': direction,
                'size': round(size, 4),
                'price': round(price, 2),
            })
        # Record cumulative price impact
        self.last_price[pair] = price
        self.trades.extend(events)
        return events

    def whale_activity(self, pair: str, num_whales: int = 2) -> List[Dict]:
        """Simulated whale activity: large orders that move the pair."""
        if pair not in self.last_price:
            raise ValueError(f'unknown pair {pair}')
        base_price = self.last_price[pair]
        results = []
        for w in WHALES[:num_whales]:
            direction = random.choice(['buy', 'sell'])
            size = random.uniform(100, 1000)
            price = base_price * (1 + (0.001 if direction == 'buy' else -0.001))
            results.append({
                'timestamp': datetime.datetime.now().isoformat(),
                'pair': pair,
                'wallet': w['name'],
                'side': direction,
                'size': round(size, 2),
                'price': round(price, 2),
            })
        return results
