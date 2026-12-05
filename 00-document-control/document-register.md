# Document Register

| Document ID | WYM-ISMS-REG-00 |
|---|---|
| Version | 0.2 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | ISMS Steering Group |
| ISO/IEC 27001:2022 | Clause 7.5.1, 7.5.3 |
| Classification | Internal |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional). Owners and approvers are fictional roles. Managed under the [Document Control Procedure](document-control-procedure.md) (WYM-ISMS-PRO-02). `tools/check_docs.py` checks this register against the document headers.

## 1. Controlled documents

"Document approval" refers to fictional governance approval (PRO-02 section 3). No document approval has been recorded or simulated. Review dates are set on first approval (PRO-02 section 8).

| ID | Title | File | Version | Status | Owner | Approver | Review interval | Document approval |
|---|---|---|---|---|---|---|---|---|
| WYM-ISMS-REG-00 | Document Register | 00-document-control/document-register.md | 0.2 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-PRO-02 | Document Control Procedure | 00-document-control/document-control-procedure.md | 0.1 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-DOC-01 | Context, Interested Parties and Scope | 01-context-and-scope/context-interested-parties-scope.md | 0.1 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group (CEO sign-off) | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-PRO-01 | Risk Assessment Methodology | 02-risk-management/risk-assessment-methodology.md | 0.1 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-REG-01 | Information Security Risk Register | 02-risk-management/risk-register.xlsx | 0.1 DRAFT | Draft | Not stated (gap G-02) | Not stated (gap G-02) | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-SOA-01 | Statement of Applicability | 03-statement-of-applicability/statement-of-applicability.xlsx | 0.1 DRAFT | Draft | Not stated (gap G-02) | Not stated (gap G-02) | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-POL-01 | Information Security Policy | 04-policies/01-information-security-policy.md | 0.1 DRAFT | Draft | Head of Security & Compliance | CEO | Annually, or after significant change | Pending |
| WYM-ISMS-POL-02 | Access Control Policy | 04-policies/02-access-control-policy.md | 0.1 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-POL-03 | Acceptable Use Policy | 04-policies/03-acceptable-use-policy.md | 0.1 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-POL-04 | Incident Management Policy | 04-policies/04-incident-management-policy.md | 0.1 DRAFT | Draft | Head of Security & Compliance | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |
| WYM-ISMS-AUD-01 | Internal Audit Programme and Plan | 05-internal-audit/internal-audit-programme-and-plan.md | 0.1 DRAFT | Draft | Head of Security & Compliance (programme manager) | ISMS Steering Group | Annual (PRO-02 section 8 default) | Pending |

Generated views: `02-risk-management/risk-register.md` and `03-statement-of-applicability/statement-of-applicability.md` are produced by `tools/gen.py` from the same data as the workbooks above. They are views of REG-01 and SOA-01, not separate documents.

Planned, not yet created: WYM-ISMS-REG-02 Traceability Register; POL-05 to POL-08, listed as *Planned* in WYM-ISMS-POL-01 section 7.

## 2. Supporting portfolio documents (not controlled ISMS documents)

These explain the portfolio. They are changed through pull requests like everything else, but they carry no document ID or approval.

| File | Purpose |
|---|---|
| README.md | Portfolio overview |
| assumptions-and-limitations.md | Scenario assumptions and known limitations |
| 01-context-and-scope/organisation-profile.md | Fictional company profile used as scenario input |
| 06-interview-prep/interview-guide.md | Interview preparation notes |

## 3. Documents of external origin

Referenced only. Copies are not held, and copyrighted text is not reproduced (PRO-02 section 11).

"Cited in" lists the documents whose text mentions the reference.

| Reference | Edition | Cited in |
|---|---|---|
| ISO/IEC 27001 | 2022 | All ISMS documents except REG-01 |
| ISO/IEC 27002 | 2022 | README references only. Not cited in any ISMS document |
| ISO/IEC 27005 | 2022 | PRO-01 |
| ISO 19011 | 2018 | AUD-01 |
| ISO/IEC 27035 | Edition not stated (gap G-03) | POL-04 |
| NIST SP 800-61 | Revision not stated (gap G-03) | POL-04 |
| UK GDPR | As amended | DOC-01, REG-01, SOA-01, POL-01, POL-03, POL-04 |
| Data Protection Act 2018 | As amended | DOC-01 |
| ICO guidance (personal data breach reporting) | Current online version | ICO mentioned in PRO-01, REG-01, SOA-01, POL-04. The guidance itself is listed in README references |
| NCSC guidance | Current online version | DOC-01, SOA-01, POL-02, POL-04 |

## 4. Document approval and review records

| Date | Document | Version | Action | By (role) | Evidence label | Record |
|---|---|---|---|---|---|---|
| - | - | - | No document approvals or reviews recorded yet | - | - | - |

Repository change approvals (real) are recorded as merged pull requests on GitHub and, where relevant, as evidence records in [`evidence/`](../evidence/).

## 5. Known gaps

| ID | Gap | Status | Resolution |
|---|---|---|---|
| G-01 | The register showed review intervals as "Not stated" for documents whose headers give none, although PRO-02 section 8 sets an annual default | Closed | Register now shows "Annual (PRO-02 section 8 default)" where a header states no interval |
| G-02 | REG-01 and SOA-01 state no owner or approver | Open | To be decided in Task 1.1. The Markdown views now carry the document ID and version (generated by `tools/gen.py`) |
| G-03 | POL-04 cites ISO/IEC 27035 and NIST SP 800-61 without an edition or revision | Open | Confirm which editions POL-04 relies on |
| G-04 | WYM-ISMS-AUD-01 checklist item 13 cites Wychmoor's SharePoint version history as evidence | Closed | Not a defect: the checklist describes Wychmoor's fictional audit of Wychmoor's fictional systems. PRO-02 section 2 separates these from this repository's real controls |
| G-05 | `assumptions-and-limitations.md` A-10 referred to a file that is not in this repository | Closed | A-10 reworded to state that the screening notes are not included |
| G-06 | No traceability register links risks, controls, policies, activities and evidence | Open | Create WYM-ISMS-REG-02 (PR C) |
| G-07 | No independent human review of changes | Open | Permanent limitation of a solo project, with compensating measures (PRO-02 section 7) |
