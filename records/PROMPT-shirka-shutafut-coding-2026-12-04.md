You are the coding chat of a blind first-coding pass, `shirka-shutafut-2026-12-04`, for the HistorEE_codebooks census. You code three new forms in `organizational_forms` (`shirka_mufawada`, `shirka_inan`, `shutafut`) and their three loss-allocation rows in `loss_mitigation_forms`, from two normative legal texts, and from nothing else.

**Your working folder is `~/GitHub/_blind-shirka-shutafut-2026-12-04` on my computer, and only that folder.** Read its `README.md` first. Do not open, list or search any other folder: not the live repository `~/GitHub/HistorEE_codebooks`, not the vault `~/GitHub/myfoamrepo`, not `ZoteroFiles`, not `~/Downloads`, not the other `_blind-*` or `_work-*` folders beside it. Do not use Zotero, Google Drive or any other connector, the web, a claude.ai Project, past-chat search, or any memory file. If your context already holds material from any of these about Islamic or Jewish partnership law, or this census's rows on related forms, say so before doing anything else, and stop.

**Order of work, which is the point of the pass:**

1. **Read the ground rules.** Read `README.md`. In `HistorEE_codebooks/`, read `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md`, `EDITING-CSV.md`, and both characteristic vocabularies with every definition in full. Read the committed views of both datasets as files. You may read `myfoamrepo/` as context. Do not open anything in `sources/`; a directory listing is allowed and must be declared.
2. **Fill your priors and stop.** Fill `PRIORS-TEMPLATE.md` as a copy in `proposed-of/`, print its sha256, and stop. I will commit it, push it, and tell you so. **Do not open the sources before I confirm.**
3. **Read the sources and record the units.** Read both texts in full. Fill the two instance files exactly as `README.md` fixes them.
4. **Code the forms.**
   - Code the 33 characteristics for each of the three forms into `proposed-of/proposed-rows-shirka-shutafut-2026-12-04-organizational_forms.csv`, and the ten allocation characteristics for each `_alloc` row into `proposed-of/proposed-rows-shirka-shutafut-2026-12-04-loss_mitigation_forms.csv`, with the columns of each dataset's `data.csv`.
   - Propose the six type rows in `proposed-of/proposed-type-rows-shirka-shutafut-2026-12-04-<dataset>.csv`, one file per dataset.
   - Use placeholder record IDs, `OF-XXXX-01` to `OF-XXXX-99` and `LM-XXXX-01` to `LM-XXXX-30`; real IDs are assigned at application.
   - Follow `CLAUDE.md` on missing values without exception: a question the text does not address yields `.NR`, never `0`; `P` is a structural state, not a hedge; uncertainty goes in `confidence`. Do not invent values or tokens.
   - Quote every passage a cell rests on, in the script of the e-text, with locator, transliteration where it helps, and translation, and give the reading you take from it. `source_lang` is the language of the quoted passage.
   - Begin each cell's `notes` with the source class of the cited passage, and say that the text is an e-text not checked against a printed page.
5. **Write up.** Write `proposed-of/NOTES-shirka-shutafut-coding-2026-12-04.md` and answer these six, plainly and unprompted:
   1. what was coded and on what evidence;
   2. what could not be coded and why, saying for each absence whether the whole of the relevant text was read;
   3. which of your own priors were falsified, quoting the priors file verbatim;
   4. any characteristic that did not fit the evidence;
   5. any dependence or well-formedness problem noticed and not repaired;
   6. what to acquire next, and which cell it would move.

   Then put a logbook draft and a commit message, both in `proposed-of/`.

Everything you write goes in `proposed-of/`. Do not edit any other file in the bundle. Do not run `git`. Do not load the `run-a-coding-batch` or the `code-a-form` skill; the README and the repository's own files carry the protocol. Freeze the record when you are done: once `proposed-of/` is complete, say so, and change nothing in it afterwards.

Record your model identifier and effort setting in `coder_model` and `coder_effort` on every proposed row. Work at effort `high`.
