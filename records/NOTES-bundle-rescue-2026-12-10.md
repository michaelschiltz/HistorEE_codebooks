# Bundle rescue, 2026-12-10: evidence held only in the blind working copies, brought into records/

**What this is.** The blind working copies that `make_blind_bundle.py` and the operator sessions left beside the repository in `~/GitHub` (21 folders and their sibling files, 433 MB, mostly source PDFs) were due to be deleted as spent. Before deleting, every top-level file of each bundle, every file in a bundle's `proposed*/` or `Claude outputs/`, every sibling file and the operator's `_work-comanda-primary-2026-10-27/` were checked against the repository: against every blob in its history (`git hash-object --no-filters` then `git cat-file -e`), and by sha256 against every tracked file and every file in the local `proposed-of/`. The files below matched nothing, and are the bundle-side record of how a batch was built, what a coder was given, or what a coder proposed. They are copied here byte for byte with `scripts/import_bundle.py`. Each line gives the name here, the path it came from and its sha256.

**Names.** A file keeps its own name where that name is specific and free. A generic name (`README.md`, `*.manifest.md`, `*.build.log`) gains its batch. A `.log` becomes `.txt`, because `.gitignore` ignores `*.log` as a LaTeX artefact. Where `records/` already holds a file of the same name with other bytes, the bundle's copy is named `-bundle-copy-`; macOS compares names without case, so `PROPOSED-rows-…` and the tracked `proposed-rows-…` count as the same name.

## Files brought in

