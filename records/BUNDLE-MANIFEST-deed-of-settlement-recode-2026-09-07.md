# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `faa6e378cc8b48cd7214b3e8974658275b4e7115`
- base `myfoamrepo` = `4257039da672ee91fd964e5fd8d2fb531ddf718d`
- withheld dates: 2026-09-05, 2026-09-06, 2026-09-07
- withheld sessions: chartered-corporation-coding, chartered-corporation-scheme, deed-of-settlement-shielding-recode, harris-omega-naties, joint-stock-scope-scheme, joint-stock-scope-verification, mutual-pole-application, shielding-witness-coding, shielding-witness-scheme
- withheld types: chartered_corporation_england, deed_of_settlement_company
- NEXT FREE record_id for organizational_forms: `OF-0836` -- SUPPLY THIS TO THE CODER

## Removed

- copied HistorEE_codebooks at faa6e378
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed from 1. database architecture.md: ## 2026-09-07 — ai — three defects flagged and not repaired: the `AP2`/`CI2` increment comes apart cleanly, `MG2` cannot express managerial hierarchy, and `AP3`/`LR1` assume a determinacy their period did not have
-   removed from 1. database architecture.md: ## 2026-09-06 (ii) — ai — `record_id` gaps are permitted and contiguity is not a rule; the census opens its first two, and the reason is that the schema already said so
-   removed from 1. database architecture.md: ## 2026-09-06 — ai — the sub-pool audit is re-run at 803 rows, three of the five new forms are sub-pool forms, no cell moves, and eight definitions stop asserting a prohibition that was discharged five days ago
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-07 — ai — the narrowed English chartered corporation is coded at full 32, the row `joint_stock`'s own `key_source` recommended; and the period question is answered against both options as it was put
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-06 (ii) — ai — `joint_stock`'s two cells are removed, not recoded; the row joins the census's ten uncoded umbrellas and the `legal-personality` column is left to its own children
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-06 — ai — `joint_stock` is declared an umbrella and its two cells do not survive; narrowing and retirement rejected on evidence; the English chartered corporation named as the row that should exist instead
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-05 (ii) — ai — `deed_of_settlement_company` in, the Antwerp form in as two phase rows, and both scopes settled against the source rather than against the slug
-   removed from 3. software packages and algorithms employed.md: ## 2026-09-07 — ai — `make_blind_bundle.py` could not blind a RE-CODING: it left the type row and every view standing, and it could not see what survived; three additions, and the audit found a real leak on its first run
-   removed from 3. software packages and algorithms employed.md: ## 2026-09-05 — ai — `build_views.py` emitted unpadded Markdown tables while `build_codebook.py` padded them; the views are now padded by the same function
-   removed from 4. tests done and results used or discarded.md: ## 2026-09-07 (ii) — ai — the reconnaissance budget for the `deed_of_settlement_company` re-coding, declared before it was spent and reconciled after: it ended one rung under, and the one rung that was spent found two defects that would have made the bundle state its own answer
-   removed from 4. tests done and results used or discarded.md: ## 2026-09-07 — ai — the operator's ten withheld predictions are reconciled against the coding: six confirmed, three falsified, one part-falsified; and the matrix gains one signature, no new value, and three empty components
-   removed from 4. tests done and results used or discarded.md: ## 2026-09-06 — ai — the sub-pool prohibition is discharged and moves no cell; `joint_stock` is settled as an uncoded umbrella and its two cells fail; `LR1` is shown to be missing a regime and the repair is refused
-   removed from 4. tests done and results used or discarded.md: ## 2026-09-05 (ii) — ai — `TS1` takes `P` for the first time, `AP2` is shown to be asking two questions, and the checker hides two of the batch's own separations
-   removed 8 standing-table row(s) for withheld session(s) from 4. tests done and results used or discarded.md (a row states what its session spent, and which cells it prejudices)
-   removed from 5. quality and nature of sources.md: ## 2026-09-07 (iv) — ai — two of the four acquisitions arrived and were read; neither moves a cell on this row, one repairs a Zotero record that would have produced a false citation, and one puts a second witness against a neighbouring row's `AP1`
-   removed from 5. quality and nature of sources.md: ## 2026-09-07 (iii) — ai — Harris's silence on `AP1` re-tested in the period's own idiom and it holds; the HKS independence is chronological rather than doctrinal; and a literature search finds the creditor-ranking question unasked of the chartered corporation
-   removed from 5. quality and nature of sources.md: ## 2026-09-07 (ii) — ai — the batch's top-ranked acquisition is unobtainable, and it was over-ranked anyway; the replacement covers only half the period, and this logbook had already said why
-   removed from 5. quality and nature of sources.md: ## 2026-09-07 — ai — Harris 2000 coded: offset re-derived at twenty-two points, HKS independence measured at zero, and an independent witness who does not testify on the disputed point
-   removed from 5. quality and nature of sources.md: ## 2026-09-06 (ii) — ai — Harris 2000 acquired and verified: it is the 2004 CUP eBook of the 2000 first edition, not the 2011 reprint, and it does NOT close the `LR1` gap I said it would
-   removed from 5. quality and nature of sources.md: ## 2026-09-06 — ai — "Harris 2020" named three held works, the article is the one `joint_stock` cites, and the reading puts a second witness directly against three coded `voc` cells
-   removed from 5. quality and nature of sources.md: ## 2026-09-05 (ii) — ai — two offsets verified independently of the brief, one DOI resolved and one confirmed absent, a volume/issue year discrepancy, and an independence failure at the level of the author
-   removed 64 row(s) for chartered_corporation_england, deed_of_settlement_company from organizational_forms/data.csv
-   removed clearing_records/codebook.md (row counts would betray the removal)
-   removed loss_mitigation_forms/codebook.md (row counts would betray the removal)
-   removed organizational_forms/codebook.md (row counts would betray the removal)
-   removed 2 vocabulary row(s) for chartered_corporation_england, deed_of_settlement_company from vocabularies/organizational_form_type.csv (key_source states the reasoning under test)
-   regenerated 9 view(s) for organizational_forms from the scrubbed data.csv
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at 4257039d
-   removed note: Harris 2020 on the late plurality of limited liability
-   removed note: The corporation is not the omega - the naties are an undisplaced niche
-   dereferenced withheld titles in 13 file(s)
-   regenerated graph/ from the scrubbed note set; removed 1 stale artefact(s) the exporter does not rewrite (graph.svg) -- they embed the titles of the removed notes

