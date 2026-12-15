# Corrections: which OG1 reading the Lanfranco predictions are scored on, 2026-12-15

Corrects one sentence of `RULINGS-lanfranco-census-2026-12-15.md` (committed in `e8ff18a`). Found by ai on 2026-12-15, the same day, on reading HistorEE_models `predictions/2026-12-14-lanfranco-census.md` while preparing the supplement bundle (`CORRECTIONS-lanfranco-census-frame-2026-12-15.md`).

## The sentence

Ruling 2 says of R2 (own capital, owner named in the act): "This is the reading for any test of the trader's own wealth exposed to the same wreck, consistent with the scored reading of the own-goods record."

## Why it is wrong

The predictions file fixes the analysis before the coding. It "reads the coder's instance file and nothing else", and defines "Contributes" and "Alongside" on OG1 as coded. A reading adopted after the coding cannot replace the pre-registered one in the scoring.

It is not even consistent with the own-goods precedent it cites. `RULINGS-own-goods-adjudication-2026-12-14.md` ruling 1 scores that record "exactly as the coder entered" it. Its ruling 2 reports the cross-act readings as variants, "not scored".

## The correction

- **The scored analysis.** Q1–Q8 of `predictions/2026-12-14-lanfranco-census.md` are scored on OG1 as coded, across T1, T2 and, once it is coded, T2S. *Etcetera* rows stay `not-stated` and the pooling clause stays `alongside`.
- **The readings as variants.** R1 (*etcetera* expanded) and R2 (own capital) are reported beside the scored result for Q5 and Q7, the questions that use OG1, as the own-goods record reports V1 and V2. They are not scored.
- **What stands.** Rulings 1 and 2 stand as readings of the record and as descriptions of the cartulary. Their figures (n = 359) are to be recomputed when the supplement is in (`CORRECTIONS-lanfranco-census-frame-2026-12-15.md`).
- **Which reading to argue from.** R2 remains, in ai's view, the reading to argue from where the question is the trader's own wealth exposed to the same wreck. That is an interpretive claim for the scoring file's discussion, not a change to what is scored.
