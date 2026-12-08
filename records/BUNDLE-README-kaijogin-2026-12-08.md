# Blind bundle: kaijogin-2026-12-08

A first coding of one new form for the `loss_mitigation_forms` census of HistorEE_codebooks, from surviving loan deeds and two secondary authors. No row of this form exists yet. Several other forms have been removed from the bundle by type; this README does not name them.

## What is in the bundle

- `HistorEE_codebooks/`: a working copy of the repository, as of 2026-12-08.
  - Read `CLAUDE.md`, `CONTRIBUTING.md` (§3 and §4 above all), `CHARACTER-CODING.md`, `EDITING-CSV.md`, and the characteristic vocabulary `vocabularies/loss_mitigation_characteristic.csv` with its full definitions. Read the committed views as files.
  - `CHANGELOG.md`, every `codebook.md`, `records/` (except its README) and `scripts/check_counts.py` have been removed, and some dated logbook sections withheld.
  - Some sentences have been redacted by hand where they named a removed row or stated one of its values. Each is marked `[redacted: names a withheld row]`. The redactions are listed by place and count at the end of this README. A redaction never removes a rule, only an instance of it.
  - Removed type codes have been dropped from visible rows' `cooccurs_with` lists, so `check_vocabularies.py` passes. Do not infer anything from a list's length.
  - Do not run anything that writes into this folder. `build_views.py` writes by default, so use `--check`, or read the committed views as files.
- **No vault.** This bundle carries no copy of the maintainer's notes. That is a decision about this pass, not a gap to infer from.
- `sources/`: the sources of this pass (below). Do not open anything in it before your priors are committed.
- `PRIORS-TEMPLATE.md`: to be filled before you open `sources/`.
- `proposed-of/`: where everything you write goes.

## The form to be coded

The maintainer has scoped it as follows, before any coding.

| Type code  | Census          | Scope                                                                                                                                                                                                                                             |
|------------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `kaijogin` | loss_mitigation | Loans of silver for voyages from Japan, late sixteenth to mid-seventeenth century, written in the deeds as 海上銀 (*kaijōgin*), and treated in the literature under that term or under 投銀 (*nagegane*), as the sources in this bundle show them |

- **Eleven characteristics:** `MC1 MB3 RB1 RB2 RB3 RB4 PR1 PY0 VF1 VF2 LS3`. The visible allocation rows show the practice for the first ten.
- **Entrusted silver** (言伝銀, *kotozutegin*), silver handed over for buying goods, is out of scope as a form. Its instances are recorded and assigned `other-contract`.
- **Time and place** are what the sources show; do not extend them from general knowledge.
- **The row is a contract form.** Where the deeds and the secondary authors disagree, the deeds govern (CONTRIBUTING §3).

## The sources

| File (in `sources/`)                        | Work                                                                                                                                                                          | Cite as                             |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| `MATSUTAKE-1989-1-keiei-to-keizai-69-2.pdf` | 松竹秀雄 Matsutake Hideo, 「朱印船時代とそれ以後の長崎の海外貿易」 (1), 『經營と經濟』 69 (2): 165–199 (Nagasaki University, September 1989)                                  | «Matsutake 1989a, <page>, doc. <n>» |
| `MATSUTAKE-1989-2-keiei-to-keizai-69-3.pdf` | the same, (2), 『經營と經濟』 69 (3): 115–153 (December 1989)                                                                                                                 | «Matsutake 1989b, <page>, doc. <n>» |
| `OKA-2001-BPJS-2.pdf`                       | Oka Mihoko, "A Great Merchant in Nagasaki in the 17th Century: Suetsugu Heizô II and the System of *Respondência*", *Bulletin of Portuguese/Japanese Studies* 2 (2001): 37–56 | «Oka 2001, <page>»                  |
| `OKA-2021-ch3-ch4.pdf`                      | Oka Mihoko, *The Namban Trade: Merchants and Missionaries in 16th and 17th Century Japan* (Leiden: Brill, 2021), chapters 3–4, printed pp. 86–147                             | «Oka 2021, <printed page>»          |
| `OKA-2021-ch6-s4-s5.pdf`                    | the same, chapter 6 §§4–5, printed pp. 186–198                                                                                                                                | as above                            |
| `fukuoka/FUKUOKA-*.jpg`                     | Fukuoka City Museum (福岡市博物館), 嶋井家文書, seven documents (eight images), below                                                                                         | «Fukuoka City Museum 2003B00137»    |

