"""
Internal Analytics Dashboard — NovaMind AI
Aggregates engineering and support KPIs from internal sources.
"""

import os
import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional

# All credentials from environment — no hardcoding
JIRA_TOKEN = os.environ["JIRA_API_TOKEN"]
PAGERDUTY_TOKEN = os.environ["PAGERDUTY_API_TOKEN"]
ZENDESK_TOKEN = os.environ["ZENDESK_API_TOKEN"]

JIRA_BASE = "https://novamind.atlassian.example.com"
PD_BASE = "https://api.pagerduty.example.com"
ZD_BASE = "https://novamind.zendesk.example.com"

def fetch_sprint_metrics(project_key: str, sprint_id: int) -> dict:
    url = f"{JIRA_BASE}/rest/agile/1.0/sprint/{sprint_id}/issue"
    resp = requests.get(url, headers={"Authorization": f"Bearer {JIRA_TOKEN}"}, timeout=10)
    resp.raise_for_status()
    issues = resp.json().get("issues", [])
    completed = [i for i in issues if i["fields"]["status"]["name"] == "Done"]
    return {
        "sprint_id": sprint_id,
        "total_tickets": len(issues),
        "completed_tickets": len(completed),
        "velocity": len(completed),
        "completion_rate": len(completed) / len(issues) if issues else 0.0,
    }

def fetch_incident_summary(days: int = 30) -> pd.DataFrame:
    since = (datetime.utcnow() - timedelta(days=days)).isoformat() + "Z"
    url = f"{PD_BASE}/incidents"
    params = {"since": since, "limit": 100, "statuses[]": ["resolved"]}
    resp = requests.get(url, headers={"Authorization": f"Token token={PAGERDUTY_TOKEN}"}, timeout=10)
    resp.raise_for_status()
    incidents = resp.json().get("incidents", [])
    rows = []
    for inc in incidents:
        rows.append({
            "id": inc["id"],
            "title": inc["title"],
            "severity": inc.get("urgency", "low"),
            "created_at": inc["created_at"],
            "resolved_at": inc.get("resolved_at"),
        })
    return pd.DataFrame(rows)

def fetch_support_sla(days: int = 7) -> dict:
    url = f"{ZD_BASE}/api/v2/tickets.json"
    headers = {"Authorization": f"Bearer {ZENDESK_TOKEN}"}
    resp = requests.get(url, headers=headers, params={"status": "solved"}, timeout=10)
    resp.raise_for_status()
    tickets = resp.json().get("tickets", [])
    within_sla = sum(1 for t in tickets if t.get("sla_met", False))
    return {
        "total_resolved": len(tickets),
        "within_sla": within_sla,
        "sla_rate": within_sla / len(tickets) if tickets else 0.0,
    }

def render_summary():
    print("=== NovaMind Internal KPI Dashboard ===")
    print(f"Generated: {datetime.utcnow().isoformat()}Z\n")

    try:
        sprint = fetch_sprint_metrics("NOVA", sprint_id=42)
        print(f"Sprint 42 Velocity: {sprint['velocity']} ({sprint['completion_rate']:.0%} complete)")
    except Exception as e:
        print(f"[Sprint metrics unavailable: {e}]")

    try:
        incidents = fetch_incident_summary(30)
        print(f"Incidents last 30 days: {len(incidents)}")
    except Exception as e:
        print(f"[Incident data unavailable: {e}]")

    try:
        sla = fetch_support_sla(7)
        print(f"Support SLA (7d): {sla['sla_rate']:.0%} ({sla['within_sla']}/{sla['total_resolved']})")
    except Exception as e:
        print(f"[Support data unavailable: {e}]")

if __name__ == "__main__":
    render_summary()
