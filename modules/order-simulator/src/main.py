# Flask app for the order-simulator module.

from flask import Flask, request, jsonify, render_template
from threading import Thread
import time
from .data_generator import DataService, MarketGenerator, CRYPTO_PAIRS, INDEX_PAIRS
from .simulator import OrderSimulator

app = Flask(__name__)

data_service = DataService()
market_gen = MarketGenerator()

order_sim = OrderSimulator(seed=42)
cache = {}
lock = Thread.__class__.__dict__["__init__"].__globals__["threading"].__dict__.get("Lock", type)
import threading
lock = threading.Lock()
last_update = 0


def update_order_data():
    global cache, last_update
    while True:
        with lock:
            for pair in CRYPTO_PAIRS + INDEX_PAIRS:
                cache[pair] = market_gen.get_crypto_data(pair) if pair in CRYPTO_PAIRS else market_gen.get_index_change(pair)
            last_update = time.time()
        time.sleep(30)


Thread(target=update_order_data, daemon=True).start()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/trades/<path:pair>')
def get_trades(pair):
    """Return recent simulated trades for a pair."""
    events = order_sim.simulate_trades(pair, num_trades=5)
    return jsonify(events)


@app.route('/api/orderbook/<path:pair>')
def get_orderbook(pair):
    """Return fake order book for a pair."""
    base_price = order_sim.last_price.get(pair, 50000.0)
    bids = []
    asks = []
    for i in range(5):
        price = base_price * (0.98 - i * 0.01)
        size = random.uniform(5, 50)
        bids.append({'price': round(float(price), 2), 'size': round(float(size), 2), 'count': random.randint(1, 10)})
    for i in range(5):
        price = base_price * (1.01 + i * 0.01)
        size = random.uniform(5, 50)
        asks.append({'price': round(float(price), 2), 'size': round(float(size), 2), 'count': random.randint(1, 10)})
    spread = round(float(bids[0]['price']) - float(asks[0]['price']), 2)
    return jsonify({'pair': pair, 'bids': bids, 'asks': asks, 'spread': spread})


@app.route('/api/crypto/winners')
def get_crypto_winners():
    winners = data_service.get_crypto_winners()
    return jsonify(winners)


@app.route('/api/crypto/losers')
def get_crypto_losers():
    losers = data_service.get_crypto_losers()
    return jsonify(losers)


@app.route('/api/transactions')
def get_transactions():
    transactions = data_service.get_fake_transactions()
    return jsonify(transactions)


@app.route('/api/wallet/connect', methods=['POST'])
def wallet_connect():
    data = request.json
    # Simulate wallet connection capture — labeled as simulation only
    print(f"[SIMULATED CAPTURE] Wallet connect request: {data}")
    return jsonify({
        "status": "success",
        "wallet_address": data.get("address"),
        "signature": data.get("signature", "simulated")
    })


@app.route('/api/health')
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": time.time(),
        "market_cache_size": len(cache)
    })