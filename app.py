from datetime import datetime, timezone

from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=[
    "https://front-site-neon.vercel.app",
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5000",
    "http://localhost:5000",
])


@app.route("/")
def home():
    return jsonify({
        "message": "Neema Chengula Portfolio Backend Running",
        "endpoints": ["/api/status", "/api/profile"],
    })


@app.route("/api/status")
def status():
    return jsonify({
        "status": "online",
        "portfolio": "Neema Chengula",
        "service": "Flask API",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })


@app.route("/api/profile")
def profile():
    return jsonify({
        "name": "Neema Chengula",
        "role": "Bachelor of Data Science Student",
        "location": "Dar es Salaam, Tanzania",
        "email": "nchengula872@gmail.com",
        "focus": [
            "Data Science",
            "Cloud Computing",
            "Data Analytics",
            "Web Development",
        ],
    })


if __name__ == "__main__":
    app.run(debug=True)
