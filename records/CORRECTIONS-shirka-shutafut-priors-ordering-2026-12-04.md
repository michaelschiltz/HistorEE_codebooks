# Correction — shirka-shutafut-2026-12-04: priors not committed before the sources were opened

`NOTES-shirka-shutafut-coding-2026-12-04.md` (§ "Record of the pass") states that the priors were committed and pushed before the sources were opened. That statement reports the maintainer's message to the coding chat ("Everything was pushed.", 2026-12-04 17:16 JST) and is wrong in fact. The notes are kept as written; this file corrects them.

- The first import of the priors into `records/` failed because `python` is not on the maintainer's machine (`python3` is). The failure went unnoticed, so nothing was committed or pushed.
- The coding chat opened `sources/` at about 17:16 JST.
- The priors were committed in c51eb70, after the coding was complete and before the coding commit. Their bytes are unchanged: sha256 `0641113f6ecf81ad3891b6f1191fe184d20f9f41aee9b5cdb965f56d0dce7455`, identical in the bundle's `proposed-of/` and in `records/`.
- The only evidence that the priors were fixed before the sources were opened is the coding chat's transcript. It printed this sha256 at about 17:09 JST and opened no file in `sources/` until 17:16. No ledger anchor precedes the coding.
- Read the pass as blind by the coding chat's own account, not by commit order. Score its falsified priors on that footing (CONTRIBUTING §3: a priors file is evidence of ordering only if committed before the coding it is scored against).
- Procedural repair, for MS to decide: the batch should not let the coding chat open the sources until the maintainer has confirmed the priors commit by its hash in `git log` (or its ledger entry), not by report.
