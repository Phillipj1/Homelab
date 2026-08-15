from flask import Flask, jsonify, send_from_directory
import os
import urllib.request
import urllib.error

app = Flask(__name__)

DEFLAB_URL = "http://192.168.1.153:8080/api/stats"
API_KEY = os.getenv("DEFLAB_API_KEY")

FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def frontend(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.route("/api/stats")
def stats():
    if not API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    request = urllib.request.Request(
        DEFLAB_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}"
        }
    )

    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            data = response.read().decode("utf-8")

        return data, 200, {
            "Content-Type": "application/json"
        }
    except urllib.error.HTTPError as error:
        return jsonify({
            "error": f"DefLab returned HTTP {error.code}"
        }), error.code
    except urllib.error.URLError as error:
        print("DefLab connection error:", error)

        return jsonify({
            "error": "Could not connect to DefLab",
            "details": str(error)
        }), 502

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )