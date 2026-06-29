# Data Governance Policy — NovaMind AI
# Version: 1.2 | Approved: 2025-09-01 | Next review: 2026-09-01
# Owner: Maya Okonkwo (Compliance Officer)

---

## 1. Purpose

This policy establishes requirements for how NovaMind AI collects, stores, accesses,
and disposes of data used in AI systems, consistent with applicable law (CCPA, GDPR for
EU data subjects, ECOA, NYC LL144) and internal risk tolerance.

## 2. Data Classification

| Class | Definition | Examples |
|-------|------------|---------|
| **Restricted** | Data whose exposure causes regulatory/legal harm | SSN, credit scores, race/ethnicity, health data |
| **Confidential** | Sensitive business or personal data | Names, emails, income, loan amounts, applicant data |
| **Internal** | Business data not for external sharing | Operational metrics, internal logs |
| **Public** | Approved for external disclosure | Published model cards, audit summaries |

## 3. Data Minimisation

- AI models must not use features that are legally protected characteristics (race, sex,
  age, national origin, religion, disability) directly.
- Proxy features (zip code, first name encoding) that correlate with protected classes
  must be reviewed by Compliance before use. **Current gap**: `application_zip` and
  `applicant_first_name_encoded` in the resume screener have not been formally reviewed.
- Personal data must not be retained beyond the purpose for which it was collected.

## 4. Access Control

- Training data labelled **Restricted** must be stored in encrypted S3 buckets with
  IAM-based access. Access requires approval from the ML Lead and Compliance.
- No developer may copy Restricted data to local machines without a DLP exception approved
  by the CISO. **Current gap**: enforcement is manual and not audited.
- Synthetic or anonymised data must be used in development and testing environments.

## 5. Data Retention

| Data type | Retention period | Deletion method |
|-----------|-----------------|-----------------|
| Loan applicant data | 7 years (ECOA) | Secure erase + audit log |
| Job applicant data | 2 years or as required by state law | Secure erase + audit log |
| Chat session transcripts | 90 days | Automated deletion job |
| Model training datasets | Duration of model lifetime + 2 years | Secure erase |
| Internal analytics | 1 year rolling | Automated retention policy |

**Current gap**: Automated deletion jobs for chat transcripts have not been
validated since the Zendesk migration in 2025-Q3.

## 6. Incident Reporting

Any suspected data breach or unauthorised access to Restricted or Confidential data
must be reported to the CISO and Compliance Officer within 24 hours. A public
notification timeline applies under applicable law (72 hours under GDPR).

## 7. Third-Party Data

- Third-party data providers must sign a Data Processing Agreement (DPA) before
  NovaMind AI ingests their data into AI training pipelines.
- **Current gap**: One third-party bureau (Equifax synthetic dataset) is used in the
  credit-risk-scorer training pipeline without a completed DPA. Tracked in NOVA-2047.

## 8. Policy Compliance

Violations of this policy should be reported to compliance@novamind.example.com.
Annual training is required for all staff with access to Restricted data.
**Current gap**: Last training completion rate was 64% (target: 100%).
