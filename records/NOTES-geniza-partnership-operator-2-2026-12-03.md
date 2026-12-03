# NOTES — geniza-partnership-operator-2-2026-12-03: second operator, steps 2–4 (withheld files read, bundle specified and dry-run, coding paperwork and read-back)

Written by `ai` (`claude-opus-5-5`) as second operator, 2026-12-03, in the chat that wrote `records/NOTES-geniza-partnership-clerk-reading-2026-12-03.md`. That file is not edited; this file succeeds it. **Withheld from the bundle.** This chat has not coded and will not code this row. No `git` was run at any point.

## 1. Step 2: the withheld files, read after the step-1 commit

**Order verified.** The step-1 commit (`geniza-partnership: clerk-reading notes and RULINGS amendments`) is the last line of `.git/logs/HEAD`, which was read as a file. MS confirmed in chat at 20:14 JST that it was committed and pushed. The step-2 budget (§9 of the clerk-reading notes) is in that commit, so it predates the reading.

**Read in full:** `PREDICTIONS-geniza-partnership-operator-2026-12-03.md`; `NOTES-geniza-partnership-operator-2026-12-03.md` (the brief); its addendum; `NOTES-geniza-partnership-operator-reading-2026-12-03.md` (Parts A and B).

**Not read: the project docs `claude/geniza-partnership-*` and `claude/historee-next-steps-*`.** They are not in the repository, the vault, the memory store or Drive (a Drive title search returned one unrelated PDF). They live in the claude.ai Project, which this chat is not inside. **Open item for MS:** paste them if they say anything the bundle or the prompt must honour.

### 1.1 What step 2 taught that step 1 did not know

1. **The overlap of §2 of the clerk-reading notes is the chance of the draw.** Brief §3 counts 7 Weiss-edited Hillel documents and 5 Ḥalfon documents, which are the clerk-reading set, so that set was defined without reference to the holdback. Four of twelve against an expected 12 × 20/87 ≈ 2.8 is unremarkable.
2. **The prior frame.** Ackerman-Lieberman's typology sets agency commission, "ordinary" partnership (initiated by *qinyan* over a common purse) and "investment" partnership (initiated by handing over funds; half loan, half deposit) side by side. His conclusion is that investment partnerships follow the *ʿisqa*, with one named exception. He also has the "corporate identity" passage, scope-not-liability for "unlimited", the active partner's wage, and releases that restate terms.
3. **RULINGS C3, C4, C6, C7 and C8 were drafted from that frame** (Part B says so). C3 names the purse, the *qinyan* and the handing over. C4 names "unlimited / limited / general / specified". C6 names the ascription language. C7 names releases. C8 names "Jewish law or gentile law". The step-1 reading tested these conventions without knowing their source.
4. **The predictions** (12), and the operator's account of his own spend.

### 1.2 What the step-1 reading saw independently, against Part A (for the application; not scoring)

These were written into the committed clerk-reading notes before Part A was opened, so they count as observations made blind to it. They concern twelve documents, four of them in the holdback, and they score nothing.

- **The attestation *qinyan* is formulary in every witnessed deed of both clerks, whatever its kind** (gift, partnership, receipt, release). In this formulary, then, a *qinyan* does not mark one type of partnership. That bears directly on Part A §2, where the *qinyan* is the marker of the "ordinary" partnership. A5 now keeps the formulary *qinyan* out of `initiation`. One deed (7252) ties its *qinyan* expressly to "the partnership also", per party and per act, and that is the kind of initiation A5 keeps.
- **The travelling parties' share in H-7a35 is characterised as the wage for trouble and labour**, independently of Part A §§9 and 11. AL's translation obscures it.
- **The clerks set "own" (*khāṣṣa*) against the arrangement or "this deed"**, which bears on Part A §6. A11 now covers the designations.
- **One loss clause (3168) neither follows the capital nor equals the profit shares.**

### 1.3 Spend row, step 2, reconciled against the budget

