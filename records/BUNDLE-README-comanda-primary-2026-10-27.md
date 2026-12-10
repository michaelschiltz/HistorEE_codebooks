# Bundle: `comanda-primary-2026-10-27` (Barcelona acts, 43 cells)

**This is a prepared copy for one coding chat.** It is not the live repository. Do not look for the live repository, the vault, Zotero, the web, the claude.ai Project or any memory file. The kickoff prompt governs the procedure; this file says what is here and why.

## Sources (`sources/`): one edition, the acts only

| file                                            | what it is                                                                                                                                                                                                                                                                                                                                                   |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `madurell-garcia-sanz-1973_docs-1-255_acts.txt` | J. M. Madurell Marimón & A. García Sanz, *Comandas comerciales barcelonesas de la Baja Edad Media* (Barcelona: Colegio Notarial, 1973): **all 255 documents, the text of the acts only**, extracted by the operator from the OCR text layer of a 400-dpi scan. Each document is headed `=== doc N \| p. P ===`, P being the printed page on which it begins. |

**Removed from the source:** the editors' heading dates, their Spanish summaries above each document, their archival and description lines (archive, notary, register, folio) with any remarks attached to them, their introduction, glossary and indexes. These are the editors' writing, and this pass reads none of it. Nothing else is supplied: no page images, no PDF.

**What remains:** the documents' text as the edition prints it, Latin for most and Catalan for a few, with the editors' bracketed restorations and their `(sic)`. Where one entry prints more than one act, the further acts are marked `--- next act in the same entry ---`.

**The text is OCR, and it shows:**

- misread letters (`c` for `e`, `n` for `h`, `l` for `t`, `u` for `n`);
- stray characters from the gutter of the scan, and words split or run together in justified lines;
- misread numerals, roman numerals included, which matters for dating clauses and amounts;
- rarely, a lost line, or a fragment of the editors' apparatus the script did not remove. Ignore such fragments; they are not evidence.

Date an act from its own dating clause. Quote every passage that carries a cell with its doc number and page. Every such quotation will be checked against the page image at adjudication.

**The edition is one corpus, and a selection.** It prints the documents its editors chose, from the archives that kept them. Frequencies over it describe the printed set, not Barcelona practice. Say so wherever you report one.

## The two rows, and the boundary between them

`scope/types-in-scope.csv` gives the name, tradition and period of the rows in scope (`comanda`, `comanda_alloc`) and of `comanda_ad_societatem` and its `_alloc` row, which are not in scope. **The census separates `comanda` from `comanda_ad_societatem` on the contract's rule for loss of the investor's capital.** Assign each act from its own loss terms. Assign an act whose loss terms are not stated to neither row, and say so; do not infer its loss rule from its other terms. Acts you assign to `comanda_ad_societatem` are recorded in the census and in the instances table, but its cells are not coded in this pass.

Because of that boundary, five cells in `cells-in-scope.csv` are marked as not a blind test: `comanda CF2` and `comanda_alloc RB1`, `RB2` and `RB4` (the loss rule), and `comanda_alloc MC1` (the type name states it). Code them all the same, from the acts.

## Sampling, fixed before you read

1. **Census.** Read every document far enough to record its act type, language, the number of acts in the entry, and the row you assign it to, in `act-census-<date>.csv` (header in `act-census-header.csv`).
2. **Sample.** Code in full, in the instances table, (a) every document whose number is divisible by 3, and (b) every document you did not class as a contract placing capital or goods in the hands of a trading party. Mark each row's `sample_basis` as `mod3` or `non-contract`.
3. **Directed search.** For a cell the sample leaves at `.NR`, you may search the remaining documents. Record every such search in the coding notes with its terms and what it found, and mark the instances it adds `directed`. A value resting only on directed instances says so in its note.

## Also here

- `cells-in-scope.csv`: the 43 cells, with `record_id`, the `recoding_id_blind` pre-assigned, and whether each is a blind test.
- `vocab/`: the organizational characteristic vocabulary (all 33 rows, since all 33 are in scope) and the loss vocabulary cut to the ten characteristics in scope, its `exemplar` column dropped as in every bundle.
- `schema/`: both `datapackage.json` files.
- `doctrine/`: `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md` (redacted), `EDITING-CSV.md`.
- `templates/`: the `recodings.csv` header of each census.
- `act-census-header.csv`, `instances-header.csv` and `instance-chars-header.csv`: the tables you fill.
- `PRIORS-TEMPLATE.md`: the priors you fill before reading.
- `proposed-of/`: where everything you write goes.

