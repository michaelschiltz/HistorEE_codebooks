# Correction: the overwritten geniza-partnership rulings file, and what its name means where

**Recorded by the assistant (`claude-opus-5-5`) on 2026-12-04, pass `geniza-partnership-application-2026-12-04`, under MS's ruling of the same day (option (b) of R1 of the ruling sheet of that pass).** Established by reading the two adjudication zips in `records/` and the repository's object store, without running Git. No record, manifest or data line is edited by this correction.

## What happened

`records/RULINGS-geniza-partnership-2026-12-03.md` was written as the scope and conventions file of the pass (S0–S8, C1–C11). It was then overwritten twice, each time when an adjudication zip was extracted into `records/`. Both zips carry a top-level file of exactly that name.

| Order | Content under the name                            | Commit         | Came from                                           |
|-------|---------------------------------------------------|----------------|-----------------------------------------------------|
| 1     | scope and conventions, S0–S8 and C1–C11           | `a241667ff9dd` | the operator                                        |
| 2     | adjudication rulings 1–8                          | `3022bbf55a46` | `geniza-partnership-2026-12-03-adjudication.zip`    |
| 3     | adjudication rulings 1–12 (the file as it stands) | `92eb51cdf83f` | `geniza-partnership-2026-12-03-adjudication-v2.zip` |

The live file is byte-identical to the v2 zip's member, and its modification time is that member's internal timestamp (22:05:32 JST) to the second, although the zip itself arrived at 22:11. That is the mark of extraction, which restores stored timestamps.

**The scope and conventions are restored under a new name,** byte-exact from the Git object of commit 1: `records/RULINGS-geniza-partnership-2026-12-03-scope-conventions.md`, sha256 `2be352ecc8449137d20ef7cace7f86c4e1f9dd1318c2e1e82e2719ac4bdb82b1`. This is the hash `records/MANIFEST-geniza-partnership-bundle-2026-12-03.sha256` lists for the bundle's copy, so that manifest verifies again. The file under the original name, sha256 `e54bcb942a218e6139e47243cf4853e929f523b887918180f9c391b644a04939`, is what `records/MANIFEST-geniza-partnership-2026-12-03-adjudication.sha256` lists, and it stays.

## How to read the name

- **In files written before the adjudication**, `RULINGS-geniza-partnership-2026-12-03.md` means the scope and conventions, now `RULINGS-geniza-partnership-2026-12-03-scope-conventions.md`. Seven records cite it in that sense:
  - `BUNDLE-README-`, `PROMPT-` and `NOTES-geniza-partnership-clerk-reading-`;
  - `PRIORS-geniza-partnership-filled-` and `LOGBOOK-DRAFT-`;
  - `RULINGS-geniza-partnership-amendments-2026-12-03.md`;
  - the bundle manifest.
- **From the adjudication on**, it means the adjudication rulings 1–12, the file under that name:
  - the adjudication manifest, and the adjudicated rows and type rows;
  - the cells of `data.csv` and the type rows of `vocabularies/`;
  - the logbooks, `CHANGELOG.md` and `CONTRIBUTING.md`.

## Seven more files replaced by the second extraction

The v2 zip also replaced seven files committed from the v1 zip in `3022bbf55a46`:

- `INSTANCE-CHARS-DELTA-geniza-partnership-2026-12-03-adjudication.csv`;
- the four adjudicated `PROPOSED-ROWS-` and `PROPOSED-TYPE-ROWS-` files;
- `SCRIPTS-geniza-partnership-2026-12-03-adjudication/split.py`;
- `MANIFEST-geniza-partnership-2026-12-03-adjudication.sha256`.

Their v1 contents survive verbatim inside the committed `geniza-partnership-2026-12-03-adjudication.zip`. Nothing is lost, and the present files are the adjudication MS ruled. The records rule (a record is succeeded, not rewritten) was nevertheless broken for them: a revision should have shipped under new names.

**Root cause.** The adjudication chat named its output after an existing record, and its v2 reused v1's names. The zip was flat, so extracting it in `records/` landed on those names. Prevention is proposed in the ruling sheet (R3 and the source-side measures), not ruled here.