**Matsutake 1989.** The two articles print 40 numbered documents, 1610–1666, in Japanese, Chinese and Japanese translation, with the author's commentary. The PDFs are scans with a text layer.
- The deeds printed in full are primary evidence. Matsutake's commentary and his translations are secondary.
- The text layer has been measured against the page images; see convention C6. Render a page with `pdftoppm -r 300 -f N -l N -png <file> <out>` and read it.

**The Fukuoka documents.** Seven documents of the Shimai house, imaged by the museum, which states no copyright restriction. The museum's titles are not given here (C5). Where a document is also printed by Matsutake, the image is the witness, and his transcription is checked against it.

| File                                                   | Museum number | Museum's date        |
|--------------------------------------------------------|---------------|----------------------|
| `FUKUOKA-2003B00122.jpg`                               | 2003B00122    | 元和9.2.15 (1623)    |
| `FUKUOKA-2003B00124.jpg`                               | 2003B00124    | 寛永2.10.11 (1625)   |
| `FUKUOKA-2003B00131.jpg`                               | 2003B00131    | 寛永8.閏10.13 (1631) |
| `FUKUOKA-2003B00132.jpg`                               | 2003B00132    | 寛永9.2.9 (1632)     |
| `FUKUOKA-2003B00137.jpg`                               | 2003B00137    | 寛永10.2.23 (1633)   |
| `FUKUOKA-2003B00138.jpg`                               | 2003B00138    | 寛永10.2.23 (1633)   |
| `FUKUOKA-2003B00139-1.jpg`, `FUKUOKA-2003B00139-2.jpg` | 2003B00139    | 1633-10-16           |

**Oka 2001 and 2021.** Secondary. Oka 2001 also prints Portuguese texts from the Historiographical Institute's copies of the Suetsugu papers; a text printed whole there is primary evidence at one remove (a printed copy of a manuscript copy). Oka 2001's own text layer is broken: read it from the page images.

**None of these files is deposited.** Quote them, with locators; do not copy them elsewhere.

## Reading conventions, ruled by MS before the coding

- **C1 The sea clause.** A clause in which the borrower states that the case at sea does not exist for him (「海上之儀は不存候」 and its variants) is read as the borrower's disclaimer of the sea: repayment lapses if the ship is lost, and the lender bears the peril (Oka 2021, 91 and n. 28, after Kawashima).
- **C2 The unit is the loan.** A document that records more than one loan yields one instance per loan, each assigned on its own clauses, with the link between them recorded.
- **C3 Documents that refer to an earlier obligation.** A document that acknowledges, reschedules, settles or guarantees an earlier obligation is an instance of what its own clauses provide, not of the obligation it refers to. Record the link.
- **C4 Clauses first.** Every clause that conditions repayment on the voyage (its timing, the ship or ships, the outcome) is quoted at instance level, in `INSTANCE-CHARS`, before any form-level cell is written.
- **C5 Titles are not evidence.** A title given to a document by an editor, a museum or a catalogue, an editor's caption and a table's classification are not evidence of the document's type or of the parties' roles. The clauses are.
- **C6 The text layer locates; it does not quote.** Matsutake's text layer is used to find passages. Every quotation, numeral, date and name is read off the page image. The layer's measured errors: a single digit before 割 dropped; era-year numerals displaced in signature lines; boxed deed text reordered across lines; look-alike kanji (躰, 舡, 筭, 憑, 與, 魏, 艘) and small-kana confusions; the seal ㊞ read as "11" or "@"; figures yield garbage.
- **C7 Tables in secondary works.** A figure taken from one of Oka's tables is checked against her text or the document. A disagreement is recorded in `notes`; the document governs, then the text.
- **C8 Original script.** Every term of art and every clause a value rests on is quoted in the script of the source (Japanese, classical Chinese, Portuguese), with transliteration where it helps and translation (CONTRIBUTING §4, "Original script"). The type row carries the form's term in script.
- **C9 Translations are not witnesses of clauses.** Matsutake's Japanese translations of Portuguese documents are recorded as `translation-only` and not assigned. A Portuguese document is an instance only where its Portuguese text is in the bundle.

