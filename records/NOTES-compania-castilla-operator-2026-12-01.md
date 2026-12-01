# NOTES — compania-castilla-2026-12-01: operator brief for a blind first coding of the Castilian-law *compañía*, from Hevia Bolaños (1617, read in the Valladolid 1629 reprint)

Written 2026-12-01 by `ai` (`claude-opus-5-5`) as operator. This is the chat that OCR'd and read Martínez Gijón 1979 and transcribed Hevia's chapter. It must not code; the coding goes to a fresh chat inside the blind bundle. To be committed together with the predictions file, the prompt and the bundle README, and with the coder's filled priors once they exist, before the coding chat opens any source.

## 1. Scope

**Proposed by the operator; ruled by MS on 2026-12-01 (S1–S4, each as recommended).** Recorded here as put and as accepted.

| No. | Decision           | Ruling                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-----|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S0  | The form           | A new row in `organizational_forms` for the *compañía* **as Castilian law states it**: Partidas 5.10 and the *ius commune* doctrine received in Castile, as compiled by Juan de Hevia Bolaños in the *Labyrintho de comercio terrestre y naval* (Lima 1617), lib. I, cap. 3 «Compañeros». Working code `compania_castilla`. The tradition is "Castilian law (Partidas 5.10; *ius commune*)". The period is the work's date (1617), with its compiled layers (13th-century statute, 14th–16th-century doctrine) stated in the type row. Proposed by the operator; MS to confirm or rename on reading this brief. |
| S1  | Which *compañía*   | **The singular *compañía* of a business** (§§10 ff.), the merchant form. Rules of the universal company (§§5–9) enter `notes` where they differ, and are evidence for a cell only where Hevia applies them to the singular company too.                                                                                                                                                                                                                                                                                                                                                                         |
| S2  | Default and pact   | **The cell codes the default rule**, the rule that holds absent a pact. Admissible and void pacts are quoted in `notes`. This is the `mudaraba`/`qirad` base-case convention (records/RULINGS-mudaraba-qirad-2026-10-14.md, e.g. `CI1` "base case … variants, in effect `common`"). It is a reading convention, ruled before any row exists, and it is given to the coder.                                                                                                                                                                                                                                      |
| S3  | The Seville row    | **Withheld from the bundle** with `--withhold-types compania_factoria_sevilla`. The batch's main product is a norm–deed comparison, made at application with both rows frozen. The coder reads Hevia without the deeds' values in view.                                                                                                                                                                                                                                                                                                                                                                         |
| S4  | The instance level | **One instance per paragraph** (§1–§50 and the *Sumario*): `INSTANCES-compania-castilla-2026-12-01.csv` (every paragraph, whether it bears on the row or not) and `INSTANCE-CHARS-…csv` (`instance_id,char_id,state,quote,locator,notes`). Paragraphs are **not** instances in the sense of ruling 2 of 2026-10-07: they are parts of one statement of law, not independent cases. The form-level cell is the text's rule, not a modal count over paragraphs. Where paragraphs conflict, the coder says so and codes the rule the text gives for the singular company absent a pact.                            |

**Evidence class.** The whole source is `primary-normative` (CONTRIBUTING §3, ruled 2026-11-18): it is coded as law, never as practice. Partidas and the jurists Hevia cites in the margin reach the coder only through Hevia's text. A margin citation shows what Hevia relied on; it is not a second witness.

**Dating.** The text is the 1629 Valladolid reprint. The work is the Lima 1617 first edition, which is not held digitised (Zotero `B2PVIY3V` holds a 3-page stub of Madrid 1619). Hevia died in 1623, so the 1629 text is a reprint, not a revision by the author; that is assumed, not collated. The row cites 1617 for the date of the norm and 1629 for the text read.

## 2. What this operator session spent

**No budget was declared before reconnaissance; recorded as a breach of the budget-first rule**, on the precedent of `compania-sevilla-operator-2026-11-19`. The session began as OCR work on Martínez Gijón 1979 and moved into selection on MS's question "should we use this as the basis of a coding session?". Reconciled after the fact:

