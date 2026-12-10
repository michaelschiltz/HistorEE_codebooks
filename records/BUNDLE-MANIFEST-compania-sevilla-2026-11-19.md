# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `72f3f36925accd4200df4e4e3854164a142f1085`
- base `myfoamrepo` = `3d6311a658f01fb6a75bc8901aec8c594de1a975`
- withheld dates: 2026-11-18
- withheld sessions: none
- withheld types: none

## Removed

- copied HistorEE_codebooks at 72f3f369 -- 334 tracked file(s)
-   1535 file(s) excluded by the standing floor (.git, __pycache__, proposed*, *.tar)
-   1 UNTRACKED file(s) in HistorEE_codebooks were NOT copied -- read this list before handing over the bundle:
-     - .claude/settings.local.json
-   ^ anything here the coder legitimately needs belongs in the repo, committed, not copied into the bundle by hand.
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed from 5. quality and nature of sources.md: ## 2026-11-18 — ai — what each class of evidence can carry: five rulings by MS before the Carrera de Indias batch
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at 3d6311a6 -- 689 tracked file(s)
-   1484 file(s) excluded by the standing floor (.git, __pycache__, proposed*, *.tar)

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
A different model (recorded in coder_model / coder_effort) is a second rater with
a shared upstream, not an independent one — logbook 6 2026-09-26. Named effort
levels are not comparable across models.
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix. FOR A RE-CODING
(--withhold-types) the forms under test are the exception and are scrubbed
everywhere they are stated: their data.csv rows, their vocabulary type rows
(whose key_source states the very reasoning under test), every codebook.md, and
the component views that tabulate them. Before 2026-09-07 the type rows and the
views were left in place, which made a re-coding bundle state its own answer.
