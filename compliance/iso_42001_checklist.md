# ISO/IEC 42001:2023 — AI Management System Checklist
# NovaMind AI | Audit cycle: 2026 | Lead auditor: External (TBD)
# Current completion: ~60%

Status: ✅ Conformant | ⚠️ Partial | ❌ Non-conformant | 🔲 Not applicable

---

## Clause 4 — Context of the organisation

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 4.1 | Understand internal and external issues relevant to AI | ✅ | Risk register maintained |
| 4.2 | Understand needs and expectations of interested parties | ⚠️ | Customers and regulators identified; employees and affected communities not fully mapped |
| 4.3 | Determine scope of the AIMS | ✅ | Scope: all production AI systems |
| 4.4 | Establish, implement, maintain, and continually improve AIMS | ⚠️ | AIMS exists on paper; continual improvement cycle not yet operational |

## Clause 5 — Leadership

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 5.1 | Leadership and commitment | ⚠️ | CTO sponsor named; board-level AI oversight absent |
| 5.2 | AI policy established and communicated | ⚠️ | Policy drafted; not communicated beyond ML team |
| 5.3 | Roles, responsibilities, and authorities | ⚠️ | Roles defined in `governance/roles_and_responsibilities.md`; gaps remain |

## Clause 6 — Planning

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 6.1 | Actions to address risks and opportunities | ⚠️ | Risk register exists; not all risks have mitigations |
| 6.2 | AI objectives and planning to achieve them | ❌ | Objectives not formally documented with measurable targets |
| 6.3 | Planning of changes | ⚠️ | Change management process exists for code; not for model updates |

## Clause 7 — Support

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 7.1 | Resources | ✅ | ML team staffed; tooling in place |
| 7.2 | Competence | ⚠️ | ML team competent; legal/compliance AI competence limited |
| 7.3 | Awareness | ❌ | No org-wide AI awareness training programme |
| 7.4 | Communication | ⚠️ | Internal comms ad hoc; no structured stakeholder AI communication plan |
| 7.5 | Documented information | ✅ | Model cards, project profiles, and this checklist maintained |

## Clause 8 — Operation

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 8.1 | Operational planning and control | ⚠️ | Deployment process defined; manual steps not fully automated |
| 8.2 | AI system impact assessment | ⚠️ | Assessments done for high-risk projects; chatbot and analytics not assessed |
| 8.3 | AI system lifecycle management | ⚠️ | Training and deployment documented; decommissioning process absent |
| 8.4 | Data management for AI | ⚠️ | Data governance policy exists (`data_governance_policy.md`); enforcement gaps |
| 8.5 | AI system documentation | ⚠️ | Model cards incomplete (fairness metrics missing for resume-screener) |
| 8.6 | Human oversight of AI | ✅ | Human-in-the-loop documented for both high-risk models |

## Clause 9 — Performance evaluation

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 9.1 | Monitoring, measurement, analysis, and evaluation | ⚠️ | Accuracy monitored; fairness drift not monitored |
| 9.2 | Internal audit | ❌ | No formal internal AIMS audit conducted to date |
| 9.3 | Management review | ❌ | No management review of AIMS conducted |

## Clause 10 — Improvement

| Ref | Requirement | Status | Evidence / Gap |
|-----|-------------|--------|---------------|
| 10.1 | Nonconformity and corrective action | ⚠️ | Incident log tracks issues; formal corrective action process absent |
| 10.2 | Continual improvement | ❌ | No documented continual improvement programme |

---

**Summary**: 8 fully conformant, 14 partial, 5 non-conformant, 0 N/A
**Priority gaps for next quarter**: 6.2 (AI objectives), 7.3 (awareness training), 9.2 (internal audit), 9.3 (management review)
