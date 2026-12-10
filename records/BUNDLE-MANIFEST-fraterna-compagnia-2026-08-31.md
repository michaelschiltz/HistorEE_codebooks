# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `7621b6f99701418350aceaffe29301ba002777e8`
- base `myfoamrepo` = `e1d5d3d110d194405282c5757f013e70804da88c`
- withheld dates: none
- withheld sessions: fraterna-compagnia
- withheld types: none

## Removed

- copied HistorEE_codebooks at 7621b6f9
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at e1d5d3d1
-   removed note: The fraterna and compagnia diverge in formation but converge at the barrier
-   removed note: commenda
-   removed note: limited-liability
-   dereferenced withheld titles in 11 file(s)
-   regenerated graph/ from the scrubbed note set

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix.
