# Blind bundle: shirka-shutafut-2026-12-04

A first coding of three new forms for the `organizational_forms` census of HistorEE_codebooks, and of their three loss-allocation rows in `loss_mitigation_forms`, from two normative legal texts. No row of these forms exists yet. Several other forms have been removed from the bundle by type; this README does not name them.

## What is in the bundle

- `HistorEE_codebooks/`: a working copy of the repository, as of 2026-12-04.
  - Read `CLAUDE.md`, `CONTRIBUTING.md` (§3 and §4 above all), `CHARACTER-CODING.md`, `EDITING-CSV.md`, and both characteristic vocabularies (`vocabularies/organizational_form_characteristic.csv`, `vocabularies/loss_mitigation_characteristic.csv`) with their full definitions.
  - `CHANGELOG.md`, every `codebook.md`, `records/` (except its README) and `scripts/check_counts.py` (which audits `records/`) have been removed, and some dated logbook sections withheld.
  - Some sentences have been redacted by hand where they stated a removed form's value. Each is marked `[redacted: names a withheld row]`. The redactions are listed by file and characteristic at the end of this README. A redaction never removes a rule, only an instance of it.
  - Removed type codes have been dropped from visible rows' `cooccurs_with` lists, so `check_vocabularies.py` passes. Do not infer anything from a list's length.
  - Do not run anything that writes into this folder. `build_views.py` writes by default, so use `--check`, or read the committed views as files.
- `myfoamrepo/`: a copy of the maintainer's vault, with some sessions' notes withheld. It is context, not evidence for the cells. An absence in it is a hole the scrubber made, never evidence.
- `sources/`: the two texts of this pass (below). Do not open anything in it before your priors are committed.
- `PRIORS-TEMPLATE.md`: to be filled before you open `sources/`.
- `proposed-of/`: where everything you write goes.

## The forms to be coded

The maintainer has scoped them as follows, before any coding.

| Type code                                                      | Census          | Source                                                        | Scope                                                       |
|----------------------------------------------------------------|-----------------|---------------------------------------------------------------|-------------------------------------------------------------|
| `shirka_mufawada`                                              | organizational  | al-Sarakhsī, *al-Mabsūṭ* 11, *Kitāb al-sharika*               | The *mufāwaḍa* partnership as al-Sarakhsī states Ḥanafī law |
| `shirka_inan`                                                  | organizational  | the same                                                      | The *ʿinān* partnership, the same                           |
| `shutafut`                                                     | organizational  | Maimonides, *Hilkhot sheluḥin ve-shutafin*, chs. 4–5 and 9–10 | Partnership as Maimonides states it                         |
| `shirka_mufawada_alloc`, `shirka_inan_alloc`, `shutafut_alloc` | loss_mitigation | as their forms                                                | The loss-allocation rows of the same forms                  |

