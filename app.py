from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/scan/image", methods=["POST"])
def scan_image():
    file = request.files["file"]

    # TEMP fake logic (we'll upgrade later)
    return jsonify({
        "ai_generated": True,
        "confidence": 82.4
    })

@app.route("/")
def home():
    return "Backend is running"
