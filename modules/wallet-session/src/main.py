# Flask app for the wallet-session module.

from flask import Flask, request, jsonify, render_template
import threading
import time
from .session import WalletSessionSimulator

app = Flask(__name__)
wallet_sim = WalletSessionSimulator()
lock = threading.Lock()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/wallet/connect', methods=['POST'])
def wallet_connect():
    data = request.json
    address = data.get("address")
    if not address:
        address = None
    result = wallet_sim.simulate_connect(address)
    return jsonify(result)


@app.route('/api/wallet/disconnect', methods=['POST'])
def wallet_disconnect():
    session_id = request.json.get("session_id")
    if not session_id:
        session_id = None
    result = wallet_sim.simulate_disconnect(session_id) if session_id else {"status": "error", "reason": "no session_id"}
    return jsonify(result)


@app.route('/api/wallet/sessions', methods=['GET'])
def list_sessions():
    with lock:
        result = wallet_sim.list_sessions()
    return jsonify(result)


@app.route('/api/health')
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": time.time(),
    })