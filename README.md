# ISO/IEC 27001:2022 ISMS: Wychmoor Ltd

Design and documentation of an information security management system (ISMS) for Wychmoor Ltd, a fictional UK-based B2B procurement SaaS company, aligned to ISO/IEC 27001:2022.

> **Fictional organisation.** Wychmoor Ltd, its people, systems and figures are invented. Any resemblance to a real organisation is coincidental. The ISMS described here has **not** been implemented in a live environment, audited or certified. See [assumptions-and-limitations.md](assumptions-and-limitations.md).

## The organisation

Wychmoor Ltd has about 250 staff, with offices in Manchester and London and remote workers across the UK. Its product, **Wychmoor Source**, is a multi-tenant procurement and supplier management platform hosted on AWS (London region). Corporate IT runs on Microsoft 365, Entra ID and Intune. The company processes customer supplier records, contracts and user identity data, acting mainly as a UK GDPR processor.

The full profile is in [organisation-profile.md](01-context-and-scope/organisation-profile.md).

## Scope and objectives

**ISMS scope** (summary of the statement in the [scope document](01-context-and-scope/context-interested-parties-scope.md)):

> The information security management system of Wychmoor Ltd covering the development, operation, support and sale of the Wychmoor Source procurement and supplier management SaaS platform, including the supporting corporate IT, people and processes, delivered from offices in Manchester and London and by remote workers in the UK.

**Intended outcomes of the ISMS:**
- Protect the confidentiality, integrity and availability of customer data processed in Wychmoor Source.
- Meet legal, regulatory and contractual information security obligations, including UK GDPR.
- Provide independent assurance to customers through ISO/IEC 27001 certification.
- Detect, respond to and recover from incidents within agreed timescales.

**What the documentation covers:**
- ISMS context, interested parties and scope, including the shared-responsibility interfaces with AWS, Microsoft and other suppliers (Clauses 4.1 to 4.4).
- A repeatable, scenario-based risk assessment methodology with defined likelihood and impact scales, risk acceptance criteria and named acceptance authorities (6.1.2).
- A risk register and treatment plan of 20 risks, each traced to Annex A controls (6.1.3, 8.2, 8.3).
- A Statement of Applicability covering all 93 Annex A controls, with a justification, linked risks, an owner and a baseline status for each (6.1.3 d).
- A top-level Information Security Policy and topic-specific policies for Access Control, Acceptable Use (including generative AI) and Incident Management (5.2, A.5.1).
- A risk-based internal audit programme, a three-day audit plan, an audit checklist and a nonconformity template (9.2, 10.2).

## Repository structure

| Folder | Contents | ISO/IEC 27001:2022 |
|---|---|---|
| [00-document-control](00-document-control/) | Document control procedure; document register | 7.5 |
| [01-context-and-scope](01-context-and-scope/) | Organisation profile; context, interested parties and scope | 4.1 to 4.4 |
| [02-risk-management](02-risk-management/) | Risk methodology; risk register (`.xlsx` and Markdown view); traceability register | 6.1.2, 6.1.3, 8.2, 8.3 |
| [03-statement-of-applicability](03-statement-of-applicability/) | Statement of Applicability (`.xlsx` and Markdown view) | 6.1.3 d |
| [04-policies](04-policies/) | Information security policy and topic-specific policies | 5.2; A.5.1 and related controls |
| [05-internal-audit](05-internal-audit/) | Audit programme, audit plan, checklist, nonconformity template | 9.2, 10.2 |
| [06-interview-prep](06-interview-prep/) | Notes explaining key design decisions and likely review questions | - |
| [tools](tools/) | Python scripts that generate the risk register and SoA workbooks from a single data source, build the traceability register, compare workbooks and check document control | - |
| [evidence](evidence/) | Sanitised evidence records for real activities on this repository, each with an evidence label | 7.5.3 |
| [.github](.github/) | Pull request template used for changes to `main` | 7.5.2, 7.5.3 |

[assumptions-and-limitations.md](assumptions-and-limitations.md) records every scenario assumption and the known limitations of the current documentation.

## Baseline assessment results

These figures describe **Wychmoor's fictional starting position**, as recorded in the risk register and Statement of Applicability. They are the output of a simulated baseline gap assessment. **They do not describe controls that have actually been implemented or tested**, and they do not mean Wychmoor has an operational or certified ISMS.

| Measure | Fictional baseline |
|---|---|
| Risks identified | 20: 12 High, 7 Medium, 1 Low (current risk, with existing controls) |
| Target residual risk, once planned treatments are complete | 0 High, 13 Medium, 7 Low |
| Risks accepted within the acceptance criteria | 2: R17 (physical intrusion), R18 (DDoS) |
| Annex A controls applicable | 92 of 93; A.8.30 (outsourced development) excluded with justification |
| Hypothetical existing-control status in Wychmoor's scenario | 19 implemented, 50 partially implemented, 23 not implemented |

The workbooks calculate risk scores, ratings, heat maps and the SoA summary with live formulas. The totals above were checked after a full recalculation in LibreOffice.

## Planned development

The documentation above is the design baseline. The next stage puts parts of the ISMS into practice and generates evidence that can be inspected independently. Each item will be recorded with exactly one status, and nothing will be described as implemented without supporting evidence:

| Status | Meaning |
|---|---|
| **Verified** | Configured and tested, with a retained artefact (export, log or screenshot) |
| **Performed** | Activity carried out, with a dated record |
| **Simulated** | Organisational act requiring people who do not exist (such as executive approval), clearly labelled |
| **Documented only** | Described, but not put into practice |

**Planned implementation and evidence-generation activities:**
- **Document control (7.5):** version control for all ISMS documents, with changes proposed through pull requests, validated with scripted checks run before each merge, and a protected main branch.
- **ISMS management platform:** a self-hosted open-source GRC tool holding the risk register, applied controls, evidence links and audit records.
- **Traceability:** a register linking each risk to its controls, policy clauses, implementation activities and evidence. A first version, [WYM-ISMS-REG-02](02-risk-management/traceability-register.md), is generated from the risk data and policy headers. It links each risk to its Annex A controls, explicitly related policies and planned treatment. Policy clause, implementation activity and evidence links are not yet included.
- **Supporting registers:** information assets (A.5.9), legal and regulatory requirements (A.5.31) and suppliers (A.5.19).
- **Technical controls with tests:** secure development controls on a demonstration code repository (A.8.4, A.8.8, A.8.28, A.8.32), a backup and restore test (A.8.13), and identity controls in a Microsoft 365 test tenant if one can be obtained free of charge (A.5.17, A.8.5).
- **Operating the ISMS:** an incident response tabletop exercise (A.5.24 to A.5.27), supplier assessments based on suppliers' published assurance reports (A.5.19 to A.5.22), and metrics reporting against the ISMS objectives (9.1).
- **Performance evaluation:** an internal audit against the collected evidence, corrective actions (10.2) and a management review (9.3).

The Statement of Applicability and risk register will be updated only where evidence supports a change.

## References

- ISO/IEC 27001:2022, ISO/IEC 27002:2022, ISO/IEC 27005:2022, ISO 19011:2018
- UK GDPR and the Data Protection Act 2018; ICO personal data breach reporting guidance
- NCSC guidance on passwords and incident management

The text of the ISO standards is not reproduced. Only clause numbers and Annex A control titles are referenced.
