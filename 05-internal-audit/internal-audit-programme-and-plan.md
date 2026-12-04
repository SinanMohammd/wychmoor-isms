# Internal Audit Programme and First Audit Plan

| Document ID | WYM-ISMS-AUD-01 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance (programme manager) |
| Approver | ISMS Steering Group |
| ISO/IEC 27001:2022 | Clause 9.2.1, 9.2.2, 10.2; Annex A 5.35, 5.36, 8.34 |
| Informed by | ISO 19011:2018 (guidelines for auditing management systems) |
| Classification | Internal |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional). No audit has been carried out. The checklist and templates below are ready for use in a simulated audit.

## Part A: Audit programme (Clause 9.2.2)

### A1. Objectives

- Determine whether the ISMS conforms to Wychmoor's own requirements and to ISO/IEC 27001:2022.
- Determine whether the ISMS is effectively implemented and maintained.
- Give top management assurance before the certification audit, and identify improvements.

### A2. Auditor independence and competence

The two-person security team runs the ISMS, so it **cannot audit its own work objectively**. The approach (assumption A-06) is:
- **Clauses 4 to 10 and governance controls:** an external, contracted ISO/IEC 27001 Lead Auditor (about 6 days a year).
- **Technical and people controls:** a trained internal auditor from outside the area being audited. For example, the Finance Systems Lead, trained on an ISO/IEC 27001 Internal Auditor course, audits Engineering. Nobody audits their own department.

### A3. Risk-based audit frequency

Areas are prioritised by the risk register, incident history and the importance of the process. Every clause and every applicable Annex A control is covered at least once in the **3-year certification cycle**.

| Audit area | Clauses / controls | Basis for priority | 2027 | 2028 | 2029 |
|---|---|---|---|---|---|
| ISMS core: context, leadership, planning, risk, objectives | 4, 5, 6, 7.5 | Certification critical | Q2 | Q2 | Q2 |
| Performance evaluation and improvement | 9.1, 9.3, 10 | Certification critical | Q2 | Q2 | Q2 |
| Identity and access management | 5.15 to 5.18, 8.2 to 8.5 | High risks R02, R04, R05 | Q2 | Q1 | Q1 |
| Cloud and platform security | 5.23, 8.9, 8.13 to 8.16, 8.20 to 8.22 | High risks R01, R08, R09, R10 | Q2 | Q3 | Q3 |
| Secure development and change | 8.25 to 8.33 | High risks R06, R13, R19 | Q2 | Q3 | Q3 |
| Incident management and continuity | 5.24 to 5.30, 6.8 | R14; new process | Q2 | Q4 | Q4 |
| Supplier management | 5.19 to 5.22 | R07 | Q3 | - | Q1 |
| People controls | 6.1 to 6.7 | Lower risk; mostly implemented | Q3 | - | Q3 |
| Physical controls | 7.1 to 7.14 | Low risk; landlord-managed | Q3 | - | Q3 |
| Legal, privacy and compliance | 5.31 to 5.37 | R20 | Q3 | Q4 | - |
| Assets, classification, information transfer, threat intel, endpoints | 5.7 to 5.14, 8.1, 8.6 to 8.8, 8.10 to 8.12, 8.17 to 8.19, 8.23, 8.24, 8.34 | Mixed | Q3 | Q4 | - |

### A4. Programme records and reporting

The programme, audit plans, checklists with evidence, reports and nonconformity records are kept for at least 3 years on the ISMS SharePoint site (Clause 9.2.2, documented information). Results are reported to the Steering Group and to management review.

### A5. Finding classification

| Grade | Definition | Response |
|---|---|---|
| **Major nonconformity** | A requirement is not met at all, or there is a systemic failure that puts the ISMS outcomes in doubt | Correction and corrective action plan within 10 working days; verified before certification |
| **Minor nonconformity** | A single lapse that does not, by itself, undermine the system | Corrective action plan within 30 days |
| **Opportunity for improvement (OFI)** | Not a nonconformity, but improvement is possible | Considered by the process owner |
| **Positive finding** | Good practice worth sharing | Recorded |

---

## Part B: Audit plan, Internal Audit IA-2027-01 (ISMS core and IAM)

| Item | Detail |
|---|---|
| Audit reference | IA-2027-01 |
| Scope | Clauses 4 to 10; Annex A 5.15 to 5.18, 8.2 to 8.5 |
| Objective | Assess readiness for Stage 1 certification and effectiveness of access control |
| Criteria | ISO/IEC 27001:2022; WYM-ISMS-POL-01, POL-02, PRO-01; SoA v0.1 |
| Lead auditor | External Lead Auditor (contracted) |
| Auditor | Internal auditor (Finance Systems Lead), for IAM technical sampling |
| Dates | Planned: 3 days in May 2027 (assumption A-07) |
| Method | Remote and on-site (Manchester); interviews, document review, sampling, observation |

### B1. Schedule

