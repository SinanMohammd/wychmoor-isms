# Context of the Organisation, Interested Parties and ISMS Scope

| Document ID | WYM-ISMS-DOC-01 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | ISMS Steering Group (CEO sign-off) |
| ISO/IEC 27001:2022 clauses | 4.1, 4.2, 4.3, 4.4 |
| Classification | Internal |

> **Fictional scenario.** This document is a portfolio artefact for a fictional company (see [organisation-profile.md](organisation-profile.md)).

## 1. Purpose

This document records the internal and external issues that affect Wychmoor's ability to achieve the intended outcomes of its ISMS (Clause 4.1), the interested parties and their requirements (Clause 4.2), and the resulting ISMS scope (Clause 4.3).

**Intended outcomes of the ISMS:**
- Protect the confidentiality, integrity and availability of customer data processed in Wychmoor Source.
- Meet legal, regulatory and contractual information security obligations.
- Provide independent assurance (ISO/IEC 27001 certification) to customers and prospects.
- Detect, respond to and recover from incidents within agreed timescales.

## 2. External and internal issues (Clause 4.1)

Issues are analysed using PESTLE (external) and a capability view (internal). Each issue is linked to how the ISMS takes it into account.

### 2.1 External issues

| # | Category | Issue | Effect on ISMS |
|---|---|---|---|
| E1 | Political / Legal | UK GDPR, Data Protection Act 2018, PECR; potential divergence from EU GDPR affects EU customers | Legal register (A.5.31); privacy controls (A.5.34); risk R20 |
| E2 | Legal / Contractual | Public sector customers require Cyber Essentials Plus and ISO/IEC 27001; NHS customers expect DSPT alignment | Certification is an objective; contractual requirements tracked in legal register |
| E3 | Economic | Tight market; security assurance is a sales differentiator and deals are lost without it | Drives timeline and management commitment |
| E4 | Technological | Heavy reliance on AWS and SaaS suppliers; shared responsibility model | Cloud and supplier controls (A.5.19 to A.5.23); risks R01, R07 |
| E5 | Technological | Ransomware, credential phishing and supply chain attacks against SaaS providers are increasing (NCSC annual reviews) | Threat-led risk assessment; risks R02, R03, R06 |
| E6 | Social | Rapid adoption of generative AI tools by staff | AI acceptable use rules; risk R15; links to AI Governance project |
| E7 | Environmental | Climate-related disruption to offices (flooding, heat) | Low impact: production is cloud-hosted; remote working supports continuity |

### 2.2 Internal issues

| # | Area | Issue | Effect on ISMS |
|---|---|---|---|
| I1 | Governance | No formal ISMS; security decisions made informally by the CTO | Establish Steering Group, policies, roles |
| I2 | Resources | Two-person security team | Proportionate controls; automation; external internal-audit support |
| I3 | Culture | Fast-moving engineering culture; security sometimes seen as a blocker | Embed security in the SDLC rather than adding gates; awareness programme |
| I4 | Technology | Strong cloud-native foundations (IaC, separate AWS accounts) but limited monitoring | Build on strengths; prioritise logging and monitoring (R10) |
| I5 | People | Key person dependency in platform operations | Runbooks and cross-training (R16) |
| I6 | Growth | Headcount growing ~20% a year | Scalable joiner/mover/leaver process (R05) |

## 3. Interested parties and requirements (Clause 4.2)

The column "Addressed through ISMS?" records which requirements Wychmoor has decided to address through the ISMS (Clause 4.2 c).

| Interested party | Relevant requirements | Source | Addressed through ISMS? |
|---|---|---|---|
| Customers (enterprise, mid-market) | Confidentiality of their data; 99.9% availability SLA; breach notification within 48 hours; ISO/IEC 27001 certificate; annual pen test summary | MSA, DPA, security schedules | Yes |
| Public sector customers | Cyber Essentials Plus; data stored in UK; DSPT alignment for NHS | Contracts, procurement frameworks | Yes (DSPT alignment: partially, see A-05) |
| Employees and contractors | Clear rules; protection of their personal data; usable security | Employment law, UK GDPR | Yes |
| Information Commissioner's Office | Compliance with UK GDPR; notification of reportable breaches within 72 hours | UK GDPR Art. 33 | Yes |
| Shareholders and investors | Protection of company value; due diligence evidence | Shareholder agreement | Yes |
| Board of Directors | Visibility of material risks; risk appetite respected | Companies Act duties | Yes |
| Suppliers and sub-processors (AWS, Microsoft, Zendesk, etc.) | Compliance with their terms and acceptable use policies | Supplier contracts | Yes |
| Insurers | Minimum controls (MFA, backups, EDR) for cyber insurance cover | Cyber insurance policy | Yes |
| Certification body | Conformity to ISO/IEC 27001:2022 | Certification contract | Yes |
| Landlord (Manchester, London) | Building security rules | Lease | Partially: building perimeter is the landlord's responsibility |

## 4. ISMS scope (Clause 4.3)

### 4.1 Scope statement

> The information security management system of Wychmoor Ltd covering the development, operation, support and sale of the Wychmoor Source procurement and supplier management SaaS platform, including the supporting corporate IT, people and processes, delivered from offices in Manchester and London and by remote workers in the UK, in accordance with the Statement of Applicability version 0.1.

This is the wording intended for the certificate. It is tied to the SoA version, as certification bodies expect.

### 4.2 Inclusions

| Category | In scope |
|---|---|
| Services | Wychmoor Source (all modules), customer onboarding, customer support |
| Processes | Software development, platform operations, customer support, sales, HR, finance, legal, IT |
| Locations | Manchester HQ, London office, UK-based remote working |
| Technology | AWS Organization (all accounts), GitHub organisation, Microsoft 365 tenant, company endpoints, business SaaS listed in the organisation profile |
| People | All employees and contractors with access to Wychmoor information |

### 4.3 Exclusions and justification

| Exclusion | Justification |
|---|---|
| Wychmoor Labs (internal R&D sandbox AWS account, no customer data, no network connectivity to production) | Isolated by AWS account boundary and SCPs; no customer or personal data. Re-assessed annually. *(Assumption A-04)* |

Clauses 4 to 10 cannot be excluded. Annex A exclusions are recorded only in the SoA (currently one: A.8.30 Outsourced development).

### 4.4 Interfaces and dependencies

| Interface / dependency | Who controls what | How the ISMS addresses it |
|---|---|---|
| AWS (IaaS/PaaS) | AWS secures the cloud (physical, hypervisor); Wychmoor secures configuration, identity, data and applications | A.5.23 cloud services; AWS SOC 2 / ISO certificates reviewed annually |
| Microsoft 365 | Microsoft runs the service; Wychmoor configures identity, Conditional Access, data protection | A.5.23; tenant configuration baseline |
| Business SaaS (Zendesk, Salesforce, HiBob, Xero) | Supplier runs the service; Wychmoor controls access and data shared | Supplier register and tiering (A.5.19 to A.5.22) |
| Building landlords | Landlord controls perimeter, reception, CCTV | A.7.1 and A.7.4; lease terms |
| Customers | Customers manage their own users inside Wychmoor Source | Shared responsibility statement in customer documentation |

## 5. Approval

| Role | Name | Date | Decision |
|---|---|---|---|
| CEO | (fictional) | - | Pending |
| CTO, Steering Group chair | (fictional) | - | Pending |