- `BUNDLE-BUILD-LOG-chartered-corporation-2026-09-06.txt` ← `~/GitHub/_blind-chartered-corporation-2026-09-06.build.log` · sha256 `ba03987d73720313ee5106d909b717fce41ad46ea61877d0f97e3e88675c35ba`
- `BUNDLE-BUILD-LOG-deed-of-settlement-recode-2026-09-07.txt` ← `~/GitHub/_blind-deed-of-settlement-recode-2026-09-07.build.log` · sha256 `77a4ab5f29e78966f0427715b3ac5da84f8b2a71e630f93fc283c9b02343b8a6`
- `BUNDLE-BUILD-LOG-opus55-mutual-pole-2026-09-26.txt` ← `~/GitHub/_blind-opus55-mutual-pole-2026-09-26.build.log` · sha256 `0a23893483a4d8d8e4b209bb294738058be2db1d068ac464579c1489b50bdb8f`
- `BUNDLE-MANIFEST-chartered-corporation-2026-09-06.md` ← `~/GitHub/_blind-chartered-corporation-2026-09-06.manifest.md` · sha256 `c3f905f057436c15bf1d221044f887de592eb613fa3fdf87bdd4fc7f129aefc0`
- `BUNDLE-MANIFEST-compania-castilla-2026-12-01.md` ← `~/GitHub/_blind-compania-castilla-2026-12-01.manifest.md` · sha256 `9802a53ca06ec3af20182fb6144471a35c52f68785f6d9fbec6a96a785bfdcdb`
- `BUNDLE-MANIFEST-compania-sevilla-2026-11-19.md` ← `~/GitHub/_blind-compania-sevilla-2026-11-19.manifest.md` · sha256 `83ce5b1d3ccab15658d9a4b29795a69f8b60304990d7f504d895158266a1b156`
- `BUNDLE-MANIFEST-cooperative-pole-2026-08-29.md` ← `~/GitHub/blind-cooperative-pole-2026-08-29.manifest.md` · sha256 `b835bd3659e1f6bde179d9546c8c4216f0da04e62f761b4366435ac800f21c8d`
- `BUNDLE-MANIFEST-deed-of-settlement-recode-2026-09-07.md` ← `~/GitHub/_blind-deed-of-settlement-recode-2026-09-07.manifest.md` · sha256 `467205e7c2cd548a3fa5d308768826bf2b8346cecb971251af9f38b188bb2199`
- `BUNDLE-MANIFEST-fraterna-compagnia-2026-08-31.md` ← `~/GitHub/_blind-fraterna-compagnia-2026-08-31.manifest.md` · sha256 `94f5c4f01ff39f7ca617dae67ee885490750a7cc9ba6e72930f839c4703fd80d`
- `BUNDLE-MANIFEST-geniza-partnership-2026-12-03.md` ← `~/GitHub/_blind-geniza-partnership-2026-12-03.manifest.md` · sha256 `3067305174c3005a33ed60024935c0453a2a63147ac2acbf7ff6b216695d32ad`
- `BUNDLE-MANIFEST-kaijogin-2026-12-08.md` ← `~/GitHub/_blind-kaijogin-2026-12-08.manifest.md` · sha256 `caaa3f92437fb25691ff9f3607b9f7fb1d4b4d9e14dc6296a4787c7429bc46f5`
- `BUNDLE-MANIFEST-mutual-pole-2026-09-04.md` ← `~/GitHub/_blind-mutual-pole-2026-09-04.manifest.md` · sha256 `6d29076b766857c56f73b9797c80e1e03aac78a838f0a822e05204cde085fd52`
- `BUNDLE-MANIFEST-opus55-mutual-pole-2026-09-26.md` ← `~/GitHub/_blind-opus55-mutual-pole-2026-09-26.manifest.md` · sha256 `8a1cbb5cb375a18afd46f2ad447f3a1e40b98fb1b7b3cfc9f2f6944e7baa0095`
- `BUNDLE-MANIFEST-shielding-witness-2026-09-05.md` ← `~/GitHub/_blind-shielding-witness-2026-09-05.manifest.md` · sha256 `d3ea79b586ad0b58e9acd8ed85cb465af45c9aaa4f122556e84d73fd047659e6`
- `BUNDLE-MANIFEST-shirka-shutafut-2026-12-04.md` ← `~/GitHub/_blind-shirka-shutafut-2026-12-04.manifest.md` · sha256 `353a17197e8f1341fe596159b7395e09293e1eb3250be7e27fa97350538b2efa`
- `BUNDLE-README-comanda-primary-2026-10-27.md` ← `~/GitHub/_blind-comanda-primary-2026-10-27/README.md` · sha256 `66b8c4d8f9d9f47c5d8070ca12343c392d48d699a259c773eb10aa53173c7494`
- `BUNDLE-REDACTIONS-LOG-opus55-mutual-pole-2026-09-26.txt` ← `~/GitHub/_blind-opus55-mutual-pole-2026-09-26.redactions.log` · sha256 `657c768a644866658d38d11d5fe7f4ef1c21a8a2153a6423a301fce1a3a1a349`
- `CODING-BRIEF-mutual-pole-2026-09-04.md` ← `~/GitHub/_blind-mutual-pole-2026-09-04/CODING-BRIEF.md` · sha256 `9e751db2c25354ab903f103392322357b86e0fb855990af322cdfaad2ed95dfb`
- `NOTES-fraterna-compagnia-2026-08-31.md` ← `~/GitHub/_blind-fraterna-compagnia-2026-08-31/HistorEE_codebooks/proposed-of/NOTES-fraterna-compagnia-2026-08-31.md` · sha256 `8c0528e2aab63829e049dc54fd707aa897101aa732191d4b8da9064e60180f0a`
- `PRIORS-TEMPLATE-comanda-primary-2026-10-27.md` ← `~/GitHub/_blind-comanda-primary-2026-10-27/PRIORS-TEMPLATE.md` · sha256 `12138b966d8f6f14d0e7339e405ec027b0b9f42ad005fc8c060e90fa3b351acf`
- `PROMPT-chartered-corporation-coding-v2-bundle-copy-2026-09-06.txt` ← `~/GitHub/_blind-chartered-corporation-2026-09-06/PROMPT-chartered-corporation-coding-v2-2026-09-06.txt` · sha256 `d69a7c9b05314f99f40fc4ab68016c6ee5be0a97738891e56615c352d2664fef`
- `PROPOSED-rows-shielding-witness-bundle-copy-2026-09-05.csv` ← `~/GitHub/_blind-shielding-witness-2026-09-05/Claude outputs/PROPOSED-rows-shielding-witness-2026-09-05.csv` · sha256 `91a29e93ada2f9617352f7438b699317b07b29824a566684a0cc534ccb9009b2`
- `PROPOSED-type-rows-shielding-witness-bundle-copy-2026-09-05.csv` ← `~/GitHub/_blind-shielding-witness-2026-09-05/Claude outputs/PROPOSED-type-rows-shielding-witness-2026-09-05.csv` · sha256 `4f7ded28c901048ae5447c13e8d1e080565f858e073cff5acdb2a16532b0cc56`
- `SCRIPTS-comanda-primary-2026-10-27/align.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/align.py` · sha256 `900860c024ba7da6c54243c74d3494937ab63a35dec681f0896137b2d39154e5`
- `SCRIPTS-comanda-primary-2026-10-27/build.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/build.py` · sha256 `9de8e2fbeb6cbb42bbab82c73462af12a0871676dd5825af23436fcd976e32a4`
- `SCRIPTS-comanda-primary-2026-10-27/bundle-build-log.txt` ← `~/GitHub/_work-comanda-primary-2026-10-27/bundle-build.log` · sha256 `7b80f87ba5a24ec41a0b7c11e01bf45b7f18ed915a57c5c98f85204e57d64f89`
- `SCRIPTS-comanda-primary-2026-10-27/bundle.sha256` ← `~/GitHub/_work-comanda-primary-2026-10-27/bundle.sha256` · sha256 `7f3ed3720675b08f93ed45e9548b11bb67810cf735fe638930af0902b8de9c80`
- `SCRIPTS-comanda-primary-2026-10-27/dates.csv` ← `~/GitHub/_work-comanda-primary-2026-10-27/dates.csv` · sha256 `a06a901b6ebf2a6c2bbca320f6067352fba3e4e586d00bb6315b34812c2cd6e4`
- `SCRIPTS-comanda-primary-2026-10-27/dates.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/dates.py` · sha256 `d402aa7c6aa6b17e79948a3f4741086f4f738907f41164b53328a842d99d68f7`
- `SCRIPTS-comanda-primary-2026-10-27/dates2.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/dates2.py` · sha256 `956b12167d1bb5d5ddfd3413362daa9d9cf78dba0fdb17351540f8824bed7f0e`
- `SCRIPTS-comanda-primary-2026-10-27/extract.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/extract.py` · sha256 `ecb59d4248beb2e458bd9e5f128889bc74ad2b087be6d43684066ab17cc23965`
- `SCRIPTS-comanda-primary-2026-10-27/hdr.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/hdr.py` · sha256 `2aa6113082d8fdd3b5de5b12ad5a3d8c790b58f6a16a956925a9c5a00f60cd4b`
- `SCRIPTS-comanda-primary-2026-10-27/hdr2.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/hdr2.py` · sha256 `e0d535e0cbc78a897067c1e7a8dda1d7c6d172358ab9a31f0a6d1be69b0b470f`
- `SCRIPTS-comanda-primary-2026-10-27/make_bundle.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/make_bundle.py` · sha256 `e7f30558bc080a579c7c33f192607140fbda526e98ff68fcaf61719a0fa9c167`
- `SCRIPTS-comanda-primary-2026-10-27/measure.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/measure.py` · sha256 `279b4e23281ee10f6e233b63cfca002a84babd7b6529e61d01cd424cca5e13ed`
- `SCRIPTS-comanda-primary-2026-10-27/priors_table.md` ← `~/GitHub/_work-comanda-primary-2026-10-27/priors_table.md` · sha256 `2777a157b442d50e3f1922b784b582bf374abcddefceb7594303db68bfa45256`
- `SCRIPTS-comanda-primary-2026-10-27/withheld-titles.txt` ← `~/GitHub/_work-comanda-primary-2026-10-27/withheld-titles.txt` · sha256 `9e0bb79cd1a3c721feafdf7721baa9f9759fd63cc82f035d49e51f44f56fdb05`
- `SCRIPTS-comanda-primary-2026-10-27/years.csv` ← `~/GitHub/_work-comanda-primary-2026-10-27/years.csv` · sha256 `0032143b3cf3a7eb2230ad44b7768fae5d4c1aa5ec3531c3a6c2b0d1abce286b`
- `SCRIPTS-comanda-primary-2026-10-27/years.py` ← `~/GitHub/_work-comanda-primary-2026-10-27/years.py` · sha256 `2fe15e9045060e2e4f7475bad8e855421b9481faa76088c3343f2d63987726a5`
- `SCRIPTS-fraterna-compagnia-2026-08-31/apply-fraterna-compagnia-2026-08-31.py` ← `~/GitHub/_blind-fraterna-compagnia-2026-08-31/HistorEE_codebooks/proposed/apply-fraterna-compagnia-2026-08-31.py` · sha256 `c956499dfb801550c5fe9048dd351d5e7437fbb7a615dd2cfe9576a54ac8ca77`
- `SCRIPTS-residual-default-2026-10-22/check_test_table.py` ← `~/GitHub/_blind-residual-default-2026-10-22/scripts/check_test_table.py` · sha256 `b9228b144fe4421c6f47783af119be2c6cb55e73390a2eda28c083803d972cae`
- `SCRIPTS-residual-default-retest-2026-10-22/check_test_table.py` ← `~/GitHub/_blind-residual-default-retest-2026-10-22/scripts/check_test_table.py` · sha256 `cd6976aa20dbed8aff7c886bccdaca1c4ff8f0650ca2fa23233419d65ef53ffc`
- `SCRIPTS-shielding-witness-2026-09-05/build.py` ← `~/GitHub/_blind-shielding-witness-2026-09-05/Claude outputs/build.py` · sha256 `aac9ec1dfc89bffecf51a2689c7c64d6fbfafc60172cf3a54fa53a457ea7da95`
- `SCRIPTS-shielding-witness-2026-09-05/gen_ant.py` ← `~/GitHub/_blind-shielding-witness-2026-09-05/Claude outputs/gen_ant.py` · sha256 `195e404e711b112bcde581c4e016dce8a01b10dfb92147de5283c3f5e3dc33f6`
- `SCRIPTS-shielding-witness-2026-09-05/gen_dsc.py` ← `~/GitHub/_blind-shielding-witness-2026-09-05/Claude outputs/gen_dsc.py` · sha256 `20d983f7493ac8fdbdab093e06cf692018dbb090664928d616d01353d5977434`
- `SCRIPTS-shielding-witness-2026-09-05/gen_types.py` ← `~/GitHub/_blind-shielding-witness-2026-09-05/Claude outputs/gen_types.py` · sha256 `2732a829835adeae6361a373667cc9e681426a063ad6bdfdd0fe65b9e2cc060f`
- `SESSION-PROMPT-mutual-pole-2026-09-04.md` ← `~/GitHub/_blind-mutual-pole-2026-09-04/SESSION-PROMPT.md` · sha256 `b414bde5fd6623399409bc9301d84b6999de6c4b1dbdb86a26f922671cddc674`
- `cells-in-scope-comanda-primary-2026-10-27.csv` ← `~/GitHub/_blind-comanda-primary-2026-10-27/cells-in-scope.csv` · sha256 `424126ffab446dd3777dbdaee4510bdf45f12b54fe70a5b44c4d7bb222a3026c`
- `credit-cooperatives-2026-08-30-acquisition-brief.md` ← `~/GitHub/blind-mutual-pole-2026-08-30/HistorEE_codebooks/proposed-of/credit-cooperatives-2026-08-30-acquisition-brief.md` · sha256 `64d48542aec8bd3296e981e3bf06cdc78887858714309c0119552dede2bf51ce`
- `credit-cooperatives-2026-08-30-adjudications.md` ← `~/GitHub/blind-mutual-pole-2026-08-30/HistorEE_codebooks/proposed-of/credit-cooperatives-2026-08-30-adjudications.md` · sha256 `f9cf24d3613750e9a8daf5ab34cecf280ef8dd1b3607b2268e6bbeb6512f03e2`
- `credit-cooperatives-2026-08-30-declined.md` ← `~/GitHub/blind-mutual-pole-2026-08-30/HistorEE_codebooks/proposed-of/credit-cooperatives-2026-08-30-declined.md` · sha256 `40150bcfd6354d13a47a9b8fb1e031f4d01fef760a4b9e8522d04c9f8b52c302`
- `proposed-fraterna-compagnia-2026-08-31.csv` ← `~/GitHub/_blind-fraterna-compagnia-2026-08-31/HistorEE_codebooks/proposed-of/proposed-fraterna-compagnia-2026-08-31.csv` · sha256 `4a990f046e15c9fcd37822457e5a36fb5c0068cf8b52f6988d66a7a2ef42937b`
- `proposed-type-rows-fraterna-compagnia-2026-08-31.csv` ← `~/GitHub/_blind-fraterna-compagnia-2026-08-31/HistorEE_codebooks/proposed-of/proposed-type-rows-fraterna-compagnia-2026-08-31.csv` · sha256 `a5af821ab4767b8d1267a952e02ffee4af65eb8dafbb33e7d6dd1548c2af3d1e`

