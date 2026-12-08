# Rulings — kaijogin-2026-12-08: the committed notes recoded

Ruled by MS on 2026-12-08 at 16:44 JST: «yes, do it». He was answering the applying chat (`claude-opus-5-5`, effort `high`), which had asked whether to correct, through `recodings.csv`, a note marker in the ten rows committed at `94884d2`. That marker says `LS3` is not coded. It became false when ruling 2 was reopened (`records/RULINGS-kaijogin-ruling-2-reopened-2026-12-08.md`) and `LM-0882` was coded. This file succeeds the last section of that file, «What this ruling does not change, flagged», which describes the markers as left for MS to decide.

## Ruling

The marker clause «LS3 is not coded for this form (ruling 2; flagged for reconsideration there)» in `LM-0872`–`LM-0881` is replaced by «LS3 is coded for this form (ruling 2, reopened: RULINGS-kaijogin-ruling-2-reopened-2026-12-08; LM-0882)». Each note ends with a `RECODED` sentence naming its recoding. The recodings are `LM-R0117`–`R0126`: pass `kaijogin-ruling-2-reopened-2026-12-08`, condition open, agreement agree, adjudication replaced, adjudicated by MS. Notes only: no value, confidence, articulation, `source_ref`, `source_lang` or `source_read` changes. This follows the `LM-R0114`–`R0116` precedent, under which a committed cell's notes change only through a recoding.

## The recoding landed in two commits, recorded

- **`ca00681`** carries the corrected `data.csv` notes, which cite `LM-R0117`–`R0126`. It does not carry the recoding rows themselves: `recodings.csv` there ends at `LM-R0116`.
- **The cause.** The commit was made from a staging taken while the applying chat was still writing. `data.csv` had been recoded, but `recodings.csv`, the reopened rulings file, the CHANGELOG and logbook 2 had not yet been updated. So its message, and the last section of the committed `records/RULINGS-kaijogin-ruling-2-reopened-2026-12-08.md`, describe the recoding as still undecided.
- **The repair.** The following commit adds the ten recoding rows, this file, and the CHANGELOG and logbook text. Between the two commits, ten `data.csv` notes name recodings that are absent from `recodings.csv`.
- **Not rewritten.** The committed rulings file stays as it is (`records/` is append-only), and so does the history.
