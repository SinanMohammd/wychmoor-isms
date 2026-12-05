# Assumptions, Limitations and Open Questions

This log records every assumption made in building the fictional scenario, so that a reviewer can see which choices were deliberate.

## Honesty statement

- Wychmoor Ltd is **fictional**. No real organisation's data was used.
- The artefacts are a **design and documentation exercise**. They represent the output of an ISMS *establishment* phase: context, scope, risk assessment, SoA, policies, audit programme.
- **Nothing here has been implemented in a live environment, audited or certified.** The "implementation status" columns describe the *fictional* company's baseline gap assessment, not work I carried out on real systems.
- Policy content and control descriptions are written in my own words. The ISO/IEC 27001:2022 standard is copyrighted, so only clause numbers and Annex A control titles are referenced.

## Assumptions

| ID | Assumption | Why it matters | Status |
|---|---|---|---|
| A-01 | Company is a UK B2B SaaS of ~250 staff, hosted on AWS with Microsoft 365 | Shapes the whole scenario; reused across the four portfolio projects | Confirmed 2026-12-04 |
| A-02 | Wychmoor acts as a GDPR **processor** for customer data in its product | Drives breach-notification design (customers within 48 hours contractually) | Assumed |
| A-03 | Impact thresholds calibrated to ~£28m ARR | Financial impact bands in risk methodology | Assumed |
| A-04 | An isolated R&D AWS account ("Wychmoor Labs") is excluded from scope | Shows how scope exclusions are justified | Assumed |
| A-05 | NHS customers exist but Wychmoor is not itself required to submit a DSPT | Keeps the regulatory model credible without overcomplicating it | Assumed |
| A-06 | Internal audit uses an external Lead Auditor plus cross-department internal auditors | Two-person security team cannot audit itself independently | Assumed |
| A-07 | Certification target: Stage 1 Q3 2027, Stage 2 Q4 2027; internal audit May 2027 | Dates in plans and objectives | Assumed |
| A-08 | Microsoft 365 E3 licensing, with Defender for Office 365 P1 and Defender for Endpoint | Some planned controls (Purview DLP, PIM) may need E5 or add-ons in reality. That would be a cost decision for the fictional company | Assumed. Licensing should be verified if used in interviews |
| A-09 | Only one Annex A control is excluded (8.30 Outsourced development) | Shows exclusion reasoning; most SaaS companies find nearly all controls applicable | Assumed |
| A-10 | Company name **Wychmoor Ltd**, product **Wychmoor Source**, chosen 4 December 2026 after screening. Replaces an earlier working name that clashed with real companies. The underlying name-screening notes are not included in this repository because they contain references to real organisations. The screening findings and resulting assumptions are documented here where relevant | Avoids association with real organisations | Confirmed 2026-12-04 |

## Known limitations of v1

1. The risk register has 20 scenarios. A real first assessment would typically have 30 to 60.
2. The information asset register (A.5.9), legal register (A.5.31) and supplier register (A.5.19) are referenced but not yet built.
3. Management review (Clause 9.3), metrics (9.1) and corrective action log (10.2) templates are not yet included.
4. Four of the planned topic-specific policies exist. Supplier, secure development, backup/BC and cryptography are listed as "planned".
5. No hands-on technical evidence yet. Possible v2 additions are listed in the README.