## What each class is evidence of

- **`BUNDLE-MANIFEST-…md`** (12): the manifest written for the maintainer when each bundle was built: what was removed (dates, sessions, types, logbook sections, rows) and the residual mentions put to hand review before the bundle shipped. `records/` held sha256 manifests for the later batches only; for the batches of 2026-08-29 to 2026-09-26 they are the only record of the scrub except `BUNDLE-EXCISIONS-shielding-witness-2026-09-05.md`, and for the later ones they are the fuller record. They were checked against the 20 geniza holdback PGPIDs withheld for replication (`MANIFEST-geniza-partnership-sources-2026-12-03.sha256`): none appears in any of them.
- **`BUNDLE-BUILD-LOG-…txt`** (3) and **`BUNDLE-REDACTIONS-LOG-…txt`** (1): the builder's own output for those bundles.
- **`SESSION-PROMPT-mutual-pole-2026-09-04.md`** and **`CODING-BRIEF-mutual-pole-2026-09-04.md`**: the prompt and brief the mutual-pole coder was given, which `records/` did not hold.
- **`BUNDLE-README-`, `PRIORS-TEMPLATE-` and `cells-in-scope-comanda-primary-2026-10-27`**: what the comanda primary coder was given, alongside the `PROMPT-` already here.
- **The fraterna-compagnia coding record (2026-08-31)**: the coder's notes and the rows and type rows as proposed, and the script that applied them. The housekeeping of 2026-09-08 recorded the fraterna brief as missing; these files are the coding record, not the brief.
- **The credit-cooperatives files (2026-08-30)**: the acquisition brief, adjudications and declined note, which survived only inside the bundle of the following day.
- **`PROPOSED-rows-` and `PROPOSED-type-rows-shielding-witness-bundle-copy-2026-09-05.csv`**, with the four generators in `SCRIPTS-shielding-witness-2026-09-05/`: the coder's rows as they left the bundle (65 and 15 lines), against 97 and 26 in the tracked `proposed-rows-` and `proposed-type-rows-shielding-witness-2026-09-05.csv`.
- **`SCRIPTS-comanda-primary-2026-10-27/`**: the operator's extraction and bundle-building scripts, the build log and sha256 list, the dates the coder was given, and the titles withheld. Left out: `docs.json`, `aligned.json`, `hdr.json`, `hdr2.json`, `doc-measure.csv`, the page texts `p*.txt` and `idx*.txt`, and `madurell-garcia-sanz-1973_docs-1-255_acts.txt`. These carry the 1973 edition's text and its editors' regests, so they come under the rule for source text from modern editions in `records/README.md`, which has not been applied to this edition.
- **`SCRIPTS-residual-default-2026-10-22/` and `SCRIPTS-residual-default-retest-2026-10-22/`**: `check_test_table.py`, the checker each test bundle shipped.

