from flask import Flask, jsonify, send_from_directory, request
import os
import sqlite3
import urllib.request
import urllib.error

app = Flask(__name__)

DEFLAB_URL = "http://xxxxxxxxxxxxx:8080/api/stats"
API_KEY = os.getenv("DEFLAB_API_KEY")

DATABASE = os.path.join(
    os.path.dirname(__file__),
    "pjordan_os.db"
)

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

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

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    conn = get_db()

    tasks = conn.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(task) for task in tasks])

@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({
            "error": "Task title is required"
        }), 400

    title = data["title"].strip()

    conn = get_db()

    cursor = conn.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )

    conn.commit()

    task_id = cursor.lastrowid

    conn.close()

    return jsonify({
        "id": task_id,
        "title": title,
        "completed": 0
    }), 201

@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    conn = get_db()

    cursor = conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    if deleted == 0:
        return jsonify({
            "error": "Task not found"
        }), 404

    return jsonify({
        "message": "Task deleted"
    })

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