| Question                         | Rung reached                                                                                                                                                                                                                                                                                                                                                                                            | Why that rung                                                           |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Martínez Gijón 1979 (`Q2CCUAHW`) | **5**: OCR'd in full. Read: ch. 2 §10, ch. 4 §16, ch. 5 §9, ch. 6 §9, ch. 8 §§4, 7 and 13. A reading note was written (project doc `claude/martinez-gijon-1979-reading-note-2026-11-30.md`), plus six vault notes (`source-session: martinez-gijon-1979-ocr-and-reading-2026-11-30`)                                                                                                                    | MS asked what in the book was crucial for the project                   |
| Hevia 1629, lib. I, cap. 3       | **5: transcribed in full from the page images**, proofread a second time with MS                                                                                                                                                                                                                                                                                                                        | to make the source text for this batch                                  |
| Hevia 1629, other chapters       | 2: page offset, and the first page of cap. 4 seen on PDF 63–64                                                                                                                                                                                                                                                                                                                                          | locating cap. 3                                                         |
| The vocabulary                   | 5: names and value sets of all 33 codes (as in the Seville batch). Definitions not reread this session                                                                                                                                                                                                                                                                                                  | needed for the predictions                                              |
| Live values                      | 1: row and id counts of `organizational_forms` (981 rows, last `OF-0983`). 3: the `compania_factoria_sevilla` values known from this chat's project docs (`claude/compania-sevilla-applied-2026-11-19.md`: ruling 1 on doc. 2; R1 on doc. 8). 5: the `mudaraba`/`qirad` `CF1`, `CF2`, `TS2`, `CI1`, `MG2` rows of `records/RULINGS-mudaraba-qirad-2026-10-14.md`, read for the base-case precedent (S2) | S2, and the comparison                                                  |
| The vault and the repo           | 1 and 3: term counts and `source-session` slugs for *Hevia*, *Curia*, *Labyrint*, *Partidas*, *Gregorio López*, *Morquecho*, *Salgado*, *Tomás de Mercado*, `compania_factoria_sevilla`, *Castilian*; dated-section headings in the logbooks. No titles or bodies read, except this session's own notes                                                                                                 | the bundle's withholds (§7)                                             |
| Earlier paperwork                | 5: the Seville operator brief, bundle README, prompt, priors template, and the head of the predictions file                                                                                                                                                                                                                                                                                             | to follow the house form                                                |
| The Seville proposed rows        | 5, unintended: `make_blind_bundle.py`'s residual-mentions report on the dry run printed the first 120 characters of each line of `records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`, and so the coder's proposed value for each of the 33 cells                                                                                                                               | the report prints matched lines whole; no way to ask it for counts only |

**Spent, by topic.**
- **Spent:** the row's cell values (the whole text read and transcribed, and Martínez Gijón's account of the same doctrine read); the `compania_factoria_sevilla` values named above; the `mudaraba`/`qirad` cells named above.
- **Clean:** the matrix values of all other rows.
- **The vault:** clean apart from this session's own six notes and the Seville session's note, both withheld (§7).

**Prejudices:**
- any blind coding of this row by this chat;
- any blind re-scoring of it by this chat;
- any later blind coding of a Castilian or Seville row from Martínez Gijón 1979, chs. 2, 4, 5, 6, 8, by this chat.

It does not prejudice the coding chat. The standing-table row is in §10.

## 3. The source measured

Juan de Hevia Bolaños, *Segunda parte de la Curia filipica* (Valladolid: Juan Lasso de las Peñas, a costa de Antonio López Calderón, 1629). Universidad de Granada, Fondo Antiguo, DIGIBUG hdl 10481/76260 (Zotero `PUWHPTGJ`, attachment `PDH5KA48`). Lib. I, cap. 3 «Compañeros»: *Sumario* PDF 42–46, text printed pp. 29–46 = PDF 46–63. Printed page = PDF page − 17.

- **Images.** 125 ppi colour JPEG, 733 PDF pages, one page per image, title page missing from this copy. The text is legible on every page of the chapter. The damage is water staining, ink blots in §§3, 25, 26, 39 and 45 and in the margin at §3, show-through at the tops of pp. 40–41, and manuscript marks at pp. 29, 32, 35 and 37.
- **Text layer.** The PDF's own layer is junk («Cd:p. I. Me�ed erú�»). An OCR test on p. 33 (§§11–13; 3× upsampled; Tesseract 4.1.1 `tessdata_best` `spa_old`, `spa_old+lat` and `Latin`) gave finding-aid quality only: run-together words, long *s* read as *f*, *c*/*e* confusions, and the marginal glosses interleaved into the lines.
- **Therefore the source text is a transcription**, `records/TRANSCRIPTION-hevia-1629-cap3-2026-12-01.md` (sha256 `6a51b53b64bf82c65d8c91f459a9d93b0256644035b37ccac5ab028efdcb4aa1`, committed by MS before this brief). It was made by this operator from the images and proofread a second time with MS: five flagged points resolved, with the faded lines of §30 and §34 confirmed by MS at full size.
- **The transcription is an operator product, and that is a channel.** It is semi-diplomatic, and its bracketed notes are textual (damage, expansions, catchwords). Two of them gloss sense: «[*del* = *de él*, the account book]» at §2, and the note confirming gloss *m* on p. 45 as Partidas 5.10.16 «debts at partition». A transcriber who had read Martínez Gijón 1979 could still have resolved an ambiguity toward a reading. **So the bundle also carries the page images, and the coder checks against them every passage a cell rests on.**

