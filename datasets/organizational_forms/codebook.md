# Codebook — Cooperative organizational forms — feature coding

> **Generated file.** Do not edit by hand. Produced by `scripts/build_codebook.py` from `datapackage.json`. Edit the schema and regenerate.

- **Dataset**: `organizational_forms`  
- **Version**: 0.15.0  
- **License**: CC-BY-4.0  
- **Contributors**: Michael Schiltz (maintainer)  
- **Rows**: 1179  
- **Forms coded**: 43  
- **`source_ref` only `[verify]`**: 94 rows, 0 of them `articulated`  
- **Generated**: deterministically from `datapackage.json` (timestamps via Git history)


PROVISIONAL / PARTLY ASSISTANT-CODED seed dataset. A morphological (Zwicky) coding of cooperative and risk-pooling organizational forms (waqf, ie, compagnia, joint-stock corporation, nación, natie, kabu-nakama, and forms to be added) against a granular set of structural characteristics. Stored long/tidy: one row per form × characteristic. Supports the comparative typology in Clearing and Settling the Realm / HistorEE. Codes for forms and characteristics live in vocabularies/organizational_form_type.csv and vocabularies/organizational_form_characteristic.csv. Rows with coder 'ai' are provisional seed codings pending human verification; source_ref '[verify]' marks a coded value whose citation is not yet pinned.


## Provenance

Attribution and timestamps are supplied by Git (`git blame` for line-level history); releases are frozen and citable via a Zenodo DOI. Per-observation coder attribution is carried in the `coder` field.


## Missing-value conventions

Absence is coded, never blank. These tokens are treated as missing by the schema (`missingValues`):

| Token | Meaning                                                                                     |
|-------|---------------------------------------------------------------------------------------------|
| `.NR` | not recorded in the source                                                                  |
| `.IL` | present but illegible / damaged                                                             |
| `.NA` | not applicable to this record type                                                          |
| `.TI` | tied across instances: no single modal state; each instance's state in `notes`              |
| `.NV` | no fitting value: the source answers, but no allowed value fits; what it says is in `notes` |

> `.ZERO` is **not** here: a source-recorded zero is the value `0`, a datum, not an absence (see the `missingness` field).


## Variables at a glance

|  # | Field           | Type   | Required | Coded values                                                                                           |   Present |
|---:|-----------------|--------|:--------:|--------------------------------------------------------------------------------------------------------|----------:|
|  1 | `record_id`     | string |    ✓     |                                                                                                        | 1179/1179 |
|  2 | `type_id`       | string |          |                                                                                                        | 1179/1179 |
|  3 | `char_id`       | string |          |                                                                                                        | 1179/1179 |
|  4 | `value`         | string |          |                                                                                                        |  780/1179 |
|  5 | `confidence`    | string |          | `high`, `medium`, `low`                                                                                |  783/1179 |
|  6 | `articulation`  | string |          | `articulated`, `analyst-imposed`                                                                       |  499/1179 |
|  7 | `source_ref`    | string |          |                                                                                                        | 1050/1179 |
|  8 | `source_lang`   | string |          | `ja`, `nl`, `de`, `fr`, `en`, `es`, `he`, `arc`, `ar`, `la`, `it`, `tr`, `pl`, `pt`, `zh`, `ca`, `jrb` | 1008/1179 |
|  9 | `coder`         | string |    ✓     |                                                                                                        | 1179/1179 |
| 10 | `source_read`   | string |          | `full`, `partial`, `none`, `unknown`                                                                   | 1069/1179 |
| 11 | `reviewed_by`   | string |    ✓     |                                                                                                        | 1179/1179 |
| 12 | `review_status` | string |          | `unreviewed`, `source-checked`, `coding-checked`, `disputed`                                           | 1179/1179 |
| 13 | `notes`         | string |          |                                                                                                        | 1179/1179 |
| 14 | `coder_model`   | string |          |                                                                                                        | 1179/1179 |
| 15 | `coder_effort`  | string |          | `low`, `medium`, `high`, `xhigh`, `max`                                                                | 1179/1179 |

## Variable definitions


### `record_id` — Record ID

Stable unique identifier for the coding. Never reused.

- **type** string · **required** · **unique** · **pattern** `^OF-[0-9]{4}$`


### `type_id` — Organizational form (coded)

Coded organizational form. Controlled vocabulary: vocabularies/organizational_form_type.csv. Not enum-constrained here because the form census is still growing (CONTRIBUTING §5); enforcement can be added once it stabilises.

- **type** string


### `char_id` — Characteristic (coded)

Coded structural characteristic. Controlled vocabulary: vocabularies/organizational_form_characteristic.csv, which also gives each characteristic's value type and allowed values.

- **type** string


### `value` — Coded state

