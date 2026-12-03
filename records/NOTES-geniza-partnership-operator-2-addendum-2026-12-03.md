# NOTES — geniza-partnership-operator-2-addendum-2026-12-03: the built bundle checked

Written by `ai` (`claude-opus-5-5`) as second operator, 2026-12-03, about 21:00 JST, after MS built the bundle with `proposed-of/build-bundle-geniza-partnership-2026-12-03.sh`. It succeeds `records/NOTES-geniza-partnership-operator-2-2026-12-03.md`, which is not edited. **Withheld from the bundle.** MS granted the bundle folder for reading. Nothing was written into it, and no `git` was run.

## 1. The build

- **Base:** `HistorEE_codebooks` `52170040` (MS's commit of the step 2–4 paperwork, 20:32 JST) and `myfoamrepo` `f9168a45`. The paperwork therefore predates the bundle.
- **Removals** matched the third dry run:
  - 30 + 98 data rows, 11 + 23 re-coding rows and 3 + 3 vocabulary rows of the six withheld types;
  - 100 vault notes by slug and 4 by hand, whose titles survive nowhere;
  - 1 + 4 standing-table rows;
  - the batch's paperwork and the withheld rows' records, from `records/`.
- **`records/MANIFEST-geniza-partnership-bundle-2026-12-03.sha256`** has 237 entries: the README, the priors template, both RULINGS files, `core-coded.csv`, 67 editions, 164 images and the fetch log. It checks clean against the bundle with `shasum -c`. The README and the template are byte-identical to the committed `records/` files, and so are both RULINGS files.
- **No inferred-date line or column survives** in `sources/`. No holdback file, `SUMMARY.json`, `clerk-reading/` or build script is in the bundle. `proposed-of/` is empty.

## 2. Page images

- **164 images fetched, 0 failed.** All are valid JPEGs: 62 at 2000 px width, the rest at their full native width (about 1,300–1,460 px), where the server held nothing larger. The total is 75 MB.
- **63 of 67 documents have images.** The four without (PGPID 2717, 2718, 2719, 9290) carry no `iiif_urls` in the PGP, and the fetch log says so.
- **Sources:** 130 Cambridge, 30 Princeton, 2 Penn, 2 NLI.

## 3. Residual check on the built bundle

**435 lines in 117 files.** The third dry run gave 422 in 115; the difference is the real README and priors template, which name the corpus. **No surviving line outside the two RULINGS files and the README and template states anything about Geniza practice.** The Geniza mentions left are:

- archival-survey prose in the vault;
- ONBOARDING (lines 172, 318 and 370; brief §8);
- the bibliographic rows of `references/works.csv`;
- two passages listing the Geniza literature as unread acquisitions: logbook 4's standing row for `commenda-followups-2026-10-13`, and `RULINGS-commenda-followups-2026-10-13.md` l. 45.

The scattered comparison-row values stand as ruled: disclosed, not removed.

## 4. Finding: one arrangement straddles the holdback line

**One bundle document shares its fragment with holdback document H-eaba.** It is a release by the same heirs to the same surviving party, written on the same sheet, which the PGP records separately (joined with a second fragment) and dates to the same month. H-eaba is that sheet's declaration of the arrangement. **Under A7 (one sheet, one arrangement, one instance), the two are one instance**, with one half on each side of the holdback line. The bundle document is named to MS in chat and not here, because naming it identifies H-eaba.

The check against the PGP dataset at the pinned commit (`documents.csv`, shelfmarks split on ` + `) finds **no other fragment shared between the 20 holdback documents and the 67 in the bundle**. Inside the bundle, PGPIDs 2718 and 2719 share Yevr.-Arab. I 1700.14, which the coder handles under A7. Inside the holdback, no fragment is shared.

**Consequences:**

- **For the coding: none to act on.** The coder sees only the release and codes what it says. The README and the prompt are not changed, because telling the coder would disclose a holdback document.
- **For the replication: H-eaba is not independent of the bundle.** Its error-rate comparison should either set H-eaba aside (n = 19) or give the replication coder the bundle's release alongside it, and say which was done. This is MS's to rule at replication. It does not change S2's draw or hash.
- **For the first operator's selection:** `SUMMARY.json` records `clerk_in_holdback` as a count, so the first operator knew that clerk-reading documents were in the holdback. Nothing in his files records a same-sheet split.

## 5. Spend, added

- the built bundle's `sources/images/FETCH-LOG.tsv`, file headers and image metadata (dimensions and signatures; no image was viewed);
- the opening of one bundle edition, the release named in chat;
- `SUMMARY.json` (keys and counts);
- the holdback list itself, read in the cloud workspace for the fragment check and never printed;
- the PGP's `documents.csv` at the pinned commit, used for shelfmarks only.

**None of this reaches the coding chat.**
