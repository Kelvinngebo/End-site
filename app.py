from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
   return jsonify({
"message": "Neema Chengula Portfolio Backend Running"
})

@app.route("/api/status")
def status():
   return jsonify({
"status": "online",
"portfolio": "Neema Chengula"
})

if __name__ == "__main__":
    app.run(debug=True)
