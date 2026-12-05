# T0.1 Repository setup: evidence

Real activities carried out on this portfolio repository by its owner. These are not Wychmoor activities. They support WYM-ISMS-PRO-02 (Clause 7.5.3: version control, protection and change control of documented information).

All artefacts were sanitised before publication: they contain no credentials, personal email addresses or local file paths.

| ID | Date (UTC) | Activity | Label | Artefacts |
|---|---|---|---|---|
| E-T0.1-01 | 2026-12-04 | README clarifying that baseline figures are fictional and untested, committed to main as 1af2d7a. Committed by the repository owner. | Performed | Commit 1af2d7a63ee8534eb04fc0e1f8e7a61568651bc8 in Git history |
| E-T0.1-02 | 2026-12-04 | Annotated tag `v1.2-baseline` created on baseline commit 978fe17 and pushed. Local and remote targets verified | Verified | [baseline-tag.txt](baseline-tag.txt) |
| E-T0.1-03 | 2026-12-04 | GitHub ruleset "Protect main" configured: pull request required (0 approvals), deletion and force push blocked, no bypass actors. A direct push was rejected with GH013 | Verified | [branch-protection-ruleset.json](branch-protection-ruleset.json), [direct-push-rejection.txt](direct-push-rejection.txt) |
| E-T0.1-04 | 2026-12-05 | `tools/gen.py` output path made portable and regression-tested against the approved outputs | Verified | [gen-portability-test.txt](gen-portability-test.txt) |
| E-T0.1-05 | 2026-12-05 | PR #1 opened and merged into main (merge commit 1553d62). Merged by the repository owner. No independent review (PRO-02 section 7) | Performed | [pr-1-merge-record.json](pr-1-merge-record.json), https://github.com/SinanMohammd/wychmoor-isms/pull/1 |

## Limits of this evidence

- **E-T0.1-03:** the ruleset export comes from GitHub's public API, which leaves out the bypass list for signed-out callers. The owner checked in the GitHub UI that the bypass list was empty (2026-12-04), but kept no screenshot. The rejected push is consistent with the owner, a repository admin, having no "always" bypass. It does not by itself prove the bypass list is empty.
- **E-T0.1-03:** force-push and deletion blocking are configured (see the JSON) but were deliberately not tested.
- **E-T0.1-04:** the local test working files (virtual environment, downloaded wheels and generated outputs) are not published. The log summarises them.
