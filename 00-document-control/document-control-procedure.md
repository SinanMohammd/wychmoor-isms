# Document Control Procedure

| Document ID | WYM-ISMS-PRO-02 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | ISMS Steering Group |
| ISO/IEC 27001:2022 | Clause 7.5.1, 7.5.2, 7.5.3; Annex A 5.1, 5.33 |
| Classification | Internal |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional). This procedure has not been approved by Wychmoor's governance bodies, because they do not exist. See section 3 for how fictional approvals and real repository approvals are kept apart.

## 1. Purpose and scope

This procedure defines how ISMS documented information is identified, created, reviewed, approved, changed, published, retained and withdrawn.

It applies to every document listed in the [Document Register](document-register.md) (WYM-ISMS-REG-00) and to evidence records held in [`evidence/`](../evidence/).

## 2. Two layers: Wychmoor's ISMS and this portfolio repository

This repository holds two things that must not be confused.

| Layer | What it is | Where it lives | Who acts |
|---|---|---|---|
| **Fictional ISMS** | Wychmoor's documents, roles, approvals and product systems | Described in the documents. In the scenario, Wychmoor keeps ISMS records on an ISMS SharePoint site (WYM-ISMS-PRO-01, WYM-ISMS-AUD-01) and its product source code in a private GitHub organisation ([organisation profile](../01-context-and-scope/organisation-profile.md)) | Fictional roles: CEO, ISMS Steering Group, Head of Security & Compliance and others |
| **Portfolio repository** | This public GitHub repository, `wychmoor-isms` | Real | The repository owner (the portfolio author) |

- Wychmoor's product repositories, SharePoint and other systems are **fictional**. Nothing in this procedure claims they exist or have been configured.
- This repository is **real**. Its controls (version history, protected `main` branch, pull requests and tags) are the actual mechanism used to control these documents, and can be inspected.
- Where this procedure describes how Wychmoor *would* operate, the activity is not treated as having happened unless a record with an evidence label (section 9) says so.

## 3. Approvals: fictional governance and real repository changes

There are two separate kinds of approval. They are recorded separately and never substituted for each other.

| Approval | Meaning | Who | How recorded | Current state |
|---|---|---|---|---|
| **Document approval (fictional governance)** | The named approver accepts a document version as Wychmoor's approved position, for example the CEO approving the Information Security Policy | Fictional approver named in the document header | Approval record in the Document Register, labelled **Simulated** when it is carried out | **Pending** for every document. No document approval has been simulated |
| **Repository change approval (real)** | The repository owner accepts a change into the `main` branch | Repository owner | Merged pull request on GitHub, recorded with the label **Performed** | Used for every change since the protected branch was introduced |

Merging a pull request does **not** mean a fictional Wychmoor approver has approved the document. A document stays at a `0.x DRAFT` version until a document approval is recorded.

## 4. Document identification

Each controlled document has a unique ID of the form `WYM-ISMS-<TYPE>-<NN>`:

| Type | Use |
|---|---|
| DOC | Context and scope documents |
| POL | Policies (top-level and topic-specific) |
| PRO | Procedures and methodologies |
| REG | Registers and logs |
| SOA | Statement of Applicability |
| AUD | Audit programme, plans and records |

IDs are never reused, including after a document is withdrawn.

Each controlled Markdown document starts with a header table giving at least: Document ID, Version, Owner, Approver, ISO/IEC 27001:2022 references and Classification. Generated workbooks carry their ID and version in the title row.

## 5. Versions

**Document versions** apply to individual documents:

| Version | Meaning |
|---|---|
| `0.x DRAFT` | Not yet approved. The minor number increases once for each merged pull request that changes the document |
| `1.0` | First approved version. Requires a recorded document approval (section 3) |
| `1.x` | Approved minor change: corrections or clarifications that do not change requirements. Owner approval |
| `2.0`, `3.0` … | Approved major change: requirements, scope or responsibilities change. Full approval as for `1.0` |

**Repository releases** are Git tags on this repository, such as `v1.2-baseline`. A tag identifies a snapshot of the whole repository. It is not a document version and does not mean any document is approved. Existing tags are never moved or deleted.

## 6. Creating and changing documents

Since the ruleset was introduced on 4 December 2026, all changes reach `main` only through a pull request. The `main` branch is protected by a GitHub ruleset that requires a pull request and blocks force pushes and branch deletion (evidence: [E-T0.1-03](../evidence/T0.1-repository-setup/README.md)).

1. Create a branch from the latest `main`.
2. Make the change. If the pull request changes a document's content, increase its version once (section 5) in the document header and the Document Register.
3. Run the repository checks: `python tools/check_docs.py`.
4. Open a pull request using the [template](../.github/pull_request_template.md). State the documents affected, the version changes, the evidence labels claimed and the checks run.
5. The repository owner reviews and merges the pull request.

Git history and pull requests are the change record. A separate change log is not kept, because it would duplicate them.

## 7. Solo-project limitation: no independent review

This portfolio has one author, who also reviews and merges every change. This is a real limitation and is stated openly:

- There is **no independent human review**. GitHub does not allow authors to approve their own pull requests, so the ruleset requires 0 approvals.
- Automated checks and tool-assisted drafting are **not** independent review and are not presented as such.
- Compensating measures: every change goes through a pull request with a checklist, automated consistency checks (`tools/check_docs.py`, `tools/gen.py`), and a review of the full diff by the owner before merging.
- In a real organisation, a second person (for example a peer in the security team or the document approver) would review each change. If an independent reviewer becomes available, their review will be recorded on the pull request.

## 8. Review

- Each document is reviewed at least **annually**, and after any significant change to the organisation, its risks or its systems, unless its header states a different interval.
- Review dates are set once a document is first approved. Until then, no review dates are recorded.
- A review that leads to no change is still recorded in the Document Register.

## 9. Evidence and records

Evidence records show that something was done. Every record carries exactly one label:

| Label | Meaning |
|---|---|
| **Verified** | Configured and tested, with a retained artefact (export, log or screenshot) |
| **Performed** | Activity carried out, with a dated record |
| **Simulated** | Organisational act requiring people who do not exist (such as executive approval), clearly labelled |
| **Documented only** | Described, but not put into practice |

- Evidence is stored under `evidence/<task-id>-<short-name>/`, with a `README.md` listing each record, its date, label and artefacts.
- Records are retained for the life of the repository (A.5.33). Git history records committed changes to these records. Branch protection restricts how `main` can be changed (pull request required, force pushes and deletion blocked), but a repository admin can still alter or disable the ruleset, so it does not prevent every possible change.
- **Sanitisation.** This repository is public. Before evidence is committed, remove credentials, tokens, personal email addresses, local file-system paths and any personal data. Keep only what is needed to support the claim. `tools/check_docs.py` scans `evidence/` for common leaks, but it does not replace a manual check.

## 10. Classification and publication

Classification labels in the documents (for example *Internal*) describe how Wychmoor would handle them. The portfolio author has intentionally published this fictional content. Real confidential information must never be added to this repository.

## 11. Documents of external origin

Standards, laws and guidance used by the ISMS are listed in the Document Register with their edition. Copies are not held in this repository, and copyrighted text is not reproduced.

## 12. Withdrawal

A withdrawn document is removed from `main` through a pull request. Its row stays in the Document Register with the status *Withdrawn*, and earlier versions remain available in Git history.
