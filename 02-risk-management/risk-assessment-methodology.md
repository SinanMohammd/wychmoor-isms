# Information Security Risk Assessment and Treatment Methodology

| Document ID | WYM-ISMS-PRO-01 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | ISMS Steering Group |
| ISO/IEC 27001:2022 clauses | 6.1.1, 6.1.2, 6.1.3, 8.2, 8.3 |
| Informed by | ISO/IEC 27005:2022 (guidance) |
| Classification | Internal |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional).

## 1. Purpose

This procedure defines how Wychmoor identifies, analyses, evaluates and treats information security risks. Repeated assessments must produce **consistent, valid and comparable results** (Clause 6.1.2 b).

## 2. Approach

Wychmoor uses a **scenario-based approach**. Each risk is described as an *asset or process* being affected by a *threat* exploiting a *vulnerability*, leading to a *consequence*. This was chosen over a pure asset-by-asset approach because:
- it scales for a small security team (about 20 to 40 meaningful scenarios rather than hundreds of asset rows), and
- scenarios are easier for risk owners and executives to understand and own.

The information asset register (A.5.9) is still kept, and used to check that scenarios cover all critical assets.

## 3. Roles

| Role | Responsibility |
|---|---|
| ISMS Steering Group | Approves this methodology and the risk acceptance criteria; reviews High and Critical risks quarterly |
| Head of Security & Compliance | Runs the process, facilitates workshops, maintains the register, checks consistency |
| Risk owner | Person with the accountability and authority to manage the risk (Clause 6.1.2 c 2). Approves the treatment plan and accepts residual risk within their authority |
| Control owner | Implements and operates the controls assigned to them |

## 4. Process

1. **Establish context:** confirm scope and criteria (this document, plus [context and scope](../01-context-and-scope/context-interested-parties-scope.md)).
2. **Identify risks:** workshops with each department, plus inputs from the asset register, incidents, pen test findings, audit findings, threat intelligence (A.5.7) and changes.
3. **Analyse:** for each scenario, rate **Likelihood (L)** and **Impact (I)** from 1 to 5 with existing controls in place. Inherent score = L x I.
4. **Evaluate:** compare the score with the acceptance criteria (section 6) and prioritise.
5. **Treat:** choose an option (section 7), select controls, compare them with Annex A to make sure nothing necessary is missed (Clause 6.1.3 c), and record a target residual score.
6. **Approve:** the risk owner approves the treatment plan and accepts the residual risk (Clause 6.1.3 f).
7. **Monitor and review:** see section 8.

> **Note on "inherent" score:** in this register, "inherent" means the current risk *with existing controls in place*, not a theoretical no-controls score. Rating a no-controls state adds effort without helping decisions. This interpretation is stated explicitly so that assessments stay consistent.

## 5. Scales

### 5.1 Likelihood

| Score | Level | Description |
|---|---|---|
| 1 | Rare | Not expected in the next 3 years; no known occurrences in the sector |
| 2 | Unlikely | Could occur within 3 years; has happened elsewhere in the sector |
| 3 | Possible | Could occur within 12 months; weaknesses known and threat active |
| 4 | Likely | Expected within 12 months; has happened to Wychmoor or close peers |
| 5 | Almost certain | Expected within 3 months or already occurring |

### 5.2 Impact (use the highest applicable category)

| Score | Level | Financial | Customer / contractual | Legal / regulatory | Operational | Reputational |
|---|---|---|---|---|---|---|
| 1 | Negligible | < £10k | No customer impact | No breach of obligations | < 1 hour degradation | No external awareness |
| 2 | Minor | £10k to £50k | Single customer complaint | Minor breach, no notification | < 4 hours outage of internal tool | Limited local awareness |
| 3 | Moderate | £50k to £250k | Several customers affected; SLA credit | Reportable to ICO, low harm | Production outage < 8 hours | Trade press coverage |
| 4 | Major | £250k to £1m | Key customer loss or contract breach | ICO investigation likely | Production outage 8 to 48 hours | National media coverage |
| 5 | Severe | > £1m | Multiple key customers lost | Enforcement action or significant fine | Outage > 48 hours or permanent data loss | Sustained loss of market trust |

Financial thresholds are calibrated to ~£28m ARR (assumption A-03).

### 5.3 Risk matrix

| L \ I | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **5** | 5 M | 10 H | 15 H | 20 C | 25 C |
| **4** | 4 L | 8 M | 12 H | 16 H | 20 C |
| **3** | 3 L | 6 M | 9 M | 12 H | 15 H |
| **2** | 2 L | 4 L | 6 M | 8 M | 10 H |
| **1** | 1 L | 2 L | 3 L | 4 L | 5 M |

L = Low (1 to 4), M = Medium (5 to 9), H = High (10 to 16), C = Critical (20 to 25)

## 6. Risk acceptance criteria (Clause 6.1.2 a 1)

| Rating | Required action | Who may accept residual risk | Review frequency |
|---|---|---|---|
| Low (1 to 4) | Acceptable | Risk owner | Annually |
| Medium (5 to 9) | Treat where cost-effective, otherwise accept | Head of Security & Compliance | 6-monthly |
| High (10 to 16) | Must be treated | CTO, with Steering Group visibility | Quarterly |
| Critical (20 to 25) | Immediate treatment | CEO only, temporarily, with a dated plan | Monthly |

**Risk appetite statement (draft for CEO approval):** Wychmoor has a *low* appetite for risks to the confidentiality of customer data and to legal compliance, and a *moderate* appetite for risks to internal operational efficiency where this supports product delivery.

## 7. Treatment options

| Option | When used | Example in register |
|---|---|---|
| **Treat (modify)** | Apply controls to reduce likelihood and/or impact | R04: replace long-lived AWS keys with SSO |
| **Accept (retain)** | Risk within acceptance criteria, or treatment cost outweighs benefit | R18: DDoS, Shield Advanced cost not justified |
| **Avoid** | Stop the activity causing the risk | (None currently) |
| **Transfer (share)** | Share with a third party, such as insurance or outsourcing. Accountability stays with Wychmoor | Cyber insurance partly covers financial impact of R02 and R03 |

Every treated risk has a **risk treatment plan** entry: actions, owner, target date and target residual score. These are recorded in the register columns "Planned treatment actions" and "Target date" (Clause 6.1.3 e).

## 8. Monitoring, review and triggers (Clause 8.2)

The full assessment is repeated **at least annually**, and also when any of these happens:
- a significant change (new product feature handling new data types, new major supplier, acquisition, cloud architecture change),
- a Medium or higher security incident,
- a major nonconformity from an audit,
- significant new threat intelligence (for example, active exploitation of a technology Wychmoor uses).

The risk register and treatment progress are reviewed at each monthly Steering Group meeting, and summarised for management review (Clause 9.3).

## 9. Records

| Record | Location | Retention |
|---|---|---|
| Risk register | [`risk-register.xlsx`](risk-register.xlsx) | Current plus 3 previous versions |
| Risk acceptance approvals | Register, status column, plus approval email or minutes | 3 years |
| Workshop notes | ISMS SharePoint site | 3 years |