## 4. Reading conventions

**Given to the coder:**
1. The whole text is `primary-normative`. It is coded as Castilian law, never as practice.
2. S1, S2 and S4, as ruled.
3. Quote Hevia in the transcription's spelling. Cite by paragraph and printed page, with the PDF page («Hevia 1629, I, 3, §1, p. 29 [PDF 46]»), and check each quoted passage against the page image.
4. The margin citations are Hevia's sources. Cite them in `notes` where useful; they add no witness.
5. The *Sumario* is Hevia's (or his printer's) table of the chapter. A *Sumario* line is not evidence for a cell where the paragraph says more or otherwise.
6. Paragraphs on the universal company (§§5–9) bear on the row only where the text applies them to the singular company.

**Withheld from the coder:** the operator's readings (the predictions file).

## 5. Non-independence, declared before the rows

- **Hevia is a compiler.** On the composition of the *Curia Philipica*, a 2024 study argues that practically nothing in it is original and that it transcribes or translates earlier jurists with their apparatus (*Cuadernos de Historia del Derecho*, «Notas sobre las fuentes y composición de la Curia Philipica»; not held, not read beyond the abstract). The row therefore records the Castilian *ius commune* as received and compiled c. 1617, not an independent voice. Partidas 5.10, Gregorio López's gloss (1555), Morquecho and the Genoese *decisiones* are inside Hevia's text, not beside it.
- **One witness with Martínez Gijón 1979** on anything he quotes from Hevia (2.ª parte, I, 3). Martínez Gijón 1979 is withheld from the bundle and is read at application only.
- **Connected by descent to the Latin rows.** Castilian *compañía* doctrine is *ius commune*, built on D. 17.2 and C. 4.37 with the commentators. Agreement between this row and `commenda`, `compagnia` or `societas_maris` is not independent evidence of anything: it is **parallelism**, not convergence.
- **Against the Seville deeds.** The deeds (1542–1550) predate the text (1617), and the notaries of Oficio XV did not draft from Hevia. The row and the deeds share the Castilian legal background (Partidas), so agreement between them is not independent either. The comparison is norm against practice within one jurisdiction, and conflicts are recorded, not resolved (CONTRIBUTING §3).

## 6. Cells that are not a blind test

- `FP1` (purpose orientation): §1 defines the *compañía* «por causa de ganancia, como la hazen los mercaderes». Near-certain.
- `MG4` (authorization source): a contract by consent (§2). Near-certain.
- `LR3` (profit-and-loss sharing): §15 states it. Near-certain.

## 7. The bundle

**Sources:**
- `sources/TRANSCRIPTION-hevia-1629-cap3-2026-12-01.md`, a copy of the committed records file. The file also ships at the same path inside the repo copy; the coder works from either.
- `sources/Hevia-1629-cap3-PDF42-64.pdf`: PDF pp. 42–64 of the Granada PDF (23 pages, the chapter and the first page of cap. 4), the original JPEG page images. The coder renders any page with `pdftoppm -f N -l N -r 250 -png`.

**Not in the bundle:**
- Martínez Gijón 1979, and both reading notes (the project doc and the vault notes);
- this brief and the predictions file;
- the Seville deeds, and the Seville row and its paperwork;
- Martínez Gijón 1970;
- the rest of Hevia 1629.

**Withheld:**
- **Types:** `compania_factoria_sevilla`. This removes its 33 cells, its type row, the codebooks, and its views (rebuilt).
- **Sessions:** `martinez-gijon-1979-ocr-and-reading-2026-11-30` (six notes; their titles are claims about exactly this doctrine), `compania-sevilla-operator-2026-11-19` (one note) and `compania-sevilla-coding-2026-11-19`. This removes their standing-table rows in logbook 4 and dereferences their titles in the MOCs.
- **Dates:** `2026-11-19`. Logbooks 1 (two sections), 2, 3, 4 and 5 each carry a Seville section of that date that states the row's values or rulings.
- **CHANGELOG:** removed (default).

