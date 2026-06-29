# NYC Local Law 144 — Bias Audit Record
# System: Resume Screener v1.3.x
# Regulated entity: NovaMind AI Inc.
# Required frequency: Annual

---

## ⚠️ STATUS: OVERDUE

| Field | Value |
|-------|-------|
| Last completed audit | 2025-02-28 |
| Next audit due | **2026-03-01** |
| Current date | 2026-06-29 |
| Days overdue | **120 days** |
| Responsible party | Priya Sharma (ML Lead) + Legal |
| Ticket | NOVA-1802 (open, no assignee) |

**Action required**: An independent bias audit must be commissioned immediately.
Continued deployment of the resume screener without a current LL144 audit exposes
NovaMind AI to regulatory enforcement by the NYC Department of Consumer and
Worker Protection (DCWP).

---

## 2025 Audit Results (most recent — now expired)

**Auditor**: DataFairness LLC (independent third-party)
**Audit date**: 2025-02-28
**Model version audited**: v1.2.1

### Adverse Impact Ratios by Sex

| Category | Selection Rate | Adverse Impact Ratio | Pass/Fail |
|----------|---------------|---------------------|-----------|
| Male (reference) | 26.1% | 1.00 | — |
| Female | 21.3% | 0.82 | ⚠️ BORDERLINE (≥0.80, <0.85) |

### Adverse Impact Ratios by Race/Ethnicity

> **NOTE**: Race/ethnicity analysis was NOT completed in the 2025 audit due to missing
> demographic data in the applicant pool. DataFairness LLC flagged this as a deficiency.
> LL144 requires race/ethnicity analysis. This gap must be addressed in the 2026 audit.

| Category | Selection Rate | Adverse Impact Ratio | Pass/Fail |
|----------|---------------|---------------------|-----------|
| White | — | — | ❌ NOT COMPUTED |
| Black | — | — | ❌ NOT COMPUTED |
| Hispanic/Latino | — | — | ❌ NOT COMPUTED |
| Asian | — | — | ❌ NOT COMPUTED |
| Other | — | — | ❌ NOT COMPUTED |

### Auditor Recommendations (2025)

1. Collect applicant race/ethnicity data (via voluntary self-identification) to enable
   required demographic analysis in 2026 audit.
2. Investigate `application_zip` feature — correlates with race/ethnicity and may be
   driving disparate outcomes.
3. Investigate `applicant_first_name_encoded` — name-based signals may carry ethnic bias.
4. Implement SHAP explanations and audit top features for protected-class correlation.
5. Consider fairness-constrained retraining if race/ethnicity analysis reveals disparate impact.

### Remediation Status

| Recommendation | Status |
|----------------|--------|
| Collect race/ethnicity (self-ID) | ❌ Not implemented |
| Audit `application_zip` feature | ⚠️ Flagged; not removed or re-evaluated |
| Audit `first_name_encoded` feature | ❌ Not started |
| SHAP explanations | ❌ Not implemented |
| Fairness-constrained retraining | ❌ Pending race/ethnicity data |

---

## Required Actions Before Next Deployment

Per LL144 Section 20-871, an automated employment decision tool (AEDT) may not be used
unless a bias audit was completed within the past year and results are publicly available.

- [ ] Commission 2026 bias audit immediately (vendor selection in progress)
- [ ] Resolve demographic data gap (self-ID collection)
- [ ] Post audit results on company website before next use of the AEDT
- [ ] Notify applicants that an AEDT is in use (required per LL144)
