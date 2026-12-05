# Risk Register (Markdown view of WYM-ISMS-REG-01 v0.1 DRAFT)

> FICTIONAL SCENARIO - Wychmoor Ltd is not a real company. Portfolio artefact, not an audited implementation.

Source of truth: [`risk-register.xlsx`](risk-register.xlsx). Scores use the 5x5 method in [`risk-assessment-methodology.md`](risk-assessment-methodology.md).

| ID | Risk | Owner | Inherent (LxI) | Treatment | Annex A | Residual target (LxI) |
|---|---|---|---|---|---|---|
| R01 | A misconfigured S3 bucket or security group exposes customer procurement data to the internet, causing a personal data breach and contract breaches. | Head of Platform Engineering | 15 High (3x5) | Treat | 5.23, 8.9, 8.16, 8.20 | 5 Medium (1x5) |
| R02 | An attacker phishes staff credentials, takes over mailboxes and uses them for invoice fraud or further intrusion. | IT Operations Manager | 16 High (4x4) | Treat | 5.17, 6.3, 8.5, 8.7 | 8 Medium (2x4) |
| R03 | Ransomware on a laptop encrypts synced SharePoint/OneDrive files and disrupts internal operations. | IT Operations Manager | 12 High (3x4) | Treat | 8.1, 8.7, 8.13, 8.19 | 6 Medium (2x3) |
| R04 | Compromise of a privileged AWS credential lets an attacker delete or exfiltrate production data and backups. | CTO | 15 High (3x5) | Treat | 5.15, 5.18, 8.2, 8.5, 8.18 | 5 Medium (1x5) |
| R05 | A leaver keeps access to SaaS tools holding customer data for days or weeks after leaving. | Head of People | 12 High (4x3) | Treat | 5.16, 5.18, 6.5, 5.11 | 6 Medium (2x3) |
| R06 | A known vulnerability in a third-party library is exploited to gain access to the application or its data. | Head of Engineering | 16 High (4x4) | Treat | 8.8, 8.25, 8.28, 8.29 | 8 Medium (2x4) |
| R07 | A breach at a sub-processor exposes Wychmoor customer contact or support data. | Head of Legal & Compliance | 8 Medium (2x4) | Treat | 5.19, 5.20, 5.21, 5.22 | 6 Medium (2x3) |
| R08 | A prolonged regional outage makes the platform unavailable beyond the 99.9% contractual SLA. | CTO | 10 High (2x5) | Treat | 5.29, 5.30, 8.13, 8.14 | 6 Medium (2x3) |
| R09 | Backups cannot be restored when needed, leading to permanent data loss. | Head of Platform Engineering | 12 High (3x4) | Treat | 8.13 | 4 Low (1x4) |
| R10 | An attacker operates in the environment for weeks without detection, increasing breach impact. | Head of Security & Compliance | 12 High (3x4) | Treat | 8.15, 8.16, 8.17, 5.25 | 6 Medium (2x3) |
| R11 | A lost laptop or personal device exposes confidential company or customer information. | IT Operations Manager | 9 Medium (3x3) | Treat | 7.9, 7.10, 8.1, 6.7 | 3 Low (1x3) |
| R12 | A support engineer views or extracts customer data without a business need. | Head of Customer Support | 8 Medium (2x4) | Treat | 5.15, 8.3, 8.11, 8.15 | 4 Low (1x4) |
| R13 | API keys or database credentials committed to GitHub are found and abused. | Head of Engineering | 12 High (3x4) | Treat | 8.4, 8.24, 8.28 | 4 Low (1x4) |
| R14 | A personal data breach is not assessed and reported to the ICO and customers within required timescales. | Head of Security & Compliance | 8 Medium (2x4) | Treat | 5.24, 5.25, 5.26, 5.27, 5.28, 6.8 | 4 Low (1x4) |
| R15 | Staff paste customer or confidential data into public AI tools, losing control of that data. | Head of Security & Compliance | 12 High (4x3) | Treat | 5.10, 5.14, 6.3, 8.12, 8.23 | 6 Medium (2x3) |
| R16 | Loss of one engineer leaves the team unable to operate or recover the platform safely. | CTO | 9 Medium (3x3) | Treat | 5.2, 5.37, 5.30 | 6 Medium (2x3) |
| R17 | Unauthorised person enters the office and steals equipment or views information. | Office Manager | 4 Low (2x2) | Accept | 7.1, 7.2, 7.3, 7.7 | 4 Low (2x2) |
| R18 | A volumetric DDoS attack makes the application unavailable for several hours. | CTO | 8 Medium (2x4) | Accept | 8.20, 8.21, 8.6 | 8 Medium (2x4) |
| R19 | An unreviewed change introduces a security defect or causes an outage. | Head of Engineering | 9 Medium (3x3) | Treat | 8.32, 8.31, 8.25 | 4 Low (2x2) |
| R20 | Wychmoor cannot evidence compliance with UK GDPR as a processor, leading to ICO action or lost deals. | Head of Legal & Compliance | 12 High (3x4) | Treat | 5.31, 5.34, 8.10, 5.33 | 6 Medium (2x3) |

## Summary

| Rating | Inherent | Residual target |
|---|---|---|
| Critical | 0 | 0 |
| High | 12 | 0 |
| Medium | 7 | 13 |
| Low | 1 | 7 |