## What you do with the sources

1. **Read all of them.**
2. **Record every document and every loan** in `proposed-of/INSTANCES-kaijogin-2026-12-08.csv`, one row per loan, and one row for each document that records no loan:

   `instance_id,source,locator,document,date_original,date_standard,lender,borrower,language,witness,assigned_type,reason,linked_to,notes`

   - `instance_id`: `MT-<doc no.>` for Matsutake's documents, `FK-<museum number>`, `OKA01-<doc no.>` for the texts Oka 2001 prints, `OKA21-<locator>` for documents Oka 2021 only describes; add `a`, `b` … where one document records more than one loan.
   - `witness`: `image`, `print`, `translation` or `description`.
   - `assigned_type`: `kaijogin`, `neither`, `other-contract`, `translation-only`, `described-only` or `not-a-loan`; `reason` says why, in a phrase.
   - `linked_to`: the `instance_id` of a loan this one is connected to, refers to, or is the same document as (an image and a print of one document are one document, two witnesses).

3. **Record every clause-level reading** in `proposed-of/INSTANCE-CHARS-kaijogin-2026-12-08.csv`, header `instance_id,char_id,state,quote,locator,notes`: one row for each instance that bears on a characteristic, with the state it supports and the quotation in script.
4. **Code** the eleven characteristics for `kaijogin` from the instances, and propose its type row. The form-level cell is the rule the deeds give; where the instances differ, say how, and let `confidence` carry it.

## Redactions

Made by the operator after the bundle was built, on 2026-12-08. Each marked `[redacted: names a withheld row]` unless stated. Listed by place and count, never by content.

| Place                                             | What was done                                                                                                                                                                                                                                                    |
|---------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `records/`                                        | Everything removed except `README.md`                                                                                                                                                                                                                            |
| `scripts/check_counts.py`                         | Removed                                                                                                                                                                                                                                                          |
| `datasets/loss_mitigation_forms/data.csv`         | 21 sentences in the `notes` of 15 cells; no value, `source_ref` or other field changed                                                                                                                                                                           |
| `datasets/loss_mitigation_forms/recodings.csv`    | 5 sentences and one quoted fragment in the `notes` of 4 rows                                                                                                                                                                                                     |
| `datasets/organizational_forms/data.csv`          | 2 sentences in the `notes` of 2 cells                                                                                                                                                                                                                            |
| `datasets/loss_mitigation_forms/datapackage.json` | One phrase in the description                                                                                                                                                                                                                                    |
| `vocabularies/loss_mitigation_characteristic.csv` | Definitions: `LS3` 3, `RB3` 1. The rules stand, including every value's definition; only instances are gone                                                                                                                                                      |
| `vocabularies/loss_mitigation_type.csv`           | `key_source`: one row, 1. `cooccurs_with`: codes removed from 5 rows (no marker)                                                                                                                                                                                 |
| `vocabularies/organizational_form_type.csv`       | `key_source`: 3 rows, 1 each                                                                                                                                                                                                                                     |
| `references/works.csv`                            | 3 rows removed: works cited by no cell left in the bundle                                                                                                                                                                                                        |
| `logbook/`                                        | 8 dated sections removed (logbooks 1: 1, 2: 2, 4: 4, 5: 1) and one row of logbook 4's standing table; 25 sentences or phrases in the remaining sections (1: 5, 2: 5, 3: 1, 4: 7, 5: 7); form codes removed from 4 rows of the standing table, one of them marked |
| `ONBOARDING.md`                                   | One example title removed (no marker)                                                                                                                                                                                                                            |
| `scripts/`                                        | One docstring passage in `check_vocabularies.py`; one usage example in `make_blind_bundle.py` (no marker)                                                                                                                                                        |

After the redactions, inside the bundle: `check_vocabularies.py`, `check_dependence.py` (both datasets), `check_softwrap.py`, `check_tables.py`, `check_quotations.py --strict` and `check_citations.py` pass, and every committed view is `current` under `build_views.py --check`.
