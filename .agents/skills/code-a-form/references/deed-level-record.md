# code-a-form: (d) the deed-level record

Part of the `code-a-form` skill, moved here verbatim from Step 3 (d) on 2026-12-05. Read it whenever you read primary documents in full.

If the batch reads primary documents in full (an edition, an appendix of deeds, a register), the rows are not the whole deliverable. Write two more files, and code the cells from them, not the other way round:

- `INSTANCES-<slug>-<date>.csv`: one row per document read, **assigned to the form or not**, with its locator (edition number, printed page, archival reference), date, notary or scribe, the editor's rubric, parties and roles, the assignment and the reason for it. A rejected document is a result: it shows where the scope line runs.
- `INSTANCE-CHARS-<slug>-<date>.csv`, columns `instance_id,char_id,state,quote,locator,notes`: one row per instance and characteristic the document answers. `state` is a value from the characteristic's `allowed_values`; `quote` is the clause that carries it, checked against the page image; `locator` is document and page. A characteristic the document is silent on needs no row.

**Then derive each form-level cell from the instance files and say how.** Give the count in `notes` ("2 of 3: docs 3, 9 = 0; doc 8 = P"), take the modal state under ruling 2 of 2026-10-07, and where the instances tie, test the split before coding `.TI` (`CONTRIBUTING.md` §4). Report under answer 4 or 5 anything visible only at deed level, such as two characteristics that do not move together across the documents: `check_dependence.py` cannot see it. Why: what goes beyond a study that reads the deeds for the type lives at this level, and a row compresses it (`CONTRIBUTING.md` §3, adopted by MS on 2026-11-19 after the Seville batch, whose instance file carried clause fields but no per-characteristic states).
