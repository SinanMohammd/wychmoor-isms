# Organisation Profile: Wychmoor Ltd

> **Fictional scenario.** Wychmoor Ltd, its people, systems and figures are invented for this portfolio. Any resemblance to a real organisation is coincidental.

| Item | Detail |
|---|---|
| Legal entity | Wychmoor Ltd, private limited company registered in England and Wales |
| Founded | 2016 |
| Headcount | ~250 (Engineering 85, Customer Success & Support 45, Sales & Marketing 50, G&A 40, Product 30) |
| Revenue | ~£28m ARR |
| Locations | Manchester (HQ, ~140 desks), London (sales office, ~25 desks), hybrid and remote staff across the UK |
| Product | **Wychmoor Source**, a multi-tenant B2B SaaS platform for procurement and supplier management |
| Customers | ~400 mid-market and enterprise organisations in the UK and EU, including two NHS trusts and several local authorities |
| Data processed | Customer supplier records, contract documents, purchase orders, user identity data (names, business emails), limited bank details for supplier payments |
| GDPR role | Processor for customer data in Wychmoor Source; controller for employee, prospect and customer contact data |

## Technology landscape

| Area | Technology |
|---|---|
| Production hosting | AWS, London region (eu-west-2), multi-AZ; Amazon RDS (PostgreSQL), S3, ECS Fargate, CloudFront, AWS WAF |
| Infrastructure as code | Terraform, deployed via GitHub Actions |
| Source code | GitHub (private organisation, SSO enforced) |
| Corporate IT | Microsoft 365 E3 with Defender for Office 365 Plan 1, Entra ID, Intune, Microsoft Defender for Endpoint |
| Endpoints | ~270 Windows and macOS laptops, all company-owned; some staff access email from personal phones |
| Business SaaS | Salesforce (CRM), Zendesk (support), HiBob (HRIS), Xero (finance), Slack, Jira/Confluence |
| AWS accounts | Organization with separate accounts: management, production, staging, development, logging |

## Security organisation

| Role | Holder (fictional) | ISMS responsibility |
|---|---|---|
| CEO | Top management | ISMS sponsor; approves Information Security Policy and risk appetite |
| CTO | Executive | Chair of ISMS Steering Group; owner of technical risks |
| Head of Security & Compliance | Reports to CTO | ISMS Manager; owns risk process, SoA, internal audit programme |
| Head of Legal & Compliance | Reports to CFO | Legal register, contracts, supplier agreements; DPO function (part-time) |
| IT Operations Manager | Reports to CTO | Corporate IT controls (Entra ID, Intune, M365) |
| Head of Platform Engineering | Reports to CTO | AWS production controls |
| Head of People | Reports to CEO | People controls (screening, training, joiners/leavers) |

The security team is small: the Head of Security & Compliance and one Security Engineer. This is typical for a company of this size and is a constraint that shapes the design. The ISMS has to be proportionate, and some work, such as internal audit, may need external support.

## Why Wychmoor is implementing an ISMS

1. **Sales pressure:** enterprise and public sector buyers increasingly require ISO/IEC 27001 certification in tenders. Three deals worth ~£1.2m ARR stalled in the last year on security questionnaires.
2. **Regulatory obligations:** UK GDPR and the Data Protection Act 2018, as processor for customer data.
3. **Risk reduction:** a phishing incident in 2025 led to a compromised mailbox. It was contained, but it showed gaps in incident response.
4. **Investor due diligence:** a Series C round is planned and investors expect a mature security posture.

**Target:** Stage 1 certification audit in Q3 2027 and Stage 2 in Q4 2027 (assumption A-07).
