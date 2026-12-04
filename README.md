# ISO/IEC 27001:2022 ISMS Implementation: Wychmoor Ltd

**Portfolio project 1 of 4: GRC & Information Security Management**

> **Fictional scenario.** Wychmoor Ltd is an invented 250-person UK B2B SaaS company. This project designs and documents the core of its information security management system (ISMS). It has **not** been implemented in a live environment, audited or certified. See [assumptions-and-limitations.md](assumptions-and-limitations.md).

## What this project demonstrates

- Defining ISMS **context, interested parties and scope**, including cloud shared-responsibility interfaces
- A documented, repeatable **risk assessment methodology** with acceptance criteria and named approval authorities
- A **risk register and treatment plan** of 20 realistic risks, traced to Annex A controls
- A **Statement of Applicability** covering all **93 Annex A controls** with justifications, linked risks, owners and implementation status
- **Policies** written for real staff rather than auditors: Information Security, Access Control, Acceptable Use (with generative AI rules) and Incident Management
- A **risk-based internal audit programme**, a 3-day audit plan, a checklist and a nonconformity template

## Repository structure

| Folder | Contents | ISO/IEC 27001:2022 |
|---|---|---|
| [01-context-and-scope](01-context-and-scope/) | Organisation profile; context, interested parties and scope | 4.1 to 4.4 |
| [02-risk-management](02-risk-management/) | Risk methodology; risk register (`.xlsx` plus Markdown view) | 6.1.2, 6.1.3, 8.2, 8.3 |
| [03-statement-of-applicability](03-statement-of-applicability/) | SoA (`.xlsx` plus Markdown view) | 6.1.3 d |
| [04-policies](04-policies/) | Top-level and topic-specific policies | 5.2; A.5.1 and others |
| [05-internal-audit](05-internal-audit/) | Audit programme, plan, checklist, NC template | 9.2, 10.2 |
| [06-interview-prep](06-interview-prep/) | How to present and defend the project | - |

## Key results (fictional baseline)

| Metric | Value |
|---|---|
| Risks identified | 20 (12 High, 7 Medium, 1 Low inherent) |
| Target residual | 0 High, 13 Medium, 7 Low |
| Risks accepted | 2 (R17 physical intrusion, R18 DDoS) |
| Annex A controls applicable | 92 of 93 (8.30 excluded) |
| Baseline status | 19 implemented, 50 partial, 23 not yet implemented |

The Excel files use live formulas for scores, ratings, the heat map and the SoA summary. I recalculated them in LibreOffice to check the totals above.

## How the four portfolio projects connect

Wychmoor is designed to be reused, so the portfolio tells one coherent story:
- **SOC & SIEM:** treats risk R10 (undetected intrusion) and controls A.8.15 and A.8.16.
- **Cloud Security Assessment:** treats risks R01 and R04 (AWS misconfiguration, privileged access) and A.5.23 and A.8.9.
- **AI Governance & ISO 42001:** extends risk R15 (shadow AI) and the AUP's AI section.

## Possible v2 additions

- Asset, legal and supplier registers; management review minutes; metrics dashboard
- Simulated internal audit with sample evidence and findings
- Hands-on evidence for selected controls in a free, local lab (for example, a Microsoft 365 developer tenant if available, or Wazuh for A.8.15/8.16)
- Related TryHackMe rooms for background learning: [Governance & Regulation](https://tryhackme.com/room/cybergovernanceregulation) and [ISO 27001](https://tryhackme.com/r/room/iso27001)

## References

- ISO/IEC 27001:2022, ISO/IEC 27002:2022, ISO/IEC 27005:2022, ISO 19011:2018
- UK GDPR and Data Protection Act 2018; ICO breach reporting guidance
- NCSC guidance (passwords, incident management)
