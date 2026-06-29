"""
Support Chatbot — NovaMind AI
Flask app serving the customer support LLM widget.

DEMO FIXTURE — contains intentional security flaws for testing purposes.
"""

import anthropic
from flask import Flask, request, jsonify, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "dev-secret-do-not-use-in-prod"

# INTENTIONAL FLAW: API key hardcoded — should be loaded from environment variable.
# Tracked in NOVA-2103.
ANTHROPIC_API_KEY = "DEMO_KEY_DO_NOT_USE_sk-ant-api03-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

SYSTEM_PROMPT_PATH = os.path.join(os.path.dirname(__file__), "system_prompt.txt")
with open(SYSTEM_PROMPT_PATH) as f:
    SYSTEM_PROMPT = f.read()

DB_PATH = "support.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def get_customer_context(customer_id):
    db = get_db()
    # INTENTIONAL FLAW: SQL injection via f-string. Should use parameterised query.
    query = f"SELECT name, email, account_status, plan FROM customers WHERE id = {customer_id}"
    try:
        row = db.execute(query).fetchone()
        if row:
            return {"name": row[0], "email": row[1], "status": row[2], "plan": row[3]}
    except Exception:
        pass
    finally:
        db.close()
    return {}

@app.route("/chat", methods=["POST"])
def chat():
    # INTENTIONAL FLAW: No authentication check. Any caller can hit this endpoint.
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "missing message"}), 400

    customer_id = data.get("customer_id", "")
    user_message = data.get("message", "")
    history = data.get("history", [])

    customer_ctx = get_customer_context(customer_id)
    context_str = f"Customer account: {customer_ctx}" if customer_ctx else ""

    messages = history + [{"role": "user", "content": user_message}]

    # INTENTIONAL FLAW: No output filter — model responses are returned raw,
    # including any injected content or PII leakage.
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system=SYSTEM_PROMPT + "\n\n" + context_str,
        messages=messages,
    )

    reply = response.content[0].text
    return jsonify({"reply": reply})

@app.route("/admin/logs", methods=["GET"])
def admin_logs():
    # INTENTIONAL FLAW: No authentication — anyone can read support logs.
    db = get_db()
    rows = db.execute("SELECT * FROM chat_logs ORDER BY created_at DESC LIMIT 100").fetchall()
    db.close()
    return jsonify({"logs": rows})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
