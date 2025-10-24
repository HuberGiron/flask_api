
import os, json, tempfile, datetime as dt
from typing import Optional
from flask import Flask, request, jsonify, abort
from flask_cors import CORS

PORT = int(os.environ.get("PORT", "8000"))
API_KEY: Optional[str] = os.environ.get("API_KEY")
FILE_PATH = os.environ.get("FILE_PATH", "data.json")

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

def require_api_key():
    if API_KEY and request.headers.get("X-API-KEY") != API_KEY:
        abort(401, description="Invalid or missing API key.")

def atomic_write_json(path: str, data) -> None:
    dir_name = os.path.dirname(path) or "."
    os.makedirs(dir_name, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dir_name, prefix=".tmp_", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, path)  # reemplazo atómico
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except Exception:
            pass

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "time": dt.datetime.utcnow().isoformat()})

@app.post("/api/save")
def save():
    require_api_key()
    if not request.data:
        abort(400, description="Empty body.")
    try:
        data = request.get_json(force=True)
    except Exception:
        abort(400, description="Body must be valid JSON.")
    atomic_write_json(FILE_PATH, data)  # sobrescribe todo
    return jsonify({"saved": True, "file": FILE_PATH}), 201

@app.get("/api/data")
def data():
    require_api_key()
    if not os.path.exists(FILE_PATH):
        abort(404, description="No data file yet.")
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            content = json.load(f)
    except json.JSONDecodeError:
        abort(500, description="Stored file is not valid JSON.")
    return jsonify(content)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