| Day | Time | Activity | Auditee |
|---|---|---|---|
| 1 | 09:00 | Opening meeting | Steering Group |
| 1 | 09:30 | Clause 4: context, interested parties, scope | Head of Security & Compliance |
| 1 | 11:00 | Clause 5: leadership, policy, roles | CEO (30 min), CTO |
| 1 | 13:30 | Clause 6: risk assessment and treatment, SoA, objectives | Head of Security & Compliance |
| 1 | 15:30 | Clause 7: competence, awareness, documented information | Head of People |
| 2 | 09:00 | Clause 8: operational planning, risk treatment progress | Head of Security & Compliance, risk owners |
| 2 | 10:30 | A.5.16, 5.18: joiner/mover/leaver sampling | IT Operations Manager, Head of People |
| 2 | 13:30 | A.8.2, 8.5: privileged access in Entra ID and AWS | IT Operations Manager, Head of Platform Engineering |
| 2 | 15:30 | A.5.17, 8.4: authentication and source code access | Head of Engineering |
| 3 | 09:00 | Clause 9: monitoring, internal audit, management review | Head of Security & Compliance, CTO |
| 3 | 11:00 | Clause 10: nonconformity and continual improvement | Head of Security & Compliance |
| 3 | 13:30 | Auditor review and grading of findings | Auditors only |
| 3 | 15:30 | Closing meeting | Steering Group |

### B2. Sampling approach

| Population | Sample |
|---|---|
| Leavers in the last 6 months (HiBob) | 10, or all if fewer: compare leaving date with Entra ID disable timestamp and SaaS deactivation |
| Joiners in the last 6 months | 5: evidence of manager-approved access and completed induction training |
| Privileged role assignments (Entra PIM, AWS permission sets) | All: check justification and last access review |
| Risk register entries | 5 High risks: check owner approval, treatment progress, target dates |

---

## Part C: Audit checklist (extract)

| # | Reference | Audit question | Evidence to request | Result | Notes |
|---|---|---|---|---|---|
| 1 | 4.1 | Have internal and external issues been determined and are they reviewed? | Context document; Steering Group minutes showing review | | |
| 2 | 4.2 | Are interested parties' requirements identified, and is it decided which are addressed through the ISMS? | Interested parties register | | |
| 3 | 4.3 | Is the scope documented, including interfaces and dependencies, and are exclusions justified? | Scope statement | | |
| 4 | 5.1 | How does top management demonstrate leadership and commitment? | Interview CEO; budget approval; management review minutes | | |
| 5 | 5.2 | Is the information security policy approved, communicated and available? | Signed policy; intranet page; staff acknowledgements | | |
| 6 | 5.3 | Are ISMS roles assigned and communicated? | RACI; job descriptions | | |
| 7 | 6.1.2 | Do risk assessments produce consistent, valid and comparable results? | Methodology; compare two assessments of similar risks | | |
| 8 | 6.1.3 | Does the SoA contain all necessary controls, justifications for inclusion/exclusion and implementation status? | SoA v0.1; check exclusion of 8.30 | | |
| 9 | 6.1.3 f | Have risk owners approved the treatment plan and accepted residual risk? | Approval records for R17, R18 | | |
| 10 | 6.2 | Are objectives measurable, monitored and planned (what, who, when, how evaluated)? | Objectives table; monthly metrics | | |
| 11 | 7.2 | Is competence determined and evidenced for ISMS roles? | Training records, certificates | | |
| 12 | 7.3 | Are staff aware of the policy, their contribution and implications of nonconformity? | Interview 3 staff at random | | |
| 13 | 7.5 | Is documented information controlled (version, approval, access)? | Document register; SharePoint version history | | |
| 14 | 8.1 | Are processes planned and controlled, including outsourced processes? | Change records; supplier list | | |
| 15 | 9.1 | What is monitored and measured, by whom, and how are results analysed? | Metrics dashboard | | |
| 16 | 9.3 | Does management review include all required inputs (9.3.2) and produce decisions (9.3.3)? | Management review minutes | | |
| 17 | 10.2 | Are nonconformities corrected, root causes found, and effectiveness reviewed? | Nonconformity log | | |
| 18 | A.5.18 | Is access removed on leaving within the 24-hour target? | Sample of 10 leavers | | |
| 19 | A.8.2 | Is privileged access time-bound, justified and reviewed quarterly? | Entra PIM report; AWS Identity Center assignments; review evidence | | |
| 20 | A.8.5 | Is MFA enforced for all users and phishing-resistant MFA for admins? | Conditional Access policy export; sign-in logs | | |

---

## Part D: Nonconformity report template

| Field | Content |
|---|---|
| NC reference | IA-2027-01-NC-xx |
| Grade | Major / Minor / OFI |
| Requirement | (clause or control, plus Wychmoor policy reference) |
| Finding statement | (what was found, objectively) |
| Evidence | (records sampled, interview, observation) |
| Correction | (immediate fix) |
| Root cause | (5 whys or fishbone) |
| Corrective action | (action to prevent recurrence), owner, due date |
| Effectiveness review | (how and when effectiveness will be verified), verified by, date |

**Worked example (illustrative, not a real finding):**
- *Requirement:* A.5.18 and WYM-ISMS-POL-02 section 2 require leaver accounts to be disabled within 24 hours.
- *Finding:* 3 of 10 sampled leavers kept active Zendesk accounts for 6, 11 and 19 days after leaving.
- *Grade:* Minor nonconformity. The Entra ID process works, but SaaS apps outside SSO are missed.
- *Root cause:* Zendesk is not connected to SSO, and the leaver checklist does not list non-SSO apps.
- *Corrective action:* Connect Zendesk to Entra ID SSO with SCIM deprovisioning; add a monthly SaaS account reconciliation. Links to risk R05.