## An open question this brings in: two versions of PROMPT-chartered-corporation-coding-v2

`PROMPT-chartered-corporation-coding-v2-bundle-copy-2026-09-06.txt` (145 lines; mtime 2026-09-07 07:01 UTC, at the bundle's root) and the tracked `PROMPT-chartered-corporation-coding-v2-2026-09-06.txt` (90 lines; committed in `e837efc`, 2026-09-08) differ in substance. The bundle copy spells out the channel prohibitions (no Zotero, no web search or fetch, no other bundle, no prior chat), states that material was removed from both halves of the bundle and that absence is never evidence, and names the stale references to `codebook.md`. The tracked copy compresses these into one paragraph. `records/README.md` says a `PROMPT-` file is what the blind chat was actually given. Which version was given is for MS to rule. Until then, neither file should be cited as the prompt given without this note.

## Not brought in

- **`LOGBOOK-DRAFT-` and `COMMIT-MSG-` files** in eleven bundles, and five `_ins-` insertion drafts. These are drafts superseded by what they became (`records/README.md`, "The line between here and `proposed-of/`"). Several were rewritten at application rather than pasted, so their wording is not in the logbooks or in Git; the coder's own account of each batch is in its `NOTES-…-coding-` record.
- **Repository snapshots inside the bundles**: the redacted copies of the logbooks, vocabularies, data and scripts each coder saw. What was removed from them is recorded in the manifests.
- **`_blind-residual-default-2026-10-22.build.tar`**: every member is either in the repository or in the files above.
- **`myfoamrepo/Claude outputs/`** copies in four bundles: vault material, held in `~/GitHub/myfoamrepo`.
- **`NOTES-comanda-primary-coding-2026-10-27.md`** as the bundle left it: it differs from the record here only by a placeholder that MS filled with the ledger entry's path on 2026-10-27, as the record itself says.