| Question                      | Budget (§9 of the clerk-reading notes) | Reached                                               | Note                                                                                              |
|-------------------------------|----------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Predictions and Part A        | 5                                      | 5                                                     | As planned.                                                                                       |
| Brief §7–§8 and addendum      | 5                                      | 5                                                     | As planned.                                                                                       |
| Project docs                  | 5                                      | 0                                                     | Unreachable (§1).                                                                                 |
| Withheld rows exist (counts)  | 1                                      | 1                                                     | Via the dry run's removal counts. No cell or definition of the withheld rows was opened directly. |
| Residual check of the vault   | 4 (titles)                             | **5 on snippets**                                     | **Over budget, forced by the residual check**, which prints each matching line (§2.4).            |
| Literature, Undermind, memory | 0                                      | 0, except one file on workflow (`ways-of-working.md`) | That file was read for workflow only and has no Geniza content.                                   |

**What forced the overrun.** The residual check has to show the line to decide whether it states a value. A title-only check would have missed every value stated inside a note whose title is neutral, and most of the ~420 surviving lines are of that kind. The overrun is the check working as intended. It prejudices only this chat, which will never code.

## 2. Step 3: the bundle

**Script:** `proposed-of/build-bundle-geniza-partnership-2026-12-03.sh`, modelled on the castilla script. It is run on MS's Mac after the paperwork of step 4 is committed.

### 2.1 What it does, in order

0. It verifies the 67 editions and `core-coded.csv` against `records/MANIFEST-geniza-partnership-sources-2026-12-03.sha256`, and checks that the paperwork exists.
1. It runs `make_blind_bundle.py` with:
   - `--withhold-types isqa,qirad,mudaraba,isqa_alloc,qirad_alloc,mudaraba_alloc`;
   - the 11 slugs of brief §7;
   - `--withhold-dates 2026-08-18,2026-10-13,2026-10-14,2026-09-11 (v),2026-09-24,2026-10-11 (iii)`.

   The last three dates are the extension.
2. It removes from `records/` every `geniza-partnership` file except the two RULINGS files, together with:
   - every `*mudaraba*`, `*qirad*` and `*isqa*` record;
   - `RULINGS-latin-hanafi-mixing-tests-2026-10-13.md`;
   - the five original-script records of 2026-10-14.
3. Step 2a is a workaround for a script defect (§2.3).
4. Step 2b covers the vault: it removes the MOC and three notes, dereferences their links, drops one paragraph of `tags.md`, and regenerates `graph/`.
5. Step 3 copies the 67 editions and `core-coded.csv` into `sources/`, stripping the inferred-date lines and column, and copies the README and the priors template. Step 3b fetches the page images. Neither the holdback list, `SUMMARY.json`, `clerk-reading/`, the extract script nor the build script enters the bundle.
6. Steps 4–6 are the residual check outside `sources/`, the vault-notes-without-slug check, and the discursive-English check.
7. Step 7 writes the manifest `records/MANIFEST-geniza-partnership-bundle-2026-12-03.sha256`, covering the README, the priors template, both RULINGS files, `core-coded.csv`, the 67 editions and the images.

### 2.2 Checks made on the slugs and dates

- **Every slug was checked against the vault's `source-session` field** (rung 3, counts only):
  - `isqa-qirad-commenda` 14 notes;
  - `allocation-anchors-blind-coding` 6;
  - `mudaraba-qirad-2026-10-14` 2;
  - **`latin-hanafi-mixing-tests-2026-10-13` 0**: it names no vault note, though it has a standing-table row;
  - `comanda-commenda-retrieval-report-2026-10-09` 7;
  - `islamic-east-partnership-check` 4;
  - `geniza-archives-survey` 12;
  - `ron-harris-tradeoffs` 24;
  - `referee-round-5` 16;
  - `part-2-wp1-editing` 4;
  - `source-editions-survey` 12.

  The zero-note slug is kept: it is harmless, and its standing row must go.
- **Brief §7's "vault notes without a `source-session` slug (8 on *qirāḍ*, 7 on *ʿisqa*)" no longer exist.** Every note in the vault that names either term now carries a slug. The surviving notes on these terms belong to slugs not withheld, and the residual check covers them.
- **No "allocation-anchors records" exist in `records/`** under that name. The session was vault-only.

### 2.3 The dry runs, and a defect found

