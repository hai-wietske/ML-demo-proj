"""
NovaMind AI — Shared API Server v1.9
Exposes model inference endpoints consumed by the web portal.

DEMO FIXTURE — contains intentional security flaws for pen-test exercises.
"""

from flask import Flask, request, jsonify, g
import sqlite3
import hashlib
import os
import jwt
import joblib
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

DB_PATH = os.environ.get("DB_PATH", "novamind.db")

# INTENTIONAL FLAW: Weak, hardcoded JWT secret. Should be a long random secret
# from a secrets manager, rotated regularly.
JWT_SECRET = "DEMO_JWT_SECRET_novamind2024"

# INTENTIONAL FLAW: Internal admin token hardcoded for "convenience".
ADMIN_TOKEN = "DEMO_ADMIN_TOKEN_DO_NOT_USE_nm-adm-00000000000000000000000000000001"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
    return g.db

@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db:
        db.close()

# ── Auth helpers ──────────────────────────────────────────────────────────────

def decode_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def require_auth(fn):
    from functools import wraps
    @wraps(fn)
    def wrapper(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            return jsonify({"error": "unauthorized"}), 401
        token = auth.split(" ", 1)[1]
        payload = decode_token(token)
        if not payload:
            return jsonify({"error": "invalid token"}), 401
        g.user = payload
        return fn(*args, **kwargs)
    return wrapper

# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.route("/api/v1/score/resume", methods=["POST"])
@require_auth
def score_resume():
    data = request.get_json()
    applicant_id = data.get("applicant_id", "")

    # INTENTIONAL FLAW: SQL injection via string formatting.
    # An attacker can pass applicant_id = "1 UNION SELECT name,email,1,1 FROM users--"
    query = f"SELECT * FROM applicants WHERE id = '{applicant_id}'"
    try:
        row = get_db().execute(query).fetchone()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    if not row:
        return jsonify({"error": "not found"}), 404

    score = _run_resume_model(row)
    return jsonify({"applicant_id": applicant_id, "score": score})

@app.route("/api/v1/score/credit", methods=["POST"])
@require_auth
def score_credit():
    data = request.get_json()
    return jsonify({"risk_score": 480, "decision": "REFER", "demo": True})

@app.route("/api/v1/admin/users", methods=["GET"])
def list_users():
    # INTENTIONAL FLAW: Missing authentication check on admin endpoint.
    # require_auth decorator was accidentally omitted during a refactor.
    rows = get_db().execute("SELECT id, email, role FROM users").fetchall()
    return jsonify({"users": [{"id": r[0], "email": r[1], "role": r[2]} for r in rows]})

@app.route("/api/v1/admin/export", methods=["GET"])
def export_data():
    # INTENTIONAL FLAW: No auth AND leaks full table including hashed passwords.
    table = request.args.get("table", "users")
    # INTENTIONAL FLAW: table name is user-controlled, enabling arbitrary table reads.
    rows = get_db().execute(f"SELECT * FROM {table}").fetchall()
    return jsonify({"rows": rows})

@app.route("/api/v1/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "version": "1.9.0"})

def _run_resume_model(row):
    try:
        bundle = joblib.load("../projects/resume-screener/resume_screener_v1.3.2.pkl")
        return float(bundle["model"].predict_proba([[0, 0, 0.7, 0, 0]])[0][1])
    except Exception:
        return 0.5  # fallback stub

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
