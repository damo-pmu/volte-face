# Local runner: prints simulated trade activity for BTC-USDT and ETH-USDT.
# Run from the module folder: python src/run.py
# All data is simulated; no on-chain interaction.

import sys
from simulator import OrderSimulator


def main():
    sim = OrderSimulator(seed=42)
    for pair in ['BTC/USDT', 'ETH/USDT']:
        trades = sim.simulate_trades(pair, num_trades=3)
        print(f'SIMULATED TRADES {pair}: {len(trades)}')
        for t in trades:
            print(' ', t)
        whales = sim.whale_activity(pair, num_whales=2)
        print(f'SIMULATED WHALES {pair}: {len(whales)}')
        for w in whales:
            print(' ', w)
    print('ORDER SIMULATOR OK')


if __name__ == '__main__':
    sys.exit(main())