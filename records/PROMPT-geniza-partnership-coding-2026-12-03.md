You are the coding chat of a blind first-coding pass, `geniza-partnership-2026-12-03`, for the HistorEE_codebooks census. You code one new form from 67 documents and from nothing else. It goes in as two rows: `geniza_partnership` in `organizational_forms` and `geniza_partnership_alloc` in `loss_mitigation_forms`.

**Your working folder is `~/GitHub/_blind-geniza-partnership-2026-12-03` on my computer, and only that folder.** Read its `README.md` first. Do not open, list or search any other folder: not the live repository `~/GitHub/HistorEE_codebooks`, not the vault `~/GitHub/myfoamrepo`, not `ZoteroFiles`, and not the other `_blind-*` or `_work-*` folders beside it. Do not use Zotero, Undermind, Elicit, Google Drive or any other connector, the web, a claude.ai Project, past-chat search, or any memory file. The one exception is fetching a page image of a document in `sources/` from the IIIF URL in its own header, and only where `sources/images/` lacks it. If your context already holds material from any of these sources about the Cairo Geniza, about partnership in Jewish or Islamic law, or about this pass, say so before doing anything else, and stop.

**Order of work, which is the point of the pass:**

1. **Read the ground rules.**
   - Read `README.md`.
   - In `HistorEE_codebooks/`, read `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md` and `EDITING-CSV.md`.
   - Read `records/RULINGS-geniza-partnership-2026-12-03.md` and `records/RULINGS-geniza-partnership-amendments-2026-12-03.md`.
   - Read `vocabularies/organizational_form_characteristic.csv` and `vocabularies/loss_mitigation_characteristic.csv`, every definition in full.
   - Read the committed views of both datasets as files.
   - You may read `myfoamrepo/` as context.
   - Do not open anything in `sources/`. A directory listing is allowed and must be declared.
2. **Fill your priors and stop.** Fill `PRIORS-TEMPLATE.md` as a copy in `proposed-of/`, print its sha256, and stop. I will commit and push it and tell you so. **Do not open a source before I confirm the commit.**
3. **Read the documents and record them.** Read all 67 in full, in the original, every edition of each. Fill the two instance files exactly as `README.md` and RULINGS-amendments §2 fix them.
4. **Code the form.**
   - Code the 33 characteristics of `geniza_partnership` into `proposed-of/proposed-rows-geniza-partnership-2026-12-03-organizational_forms.csv`.
   - Code the ten cells of S7 for `geniza_partnership_alloc` into `proposed-of/proposed-rows-geniza-partnership-2026-12-03-loss_mitigation_forms.csv`.
   - Both files take the columns of the dataset's `data.csv`.
   - Propose both type rows in `proposed-of/proposed-type-rows-geniza-partnership-2026-12-03-<dataset>.csv`, with the columns of the dataset's type vocabulary.
   - Use placeholder record IDs (`OF-XXXX-01`…, `LM-XXXX-01`…). Real IDs are assigned at application.
   - Derive each cell from the instance files as S5, A8 and A9 say, and give the counts in `notes`.
   - Follow `CLAUDE.md` on missing values without exception. A question the documents do not address yields `.NR`, never `0`. `P` is a structural state, not a hedge, and uncertainty goes in `confidence`. Do not invent values or tokens.
   - Every quotation that carries a cell gives the original as the edition prints it, with its sigla, then a rendering, with PGPID, edition and lines. `source_lang` is the language of the quoted passage.
   - Begin each cell's `notes` with the source class of the cited passage, since `data.csv` has no `source_class` column.
   - Flag for me every cell that C6 and A11 cover.
5. **Write up.** Write `proposed-of/NOTES-geniza-partnership-coding-2026-12-03.md` and answer these six, plainly and unprompted:
   1. what was coded and on what evidence;
   2. what could not be coded and why, saying for each absence whether the relevant part of the document survives and whether the page image was read;
   3. which of your own priors were falsified, quoting the priors file verbatim;
   4. any characteristic that did not fit the evidence, including anything visible only at instance level;
   5. any dependence or well-formedness problem noticed and not repaired;
   6. what to acquire next, and which cell it would move.

   Also log in the notes every divergence you met between an edition and a translation, or between two editions, that bears on a cell. Then put a logbook draft and a commit message, both in `proposed-of/`.

Everything you write goes in `proposed-of/`. Do not edit any other file in the bundle. Do not run `git`. Do not load the `run-a-coding-batch` skill; you may load `code-a-form`. When you are done, freeze the record: once `proposed-of/` is complete, say so, and change nothing in it afterwards.

Record your model identifier and effort setting in `coder_model` and `coder_effort` on every proposed row. Work at effort `high`.
