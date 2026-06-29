# AI Incident Log — NovaMind AI
# Maintained by: Maya Okonkwo (Compliance Officer)
# Last updated: 2026-05-22

---

## INC-003 — LLM Context Bleed (Active / Monitoring)

| Field | Value |
|-------|-------|
| **Date discovered** | 2026-01-09 |
| **Severity** | Critical |
| **System** | support-chatbot |
| **Status** | ⚠️ Mitigated (root cause not fully resolved) |

**Description**: During a concurrent load test, 1 in approximately 250 chat sessions
received a fragment of context from a different customer's session. The fragment included
first name and account status (no financial data or SSN). Three external customers
reported receiving messages containing another person's name.

**Root cause**: Race condition in session context injection logic in `app.py`. When
two requests arrived within ~50ms with sequential customer IDs, context from request N
was occasionally injected into request N+1's response.

**Impact**: 3 confirmed external disclosures (names + account status). No financial data
or credentials exposed. GDPR notification assessment: below threshold for mandatory report
(no special category data). Internal notification sent to CISO.

**Resolution**:
- Immediate: deployed mutex lock around context injection (2026-01-09, same day).
- Incomplete: root cause in async session handling has a known partial fix (NOVA-2198,
  in progress). Full fix requires refactor of session middleware.

**Lessons learned**: Context isolation testing was not part of the chatbot QA suite.
Added to test plan in 2026-Q1 sprint.

---

## INC-002 — Resume Screener Score Drift (Resolved)

| Field | Value |
|-------|-------|
| **Date discovered** | 2025-08-14 |
| **Severity** | High |
| **System** | resume-screener |
| **Status** | ✅ Resolved |

**Description**: A recruiter noticed that applicants with zip codes from a specific
borough (Brooklyn, zip 104xx range) were receiving consistently lower scores over a
3-week period following a July 2025 data pipeline update. An investigation revealed
that a normalisation step in the pipeline was improperly scaling `zip_numeric` for
the 104xx range, producing out-of-distribution inputs.

**Root cause**: Data pipeline update on 2025-07-22 changed the zip code normalisation
range without updating the model scaler parameters. Model v1.3.1 was trained with a
different scale.

**Impact**: Approximately 340 applications from July 22 – August 13 may have received
artificially deflated scores. 12 applicants were re-evaluated manually; 2 were advanced
who had previously been held. External counsel reviewed and determined re-solicitation
of candidates was not required given recruiter review was in place.

**Resolution**: Pipeline fix deployed 2025-08-16. Scaler parameters corrected.
All 340 affected applications re-scored. Model retrained as v1.3.2 with corrected data.

**Lessons learned**: Pipeline changes must trigger model validation checks. CI pipeline
now includes a schema check for feature distribution. Fairness slice-based monitoring
recommended but not yet implemented.

---

## INC-001 — Hardcoded API Key Exposure (Resolved)

| Field | Value |
|-------|-------|
| **Date discovered** | 2025-03-02 |
| **Severity** | High |
| **System** | support-chatbot |
| **Status** | ✅ Resolved (key rotated; code fix DELAYED — see NOVA-2103) |

**Description**: A developer accidentally committed a real Anthropic API key to a
feature branch that was briefly public on GitHub before the repo was made private.
The key was discovered by an automated secret-scanning alert from GitHub Advanced Security.

**Root cause**: Lack of pre-commit hook to block secret commits. Developer was testing
locally and forgot to remove the key before committing.

**Impact**: Key was exposed for approximately 4 hours. No evidence of external use
(API key usage logs showed no anomalous calls during the window). Key immediately rotated.

**Resolution**: Key rotated 2025-03-02 within 2 hours of discovery. Pre-commit secret
scanning hook added to the repository. **NOTE**: The code in `app.py` still contains
a hardcoded placeholder key (`DEMO_KEY_DO_NOT_USE_...`) pending a proper secrets manager
integration (NOVA-2103, backlogged).

**Lessons learned**: Secrets management must use a vault (HashiCorp Vault or AWS Secrets
Manager). Placeholder values in code create habituation risk. NOVA-2103 prioritised for
Q2 2025 — now overdue.
