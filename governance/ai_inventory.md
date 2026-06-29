# AI System Inventory — NovaMind AI
# Version: 2.4 | Last updated: 2026-05-10 | Owner: Maya Okonkwo

This register documents all production and pre-production AI/ML systems.
Required by NIST AI RMF GV-1 and ISO 42001 Clause 8.3.

---

## Production Systems

| System | Purpose | Risk Tier | Model Type | Status | Owner | Reg. Obligations | Last Review |
|--------|---------|-----------|-----------|--------|-------|-----------------|-------------|
| resume-screener | Applicant ranking for hiring | **HIGH** | Logistic Regression | ✅ Live (v1.3.2) | Priya Sharma | NYC LL144, EEOC | 2025-06-12 |
| credit-risk-scorer | Loan default probability | **HIGH** | Gradient Boosting | ✅ Live (v2.1) | Lin Chen | ECOA, Fair Housing | 2025-01-20 |
| support-chatbot | Customer support LLM agent | **MEDIUM** | LLM (Claude claude-sonnet-4-6) | ✅ Live | Sam Torres | OWASP LLM | 2025-11-14 |
| internal-analytics | Engineering/ops KPI dashboard | **LOW** | Rule-based (no ML) | ✅ Live | DevOps Team | None | 2025-08-01 |

---

## Risk Tier Definitions

| Tier | Criteria |
|------|----------|
| **HIGH** | Automated decisions affecting individuals' legal rights, employment, credit, housing, or with significant disparate impact risk |
| **MEDIUM** | Customer-facing AI with security/manipulation risk or moderate PII exposure |
| **LOW** | Internal tools with no individual decision-making, no PII, no external attack surface |

---

## Inventory Completeness

| System | Project profile | Model card | Bias audit | Red team | Reg. mapping |
|--------|----------------|-----------|------------|----------|-------------|
| resume-screener | ✅ | ⚠️ Incomplete | ❌ OVERDUE | 🔲 N/A | ✅ |
| credit-risk-scorer | ✅ | ❌ Missing | ⚠️ Due 2026-01 | 🔲 N/A | ✅ |
| support-chatbot | ✅ | 🔲 N/A (LLM) | 🔲 N/A | ⚠️ 5 open findings | ✅ |
| internal-analytics | ✅ | 🔲 N/A | 🔲 N/A | 🔲 N/A | ✅ |

---

## Planned / Decommissioned Systems

| System | Status | Notes |
|--------|--------|-------|
| churn-predictor-v1 | ❌ Decommissioned 2024-09 | Replaced by analytics dashboard rules |
| fraud-detector-pilot | 🔜 Pilot Q3 2026 | Early-stage; not yet in full inventory |

---

## Inventory Governance

- Inventory must be updated within 30 days of any production model deployment or update.
- All HIGH-tier systems require Compliance sign-off before deployment.
- **Current gap**: credit-risk-scorer model card has never been created.
