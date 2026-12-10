# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `9de686f0abaac7e89728ad47ae899ec41d4ddcae`
- base `myfoamrepo` = `4257039da672ee91fd964e5fd8d2fb531ddf718d`
- withheld dates: 2026-09-04, 2026-09-05
- withheld sessions: entity-census-scheme, entity-questions-commenda-family, fraterna-compagnia-acquisition, mutual-pole-application, mutual-pole-scheme, shareholding-and-pooling-scheme, shielding-witness-scheme
- withheld types: none

## Removed

- copied HistorEE_codebooks at 9de686f0
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed from 2. data inclusion and exclusion.md: ## 2026-09-04 — ai — `avariz_vakfi` and `bruderschaft_salzburg` in; `confraternita` created as an umbrella and deliberately not coded
-   removed from 3. software packages and algorithms employed.md: ## 2026-09-05 — ai — `build_views.py` emitted unpadded Markdown tables while `build_codebook.py` padded them; the views are now padded by the same function
-   removed from 4. tests done and results used or discarded.md: ## 2026-09-04 — ai — the zero-instance set was computed on purpose, one value was filled and three were reached and refused
-   removed from 5. quality and nature of sources.md: ## 2026-09-04 — ai — five sources read in full, one OCR substitution class that would have produced a false absence, and the Kars/Kıvrım dependence confirmed from both sides
-   removed from 6. other.md: ## 2026-09-04 — ai — the `organizational_forms` `source_lang` enum had no `tr`, and it blocked the batch rather than merely annoying it
-   removed from 6. other.md: ## 2026-09-04 (ii) — ai — six vocabulary and schema strains recorded, none repaired
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at 4257039d
-   removed note: A scheme for extending the cooperative pooling census
-   removed note: A scheme for extending the entity census
-   removed note: The mutual pole entered the library through the wrong census
-   dereferenced withheld titles in 2 file(s)
-   regenerated graph/ from the scrubbed note set

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix.
