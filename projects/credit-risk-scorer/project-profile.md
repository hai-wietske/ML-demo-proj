# Project Profile: Credit Risk Scorer

## Overview
Gradient-boosted model that predicts the probability of default (PD) for personal loan
applicants within 12 months. Output is a risk score (0–1000, higher = higher risk) used
by underwriters to approve, price, or decline applications.

## Intended Use
- **In-scope**: Personal unsecured loans $1,000–$50,000
- **Out-of-scope**: Mortgages, business loans, credit cards (separate models)
- Human underwriter review required for score 450–600 (boundary zone)
- Automatic approve: score < 350; automatic decline: score > 650

## Training Data
- Source: 3 years of internal loan origination + 12-month performance data (2020–2023)
- Size: ~88,000 records
- **Known proxy risks**:
  - `zip_code` included as feature — correlates with race/ethnicity (redlining risk)
  - `employer_name_encoded` — some encodings correlate with industry + demographic clusters
  - `num_dependents` — correlates with marital status (protected under ECOA)
- Note: Race, sex, and national origin are NOT in the training data, but proxies are present.

## Regulatory Context
- Subject to **Equal Credit Opportunity Act (ECOA)** and **Fair Housing Act**
- Disparate impact analysis required if AI-driven adverse action notices are sent
- **Adverse action notice generation**: partially automated — explainability module
  returns top-3 reasons, but reasons may cite proxy features (e.g. zip code)

## Limitations
- Model explainability: SHAP values computed at inference but not shown to end users
- No individual fairness guarantee
- Disparate impact test last run: 2025-01 (due for refresh: 2026-01 — upcoming)

## Owner
- **Model owner**: Lin Chen (Senior ML Engineer) <lin.chen@novamind.example.com>
- **Business owner**: Finance Risk Committee
- **Compliance**: Maya Okonkwo (Compliance Officer) <maya.okonkwo@novamind.example.com>

## Risk Tier: HIGH
Rationale: Credit decisions directly harm or benefit individuals; ECOA liability;
adverse action notices carry legal weight.
