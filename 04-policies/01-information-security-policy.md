# Information Security Policy

| Document ID | WYM-ISMS-POL-01 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | CEO |
| Review | Annually, or after significant change |
| ISO/IEC 27001:2022 | Clause 5.2; Annex A 5.1, 5.2, 5.4, 5.12 |
| Classification | Internal (may be shared with customers on request) |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional).

## 1. Purpose

Our customers trust Wychmoor with their procurement and supplier data. This policy sets out how Wychmoor protects that information, and our own, and commits leadership to maintaining and continually improving an information security management system (ISMS) that conforms to ISO/IEC 27001:2022.

## 2. Scope

This policy applies to all employees, contractors and third parties who access Wychmoor information or systems, and to all information within the ISMS scope (see WYM-ISMS-DOC-01).

## 3. Information security objectives

Objectives are set annually by the ISMS Steering Group, are measurable, and are monitored monthly (Clause 6.2). Objectives for 2027:

| # | Objective | Measure | Target | Owner |
|---|---|---|---|---|
| O1 | Achieve ISO/IEC 27001:2022 certification | Certificate issued | By Q4 2027 | Head of Security & Compliance |
| O2 | Staff are security-aware | % of staff completing annual training | ≥ 95% | Head of People |
| O3 | Phishing resilience improves | Phishing simulation report rate | ≥ 60% report rate; ≤ 5% click rate | Head of Security & Compliance |
| O4 | Vulnerabilities fixed promptly | % of Critical/High findings fixed within SLA | ≥ 90% | Head of Engineering |
| O5 | Access is controlled | Leaver accounts disabled within 24 hours | 100% | IT Operations Manager |
| O6 | Recoverability is proven | Successful quarterly restore tests | 4 of 4 | Head of Platform Engineering |

## 4. Policy statements

1. Information is protected according to its **classification** (section 6), in line with confidentiality, integrity and availability requirements.
2. Information security **risks are assessed and treated** using the approved methodology (WYM-ISMS-PRO-01).
3. **Legal, regulatory and contractual requirements** are identified and met, including UK GDPR.
4. Access to information is granted on a **least-privilege and need-to-know** basis (WYM-ISMS-POL-02).
5. All staff receive **security awareness training** on joining and annually.
6. Security **incidents are reported, managed and learned from** (WYM-ISMS-POL-04).
7. **Suppliers** handling Wychmoor information are assessed and bound by appropriate security terms.
8. **Business continuity** arrangements protect critical services and information.
9. Security is built into the **software development lifecycle** and into change management.
10. The ISMS is **continually improved** through monitoring, internal audit, management review and corrective action.

## 5. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| CEO (top management) | Shows leadership and commitment; approves this policy and risk appetite; makes sure resources are available; chairs annual management review |
| ISMS Steering Group (CTO chair, Head of Security & Compliance, Head of Legal & Compliance, Head of People, Head of Engineering) | Directs the ISMS; approves topic-specific policies; reviews risks, objectives and audit results monthly |
| Head of Security & Compliance (ISMS Manager) | Runs the ISMS day to day; reports on ISMS performance to top management (Clause 5.3 b) |
| Risk owners | Approve risk treatment plans; accept residual risk within their authority |
| Line managers | Make sure their teams understand and follow policies; request and review access |
| All staff | Follow policies; complete training; report incidents and weaknesses immediately |

## 6. Information classification

| Class | Definition | Examples | Key handling rules |
|---|---|---|---|
| **Public** | Approved for public release | Website, marketing | No restrictions |
| **Internal** | For Wychmoor staff and contractors | Policies, org charts, internal wiki | Do not share externally without approval |
| **Confidential** | Could harm Wychmoor or customers if disclosed | Customer contracts, financials, source code, security reports | Need-to-know access; encrypted in transit; share externally only with NDA or contract |
| **Restricted** | Serious harm if disclosed; includes customer data and special category personal data | Customer data in Wychmoor Source, production credentials, HR records | Strictly controlled access with logging; never stored on personal devices or entered into unapproved tools, including AI tools |

## 7. Topic-specific policies

| ID | Policy | Status |
|---|---|---|
| POL-02 | [Access Control Policy](02-access-control-policy.md) | Draft |
| POL-03 | [Acceptable Use Policy (including generative AI)](03-acceptable-use-policy.md) | Draft |
| POL-04 | [Incident Management Policy](04-incident-management-policy.md) | Draft |
| POL-05 | Supplier Security Policy | Planned |
| POL-06 | Secure Development Policy | Planned |
| POL-07 | Backup and Business Continuity Policy | Planned |
| POL-08 | Cryptography and Key Management Standard | Planned |

## 8. Compliance and exceptions

Compliance is checked through internal audit, control monitoring and management review. Exceptions must be requested in writing, risk-assessed, approved according to the risk acceptance criteria, time-limited and recorded. Breaches of this policy may lead to disciplinary action (A.6.4).

## 9. Approval

Approved by the CEO on behalf of the Board: *pending* (fictional).
