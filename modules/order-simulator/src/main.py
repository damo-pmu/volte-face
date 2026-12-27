# Flask app for the order-simulator module.

from flask import Flask, request, jsonify, render_template
import threading
import time
import random
from .simulator import OrderSimulator

app = Flask(__name__)
order_sim = OrderSimulator(seed=42)
lock = threading.Lock()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/trades/<path:pair>')
def get_trades(pair):
    """Return recent simulated trades for a pair."""
    events = order_sim.simulate_trades(pair, num_trades=5)
    return jsonify(events)


@app.route('/api/whales/<path:pair>')
def get_whales(pair):
    """Return simulated whale activity for a pair."""
    events = order_sim.whale_activity(pair, num_whales=2)
    return jsonify(events)


@app.route('/api/orderbook/<path:pair>')
def get_orderbook(pair):
    """Return simulated order book for a pair."""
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


@app.route('/api/health')
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": time.time(),
    })