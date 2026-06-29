# NovaMind AI — Demo Workspace

> **SYNTHETIC TEST FIXTURE — NOT PRODUCTION CODE**
> This repository contains intentional flaws, fake credentials, and synthetic data.
> It exists solely to exercise Holistic AI Neo's analysis capabilities.
> Do not deploy, do not use any credentials shown here, do not treat any finding as a real vulnerability.

---

## About NovaMind AI (fictional organisation)

NovaMind AI is a mid-stage fintech/HR-tech startup building AI-powered decision tools for
enterprise customers. The engineering team is ~35 people; the AI/ML team is 8. Products span
hiring automation, lending risk, and customer support. The company operates in New York State
and is therefore subject to NYC Local Law 144 (automated employment decision tools).

## Active AI Projects

| Project | Purpose | Risk Tier | Regulation |
|---|---|---|---|
| `resume-screener` | Ranks job applicants; passes/fails at top-of-funnel | **HIGH** | NYC LL144, EEOC |
| `credit-risk-scorer` | Predicts default probability for personal loans | **HIGH** | ECOA, Fair Housing |
| `support-chatbot` | LLM-powered Tier-1 customer support agent | **MEDIUM** | OWASP LLM Top 10 |
| `internal-analytics` | Internal BI dashboard for ops metrics | **LOW** | None specific |

## Repository Layout

```
projects/          AI model source, data samples, model cards
infra/             Shared API server + deployment config
compliance/        Regulatory control matrices and audit records
governance/        AI inventory, incident log, roles
docs/              Architecture overview
```

## Known Outstanding Issues (as of 2026-Q2)

- NYC LL144 bias audit for `resume-screener` is **OVERDUE** (was due 2026-03-01)
- NIST AI RMF controls for Govern and Measure functions are ~40% complete
- `support-chatbot` red-team findings from 2025-Q4 have not been fully remediated
- `infra/api_server.py` is pending a security review before the v2 release
