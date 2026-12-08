# Rulings — kaijogin-2026-12-08: ruling 2 reopened

Ruled by MS on 2026-12-08 at 16:40 JST: «Yes, reopen ruling 2.» He was answering the applying chat's report (`claude-opus-5-5`, effort `high`). The report said ruling 2 of `records/RULINGS-kaijogin-adjudication-2026-12-08.md` had been put on an incomplete premise, and that the frozen `.NR` cell could be applied as it stands. The first application, with `LS3` withdrawn, had been committed two minutes earlier (`94884d2`). This file succeeds ruling 2 and leaves the committed file as it was.

## What was reopened

Ruling 2 withdrew `LS3` from `kaijogin`. The question had been argued on the commenda locator ground: the census does not code `LS3` for bilateral capital-labour contracts. The live definition (`vocabularies/loss_mitigation_characteristic.csv`, `LS3`, QUALIFIED 2026-08-18 (ii)) says something more. `LS3` is exact for 'the sea-loan family', where the member is a single party facing outside creditors. The census codes it there: `sea_loan` 1 (LM-0526), `bodemerij_amsterdam` 1 (LM-0515) and `bottomry` 0 (LM-0525). The blind bundle had replaced that clause with `[redacted: names a withheld row]`.

## Ruling

**`LS3` is coded for `kaijogin`, and the frozen cell is applied as it stands: `.NR`, as `LM-0882`.**

- **The referent.** The member is the borrower, a single debtor facing his lender. The cell asks the question of the debtor route (`records/RULINGS-residual-default-2026-10-22.md`, ruling 2): is the borrower expressly liable beyond his pledge with his person or whole estate? The proposal's referent (a), the lender's trivial 0, is not coded.
- **The value.** `.NR`. None of the 16 loans binds the borrower's person or estate, and none confines him to a pledge. The deeds state a sum due on the ship's return and nothing about recourse.
- **What the row now says.**
  - `kaijogin` differs from `sea_loan` on three of the nine characteristics both code: `RB3`, `PR1` and `LS3` (`.NR` against 1).
  - It differs from `bottomry` on `RB3` and `LS3` (`.NR` against 0).
  - Whether the Japanese deeds are silent where the sea loan as Schuster states it binds the debtor's whole estate is a question for acquisitions (NOTES §6: Shiba 1937 for the Portuguese formulary, and ordinary Hakata and Nagasaki loan deeds), not for this cell.
- **Scoring.** The operator's P11 (`LS3` 1, medium) now scores against an applied cell: a miss, toward a weaker claim. Its P12 count, 6 matches with `sea_loan` against 7 predicted, is now the same on the applied rows as on the proposal.

## What this ruling does not change, flagged

- **The ten rows `LM-0872`–`LM-0881`, as committed in `94884d2`, keep a note marker that reads «LS3 is not coded for this form (ruling 2; flagged for reconsideration there)».** It is now false. Correcting a committed cell's notes goes through `recodings.csv` (the `LM-R0114`–`R0116` precedent), so the markers are left for MS to decide.
- **The committed rulings file is not edited** (`records/` is append-only). Its ruling 2 is superseded by this file. The type row's `key_source` gains a sentence pointing here.
