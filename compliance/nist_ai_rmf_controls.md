# NIST AI Risk Management Framework — Control Matrix
# NovaMind AI | Last reviewed: 2026-04-15 | Reviewer: Maya Okonkwo

Status codes: ✅ Implemented | ⚠️ Partial | ❌ Not started | 🔲 N/A for org

---

## GOVERN Function

| Control ID | Control Description | Status | Notes |
|------------|--------------------|---------|----|
| GV-1.1 | Organisational AI risk policies established and communicated | ⚠️ Partial | Policy exists but not communicated to all engineering staff |
| GV-1.2 | AI risk roles and responsibilities assigned | ⚠️ Partial | Roles documented; compliance owner for resume-screener unassigned |
| GV-1.3 | AI risk governance processes integrated into enterprise risk | ❌ Not started | ERM integration not yet initiated |
| GV-2.1 | Accountability structure for AI outcomes established | ⚠️ Partial | Owners assigned for 3/4 projects |
| GV-2.2 | Escalation paths for AI incidents defined | ✅ Implemented | See `governance/incident_log.md` |
| GV-3.1 | Third-party AI risk managed | ❌ Not started | No vendor AI risk assessments conducted |
| GV-4.1 | Organisational risk tolerance for AI defined | ❌ Not started | |
| GV-5.1 | AI policies reviewed and updated regularly | ⚠️ Partial | Annual review planned but never executed |
| GV-6.1 | AI workforce trained on responsible AI | ⚠️ Partial | Training completed for ML team only; not GTM/sales |

---

## MAP Function

| Control ID | Control Description | Status | Notes |
|------------|--------------------|---------|----|
| MP-1.1 | AI system context and intended use documented | ✅ Implemented | All 4 projects have project-profile.md |
| MP-1.2 | Affected populations and stakeholders identified | ⚠️ Partial | Identified for resume-screener and credit-scorer; not chatbot |
| MP-1.3 | Legal and regulatory requirements identified | ✅ Implemented | NYC LL144, ECOA mapped |
| MP-2.1 | AI risk categories assessed (bias, safety, security) | ⚠️ Partial | Bias assessed partially; security gaps remain in chatbot |
| MP-2.2 | Impacts on individuals and communities evaluated | ❌ Not started | |
| MP-3.1 | AI system benefits and costs documented | ⚠️ Partial | Benefits documented; costs/risks incomplete |
| MP-4.1 | Data provenance and quality assessed | ⚠️ Partial | Provenance documented; quality audits pending |

---

## MEASURE Function

| Control ID | Control Description | Status | Notes |
|------------|--------------------|---------|----|
| MS-1.1 | Metrics defined for AI system performance | ✅ Implemented | Accuracy, AUC-ROC defined for both models |
| MS-1.2 | Fairness/bias metrics defined and measured | ⚠️ Partial | Gender measured; race/age NOT measured (gap) |
| MS-1.3 | Explainability requirements defined | ⚠️ Partial | SHAP computed for credit-scorer; not for resume-screener |
| MS-2.1 | Ongoing monitoring plan in place | ⚠️ Partial | Accuracy monitored; no fairness drift monitoring |
| MS-2.2 | Data and model drift detection implemented | ❌ Not started | |
| MS-2.3 | Human oversight mechanisms documented | ✅ Implemented | Documented in project profiles |
| MS-3.1 | AI system tested against adversarial inputs | ⚠️ Partial | Chatbot red-teamed; ML models not adversarially tested |
| MS-4.1 | Incident tracking and review in place | ✅ Implemented | See `governance/incident_log.md` |

---

## MANAGE Function

| Control ID | Control Description | Status | Notes |
|------------|--------------------|---------|----|
| MG-1.1 | Risk response plans documented for high-risk AI | ⚠️ Partial | Resume-screener plan drafted; credit-scorer pending |
| MG-1.2 | Decommissioning and model retirement plan exists | ❌ Not started | |
| MG-2.1 | Prioritised risks are actively remediated | ⚠️ Partial | 5 open red-team findings; LL144 audit overdue |
| MG-2.2 | Residual risk acceptance documented | ❌ Not started | |
| MG-3.1 | AI risk information shared with relevant parties | ❌ Not started | No external stakeholder reporting yet |
| MG-4.1 | Lessons learned from AI incidents captured | ✅ Implemented | Incident log maintained |

---

**Overall completion**: ~42% of controls fully implemented.
**Critical gaps**: GV-3.1 (third-party AI), MS-2.2 (drift detection), MG-1.2 (retirement plans), race/age fairness metrics.
