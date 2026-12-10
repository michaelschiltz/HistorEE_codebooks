# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `923662dafb5f1b4e9e6beb7257c6531462ca7e4d`
- base `myfoamrepo` = `7db6471f9da4a1496688c9945a7c713ca11e36ce`
- withheld dates: 2026-09-04
- withheld sessions: entity-census-scheme, entity-questions-commenda-family, fraterna-compagnia-acquisition, mutual-pole-scheme, shareholding-and-pooling-scheme
- withheld types: none

## Removed

- copied HistorEE_codebooks at 923662da
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at 7db6471f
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

## Hand excision, 2026-09-04 — three passages removed after the script ran

`make_blind_bundle.py` scrubs the **vault** by `source-session`. It does not read `HistorEE_codebooks/logbook/`. Three passages there stated the batch's targets in advance and were removed by hand from the bundle copy, each replaced by a visible banner. **Nothing in the tracked repository was altered.**

| file | passage | lines |
|---|---|---|
| `logbook/2. data inclusion and exclusion.md` | §2 *"Thirteen values in `organizational_forms` have no instance"* — the zero-instance table naming `TS4=1`, `LR1=none`, `LR2=attenuated`, `LR6=downside-only`, `FP1=mutual-provision`, and the paragraph beginning *"`FP1=mutual-provision` is the finding"*, which names friendly societies and avarız funds as uncoded mutual institutions | 149–168 |
| `logbook/2. data inclusion and exclusion.md` | §3 *"Third — the cooperative pole, which needs a new row either way"* | 194–200 |
| `logbook/4. tests done and results used or discarded.md` | *"`FP1=mutual-provision` is still empty, and that is the batch's negative result"* | 182–189 |

**What remains disclosed, and cannot be removed.** `mutual-provision`, `attenuated` and `downside-only` appear in `vocabularies/organizational_form_characteristic.csv` as allowed values, and the `views/organizational_forms--*.md` files show which values the matrix does and does not contain. **A coder holding the matrix can always compute the zero-instance set.** What the excision removes is not the computable fact but the *instruction* — the statement that these are targets and which forms were expected to supply them. That distinction is the whole of what this bundle's blind now protects, and the coding session should be told as much rather than left to assume more.

The loss-census entries on `avariz_fund` and `confraternity_fund_it` (logbook 2, §§ on the 2026-08-2x batch) are **left in deliberately**: the coder needs them to declare `cooccurrence_basis`, and they record WP1 loss coding, not entity expectations.
