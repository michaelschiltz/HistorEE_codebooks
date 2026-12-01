# Blind bundle: compania-castilla-2026-12-01

A first coding of a new form for the `organizational_forms` census of HistorEE_codebooks, from one printed legal treatise. No row of this form exists yet. One other form has been removed from the bundle by type; this README does not name it.

## What is in the bundle

- `HistorEE_codebooks/`: a working copy of the repository, as of 2026-12-01.
  - Read `CLAUDE.md`, `CONTRIBUTING.md` (§3 and §4 above all), `CHARACTER-CODING.md`, `EDITING-CSV.md`, and `vocabularies/organizational_form_characteristic.csv` with its full definitions.
  - `CHANGELOG.md` has been removed, and some dated logbook sections and records have been withheld.
  - Do not run anything that writes into this folder. `build_views.py` writes by default, so use `--check`, or read the committed views as files.
- `myfoamrepo/`: a copy of the maintainer's vault. It is context, not evidence for the cells.
- `sources/TRANSCRIPTION-hevia-1629-cap3-2026-12-01.md`: the source text for this pass. Its conventions are stated at its head.
  - It is a semi-diplomatic transcription, made for the project from the page images and proofread a second time against them, of Juan de Hevia Bolaños, *Segunda parte de la Curia filipica* (Valladolid 1629), lib. I, cap. 3 «Compañeros»: the *Sumario* and §§1–50, printed pp. 25–46.
  - The work is the *Labyrintho de comercio terrestre y naval*, first printed at Lima in 1617. The 1629 text is a reprint after the author's death (1623).
- `sources/Hevia-1629-cap3-PDF42-64.pdf`: the page images of the same pages, PDF pp. 42–64 of the Universidad de Granada copy (DIGIBUG hdl 10481/76260).
  - PDF page *n* of this excerpt is PDF page *n*+41 of the full copy, and printed page = full-copy PDF page − 17.
  - The images are 125 ppi colour scans with no usable text layer. Render a page with `pdftoppm -f N -l N -r 250 -png`.
- `PRIORS-TEMPLATE.md`: to be filled before you open `sources/`.
- `proposed-of/`: where everything you write goes.

## The form to be coded

Working type code `compania_castilla`, in `organizational_forms`. The maintainer has scoped it as follows, before any coding:

- **The *compañía* as Castilian law states it**: the statute (the Partidas) and the learned doctrine received in Castile, as Hevia compiles them. The row is a **legal** form. The source is `primary-normative` throughout (CONTRIBUTING §3), and nothing in it is coded as practice.
- **The singular *compañía*** of a particular business or thing, which is the merchant form. The universal company of all goods (§§5–9) is out of scope as a form. Its rules enter `notes` where they differ, and they are evidence for a cell only where the text applies them to the singular company too.
- **Default and pact.** Where the text states a rule and the pacts that may vary it, **the cell codes the rule that holds absent a pact.** Admissible and void pacts are quoted in `notes`. This is the census's base-case convention for juristic sources (the `mudaraba` and `qirad` rows, 2026-10-14).
- **Time and place** are what the text shows; do not extend them from general knowledge.

## The source

- Quote Hevia in the transcription's spelling. Cite by paragraph, printed page and PDF page of the full copy, e.g. «Hevia 1629, I, 3, §1, p. 29 [PDF 46]».
- **Check every passage a cell rests on against the page image.** The transcription was made by a reader who had studied this doctrine, so treat it as a careful copy, not as an authority. Where you read the image otherwise, the image governs: say so in `notes` and in your coding notes.
- **The marginal citations** (Partidas, Gregorio López, Baldo, the Genoese *decisiones* and others) are Hevia's sources. They are not further witnesses. Cite them where useful.
- **The *Sumario*** is a table of the chapter. Where a paragraph says more than its *Sumario* line, or says it otherwise, the paragraph governs.

## What you do with the text

1. Read the whole chapter, the *Sumario* and §§1–50.
2. **Record every paragraph** in `proposed-of/INSTANCES-compania-castilla-2026-12-01.csv`, one row per paragraph (and one for the *Sumario*), with this header:

   `instance_id,para_no,page_printed,pdf_page,topic,company_kind,bears_on_row,reason,image_checked,notes`

   - `instance_id` is `HB3-§n` (`HB3-sum` for the *Sumario*).
   - `company_kind` is `singular`, `universal`, `both` or `general`.
   - `bears_on_row` is `yes` or `no`.
   - `image_checked` is `yes` or `no`.

3. **Record every paragraph-level reading** in `proposed-of/INSTANCE-CHARS-compania-castilla-2026-12-01.csv`, with the header `instance_id,char_id,state,quote,locator,notes`: one row for each paragraph that bears on a characteristic, with the state that paragraph supports, the quotation, and the locator where the characteristic has one.
   - **Paragraphs are parts of one statement of law, not independent instances.** The form-level cell is the rule the text gives for the singular company absent a pact, not a count over paragraphs.
   - Where paragraphs pull different ways, say so in the cell's `notes` and in your coding notes.
4. **Code all 33 characteristics** of `organizational_form_characteristic.csv` for the new form, as a proposed row fragment, and propose the type row for `vocabularies/organizational_form_type.csv`.
