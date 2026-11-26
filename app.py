from flask import Flask, render_template, request, jsonify
import sqlite3, os
from datetime import datetime

app = Flask(__name__)
DB_PATH = os.environ.get("DATABASE_PATH", "flowcity.db")

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS simulations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            area TEXT NOT NULL,
            crowd INTEGER NOT NULL,
            density TEXT NOT NULL,
            recommendation TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/simulate", methods=["POST"])
def simulate():
    data = request.get_json(silent=True) or {}
    area = str(data.get("area", "Main Gate")).strip()
    try:
        crowd = int(data.get("crowd", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Please enter a valid crowd number."}), 400
    if not area or crowd < 0 or crowd > 10000:
        return jsonify({"error": "Choose an area and enter a crowd value from 0 to 10000."}), 400

    # Demonstration model using sample thresholds, not live sensor data.
    if crowd < 30:
        density, recommendation = "Low", "The selected area appears manageable. Keep monitoring."
    elif crowd < 70:
        density, recommendation = "Medium", "Consider guiding visitors through the alternate route."
    else:
        density, recommendation = "High", "Potential congestion detected. Direct visitors to the alternate route."

    with db() as conn:
        cur = conn.execute(
            "INSERT INTO simulations(area,crowd,density,recommendation,created_at) VALUES(?,?,?,?,?)",
            (area, crowd, density, recommendation, datetime.now().isoformat(timespec="seconds"))
        )
        sim_id = cur.lastrowid
    return jsonify({
        "id": sim_id, "area": area, "crowd": crowd, "density": density,
        "recommendation": recommendation,
        "routes": [
            {"name": "Route A – Main Corridor", "distance": "120 m", "status": "Standard"},
            {"name": "Route B – Library Walkway", "distance": "160 m", "status": "Alternative"}
        ]
    })

@app.route("/api/results")
def results():
    with db() as conn:
        rows = conn.execute("SELECT * FROM simulations ORDER BY id DESC LIMIT 10").fetchall()
    return jsonify([dict(r) for r in rows])

@app.route("/health")
def health():
    return jsonify({"status": "ok", "app": "FlowCity"})

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
