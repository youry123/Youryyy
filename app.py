from flask import Flask, render_template, request, jsonify, session
from api import BuyTheFansAPI
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/set_key", methods=["POST"])
def set_key():
    data = request.json
    session["api_key"] = data.get("api_key", "")
    return jsonify({"success": True})

@app.route("/api/balance", methods=["POST"])
def get_balance():
    api_key = session.get("api_key") or request.json.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    api = BuyTheFansAPI(api_key)
    return jsonify(api.balance())

@app.route("/api/services", methods=["POST"])
def get_services():
    api_key = session.get("api_key") or request.json.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    api = BuyTheFansAPI(api_key)
    return jsonify(api.services())

@app.route("/api/order", methods=["POST"])
def place_order():
    api_key = session.get("api_key") or request.json.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    data = request.json
    api = BuyTheFansAPI(api_key)
    result = api.order({
        "service": data.get("service"),
        "link": data.get("link"),
        "quantity": data.get("quantity"),
        "runs": data.get("runs"),
        "interval": data.get("interval")
    })
    return jsonify(result)

@app.route("/api/status", methods=["POST"])
def order_status():
    api_key = session.get("api_key") or request.json.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    order_id = request.json.get("order_id")
    api = BuyTheFansAPI(api_key)
    return jsonify(api.status(order_id))

@app.route("/api/refill", methods=["POST"])
def refill_order():
    api_key = session.get("api_key") or request.json.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    order_id = request.json.get("order_id")
    api = BuyTheFansAPI(api_key)
    return jsonify(api.refill(order_id))

@app.route("/api/cancel", methods=["POST"])
def cancel_orders():
    api_key = session.get("api_key") or request.json.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    order_ids = request.json.get("order_ids", [])
    api = BuyTheFansAPI(api_key)
    return jsonify(api.cancel(order_ids))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
