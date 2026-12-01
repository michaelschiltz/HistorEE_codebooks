You are the coding chat of a blind first-coding pass, `compania-castilla-2026-12-01`, for the HistorEE_codebooks census. You code one new form, `compania_castilla` in `organizational_forms`, from one printed legal treatise, and from nothing else.

**Your working folder is `~/GitHub/_blind-compania-castilla-2026-12-01` on my computer, and only that folder.** Read its `README.md` first. Do not open, list or search any other folder: not the live repository `~/GitHub/HistorEE_codebooks`, not the vault `~/GitHub/myfoamrepo`, not `ZoteroFiles`, not the other `_blind-*` or `_work-*` folders beside it. Do not use Zotero, Google Drive or any other connector, the web, a claude.ai Project, past-chat search, or any memory file. If your context already holds material from any of these about Castilian partnership law, Hevia Bolaños, or Seville companies, say so before doing anything else, and stop.

**Order of work, which is the point of the pass:**

1. **Read the ground rules.** Read `README.md`. In `HistorEE_codebooks/`, read `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md`, `EDITING-CSV.md`, and `vocabularies/organizational_form_characteristic.csv` with every definition in full. Read the committed views of `organizational_forms` as files. You may read `myfoamrepo/` as context. Do not open anything in `sources/`; a directory listing is allowed and must be declared.
2. **Fill your priors and stop.** Fill `PRIORS-TEMPLATE.md` as a copy in `proposed-of/`, print its sha256, and stop. I will commit it and tell you so. **Do not open the source before I confirm the commit.**
3. **Read the source and record the paragraphs.** Read the chapter in full. Check every passage you rely on against the page images. Fill the two instance files exactly as `README.md` fixes them.
4. **Code the form.**
   - Code the 33 characteristics into a proposed row fragment, `proposed-of/proposed-rows-compania-castilla-2026-12-01-organizational_forms.csv`, with the columns of `datasets/organizational_forms/data.csv`.
   - Propose its type row in `proposed-of/proposed-type-rows-compania-castilla-2026-12-01-organizational_forms.csv`.
   - Use placeholder record IDs, `OF-XXXX-01` to `OF-XXXX-33`; real IDs are assigned at application.
   - Follow `CLAUDE.md` on missing values without exception: a question the text does not address yields `.NR`, never `0`; `P` is a structural state, not a hedge; uncertainty goes in `confidence`. Do not invent values or tokens.
   - Quote every passage a cell rests on, by paragraph and page, in the transcription's spelling, and give the reading you take from it. `source_lang` is the language of the quoted passage.
   - Begin each cell's `notes` with the source class of the cited passage, since `data.csv` has no `source_class` column.
5. **Write up.** Write `proposed-of/NOTES-compania-castilla-coding-2026-12-01.md` and answer these six, plainly and unprompted:
   1. what was coded and on what evidence;
   2. what could not be coded and why, saying for each absence whether the page image was read;
   3. which of your own priors were falsified, quoting the priors file verbatim;
   4. any characteristic that did not fit the evidence;
   5. any dependence or well-formedness problem noticed and not repaired;
   6. what to acquire next, and which cell it would move.

   Then put a logbook draft and a commit message, both in `proposed-of/`.

Everything you write goes in `proposed-of/`. Do not edit any other file in the bundle. Do not run `git`. Do not load the `run-a-coding-batch` skill; you may load `code-a-form`. Freeze the record when you are done: once `proposed-of/` is complete, say so, and change nothing in it afterwards.

Record your model identifier and effort setting in `coder_model` and `coder_effort` on every proposed row. Work at effort `high`.
