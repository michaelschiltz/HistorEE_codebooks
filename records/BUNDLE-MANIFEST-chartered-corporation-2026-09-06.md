# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `8ac97545f8d0385b4a84ef017e151b1973848dbe`
- base `myfoamrepo` = `4257039da672ee91fd964e5fd8d2fb531ddf718d`
- withheld dates: 2026-09-06
- withheld sessions: eic-voc-archives, harris-omega-naties, ron-harris-tradeoffs
- withheld types: deed_of_settlement_company
- NEXT FREE record_id for organizational_forms: `OF-0804` -- SUPPLY THIS TO THE CODER

## Removed

- copied HistorEE_codebooks at 8ac97545
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed from 1. database architecture.md: ## 2026-09-06 (ii) — ai — `record_id` gaps are permitted and contiguity is not a rule; the census opens its first two, and the reason is that the schema already said so
-   removed from 1. database architecture.md: ## 2026-09-06 — ai — the sub-pool audit is re-run at 803 rows, three of the five new forms are sub-pool forms, no cell moves, and eight definitions stop asserting a prohibition that was discharged five days ago
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-06 (ii) — ai — `joint_stock`'s two cells are removed, not recoded; the row joins the census's ten uncoded umbrellas and the `legal-personality` column is left to its own children
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-06 — ai — `joint_stock` is declared an umbrella and its two cells do not survive; narrowing and retirement rejected on evidence; the English chartered corporation named as the row that should exist instead
-   removed from 4. tests done and results used or discarded.md: ## 2026-09-06 — ai — the sub-pool prohibition is discharged and moves no cell; `joint_stock` is settled as an uncoded umbrella and its two cells fail; `LR1` is shown to be missing a regime and the repair is refused
-   removed from 5. quality and nature of sources.md: ## 2026-09-06 (ii) — ai — Harris 2000 acquired and verified: it is the 2004 CUP eBook of the 2000 first edition, not the 2011 reprint, and it does NOT close the `LR1` gap I said it would
-   removed from 5. quality and nature of sources.md: ## 2026-09-06 — ai — "Harris 2020" named three held works, the article is the one `joint_stock` cites, and the reading puts a second witness directly against three coded `voc` cells
-   removed 32 row(s) for deed_of_settlement_company from organizational_forms/data.csv
-   removed clearing_records/codebook.md (row counts would betray the removal)
-   removed loss_mitigation_forms/codebook.md (row counts would betray the removal)
-   removed organizational_forms/codebook.md (row counts would betray the removal)
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at 4257039d
-   removed note: Decoupling substitutes proxy legibility for outcome legibility
-   removed note: EIC digital corpus - what is online and on what terms
-   removed note: Entitlement by liability versus entitlement by membership
-   removed note: GLOBALISE removes the HTR question for the VOC and leaves it standing for the EIC
-   removed note: Harris 2020 on the late plurality of limited liability
-   removed note: Islamic doctrine refuses risk-commodification at step one
-   removed note: Kuran's brake is a refusal of immortal entities
-   removed note: Legal violence is the weapon of the militarily insufficient
-   removed note: Lock-in and outcome-coupling are distinct bindings
-   removed note: Loghi - the KNAW-Nationaal Archief HTR pipeline
-   removed note: Mare Liberum was a corporate legal weapon
-   removed note: Naviganti - Latin Christendom rejected the sea loan too
-   removed note: Outcome-coupling is the condition of legibility
-   removed note: Persona ficta made the corporation a-moral ab initio
-   removed note: Pricing risk does not remove it
-   removed note: Refusals are observations of the filter not inferences from survivors
-   removed note: Scuttling rewards fraud in the sea loan
-   removed note: Selection frequency trades against organizational memory
-   removed note: Skin in the game is asymmetric in the mudaraba
-   removed note: Split provenance into priority and independence
-   removed note: The QDL corpus is conditioned on its funder's geography
-   removed note: The VOC-EIC digital asymmetry is an access regime not a survival difference
-   removed note: The corporation is not the omega - the naties are an undisplaced niche
-   removed note: The deficit reading of absence is the scalar ranking in evidentiary form
-   removed note: The durable-and-coupled cell is the underexplored one
-   removed note: The four-step decoupling from participation to the veil
-   removed note: The liability principle was demoted from rule to maxim
-   removed note: The mudaraba is revocable not locked in
-   removed note: The qirad envelops the sea loan
-   removed note: The sea loan is a contingent claim not a loan
-   removed note: The waqf partition converts absence into refusal
-   removed note: VOC digital corpus - what is online and on what terms
-   dereferenced withheld titles in 93 file(s)
-   regenerated graph/ from the scrubbed note set

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix.