## RESIDUAL MENTIONS -- HAND REVIEW REQUIRED BEFORE THE BUNDLE SHIPS

A withheld type code, or the TITLE of a withheld vault note, is still named in
the files below. This is expected and cannot be automated away: characteristic
definitions, neighbouring forms' cell notes and other type rows' scope prose all
legitimately discuss a withheld form and must survive, and prose that QUOTES a
note title -- logbook 4's standing table does, as evidence of what a session
spent -- is beyond the reach of any dereferencer.
READ EACH ONE AND DECIDE. A mention that merely names the form is usually fine;
a mention that states one of its VALUES, or the reasoning behind one, is a leak,
and so is a quoted note title, because in this vault a title IS a claim. Redact
by hand, or withhold the neighbouring type or session as well.

- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:711 (`deed_of_settlement_company`) -- his batch separates them; see proposed-of/PATCH-AP2-well-formedness-2026-09-05.md and the deed_of_settlement_company AP2 note. Both that row and this one read P and the two P's are not the same state, so they are not agreement."
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:725 (`deed_of_settlement_company`) -- 582,LR4,.NR,.NR,.NR,.NR,.NR,ai,.NR,none,unreviewed,"Not recorded, for the reason given at deed_of_settlement_company LR4. The periculum communis material at 253 is loss-sharing within one venture, which is LR3's question; De ruysscher never asks whet
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:728 (`deed_of_settlement_company`) -- the 1582 rules turn throughout on what the partnership contract provided (251). Contrast deed_of_settlement_company MG1=.NR, where the holder is member, contracting party and trust beneficiary at once and no allowed value fits. PHASE SPLIT 2026-09-0
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:733 (`deed_of_settlement_company`) -- Antwerp. Coding 0 from it would launder a restatement into an observed absence. Contrast deed_of_settlement_company FP2=0, where the question is squarely put by the source itself."
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:734 (`deed_of_settlement_company`) -- unreviewed,"DEFINITION UNDERDETERMINED, FLAGGED AND NOT REPAIRED - the same problem as at deed_of_settlement_company FP3. Under the IDENTITY-MASKING reading this phase supplies evidence: merchants invested while keeping their names out of the company
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:738 (`deed_of_settlement_company`) -- allowed value states a fact about it, and the nearest wrong value is not taken. Contrast deed_of_settlement_company CF3=multilateral, where many members ARE constitutive of the form."
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:757 (`deed_of_settlement_company`) -- 608,LR4,.NR,.NR,.NR,.NR,.NR,ai,.NR,none,unreviewed,"Not recorded, for the reason given at deed_of_settlement_company LR4. The periculum communis material at 253 is loss-sharing within one venture, which is LR3's question; De ruysscher never asks whet
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:765 (`deed_of_settlement_company`) -- Antwerp. Coding 0 from it would launder a restatement into an observed absence. Contrast deed_of_settlement_company FP2=0, where the question is squarely put by the source itself."
- `HistorEE_codebooks/datasets/organizational_forms/data.csv`:770 (`deed_of_settlement_company`) -- allowed value states a fact about it, and the nearest wrong value is not taken. Contrast deed_of_settlement_company CF3=multilateral, where many members ARE constitutive of the form."
- `HistorEE_codebooks/logbook/1. database architecture.md`:57 (`deed_of_settlement_company`) -- could not bind the five forms added after it — `avariz_vakfi`, `bruderschaft_salzburg`, `deed_of_settlement_company`, `compagnie_antwerpen_1582` and `compagnie_antwerpen_1608`. It was re-run over those five at 803 rows on 2026-09-06: three are sub-p
- `HistorEE_codebooks/vocabularies/loss_mitigation_type.csv`:49 (`deed_of_settlement_company`) -- financial viability of these same lodges. CROSS-CENSUS CO-OCCURRENCE, WRITTEN 2026-09-05: deed_of_settlement_company@organizational_forms at basis same-polity, declared in the shielding-witness selection brief before either row existed. Both are Engl
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:2 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:3 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:4 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:5 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:6 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:26 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:28 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv`:30 (`deed_of_settlement_company`) -- aft_salzburg, one association with one Vermoegen reported as a single annual balance; and deed_of_settlement_company, whose trust settles LEGAL TITLE over one undivided joint stock rather than partitioning it - a split of title is not a partition of
- `HistorEE_codebooks/vocabularies/organizational_form_type.csv`:14 (`deed_of_settlement_company`) -- TOUCHED, per MS's instruction of 2026-09-06; see logbook 5, 2026-09-06. BOUNDARY AGAINST deed_of_settlement_company, WHICH IS WHY A NOTE WAS ASKED FOR IN THE FIRST PLACE AND WHICH SURVIVES THE UMBRELLA DECISION UNCHANGED. Televantos 2020's glossary
- `HistorEE_codebooks/vocabularies/organizational_form_type.csv`:64 (`deed_of_settlement_company`) -- nted 257 and 261-263, and that is a SCOPE RULE, not a co-occurrence. NOT DECLARED against deed_of_settlement_company, per the brief. RECRUITMENT HAZARD, CARRIED FROM THE SELECTION BRIEF SS11.3 AT THE OPERATOR'S EXPRESS INSTRUCTION THAT IT APPEAR IN T
- `HistorEE_codebooks/vocabularies/organizational_form_type.csv`:72 (`deed_of_settlement_company`) -- nted 257 and 261-263, and that is a SCOPE RULE, not a co-occurrence. NOT DECLARED against deed_of_settlement_company, per the brief. RECRUITMENT HAZARD, CARRIED FROM THE SELECTION BRIEF SS11.3 AT THE OPERATOR'S EXPRESS INSTRUCTION THAT IT APPEAR IN T

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix. FOR A RE-CODING
(--withhold-types) the forms under test are the exception and are scrubbed
everywhere they are stated: their data.csv rows, their vocabulary type rows
(whose key_source states the very reasoning under test), every codebook.md, and
the component views that tabulate them. Before 2026-09-07 the type rows and the
views were left in place, which made a re-coding bundle state its own answer.
