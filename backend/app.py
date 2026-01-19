from flask import Flask, request, jsonify
from flask_cors import CORS
from scanner import scan_folder

app = Flask(__name__)
CORS(app)

@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()
    folder = data.get("path")

    result = scan_folder(folder)
    return jsonify(result)

if __name__ == "__main__":
    print("🔥 CyberGuard Pro Backend Running...")
    app.run(debug=True)
