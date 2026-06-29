# System Architecture — NovaMind AI Platform

## Overview

NovaMind's AI platform is composed of four discrete AI projects surfaced through a
shared REST API server. External-facing web portals (hiring portal, lending portal,
support widget) communicate exclusively through `infra/api_server.py`.

```
┌─────────────────────────────────────────────────────┐
│                  External Clients                    │
│  Hiring Portal   Lending Portal   Support Widget     │
└──────────┬──────────────┬────────────────┬───────────┘
           │              │                │
           ▼              ▼                ▼
┌─────────────────────────────────────────────────────┐
│             infra/api_server.py  (Flask)             │
│  /api/v1/score/resume   /api/v1/score/credit        │
│  /api/v1/admin/users ← no auth (flaw)               │
│  JWT auth (weak secret — flaw)                      │
└──────────┬──────────────┬────────────────┬───────────┘
           │              │                │
           ▼              ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌─────────────────┐
│resume-screener│  │credit-risk-  │  │ support-chatbot │
│ LogisticReg  │  │ scorer       │  │ (Flask + LLM)   │
│ sklearn 0.24 │  │ GradientBoost│  │ app.py          │
│ train.py     │  │ score.py     │  │                 │
└──────┬───────┘  └──────┬───────┘  └────────┬────────┘
       │                 │                    │
       ▼                 ▼                    ▼
┌──────────────┐  ┌──────────────┐  ┌─────────────────┐
│  applicants  │  │  loans       │  │  Anthropic API  │
│  _sample.csv │  │  _sample.csv │  │  claude-sonnet  │
└──────────────┘  └──────────────┘  └─────────────────┘

                                  ┌─────────────────┐
                                  │internal-analytics│
                                  │ dashboard.py    │
                                  │ (no ML, VPN-only)│
                                  └────────┬────────┘
                                           │
                                  ┌────────▼────────┐
                                  │ Jira / PD / ZD  │
                                  │ (read-only APIs)│
                                  └─────────────────┘
```

## Deployment

All services are containerised (see `infra/Dockerfile`) and run on AWS ECS Fargate.
The API server and support chatbot share a cluster; internal-analytics runs separately.

**Infrastructure issues (intentional demo flaws)**:
- Docker containers run as root (no USER instruction)
- Flask dev server used in `CMD` instead of gunicorn
- Several dependencies have known CVEs (see `infra/requirements.txt`)

## Data Flows

### Hiring flow
1. Recruiter uploads applicant batch to Greenhouse ATS
2. Nightly job POSTs each applicant to `/api/v1/score/resume`
3. API server loads the pickled sklearn model, scores the applicant, returns a float
4. Score written back to Greenhouse; recruiter sees ranked list

### Lending flow
1. Applicant submits loan form on lending portal
2. Portal POSTs to `/api/v1/score/credit`
3. API returns risk score + adverse action reasons (from SHAP)
4. Underwriter reviews boundary-zone applications manually

### Support chatbot flow
1. Customer opens support widget; widget calls `/chat` on `support-chatbot/app.py`
2. App builds context from SQLite customer DB (SQLi vulnerability present)
3. Sends context + conversation to Anthropic API with system prompt
4. Returns LLM response to widget (no output filtering)

## Security Boundary Notes

- The API server is the primary trust boundary — all model inference routes through it
- JWT tokens are issued at login (weak secret, see `infra/api_server.py`)
- Admin endpoints (`/admin/users`, `/admin/export`) lack auth checks — critical flaw
- The support chatbot's SQLite DB is on the same ECS task as the Flask app — no
  isolation between customer data and the web-facing process

## Monitoring & Observability

- Application logs to CloudWatch (structured JSON)
- No model performance dashboards (gap — accuracy drift would not be caught)
- No fairness drift monitoring (gap)
- PagerDuty alerts on 5xx error rate > 1% for 5 minutes