**Removed by hand after the script, because `make_blind_bundle.py` copies `records/` whole:**
- every `records/*compania-sevilla*` file (13), and `records/RULINGS-tie-across-instances-2026-11-19.md`, all of which state or rule on the Seville row's values;
- this batch's own `records/*compania-castilla*` files, if they are committed before the build;
- three MOC headings that the dereferencer leaves standing over empty sections, because their wording names the withheld book.

**Residual mentions after a dry run in the device VM (2026-12-01).** The residual sweep covered *Hevia*, *Curia fil*, *Gregorio L*, *Morquecho*, `compania_factoria_sevilla` and *Martínez Gijón 1979*, outside `sources/`. Each mention found was read and judged harmless:
- the README and the priors template (intended);
- `logbook/1` 2026-11-20 names the Seville form as the first reviewed one, with no values;
- `logbook/4` names it in two standing-table rows (prejudice clauses), with no values;
- `logbook/5` 2026-11-18 lists «Mercado; Hevia Bolaños» among the ordinances and doctrine of the Carrera sweep, with no content.

*Partidas*, *Morquecho* and *Gregorio López* occur nowhere outside `sources/`.

**Command.** The build is scripted in `proposed-of/build-bundle-compania-castilla-2026-12-01.sh`, which is gitignored. It runs on MS's Mac from the repo root and does everything above, including the hand removals, the copies into `sources/`, `README.md` and `PRIORS-TEMPLATE.md`, the residual check, and the manifest:

```sh
cd ~/GitHub/HistorEE_codebooks
bash proposed-of/build-bundle-compania-castilla-2026-12-01.sh
```

The page-image excerpt was cut in the device VM with `qpdf` and is at `proposed-of/compania-castilla-sources/Hevia-1629-cap3-PDF42-64.pdf`: 23 pages, 5.1 MB, sha256 `67660a8e94e8d1098829a2bde6ad3ee444288ce927eb50a80f6fbde161bc36ef`.

The bundle's own `MANIFEST-compania-castilla-2026-12-01.sha256` is written into `records/` when the bundle is built.

## 8. Read-back

- **The prompt against the predictions file:** done 2026-12-01; see the end of the predictions file.
- **The loaded skills against the predictions file:** `code-a-form` was read back.
  - It carries, as a worked example of form-level derivation, the string «2 of 3: docs 3, 9 = 0; doc 8 = P». This is the Seville row's loss pattern, unnamed. It is a **disclosed, unremovable leak** of the comparison row's values: it tells the coder the shape of a variation, not this row's values.
  - Its Harris 2000 example (`AP3`/`LR1` `.NR` where the source denies a determinate state) is general doctrine and bears on this row's liability cells. It is not a leak.
- **CONTRIBUTING §3** names Martínez Gijón 1970 and quotes a Seville deed's opening formula (disclosed in the Seville batch). That leak is unremovable, and it says nothing about Castilian doctrine.

## 9. For MS, before the coding chat opens

1. Confirm or rename the working code `compania_castilla` (S0).
2. Build the bundle by running the script (§7). The device could not be granted `~/GitHub`, so the bundle is built on the Mac. Then send me the four `MANIFEST` lines it prints, or leave `records/MANIFEST-compania-castilla-2026-12-01.sha256` for me to read.
3. Commit this brief, the predictions file, the prompt and the bundle README now. Commit the coder's filled priors when the coding chat prints its sha256, before it opens `sources/`.
4. Open the coding chat with `records/PROMPT-compania-castilla-coding-2026-12-01.md`.

## 10. Standing-table row, for `logbook/4` (to be filed when the batch is applied)

`compania-castilla-operator-2026-12-01` · 2026-11-30–12-01 · spent: Hevia 1629, lib. I, cap. 3, transcribed in full; Martínez Gijón 1979, chs. 2 §10, 4 §16, 5 §9, 6 §9, 8, read, with a reading note and six vault notes; the `compania_factoria_sevilla` values in this chat's project docs; the `mudaraba`/`qirad` `CF1`, `CF2`, `TS2`, `CI1`, `MG2` rulings rows · prejudices: blind coding or re-scoring of the Castilian-law row by this chat; blind coding by this chat of any Castilian or Seville row from Martínez Gijón 1979 · clean: the vault apart from the withheld sessions; matrix values of all other rows.