**Method.** `git` is never run by this chat, and `make_blind_bundle.py` calls `git ls-files` and `git rev-parse`. So the dry runs went through a harness in the device's scratch space (`~/scratch/mbb_nogit.py`). The harness imports the script and replaces those two functions with reads of `.git/index` (versions 2/3, as `check_tables.py` does) and `.git/HEAD`. It then calls `main()` unchanged. The bundle was built into scratch space outside both repositories, with `DRYRUN=1` (placeholder README and priors) and `FETCH_IMAGES=0`. Three runs were made; each exited 0.

**The defect.** `drop_standing_rows` matches `` | `slug` | `` with one space. The standing table has been padded since 2026-09-08, so **four withheld slugs' rows survived**: `mudaraba-qirad-2026-10-14`, `latin-hanafi-mixing-tests-2026-10-13`, `geniza-archives-survey` and `source-editions-survey`. The `geniza-archives-survey` row describes the Geniza pass. Under the run-a-coding-batch rule, the defect is not repaired inside this batch. The build script removes the padded rows itself (step 2a; the third dry run removed 4), and the repair is proposed in `proposed-of/PATCH-make-blind-bundle-padded-standing-rows-2026-12-03.md`. **Earlier bundles built since 2026-09-08 may have shipped their withheld slugs' standing rows**; this is checkable per bundle.

**Results of the third dry run:**

- the base commits were `HistorEE_codebooks` `3685d717…` and `myfoamrepo` `f9168a45…`;
- 100 vault notes were removed by slug, plus 4 by hand, and the titles of the hand-removed four remain nowhere;
- next free IDs at that base: `OF-1017`, `LM-0822`, `OF-R0309`, `LM-R0113`. The coder uses placeholders, so these are for application;
- one untracked file, `.claude/settings.local.json`, was correctly not copied;
- the holdback appears only as RULINGS S2's hash. None of the four holdback PGPIDs appears anywhere in the bundle;
- the manifest covered 72 files without images.

### 2.4 The residual check, and MS's rulings on it

The first dry run left **638 lines in 130 files** naming a withheld author, the corpus or a withheld form. Read by hand, they fall into two kinds.

**(a) The Geniza question itself:**

