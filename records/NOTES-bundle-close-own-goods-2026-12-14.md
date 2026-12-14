# Closing the own-goods bundle, 2026-12-14

The bundle `~/GitHub/_blind-own-goods-2026-12-14` was closed after the batch was committed and pushed. The procedure is step 11 of the run-a-coding-batch application pipeline (`records/NOTES-bundle-rescue-2026-12-10.md`). Every file in it was hashed by sha256 against every file in the HistorEE_codebooks working tree, `proposed-of/` included, and against `MANIFEST-own-goods-bundle-2026-12-14.sha256`.

- **Matched in the repository (all files outside `sources/`):** the README, the prompt, the priors template and the instances header (the `BUNDLE-`, `PROMPT-` and `PRIORS-TEMPLATE-` copies in `records/`); the coder's priors, instances and notes; its `PROMPT-as-received.md`, identical to the prompt on record; the empty `proposed-of/.keep`.
- **Not in the repository, with reason:** the 297 files under `sources/` (act texts, page images, Geniza editions and image PDFs). They are third-party text and images, declared uncommitted in the manifest, and unchanged since it was written.
- **Builder's files:** the key, build script and build log were brought into `records/` from `proposed-of/`. The build scratch on the Mac workspace (`~/ogb`) holds a copy of the bundle and is deleted with that workspace.
- **No holdback.** The batch withheld nothing for a replication, so the bundle need not be kept.