## What is deliberately NOT in this bundle

- No `data.csv` or `recodings.csv` of either census, no logbooks, CHANGELOG, codebooks, views, `records/`, vault or earlier bundles.
- No type row's `key_source`, `cooccurs_with` or boundary columns: for the rows in scope they state the reasoning under test.

## Redactions

- **Where they are:** one worked case in `doctrine/CHARACTER-CODING.md` (test 1); the `source_lang` description in both `schema/` files; the definitions of `AP1`, `CI1`, `CI5`, `MG2` and `CF2` in the organizational vocabulary and of `VF1` and `RB3` in the loss vocabulary; the parenthetical in the `period` of both `comanda` rows in `scope/`.
- **How to read the markers:** each is `[withheld 2026-10-27: names a form under re-coding]` or `[withheld 2026-10-27: names forms related to the rows under re-coding]`. A marker says only that something was removed. Do not guess what.

## Known leaks that could not be removed (list them in your priors' exposure section)

1. **The type names.** `comanda` is "Comanda (Catalan unilateral comanda; comanda ad usum maris)" and `comanda_ad_societatem` is "Comanda ad societatem (loss-sharing comanda; comanda sive societas)". Together they state the boundary between the rows, which is why the loss-rule cells are not blind tests; "ad usum maris" also names a use. `comanda_alloc` is "Comanda (loss-allocation aspect)", which states `MC1`.
2. **The traditions and periods.** `comanda` is placed in Barcelona, Vic, Mallorca and Valencia, 1230s–15c; `comanda_ad_societatem` in Vic, Barcelona and Manresa, 13c–14c. These bear on any expectation about where and when each form occurs.
3. **Related forms' values in the definitions.** Eleven of the characteristic definitions name values that the census gives to the Italian *commenda*, the *societas maris*, the *qirāḍ*, the *ʿisqa*, the *muḍāraba* or the *ortoq*: `AP3`, `AP1`, `LR4`, `VF1`, `LR1`, `LR3`, `AP4`, `LR6`, `CI1`, `MG2`, `CF2`. General knowledge relates these forms to the comanda. They are doctrine, and they stay.
4. **`VF1`.** Its value `claimant-oath` was added on 2026-10-11 by a ruling whose name is withheld, and the definition cites oath rules from other traditions as instances.
5. **`LR4`.** A worked example quotes Marseille acts on *lucrum omnium comandarum*; the Latin word is the same as the form's.
6. **The doctrine's reasoning about a class.** `doctrine/CHARACTER-CODING.md`, test 4, explains why `AP3`, `LR1`, `CF2` and `LR6` were grouped as `agent-loss-exposure` "for bilateral capital-labour contracts". It names no form; the comanda belongs to that class.
7. **General knowledge.** You know the historiography of the comanda and the commenda from training. No bundle removes that. The priors template asks you to write it down, so that it can be kept apart from what the acts say.

## What you hand back (into `proposed-of/`)

- `PRIORS-comanda-primary-filled-<date>.md` (written first; see the template).
- `act-census-<date>.csv`, `instances-<date>.csv`, `instance-chars-<date>.csv`.
- `recodings-comanda-primary-2026-10-27-organizational_forms.csv` and `…-loss_mitigation_forms.csv`: one row per cell in `cells-in-scope.csv`, with the pre-assigned `recoding_id`, `pass` = `comanda-primary-2026-10-27`, `condition` = `blind`, `coder` = `ai`, your model and effort, `adjudication` = `pending`, `source_class` the class of the cited passage. Leave `value_at_recoding`, `agreement` and `adjudicated_by` empty: you do not know the live values, and the applying session fills them.
- `NOTES-comanda-primary-coding-<date>.md`, with the six answers the kickoff asks for.
- `LOGBOOK-DRAFT-comanda-primary-<date>.md` and `COMMIT-MSG-comanda-primary-<date>.txt`.
