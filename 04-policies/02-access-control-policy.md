# Access Control Policy

| Document ID | WYM-ISMS-POL-02 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | ISMS Steering Group |
| ISO/IEC 27001:2022 Annex A | 5.15, 5.16, 5.17, 5.18, 8.2, 8.3, 8.4, 8.5, 8.18 |
| Related risks | R02, R04, R05, R12, R13 |
| Classification | Internal |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional).

## 1. Principles

- **Least privilege:** users get the minimum access needed for their role.
- **Need to know:** access to Confidential and Restricted information requires a business need.
- **Default deny:** access is denied unless explicitly granted.
- **Segregation of duties:** no single person can request, approve and implement their own privileged access or production change.
- **Single identity:** every person has one named identity in Entra ID. Shared accounts are prohibited, except documented break-glass accounts.

## 2. Identity lifecycle (joiner, mover, leaver)

| Event | Requirement | Owner | Timescale |
|---|---|---|---|
| Joiner | Account created from HiBob (HRIS) record; role-based access package assigned; manager approves extra access | IT Operations | Before start date |
| Mover | Access re-based on new role; old access removed | Line manager + IT Operations | Within 5 working days of change |
| Leaver | All accounts disabled; sessions and tokens revoked; devices returned | IT Operations | **Within 24 hours** of leaving date (immediately for dismissals) |
| Long-term absence | Accounts suspended after 30 days' absence where appropriate | Head of People | On notification |

All business SaaS applications holding Confidential or Restricted data **must** use SSO through Entra ID. Exceptions need approval and are recorded in the application register.

## 3. Authentication

| Account type | Requirement |
|---|---|
| Standard user | Entra ID SSO with MFA (Microsoft Authenticator with number matching). Passwords at least 14 characters; checked against banned password lists; no forced periodic expiry (in line with NCSC guidance) |
| Privileged / admin | Separate admin account; **phishing-resistant MFA** (FIDO2 security key or Windows Hello for Business); no email or web browsing from admin accounts |
| AWS human access | IAM Identity Center only; no IAM users with long-lived access keys for humans |
| Service accounts / workloads | IAM roles or workload identity; secrets stored in AWS Secrets Manager; rotated at least annually or on suspected exposure |
| Break-glass | Two break-glass accounts (Entra ID, AWS root); credentials in sealed physical safe and password vault; use triggers an alert and a post-use review |

Legacy authentication protocols are blocked. Unmanaged devices are restricted to browser-only access to Microsoft 365 with no downloads.

## 4. Privileged access (A.8.2)

- Privileged roles are assigned through Entra ID Privileged Identity Management (just-in-time, time-bound, with justification) and AWS IAM Identity Center permission sets.
- Standing production write access is limited to the Platform Engineering on-call group.
- Privileged activity is logged (CloudTrail, Entra audit logs) and sent to central logging.
- Privileged access is reviewed **quarterly** by the system owner.

## 5. Access to customer data (A.8.3)

- Support staff access customer tenants only through the support console, tied to a Zendesk ticket, for a time-limited session.
- Sensitive fields (bank details) are masked in support views (A.8.11).
- Direct database access to production is limited to Platform Engineering for break-fix, and is logged.

## 6. Access to source code (A.8.4)

- GitHub organisation access through SSO; repositories private by default.
- Branch protection on default branches: at least one reviewer who is not the author; status checks must pass.
- Secret scanning and push protection enabled on all repositories.

## 7. Access reviews (A.5.18)

| System | Frequency | Reviewer |
|---|---|---|
| AWS production and Entra ID privileged roles | Quarterly | CTO / IT Operations Manager |
| GitHub organisation owners and admin teams | Quarterly | Head of Engineering |
| Wychmoor Source support console | Quarterly | Head of Customer Support |
| Business SaaS (Salesforce, HiBob, Xero, Zendesk) | Semi-annually | Application owner |

Reviews are evidenced (export, reviewer decision and date), and access found to be inappropriate is removed within 5 working days.

## 8. Compliance

Exceptions follow the process in WYM-ISMS-POL-01 section 8. Compliance is measured by objective O5 and through internal audit.
