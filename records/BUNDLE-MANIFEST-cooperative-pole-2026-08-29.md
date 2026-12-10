# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `bfda1ca4c53f83f40c88d48cd52553c99503808b`
- base `myfoamrepo` = `e1d5d3d110d194405282c5757f013e70804da88c`
- withheld dates: 2026-08-29
- withheld sessions: entity-census-scheme, shareholding-and-pooling-scheme
- withheld types: none

## Removed

- copied HistorEE_codebooks at bfda1ca4
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed from 1. database architecture.md: ## 2026-08-29 — ai — WP2 is a comparative concept, and is now declared as one
-   removed from 2. data inclusion and exclusion.md: ## 2026-08-29 (ii) — ai — `maona_chios` included; the 1347 Old Maona not coded
-   removed from 2. data inclusion and exclusion.md: ## 2026-08-29 — ai — three inclusions, two splits, and one form deliberately not coded
-   removed from 3. software packages and algorithms employed.md: ## 2026-08-29 — ai — four defects in `build_views.py`, and no check mode in `build_codebook.py`
-   removed from 4. tests done and results used or discarded.md: ## 2026-08-29 (ii) — ai — a reported result falsified by the next form coded
-   removed from 5. quality and nature of sources.md: ## 2026-08-29 (ii) — ai — Balletto 1990, and a thirty-year metadata error
-   removed from 5. quality and nature of sources.md: ## 2026-08-29 — ai — the entity-census batch: OCR, offsets, containers, and an independence failure
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at e1d5d3d1
-   removed note: A scheme for extending the cooperative pooling census
-   removed note: A scheme for extending the entity census
-   dereferenced withheld titles in 2 file(s)
-   regenerated graph/ from the scrubbed note set

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix.
