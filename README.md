from flask import Flask, render_template, request, jsonify, session
from api import BuyTheFansAPI
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-in-production")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/set_key", methods=["POST"])
def set_key():
    session["api_key"] = request.json.get("api_key", "")
    return jsonify({"success": True})

@app.route("/api/balance", methods=["POST"])
def get_balance():
    api_key = session.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    return jsonify(BuyTheFansAPI(api_key).balance())

@app.route("/api/services", methods=["POST"])
def get_services():
    api_key = session.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    return jsonify(BuyTheFansAPI(api_key).services())

@app.route("/api/order", methods=["POST"])
def place_order():
    api_key = session.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    data = request.json or {}
    return jsonify(BuyTheFansAPI(api_key).order({
        "service": data.get("service"),
        "link": data.get("link"),
        "quantity": data.get("quantity")
    }))

@app.route("/api/status", methods=["POST"])
def order_status():
    api_key = session.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    return jsonify(BuyTheFansAPI(api_key).status(request.json.get("order_id")))

@app.route("/api/refill", methods=["POST"])
def refill_order():
    api_key = session.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    return jsonify(BuyTheFansAPI(api_key).refill(request.json.get("order_id")))

@app.route("/api/cancel", methods=["POST"])
def cancel_orders():
    api_key = session.get("api_key")
    if not api_key:
        return jsonify({"error": "API key required"}), 400
    return jsonify(BuyTheFansAPI(api_key).cancel(request.json.get("order_ids", [])))
