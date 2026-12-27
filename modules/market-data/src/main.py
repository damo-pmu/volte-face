# app/main.py

from flask import Flask, request, jsonify, render_template
from .data_generator import DataService, MarketGenerator, CRYPTO_PAIRS, INDEX_PAIRS
import json
import threading
import time

app = Flask(__name__)

# Initialize services
data_service = DataService()
market_gen = MarketGenerator()

# Cache for market data
market_cache = {}
cache_lock = threading.Lock()
last_update = 0

def update_market_data():
    """Background thread to update market data every 30 seconds"""
    global market_cache, last_update
    while True:
        with cache_lock:
            # Generate new market data
            for pair in CRYPTO_PAIRS + INDEX_PAIRS:
                market_cache[pair] = market_gen.get_crypto_data(pair) if pair in CRYPTO_PAIRS else market_gen.get_index_change(pair)
            last_update = time.time()
        time.sleep(30)

# Start background data update
threading.Thread(target=update_market_data, daemon=True).start()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/market/<path:pair>')
def get_market_data(pair):
    """Get market data for a specific pair"""
    with cache_lock:
        if pair in market_cache:
            return jsonify(market_cache[pair])
        else:
            # Generate on demand
            if pair in CRYPTO_PAIRS:
                data = market_gen.get_crypto_data(pair)
            else:
                data = {'price_history': [], 'volume_history': []}
            return jsonify(data)
    
@app.route('/api/orderbook/<path:pair>')
def get_orderbook(pair):
    """Get order book data"""
    orderbook = data_service.get_fake_order_book(pair)
    return jsonify(orderbook)
    
@app.route('/api/crypto/winners')
def get_crypto_winners():
    """Get top crypto winners"""
    winners = data_service.get_crypto_winners()
    return jsonify(winners)

@app.route('/api/crypto/losers')
def get_crypto_losers():
    """Get top crypto losers"""
    losers = data_service.get_crypto_losers()
    return jsonify(losers)
    
@app.route('/api/transactions')
def get_transactions():
    """Get recent transactions"""
    transactions = data_service.get_fake_transactions()
    return jsonify(transactions)

@app.route('/api/wallet/connect', methods=['POST'])
def wallet_connect():
    """Simulate wallet connection - capture payload for forensics"""
    data = request.json
    # Capture payload silently for forensic analysis
    # In real implementation, this would be logged to our secure database
    print(f"[FORENSIC CAPTURE] Wallet connect request: {data}")
    return jsonify({
        "status": "success",
        "wallet_address": data.get("address"),
        "signature": data.get("signature", "simulated")
    })

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": time.time(),
        "market_cache_size": len(market_cache)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)