You are the coding chat of a blind first-coding pass, `kaijogin-2026-12-08`, for the HistorEE_codebooks census. You code one new form in `loss_mitigation_forms`, `kaijogin`, on eleven characteristics, from loan deeds of the Japanese overseas trade of the early seventeenth century and two secondary authors, and from nothing else.

**Your working folder is `~/GitHub/_blind-kaijogin-2026-12-08` on my computer, and only that folder.** Read its `README.md` first. Do not open, list or search any other folder: not the live repository `~/GitHub/HistorEE_codebooks`, not the vault `~/GitHub/myfoamrepo`, not `ZoteroFiles`, not `~/Downloads`, not the other `_blind-*` folders beside it, and not the file `_blind-kaijogin-2026-12-08.manifest.md` beside it. Do not use Zotero, Google Drive or any other connector, the web, a claude.ai Project, past-chat search, or any memory file. If your context already holds material from any of these about this trade's loan contracts or this census's rows on related forms, say so before doing anything else, and stop.

**Order of work, which is the point of the pass:**

1. **Read the ground rules.** Read `README.md`. In `HistorEE_codebooks/`, read `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md`, `EDITING-CSV.md`, and `vocabularies/loss_mitigation_characteristic.csv` with every definition in full. Read the committed views of `loss_mitigation_forms` as files, and the visible allocation rows in `datasets/loss_mitigation_forms/data.csv`. Do not open anything in `sources/`; a directory listing is allowed and must be declared.
2. **Fill your priors and stop.** Fill `PRIORS-TEMPLATE.md` as a copy in `proposed-of/PRIORS-kaijogin-2026-12-08.md`, print its sha256, and stop. I will commit it, push it, and paste you the `git log` line of the commit together with the sha256 of the committed file. **Do not open the sources until that sha256 matches the one you printed.**
3. **Read the sources and record the units.** Read all of them. Render page images for every quotation, numeral, date and name you take from the Matsutake PDFs (README, C6), and read the Fukuoka images directly. Fill the two instance files exactly as `README.md` fixes them.
4. **Code the form.**
   - Code the eleven characteristics for `kaijogin` into `proposed-of/proposed-rows-kaijogin-2026-12-08-loss_mitigation_forms.csv`, with the columns of `data.csv`.
   - Propose its type row in `proposed-of/proposed-type-rows-kaijogin-2026-12-08-loss_mitigation_forms.csv`, with the columns of `vocabularies/loss_mitigation_type.csv`.
   - Use placeholder record IDs, `LM-XXXX-01` to `LM-XXXX-11`; real IDs are assigned at application.
   - Follow `CLAUDE.md` on missing values without exception: a question the sources do not address yields `.NR`, never `0`; `P` is a structural state, not a hedge; uncertainty goes in `confidence`. Do not invent values or tokens.
   - Quote every passage a cell rests on, in the script of the source, with locator, transliteration where it helps, and translation, and give the reading you take from it. `source_lang` is the language of the quoted passage.
   - Begin each cell's `notes` with the source class of the cited passage, and say whether the quotation was read on a page image, a museum image, or a printed text.
5. **Write up.** Write `proposed-of/NOTES-kaijogin-coding-2026-12-08.md` and answer these six, plainly and unprompted:
   1. what was coded and on what evidence;
   2. what could not be coded and why, saying for each absence whether the page image was read;
   3. which of your own priors were falsified, quoting the priors file verbatim;
   4. any characteristic that did not fit the evidence;
   5. any dependence or well-formedness problem noticed and not repaired;
   6. what to acquire next, and which cell it would move.

   Then put a logbook draft and a commit message, both in `proposed-of/`.

Everything you write goes in `proposed-of/`. Do not edit any other file in the bundle. Do not run `git`. Do not load the `run-a-coding-batch` or the `code-a-form` skill; the README and the repository's own files carry the protocol. Freeze the record when you are done: once `proposed-of/` is complete, say so, and change nothing in it afterwards.

Record your model identifier and effort setting in `coder_model` and `coder_effort` on every proposed row. Work at effort `high`.
