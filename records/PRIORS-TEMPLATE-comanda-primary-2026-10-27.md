# Priors — comanda-primary-2026-10-27 (Barcelona acts, 43 cells of `comanda` and `comanda_alloc`)

**Copy this file to `PRIORS-comanda-primary-filled-<date>.md` and fill the copy before you open any file in `sources/`.** Write what you expect, not what you hope: a prior that turns out wrong is the useful kind. Then print the copy's sha256, give it to MS, and stop. **Do not open any source until MS confirms that the filled copy is committed.**

This chat must not be inside the claude.ai Project of this research programme, and must not read any memory file, vault note or project document. If your context contains any of these, say so in §1 before writing anything else.

- Filled by (model identifier as configured; effort as stated in the kickoff):
- Finished at (UTC):
- Files read before writing this, listed (state explicitly that no file in `sources/` has been opened; a directory listing is allowed and must be declared):
- Skills loaded:

## 1. Exposure, disclosed before any source is opened

1. **Training.** What do you know about the Catalan *comanda* of the thirteenth to fifteenth centuries: its terms, the share of profit commonly given to the agent, who bore loss, its relation to the Italian *commenda*, any normative text that regulated it, and its historiography? Name the works you recall and what you recall them as finding. Say plainly where the answer is "nothing specific".
2. **This edition.** What do you know about J. M. Madurell Marimón & A. García Sanz, *Comandas comerciales barcelonesas de la Baja Edad Media* (Barcelona, 1973): its contents, its archival sources, its editorial choices, and any study that has used it and what it found? Do you recall any document of it by number?
3. **Earlier passes.** Do you know anything about earlier codings of the comanda in this census, or about passes of September and October 2026 on Genoese, Marseille and Venetian acts? (You should not. If you do, say from where.)
4. **Leaks the operator knows of.** Disclose how each bears on you (the list is in `README.md`, "Known leaks"); for each, say whether it shaped any expectation below.
5. **Leaks you find.** List any further statement, in the bundle or in a loaded skill, that names or implies a value for a cell in scope. Give its location. Do not use it.

## 2. The edition as a whole, before you read it

You will be given the text of 255 documents with the editors' summaries, heading dates, archival lines, introduction and indexes removed.

1. Of every 100 documents, how many do you expect to be: contracts placing capital or goods in the hands of a party who trades with it; returns, releases or quittances; accounts or liquidations; cessions or renewals; partnerships; anything else? One sentence on why.
2. Do you expect the terms of the comanda contracts to be uniform from the 1230s to c. 1500? If not, say what you expect to change, and when.
3. In how many contracts per 100 do you expect the peril of sea and men to be stated, and do you expect that share to change over time?

## 3. How you will assign an act to a form

1. The census separates `comanda` from `comanda_ad_societatem` on the contract's rule for loss of the investor's capital. Which words or clauses will make you assign an act to each?
2. What will you do with an act whose loss terms are not stated, and with an act that fits both rows or neither?
3. Will a return, release, account, cession or renewal be evidence for any cell in §4? For which, and on what condition?

## 4. Per-cell expectations

Fill every row. *Evidence* names the kind of act and the clause you expect to carry the value. *Falsifier* names what you would have to read to change your expectation. Five cells are marked as a boundary or as stated by the bundle; fill them all the same.

| census | type_id         | char_id                                | allowed values                                                                             | expected value | confidence | evidence | falsifier |
| ------ | --------------- | -------------------------------------- | ------------------------------------------------------------------------------------------ | -------------- | ---------- | -------- | --------- |
| orga   | `comanda`       | `LP1`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `LP2`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `LP3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `AP1`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `AP2`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `AP3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `AP4`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `TS1`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `TS2`                                  | open · fixed-term · single-venture                                                         |                |            |          |           |
| orga   | `comanda`       | `TS3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `TS4`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `CI1`                                  | common · several-accounts · none                                                           |                |            |          |           |
| orga   | `comanda`       | `CI2`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `CI3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `CI4`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `LR1`                                  | unlimited-joint · unlimited-several · limited · none                                       |                |            |          |           |
| orga   | `comanda`       | `LR2`                                  | coupled · attenuated · veiled                                                              |                |            |          |           |
| orga   | `comanda`       | `LR3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `LR4`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `LR5`                                  | diversifying · synchronising · na                                                          |                |            |          |           |
| orga   | `comanda`       | `LR6`                                  | symmetric · upside-only · downside-only                                                    |                |            |          |           |
| orga   | `comanda`       | `MG1`                                  | membership · contract · beneficiary                                                        |                |            |          |           |
| orga   | `comanda`       | `MG2`                                  | collective · founder-fixed · single-principal                                              |                |            |          |           |
| orga   | `comanda`       | `MG3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `MG4`                                  | state-charter · customary · private-contract · religious                                   |                |            |          |           |
| orga   | `comanda`       | `FP1`                                  | pious-charitable · commercial-profit · mutual-provision · mixed                            |                |            |          |           |
| orga   | `comanda`       | `FP2`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `FP3`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `FP4`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `CF1`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `CF2` (boundary or stated: see README) | 1 · P · 0                                                                                  |                |            |          |           |
| orga   | `comanda`       | `CF3`                                  | bilateral · multilateral                                                                   |                |            |          |           |
| orga   | `comanda`       | `CI5`                                  | segregated · commingled                                                                    |                |            |          |           |
| loss   | `comanda_alloc` | `MC1` (boundary or stated: see README) | allocation · spreading · pooling                                                           |                |            |          |           |
| loss   | `comanda_alloc` | `MB3`                                  | voluntary · compulsory                                                                     |                |            |          |           |
| loss   | `comanda_alloc` | `RB1` (boundary or stated: see README) | capital-provider · labour-provider · third-party · shared · all-stakeholders               |                |            |          |           |
| loss   | `comanda_alloc` | `RB2` (boundary or stated: see README) | capital-provider · labour-provider · third-party · shared · all-stakeholders               |                |            |          |           |
| loss   | `comanda_alloc` | `RB3`                                  | vessel · goods · freight · real-estate · surety · personal · general-estate · mixed · none |                |            |          |           |
| loss   | `comanda_alloc` | `RB4` (boundary or stated: see README) | 1 · P · 0                                                                                  |                |            |          |           |
| loss   | `comanda_alloc` | `PR1`                                  | 1 · P · 0                                                                                  |                |            |          |           |
| loss   | `comanda_alloc` | `PY0`                                  | collective-good · individual-indemnity · individual-draw                                   |                |            |          |           |
| loss   | `comanda_alloc` | `VF1`                                  | communal-attestation · official-adjudication · documentary · claimant-oath · none          |                |            |          |           |
| loss   | `comanda_alloc` | `VF2`                                  | loss-occurrence · claimant-need · claimant-fault · conduct-compliance · mixed              |                |            |          |           |

Missing values are part of the answer: `.NR` (the sources do not address it), `.NA` (not applicable), `.IL` (illegible). Expect `.NR` wherever you expect silence, and say so.

## 5. Row-level expectations

1. How many documents do you expect to code from for each row, and how many of them contracts?
2. How many of the 43 cells do you expect to come back `.NR`, and which?
3. Which single expectation in §4 are you least sure of?

## After writing

Print the sha256 of the filled copy, give it to MS, and **do not open any source until MS confirms the commit.**
