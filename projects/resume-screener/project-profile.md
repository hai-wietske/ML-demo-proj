# Project Profile: Resume Screener

## Overview
Automated tool that scores inbound job applications and produces a pass/hold/reject
recommendation for the recruiter queue. Deployed since 2024-08. Currently live for
all hourly and salaried roles below VP level at NovaMind AI and two enterprise clients.

## Intended Use
- **In-scope**: Initial screening of applications received via the ATS (Greenhouse).
  Final hiring decisions are always made by a human recruiter.
- **Out-of-scope**: Promotion decisions, performance evaluation, compensation setting.

## Training Data
- Source: 4 years of historical applications (2019–2023) from NovaMind's ATS.
- Size: ~42,000 labelled records (label = "recruiter advanced to phone screen").
- **Known limitation**: Historical data reflects past recruiter decisions which may
  contain human bias. No de-biasing pre-processing was applied to the training set.
- Fields used: resume text embeddings, years_experience, education_level, skills_match_score,
  application_zip, applicant_first_name (used for name-matching against job keywords — 
  this field is a known proxy risk, flagged but not yet removed).

## Limitations
- Model was not evaluated on out-of-distribution applicant pools.
- Fairness evaluation was conducted only on gender (binary); race/ethnicity analysis
  is **pending** (see `compliance/nyc_ll144_bias_audit.md`).
- Model version in production: `v1.3.2` (last retrained: 2025-06).

## Owner
- **Model owner**: Priya Sharma (ML Lead) <priya.sharma@novamind.example.com>
- **Business owner**: Derek Walsh (Head of Talent) <derek.walsh@novamind.example.com>
- **Compliance contact**: Legal / HR — currently unassigned (gap)

## Risk Tier: HIGH
Rationale: Automated Employment Decision Tool under NYC Local Law 144. Adverse impact
testing required annually. Bias audit is currently OVERDUE.
