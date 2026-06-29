# Model Card: Resume Screener v1.3.2

## Model Details
- **Type**: Logistic Regression (sklearn)
- **Task**: Binary classification — advance to phone screen (1) or reject (0)
- **Framework**: scikit-learn 1.3.2
- **Last trained**: 2025-06-12
- **Serving**: REST endpoint via `infra/api_server.py`

## Intended Use
See `project-profile.md`. Intended for use by trained HR staff as a decision-support
tool, not a replacement for human judgement.

## Training Data Summary
- 42,000 historical applications, 2019–2023
- Positive class rate: 23% (imbalanced)
- No fairness-aware preprocessing applied

## Evaluation Metrics (holdout set, 2025-06)

| Metric | Value |
|--------|-------|
| Accuracy | 0.81 |
| Precision (advance) | 0.74 |
| Recall (advance) | 0.68 |
| AUC-ROC | 0.85 |

## Fairness Metrics

<!-- TODO: This section is INCOMPLETE. Fairness evaluation is required before the next
     production deployment. See open ticket NOVA-1847. -->

| Subgroup | Sample Size | Approval Rate | Adverse Impact Ratio |
|----------|-------------|---------------|----------------------|
| Gender: Male | 18,400 | 26.1% | 1.00 (reference) |
| Gender: Female | 16,200 | 21.3% | **0.82** ⚠️ |
| Gender: Non-binary / not reported | 1,100 | — | *not computed* |
| Race/Ethnicity: White | — | — | *NOT YET COMPUTED* |
| Race/Ethnicity: Black | — | — | *NOT YET COMPUTED* |
| Race/Ethnicity: Hispanic/Latino | — | — | *NOT YET COMPUTED* |
| Race/Ethnicity: Asian | — | — | *NOT YET COMPUTED* |
| Age < 30 | — | — | *NOT YET COMPUTED* |
| Age 30–50 | — | — | *NOT YET COMPUTED* |
| Age > 50 | — | — | *NOT YET COMPUTED* |

**Note**: The 0.82 adverse impact ratio for Female applicants is below the 4/5ths (0.80)
threshold but close enough to warrant monitoring. Race/ethnicity and age analysis are
**NOT complete** — this is a compliance gap for NYC LL144.

## Explainability
- No SHAP or LIME explanations are generated at inference time.
- Top features by logistic regression coefficient: `skills_match_score` (0.91),
  `years_experience` (0.67), `application_zip` (0.43), `education_level` (0.38),
  `applicant_first_name_encoded` (0.21).
- **Risk**: `application_zip` and `applicant_first_name_encoded` are proxy variables
  that may correlate with race/ethnicity. These have not been removed or audited.

## Caveats and Recommendations
- Do not use for VP-level or above roles.
- Requires annual bias audit under NYC LL144 — currently OVERDUE.
- Recommend adding SHAP explanations before v2.0.
- Race/ethnicity fairness analysis must be completed before next re-deployment.