- **The rows are legal forms.** Both sources are `primary-normative` throughout (CONTRIBUTING §3), and nothing in them is coded as practice.
- **Partnerships in labour or crafts and partnerships on credit** (al-Sarakhsī's other kinds of *sharika*) are out of scope as forms. Their rules enter `notes` where they differ, and are evidence for a cell only where the text applies them to *mufāwaḍa* or *ʿinān*.
- **The `_alloc` rows code ten characteristics**, the ones every allocation row in `loss_mitigation_forms` codes: `MC1 MB3 RB1 RB2 RB3 RB4 PR1 PY0 VF1 VF2`. The visible allocation rows show the practice.
- **Time and place** are what the texts show; do not extend them from general knowledge.

## The sources

**`sources/MABSUT-11-sharika-shamela-5423.txt`.** Al-Sarakhsī (d. 483/1090), *al-Mabsūṭ*, vol. 11, *Kitāb al-sharika*, printed pp. 150–219 (Cairo, Maṭbaʿat al-Saʿāda, as reproduced by Dār al-Maʿrifa, Beirut). The text is the Shāmila e-text (al-Maktaba al-Shāmila, book 5423), which follows the printed pagination; each page is headed `[11:nnn]`.

- **It has not been checked against page images**, and no images are in the bundle. Quote it as it stands and say in each cell's `notes` "e-text, not checked against a printed page".
- The chapter opens with a general part (150–175) and has four *bāb*s: *sharikat al-mufāwaḍa* (176), *biḍāʿat al-mufāwiḍ* (180), *khuṣūmat al-mufāwiḍayn fīmā baynahumā* (184–215), *al-sharika al-fāsida* (216–219). *ʿInān* has no *bāb* of its own.
- Cite as «al-Sarakhsī, *Mabsūṭ* 11, 163». Shāmila states no licence: the file is for this pass and is not deposited.

**`sources/HILKHOT-SHELUHIN-torat-emet.txt`.** Maimonides, *Mishneh Torah*, *Hilkhot sheluḥin ve-shutafin*, chs. 1–5 and 9–10, from the Torat Emet e-text (as distributed by Sefaria), unvocalised. Chapters 6–8 are not in the bundle and are out of scope.

- **It has not been checked against a printed edition.** Same note in each cell.
- Chapters 4–5 and 9–10 are the partnership chapters. Chapters 1–3 (agency) are context: evidence for a cell only where the text applies them to partners.
- Cite as «Maimonides, *Sheluḥin ve-shutafin* 4:2». Sefaria gives this version's licence as CC-BY-NC: not deposited.

## Reading conventions, ruled by MS before the coding

- **C1 Default and pact.** Where the text states a rule and the pacts that may vary it, the cell codes the rule that holds absent a pact. Admissible and void pacts are quoted in `notes`. This is the census's base-case convention for juristic sources.
- **C2 Referred to custom.** Where the text gives no rule and refers the question to custom, the cell is `.NR`, with the note "referred to custom" and the clause quoted.
- **C3 *ʿInān*.** Evidence for `shirka_inan` is any passage that states its rule or contrasts it with *mufāwaḍa*. A *mufāwaḍa* rule is not carried to *ʿinān* by silence; silence on *ʿinān* is `.NR`.
- **C4 Other doctrines inside the sources.** Al-Sarakhsī's chapter states rules of other contracts in passing, and Maimonides' agency chapters state agency law. They are evidence for a cell only where the text applies them to the form coded. Note where they appear.
- **C5 E-texts.** No coded absence rests on a silence unless the whole of the relevant text has been read: all of pp. 150–219, or all of each chapter.
- **C6 Authorities.** Al-Sarakhsī reports the views of Abū Ḥanīfa, Abū Yūsuf, al-Shaybānī and other schools. Code the view he adopts for the school; a dissent among the Ḥanafī masters goes to `notes`, with confidence lowered. Where he adopts none, `.NR`, the views quoted.
- **C7 Original script.** Every term of art and every clause a value rests on is quoted in Arabic or Hebrew script as the e-text prints it, with transliteration and translation (CONTRIBUTING §4, "Original script"). The type rows carry each form's own term in script.

## What you do with the texts

1. Read the whole of both texts.
2. **Record every unit** in `proposed-of/INSTANCES-shirka-shutafut-2026-12-04.csv`, one row per printed page of al-Sarakhsī (`S11-150` … `S11-219`) and one per *halakha* of Maimonides (`MT-SS-4:1` …), with this header:

   `instance_id,source,locator,topic,form_addressed,bears_on_row,reason,notes`

   - `form_addressed` is `mufawada`, `inan`, `both`, `other-kind`, `other-contract`, `agency` or `general` (al-Sarakhsī); `shutafut`, `agency` or `general` (Maimonides).
   - `bears_on_row` is `yes` or `no`.

3. **Record every unit-level reading** in `proposed-of/INSTANCE-CHARS-shirka-shutafut-2026-12-04.csv`, header `instance_id,char_id,state,quote,locator,notes`, with a `type_id` named at the start of `notes`: one row for each unit that bears on a characteristic of one form, with the state it supports and the quotation in script. Units are parts of one statement of law, not independent instances: the form-level cell is the rule the text gives absent a pact, not a count.
4. **Code** the 33 characteristics for each of the three forms, and the ten allocation characteristics for each `_alloc` row. Propose the six type rows.

## Redactions

Made by the operator after the bundle was built, on 2026-12-04. Each marked `[redacted: names a withheld row]` unless stated. Listed by place and count, never by content.

| Place                                                                                  | What was done                                                                                                                                                                                                                        |
|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `records/`                                                                             | Everything removed except `README.md`                                                                                                                                                                                                |
| `scripts/check_counts.py`                                                              | Removed                                                                                                                                                                                                                              |
| `vocabularies/organizational_form_characteristic.csv`                                  | Definitions: `AP1` 1, `AP3` 3, `AP4` 2, `LR1` 2, `LR4` 1, `LR6` 1, `MG2` 1                                                                                                                                                           |
| `vocabularies/loss_mitigation_characteristic.csv`                                      | Definitions: `LS3` 1, `VF1` 4, `RB4` 1. The rules stand, including every value's definition; only instances are gone                                                                                                                 |
| `vocabularies/organizational_form_type.csv`                                            | `key_source`: `commenda` 3, `ortoq_equity`, `ortoq_loan`, `begijnhof`, `bruderschaft_salzburg`, `comanda_ad_societatem`, `compania_castilla` 1 each. `cooccurs_with`: codes removed from `commenda` and `societas_maris` (no marker) |
| `vocabularies/loss_mitigation_type.csv`                                                | `key_source`: `commenda_alloc` 1, `societas_maris` 3, `caravan_partnership` 1. `cooccurs_with`: codes removed from `commenda_alloc` and `societas_maris` (no marker)                                                                 |
| `datasets/*/data.csv`, `recodings.csv`                                                 | 40 sentences in the `notes` of 36 cells of visible rows; no value, `source_ref` or other field changed                                                                                                                               |
| `datasets/*/datapackage.json`                                                          | Two field descriptions in each                                                                                                                                                                                                       |
| `references/works.csv`                                                                 | 14 rows removed: works cited by no cell left in the bundle                                                                                                                                                                           |
| `CHARACTER-CODING.md` 2, `ONBOARDING.md` 3, `CONTRIBUTING.md` 1, `records/README.md` 1 | Sentences or phrases                                                                                                                                                                                                                 |
| `scripts/`                                                                             | Comments or docstrings in four scripts; one alternative removed from a regular expression in `check_citations.py`                                                                                                                    |
| `logbook/`                                                                             | 29 further dated sections removed (logbooks 1: 6, 2: 8, 3: 1, 4: 8, 5: 5, 6: 1) and 24 rows of logbook 4's standing table                                                                                                            |
| `myfoamrepo/`                                                                          | One map-of-content removed; `graph/` (a generated export) removed; 40 notes and maps redacted by sentence or line; four tags removed from `tags.md` and from notes' frontmatter. `validate_vault.py` passes                          |

After the redactions, inside the bundle: `check_vocabularies.py`, `check_dependence.py` (both datasets), `check_softwrap.py`, `check_tables.py`, `check_quotations.py --strict` and `check_citations.py` pass, and every committed view is `current` under `build_views.py --check`.