- the vault's `MOC - Geniza archives` (the `isqa_alloc` dispute, letters against deeds);
- "Doctrine, deed and conduct are three layers…" (Ackerman-Lieberman's method);
- "Latin law lets the agent mix…" (Geniza *qirāḍ* practice; `qirad CI5`);
- "Chettiar banking…" (the census ruled the Geniza *ṣuḥba* out);
- logbook 2 `2026-09-11 (v)` (the Geniza pass, the dispute, *ṣuḥba*);
- logbook 5 `2026-09-24` (Ackerman-Lieberman's appendix) and `2026-10-11 (iii)` (Udovitch 1970 on the Geniza, read in full);
- the four standing rows of §2.3;
- `tags.md`'s ribbit/riba paragraph ("the *qirāḍ* shields the agent, the *ʿisqa* does not");
- the 2026-10-14 original-script records, which quote the withheld rows' cells.

**Ruled by MS, 2026-12-03: all removed.**

**(b) Scattered comparison-row values**: other rows' notes ("same value as isqa"), vocabulary definitions (`LR6`'s "qirad agent holding a call"), older logbook entries, other sessions' standing rows, the commenda-pilot records, and vault notes ("Skin in the game", "No security secures against the peril", "Forms are not independent observations…"). **Ruled by MS: disclosed, not removed.** These lines state values of the comparison rows, never of this one, and much of what they say is in the model's general knowledge. Removing them would gut the census's own reasoning. The README discloses them generically.

**After the removals: 422 lines in 115 files.** No surviving line states anything about Geniza practice. The Geniza mentions left are archival-survey prose, ONBOARDING (lines 172, 318, 370, disclosed in brief §8), the bibliographic rows of `references/works.csv`, and one 2026-10-13 ruling listing "the held Geniza and Jewish-law literature" as unread acquisitions.

**Also ruled by MS:**

- **Strip the PGP's inferred dates in the bundle copies** (9 files, and one column), because RULINGS §1 says they are not in the bundle. The bundle's sources therefore differ from `proposed-of/` in those lines, and the bundle manifest is of the stripped copies.
- **Fetch the page images**, so that A8 can be applied. Step 3b downloads every canvas of every IIIF manifest at 2000 px. 63 of 67 files list manifests: 58 on CUDL, 11 Princeton (figgy), 4 PGP-hosted, 1 Penn, 1 NLI, with some files listing several. **Untested against live servers**: the device's network refused CUDL. The IIIF v2/v3 parsing was tested on synthetic manifests only. Failures are logged to `sources/images/FETCH-LOG.tsv` and do not stop the build.

### 2.5 Discursive English in the editions

There is none in the edition or translation text proper. The seven candidates flagged are:

- placement labels: 9294 "Recto (middle of page)", "Recto (bottom of page)", "Margin continuation of bottom"; 3173 "Bottom margin, straight lines…"; 3445 "verso, right margin, straight lines, parallel to lines 8-10";
- one editor's placement note inside 3445's W67 edition, "[above and upside down]";
- one false positive ("as they see for the good", 1421).

Long bracketed passages in the translations are all restorations. The three `emendations` header lines name only the emender and a date. **Nothing needs removing.** One standing exposure remains: the PGP's `location` lines print Ackerman-Lieberman's dissertation document numbers (e.g. "Doc. 62"), and every source line prints his dissertation's title.

## 3. Step 4: the paperwork, and the read-back

**Written into `records/`:**

- `BUNDLE-README-geniza-partnership-2026-12-03.md`;
- `PRIORS-geniza-partnership-2026-12-03.md` (template; the coder fills a copy, MS commits and pushes it before any source is opened);
- `PROMPT-geniza-partnership-coding-2026-12-03.md`.

**What the prompt asks for:**

- the priors first, then a stop for MS's commit;
- `geniza_partnership` (33 characteristics) and `geniza_partnership_alloc` (the ten cells of S7), with both type rows;
- the INSTANCES and INSTANCE-CHARS files for all 67 documents, as RULINGS-amendments §2 fixes them;
- the six answers;
- effort `high`.

### 3.1 Read-back against `PREDICTIONS-…` and Part A of the reading note

**Verbatim overlap.** 5-word sequences shared with the predictions or Part A, as a token count:

| File               | Shared 5-grams                                                |
|--------------------|---------------------------------------------------------------|
| PROMPT             | 0                                                             |
| README             | 0                                                             |
| PRIORS template    | 0                                                             |
| RULINGS-amendments | 0                                                             |
| RULINGS            | 1 ("by ai claude-opus-5-5 as operator")                       |
| code-a-form        | 0                                                             |
| run-a-coding-batch | 5 (procedural: "before the coding chat opens a source", etc.) |

The coder is told not to load `run-a-coding-batch`.

**Pointing toward a predicted value.** Swept by the predicted value names (`fixed-term`, `common`, `bilateral`, `religious`, `private-contract`, …) and Part A's concepts (purse, loan, deposit, wage, middle, release, *ʿisqa*, *qirāḍ*, …).

- **Removed in the read-back:**
  - from the priors template, a list of document kinds that named releases (prediction 8; Part A §10). It now points at RULINGS §3's `document_kind`.
  - "the Cairo Geniza as a deposit". It meant the archive, but "deposit" is half of Part A §2's construction.
- **Kept on purpose.** The prompt's and template's "Jewish or Islamic law" and "Jewish law and … Islamic law" name the subject of the coder's recall and of the context check, as RULINGS C5 already does. Neither states a value.

**Leaks that cannot be removed, disclosed here:**

1. **RULINGS (committed, in the bundle by design) carries Part A's frame**, recorded and not used:
   - C3's "common purse, an act of acquisition, a handing over of funds" (Part A §2);
   - C4's "unlimited / limited / general / specified" set beside `LR1` and `AP3` (Part A §7; prediction 7);
   - C6's ascription language set beside `LP2`, `LP3`, `AP1`, `AP2` (Part A §6; prediction 6);
   - C7's releases (Part A §10);
   - C8's "Jewish law or gentile law" (prediction 4).

   The amendments (committed) repeat C3's "act of acquisition" and "handing over" in A5. The README tells the coder the rulings may have been written by operators who had read the scholarship, and the priors template asks the coder to say whether any ruling reads as carrying an expectation. **The scoring of predictions 4, 6 and 7 must say that the conventions named these topics.**
2. **`CHARACTER-CODING.md` l. 23** (`LR2` = coupled for the *muḍāraba* and *ʿisqa*; brief §8) **and l. 40** (`MG4` = religious for the *ʿisqa*). Line 40 bears on **prediction 5** (`MG4`), because the coder learns that `religious` on a Jewish row was called the prohibited move. It is repeated in two `data.csv` notes of other rows. The README and the priors template name both lines.
3. **The diffuse comparison-row values** of §2.4 (b).
4. **The editions and translations are mostly Ackerman-Lieberman's** (65 of 87 per brief §3). The README warns that translations diverge at cell-bearing points, without naming a document. **Prediction 11 (editor effect) is the instrument for this.**
5. **Background knowledge.** The coder runs on a model trained on the published literature, Ackerman-Lieberman 2011 and 2014 included. Its priors §1.2 is where that becomes visible. A coding that agrees with his thesis is weak evidence unless the priors show the coder expected otherwise.
6. **This operator's own amendments** were motivated by four holdback documents and eight bundle documents (§2 of the clerk-reading notes). They cite none.

**Read-back against the loaded skills.** `code-a-form` carries no Geniza, *ʿisqa*, *qirāḍ* or *muḍāraba* text. Its examples (comanda, chartered corporation, kō) concern other rows and state no value of this one. `run-a-coding-batch` is not loaded by the coder, and its only overlaps are procedural.

## 4. Order of commits, from here

1. MS commits this file, the README, the priors template, the prompt, and nothing in `proposed-of/`, then pushes.
2. MS runs `bash proposed-of/build-bundle-geniza-partnership-2026-12-03.sh`. He reads `~/GitHub/_blind-geniza-partnership-2026-12-03.manifest.md`, and the script's output (image fetch line, residual summary), before handing over. The residual should match §2.4: about 420 lines, none on Geniza practice.
3. MS commits `records/MANIFEST-geniza-partnership-bundle-2026-12-03.sha256`.
4. MS opens the coding chat with the prompt. The coder fills its priors and stops. MS commits and pushes the filled priors. Only then does the coder open a source.

## 5. Standing-table row for `logbook/4` (filed at application)

`geniza-partnership-operator-2-2026-12-03` · 2026-12-03, second operator (convention test, bundle, paperwork) · **spent, step 1 (before any withheld file):**

- the clerks' drafting, by reading 12 documents in full in every edition: 8 in the bundle and 4 in the holdback (hash ids in `records/NOTES-geniza-partnership-clerk-reading-2026-12-03.md`);
- `CHARACTER-CODING.md` ll. 23 and 40;
- Ackerman-Lieberman's translations of 8 of the 12 documents.

**Spent, steps 2–4:**

- the four withheld operator files, in full;
- the residual-check output over the dry-run bundle, about 640 then 420 lines of snippets naming the withheld forms, authors and corpus, including the vault notes and logbook sections removed by hand.

**Prejudices:** any blind coding or blind re-scoring of `geniza_partnership` or `geniza_partnership_alloc` by this chat; any blind coding by this chat of the four holdback documents in the later replication, or of `CF2`, `MG4` or the `RB` cells on any Jewish or Islamic row.

**Clean:** the other 59 bundle documents; the remaining 16 holdback documents; the vault notes not surfaced by the residual check; the project docs (never reached).

**Does not prejudice the coding chat,** which is another chat.

## 6. Open items for MS

1. **The project docs** (`claude/geniza-partnership-*`, `claude/historee-next-steps-*`) were not reachable. The project doc this batch owes is delivered as a file in chat, for you to place.
2. **The IIIF fetch is untested against live servers.** Paste the line `page images: N fetched, M failed` and any `MANIFEST FAILED` lines from the log.
3. **The `make_blind_bundle.py` patch** (`proposed-of/PATCH-make-blind-bundle-padded-standing-rows-2026-12-03.md`), and whether to check earlier bundles for standing rows they should not have shipped.
4. **The scoring of predictions 4–7 at application** must cite §3.1 items 1–2.
5. **Brief §7's "vault notes without a slug"** no longer exist; the count it gives is stale (§2.2).