The characteristic's state for this form. Ternary characteristics: 1 present, P partial, 0 absent. Nominal/ordinal characteristics: one of that characteristic's allowed categories (see vocabulary). Absence (0) is a datum, kept distinct from .NA (characteristic does not apply to this form) and .NR (not recorded in the source; corrected 2026-12-09 from 'not yet coded', which no row has meant: a cell not yet coded has no row). Because admissible values are per-characteristic, this field is not enum-constrained. .TI (tied across instances, added 2026-12-03 with pass geniza-partnership-2026-12-03): for a form coded from several instances, the instances that answer the cell have no single modal state and no split resolves it; each instance's state is given in notes (CONTRIBUTING §4; records/RULINGS-tie-across-instances-2026-11-19.md). .NV (no fitting value in the vocabulary, added 2026-12-09): the source addresses the question, and none of the characteristic's allowed values fits what it says; the cell's notes state what the source says and why no value fits. It is not silence (.NR) and not inapplicability (.NA). Ruled by MS, records/RULINGS-instrument-gaps-2026-12-09.md, ruling 1; logbook 1, 2026-12-09 (iv).

- **type** string


### `confidence` — Record confidence

Confidence in the coding. Orthogonal to value: a contested coding is low even where value is 1 (present). Uncertainty is an explicit column, not prose.

- **type** string · **values** `high`, `medium`, `low`


### `articulation` — Articulation

Whether the coded function was articulated by the tradition's own advocates in their own idiom ('articulated'), or is visible only under the analyst's description ('analyst-imposed'). '.NR' where not yet assessed; propagates '.NA' with the value. Implements the methodology's constraint that functional coding be bounded by the sources' vocabulary, so that the two kinds of claim are never aggregated.

- **type** string · **values** `articulated`, `analyst-imposed`


### `source_ref` — Source reference

Short citation supporting the coding, or '[verify]' where the value is asserted pending a pinned reference.

- **type** string


### `source_lang` — Source language

Language of source_ref. ISO 639-1 where a two-letter code exists, otherwise ISO 639-3. 'arc' is used broadly for Aramaic; the Babylonian Talmud is strictly Jewish Babylonian Aramaic (ISO 639-3 'tmr'), and a row citing it carries 'arc' with the distinction noted rather than a separate code. 'ca' (Catalan) added 2026-10-11 for the Llibre del Consolat de Mar read in Catalan; the field records the language of the passage the coding rests on, so a cell resting on a Castilian study of a Catalan text stays 'es'. Scripts are not languages and are not recorded here. 'jrb' (Judaeo-Arabic, ISO 639-3) added 2026-12-03 for the Judaeo-Arabic deeds of the Cairo Geniza (pass geniza-partnership-2026-12-03, MS ruling 8): Judaeo-Arabic is its own code, not 'ar'.

- **type** string · **values** `ja`, `nl`, `de`, `fr`, `en`, `es`, `he`, `arc`, `ar`, `la`, `it`, `tr`, `pl`, `pt`, `zh`, `ca`, `jrb`


### `coder` — Coder

Initials of the team member who entered the record. 'ai' marks a provisional assistant-generated seed coding pending human verification. The model and effort setting of an 'ai' coding are carried in `coder_model` and `coder_effort`.

- **type** string · **required**


### `source_read` — Source read

Whether the coder had read source_ref when the cell was entered, or has since. 'full' = read throughout; 'partial' = read the cited passages and their context; 'none' = coded from secondary description without opening the source; 'unknown' = not recorded at coding time. '.NA' where the row has no source. PROCESS METADATA, NOT A CLAIM ABOUT THE SOURCE.

- **type** string · **values** `full`, `partial`, `none`, `unknown`


### `reviewed_by` — Reviewed by

Initials of the team member who has checked this cell, or 'none'. Distinct from 'coder'. Multiple reviewers separated by ';'.

- **type** string · **required**


### `review_status` — Review status

'unreviewed' (default); 'source-checked' = a reviewer read source_ref and confirms the cell against it; 'coding-checked' = a reviewer accepts the reasoning but did not or could not verify against the source, which is the honest state where source_lang lies outside the reviewer's languages; 'disputed' = a reviewer disagrees and resolution is pending.

- **type** string · **values** `unreviewed`, `source-checked`, `coding-checked`, `disputed`


### `notes` — Notes

Free-text coder note: rationale, the school that dissents, caveats, cross-references.

- **type** string


### `coder_model` — Coder model

Identifier of the AI model that produced the value currently in this row, where `coder` is 'ai' (e.g. `claude-opus-5`); `.NA` where the coder is a person; `.NR` where not recorded. Back-filled on 2026-09-26 for every row then in the census, on the maintainer's statement that all cells to that date were coded by Claude Opus 5 at effort 'high' (logbook 1, 2026-09-26). When an adjudicated re-coding replaces a value, this field changes with it; the superseded coding survives in `recodings.csv`.

- **type** string · **pattern** `^[a-z0-9][a-z0-9.-]*$`


### `coder_effort` — Coder effort

Named effort (reasoning-budget) setting under which `coder_model` produced this row's value; `.NA` where the coder is a person; `.NR` where not recorded. Named levels are not comparable across models: 'high' on one model is not the same budget as 'high' on another, so compare codings by the pair (`coder_model`, `coder_effort`), never by this field alone.

- **type** string · **values** `low`, `medium`, `high`, `xhigh`, `max`

