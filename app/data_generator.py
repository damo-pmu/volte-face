# app/data_generator.py

import random
import datetime
import json
from typing import Dict, List, Tuple

# Mock crypto pairs and indices
CRYPTO_PAIRS = ['BTC/USDT', 'ETH/USDT', 'SOL/USDT', 'XRP/USDT', 'DOGE/USDT']
INDEX_PAIRS = ['US', 'DE', 'GB', 'JP', 'HK']  # Representing indices with country flags

# Mock whale wallets
WHALES = [
    {'address': '0x1234567890abcdef1234567890abcdef12345678', 'name': 'WhaleAlpha'},
    {'address': '0x9876543210fedcba09876543210fedcba09876543', 'name': 'WhaleBeta'},
    {'address': '0x5555555555555555555555555555555555555555', 'name': 'WhaleGamma'},
]

# Mock market data generator
class MarketGenerator:
    def __init__(self):
        self.last_price: Dict[str, float] = {}
        self.last_volume: Dict[str, float] = {}

    def get_crypto_data(self, pair: str, days: int = 7) -> Dict:
        """Generate realistic crypto market data for a pair"""
        # Initialize if new pair
        if pair not in self.last_price:
            self.last_price[pair] = 50000.0
            self.last_volume[pair] = 1000000.0

        prices: List[float] = []
        volumes: List[float] = []

        for day in range(days):
            # Generate realistic price movement (1-5% daily)
            prev_price = self.last_price[pair]
            daily_change = random.uniform(-0.05, 0.05)  # -5% to +5%
            new_price = prev_price * (1 + daily_change)
            self.last_price[pair] = new_price

            # Volume variation
            volume_change = random.uniform(0.9, 1.1)
            new_volume = self.last_volume[pair] * volume_change
            self.last_volume[pair] = new_volume

            prices.append(new_price)
            volumes.append(new_volume)

            # Add timestamp
            prices[-1] = {
                'price': new_price,
                'timestamp': datetime.datetime.now().isoformat(),
                'volume': volumes[-1]
            }

        return {
            'pair': pair,
            'price_history': prices,
            'volume_history': volumes
        }

    def get_index_change(self, index_code: str, days: int = 7) -> float:
        """Generate realistic index change percentage"""
        base_change = random.uniform(-1.0, 1.0)  # -1% to +1% daily
        # Cumulative effect over days
        change = base_change * days
        return max(-100.0, min(100.0, change))  # Keep within reasonable bounds


# Mock data service
class DataService:
    def __init__(self):
        self.generator = MarketGenerator()
        self.whales = WHALES

    def get_crypto_winners(self) -> List[Dict]:
        """Generate top crypto winners (7d)"""
        winners = []
        for pair in CRYPTO_PAIRS:
            data = self.generator.get_crypto_data(pair)
            # Calculate 7d change
            first_price = float(data['price_history'][0]['price'])
            last_price = float(data['price_history'][-1]['price'])
            change_pct = ((last_price - first_price) / first_price) * 100

            # Only include significant movers
            if abs(float(change_pct)) > 5.0:
                winners.append({
                    'pair': pair,
                    'price_change_7d': float(change_pct),
                    'price_usd': float(last_price)
                })

        # Sort by absolute change
        winners.sort(key=lambda x: abs(x['price_change_7d']), reverse=True)
        return winners[:5]  # Top 5

    def get_crypto_losers(self) -> List[Dict]:
        """Generate top crypto losers (7d)"""
        losers = []
        for pair in CRYPTO_PAIRS:
            data = self.generator.get_crypto_data(pair)
            first_price = float(data['price_history'][0]['price'])
            last_price = float(data['price_history'][-1]['price'])
            change_pct = ((last_price - first_price) / first_price) * 100

            if abs(float(change_pct)) > 5.0:
                losers.append({
                    'pair': pair,
                    'price_change_7d': float(change_pct),
                    'price_usd': float(last_price)
                })

        # Sort by absolute change
        losers.sort(key=lambda x: abs(x['price_change_7d']), reverse=True)
        return losers[:5]  # Top 5

    def get_fake_transactions(self) -> List[Dict]:
        """Generate realistic fake transactions"""
        transactions = []
        for _ in range(10):
            tx = {
                'timestamp': datetime.datetime.now().isoformat(),
                'from': random.choice([w['address'] for w in self.whales]),
                'to': random.choice([w['address'] for w in self.whales]),
                'amount': round(random.uniform(1000, 1000000), 2),
                'token': random.choice(['ETH', 'USDT', 'SOL']),
                'tx_hash': self._generate_tx_hash()
            }
            transactions.append(tx)
        return transactions

    def _generate_tx_hash(self) -> str:
        """Generate a fake transaction hash"""
        return ''.join(random.choice('0123456789abcdef') for _ in range(64))

    def get_fake_order_book(self, pair: str) -> Dict:
        """Generate realistic order book for a pair"""
        bids = []
        asks = []

        # Generate bid levels (5 levels)
        base_price = self.generator.last_price.get(pair, 50000.0)
        for i in range(5):
            price = base_price * (0.98 - i * 0.01)
            size = random.uniform(5, 50)
            bids.append({
                'price': round(float(price), 2),
                'size': round(float(size), 2),
                'count': random.randint(1, 10)
            })

        # Generate ask levels (5 levels)
        for i in range(5):
            price = base_price * (1.01 + i * 0.01)
            size = random.uniform(5, 50)
            asks.append({
                'price': round(float(price), 2),
                'size': round(float(size), 2),
                'count': random.randint(1, 10)
            })

        spread = round(float(bids[0]['price']) - float(asks[0]['price']), 2)
        return {
            'pair': pair,
            'bids': bids,
            'asks': asks,
            'spread': spread
        }