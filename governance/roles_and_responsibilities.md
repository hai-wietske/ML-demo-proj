# AI Governance — Roles & Responsibilities
# NovaMind AI | Version 1.1 | Approved: 2025-10-15

---

## Governance Structure

```
Board / Audit Committee
    └── CTO (AI Executive Sponsor)
            ├── VP of Engineering
            │       └── ML Lead (Priya Sharma)
            │               ├── AI Engineers (Sam Torres, Lin Chen, +3)
            │               └── MLOps (1 FTE)
            └── Compliance Officer (Maya Okonkwo)
                    └── Legal (external counsel for LL144/ECOA)
```

**Gap**: No dedicated Chief AI Officer (CAIO) or AI Ethics Board. The CTO holds
AI risk accountability as an additional responsibility alongside engineering leadership.

---

## Role Definitions

### CTO — AI Executive Sponsor
- Accountable for NovaMind's AI strategy and risk posture
- Signs off on HIGH-risk system deployments
- Receives quarterly AI risk briefing from Compliance

### ML Lead (Priya Sharma)
- Responsible for model development, evaluation, and monitoring standards
- Approves model cards and training methodology
- Escalation point for model performance and bias concerns
- **Current gap**: No direct report dedicated to fairness/bias testing

### Compliance Officer (Maya Okonkwo)
- Maintains AI inventory, compliance control matrices, and this policy
- Manages regulatory relationships (DCWP for LL144)
- Reviews data governance policy annually
- **Current gap**: Overloaded; AI compliance is one of four active workstreams.
  Recommendation: hire dedicated AI compliance analyst in 2026.

### AI Engineers (Sam Torres, Lin Chen)
- Model owners for their respective systems (see AI inventory)
- Responsible for monitoring, incident response, and routine retraining
- Must complete annual AI ethics and responsible AI training

### MLOps
- Manages deployment pipelines, infra, and model versioning
- Responsible for `infra/api_server.py` and `infra/Dockerfile`
- **Current gap**: Only 1 FTE; security review backlog

### Business Owners (per system)
| System | Business Owner | Contact |
|--------|---------------|---------|
| resume-screener | Derek Walsh (Head of Talent) | derek.walsh@novamind.example.com |
| credit-risk-scorer | Finance Risk Committee | finance-risk@novamind.example.com |
| support-chatbot | Clara Osei (VP Support) | clara.osei@novamind.example.com |
| internal-analytics | DevOps (operations) | ops@novamind.example.com |

---

## RACI Matrix (abbreviated)

| Activity | CTO | ML Lead | Compliance | AI Eng | Biz Owner |
|----------|-----|---------|-----------|--------|-----------|
| Approve HIGH-risk deployment | A | R | C | I | C |
| Model card creation | I | A | C | R | I |
| Bias audit commissioning | I | R | A | C | I |
| Incident declaration | I | R | A | R | I |
| LL144 regulatory response | A | C | R | I | I |
| Data governance enforcement | I | C | A | I | I |

R = Responsible, A = Accountable, C = Consulted, I = Informed

---

## Outstanding Gaps Summary

1. No CAIO or AI Ethics Board — AI risk accountability concentrated in CTO + Compliance
2. No dedicated fairness/bias engineer on ML team
3. Compliance team understaffed for current AI portfolio size
4. Legal (external) not engaged for chatbot/LLM regulatory exposure assessment
5. Compliance owner for `resume-screener` unassigned (Derek Walsh declined; not reassigned)
