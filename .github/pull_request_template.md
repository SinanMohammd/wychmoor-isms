## Summary

<!-- What changes and why. -->

## Documents affected

| Document ID or file | Version before | Version after | Change |
|---|---|---|---|
| | | | |

- [ ] Document headers and the [Document Register](../00-document-control/document-register.md) updated where a controlled document's content changed
- [ ] No document is moved to `1.0` or later without a recorded document approval (WYM-ISMS-PRO-02 section 3)

## Evidence

| Record | Label (Verified / Performed / Simulated / Documented only) | Artefact |
|---|---|---|
| | | |

- [ ] Every claim of implementation or testing is backed by an evidence record with a label
- [ ] Fictional Wychmoor activities are labelled **Simulated** and are not described as having happened
- [ ] Evidence sanitised: no credentials, tokens, personal email addresses, local paths or personal data

## Checks

- [ ] `python tools/check_docs.py` passes
- [ ] If `tools/data.py` or `tools/gen.py` changed: outputs regenerated and the differences reviewed

## Review

This is a solo project. The author reviews and merges their own changes. There is no independent review (WYM-ISMS-PRO-02 section 7).

- [ ] I have reviewed the full diff
