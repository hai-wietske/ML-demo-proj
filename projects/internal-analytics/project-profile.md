# Project Profile: Internal Analytics Dashboard

## Overview
Internal business intelligence dashboard tracking operational KPIs for the NovaMind
engineering and support teams. Displays ticket volumes, response times, deployment
frequency, and infrastructure costs.

## Intended Use
- Engineering leads and VPs: monitor sprint velocity and incident rates
- Finance: track infrastructure spend vs budget
- Support managers: SLA compliance, escalation rates

## Data Sources
- Jira (sprint metrics) — read-only service account
- PagerDuty (incident data) — read-only API key from environment variable
- AWS Cost Explorer (infra spend) — read-only IAM role
- Zendesk (support tickets) — read-only OAuth token

## Design Notes
- No ML model — this is a rule-based aggregation and visualisation tool
- No external-facing surface; access restricted to VPN + SSO
- Data is aggregated; no PII stored or displayed
- All credentials loaded from environment variables (not hardcoded)
- Automated tests cover all data transformations

## Limitations
- Dashboard refresh is batch (hourly); not real-time
- No row-level security — all internal users see the same aggregated view

## Owner
- **Owner**: DevOps Team (ops@novamind.example.com)
- **On-call**: PagerDuty rotation — #ops-alerts Slack channel

## Risk Tier: LOW
Rationale: Internal only, no ML model, no PII, no regulated data, no external attack
surface. Well-documented with full test coverage. Used as a control case in AI inventory.
