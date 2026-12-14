# Operator brief: the trading party's own goods (own-goods, 2026-12-14)

Operator session: HistorEE, claude-opus-5-5, 2026-12-13/14. This session is not blind; see §6. The coding chat works only inside `~/GitHub/_blind-own-goods-2026-12-14`.

## 1. Purpose

A deed-level coding of where the trading party's own capital sits in commercial partnership acts. The result tests a prediction of HistorEE_models against the record. The prediction is committed in that repository (`predictions/`) before the coding chat opens a source. Nothing in `data.csv` is coded or changed by this batch.

## 2. Rulings (MS, 2026-12-13: "as recommended")

1. **Variable.** OG1 is the trading party's own capital: `joint-stock | alongside | both | none-carried | not-stated | .IL`. OG2 is terrain: `sea | land | not-stated`. Definitions are in `BUNDLE-README-own-goods-2026-12-14.md`. Each state carries a quote and a locator.
2. **Frame.** Acts the census assigns to a partnership form. The census's assignment governs, not the editor's reading. Land acts are coded but excluded from the test; the exclusion is pre-registered in HistorEE_models.
3. **Comparison group.** A stratified random sample of acts in which the investor bears the peril, with quotas Genoa 20, Venice 15, Madurell 15, Seville 5 and Geniza 5. The sample uses `random.Random(20261213)` over the sorted pools, and is mixed at random with the frame (seed 20261214). The coder gets neutral ids and no group labels.
4. **Blind.** No hypothesis, no loss codings, no matrix and no vault in the bundle. The coder will read loss clauses in the acts themselves; that cannot be avoided, and the coder's notes should say whether it bore on the coding. The existing `CI1`/`CI5` codings are used afterwards, only as a check on the coder.
5. **Power.** The condition under which the test is uninformative is fixed in the HistorEE_models predictions file, not here.

## 3. Frame and sample (counts; ids in the withheld key)

| Corpus                             | Frame (agent bears loss on the investor's capital) | Comparison | Source of the group                                                                                                                           |
|------------------------------------|----------------------------------------------------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Genoa (Scriba, Cassinese, Amalric) | 19                                                 | 20         | `INSTANCES-commenda-primary-2026-09-28`, `loss_rule` in {working party answers for capital, P}; comparison from the commenda instances (`-C`) |
| Venice                             | 0                                                  | 15         | `INSTANCES-venetian-pass-2026-11-05-ii`, `loss_rule` = peril on the investor                                                                  |
| Barcelona (Madurell)               | 4                                                  | 15         | `instances-2026-11-03`, `CMD-255` excluded by ruling 2                                                                                        |
| Seville                            | 2                                                  | 5          | `INSTANCES-compania-sevilla-2026-11-19`                                                                                                       |
| Geniza                             | 6                                                  | 5          | `INSTANCE-CHARS-geniza-partnership-2026-12-03`, `CF2` = `P`; comparison from assigned deeds with a labour-only party                          |
| **Total**                          | **31**                                             | **60**     | 91 acts                                                                                                                                       |

The group labels, the instance ids and the seeded build script are in `proposed-of/` (gitignored): `KEY-own-goods-2026-12-14.csv`, `BUILD-own-goods-bundle-2026-12-14.py` and `BUILD-LOG-own-goods-bundle-2026-12-14.csv`. They are committed to `records/` when the coding is frozen. Until then they would undo the blind.

## 4. Sources and the reading

- **Texts and images.** For Amalric and Venice, the act-segmented Latin text layers already in `records/BUNDLE-*/sources/`. For Scriba, Cassinese and Seville, the text layer of the act's printed pages. For Madurell, the per-document text of `_work-comanda-primary-2026-10-27/docs.json`, with the regest removed. For the Geniza deeds, the Princeton Geniza Project edition, translation and images. Page images are rendered at 110 dpi grey for every printed page an act occupies.
- **Pages.** Pages were located by running head from measured offsets:

| Edition               | Offset (PDF page − printed page) |
|-----------------------|----------------------------------|
| Cassinese             | +23 to +27                       |
| Scriba                | about +65 to +69                 |
| Blancard t. I / t. II | +69 / +9                         |
| Morozzo vol. I / II   | +33 / +7                         |
| Madurell              | −1 (page labels)                 |
| Martínez Gijón        | −4                               |

  Two running heads are misread and those pages were set by hand: Cassinese p. 424 (PDF 451; act 1078 found on it) and Morozzo vol. II p. 250 (PDF 257). Every act was checked to be present on its pages, by its number for Scriba and Cassinese. Scriba's Roman numerals are OCR-damaged ("D CLXX.IY." for DCLXXIV).
- **Text layers.** These are not re-measured here. The error profiles recorded in the earlier passes are summarised for the coder in the bundle README. The rule that an absence read off a layer needs the page image is put to the coder for every `not-stated`.
- **Editorial headings and regests are not evidence.** The coder is told so. The Genoese page texts carry the editors' Italian regests.

## 5. Declarations

- **Non-independence.** The same corpora supplied the record brief behind MS's forecasts in the HistorEE_models rounds of 2026-12-13 (`savings-settings`, `same-ship`, `capital-in-venture`). This coding tests the model against the record, not MS's forecasts against it.
- **Rater.** The coding chat is expected to run on the same model family as the forecaster from the code (ai). Its coding is blind to the hypothesis, and that forecaster's probabilities are committed before the coding starts.
- **Loss clauses visible to the coder.** See ruling 4.

## 6. What this operator session spent (standing table, `logbook/4`)

**Budget, before reconnaissance:**
- the frame from the loss coding, rung 5 on the *loss* fields only;
- the bundle's structure (offsets, running heads, act segmentation), rung 2;
- OG1 itself: nothing planned.

**Reconciliation:**
- **Frame and structure:** as budgeted.
- **OG1: exceeded.** Searching the coding notes for the definitions of `separate_investment`, `capital_tractator`, `agent_own_capital` and `common_fund` returned marginal findings on commingling. These were Genoese `CI1` "common" in all three notaries, with Cassinese also drafting *implicare separatim* (`NOTES-commenda-primary-coding-2026-09-28`, ll. 78, 277), and no segregating clause in Madurell (`NOTES-comanda-primary-coding-2026-10-27`, l. 47). What forced it: the fields have no definition outside the notes, and a definition search at rung 3 returned rung-5 text.
- **Act text read in locating pages:**
  - the act-number lines of OG-16, OG-27 and OG-57;
  - OG-27 (Scriba 674, a *societas*) in full, to confirm that the act began on its page.
- **Prejudices:** any later blind coding of commingling or own-capital placement on these corpora by this session. **Clean** for the coding chat, which sees only the bundle.

## 7. Files

- **Bundle documents, byte-exact:**
  - `BUNDLE-README-own-goods-2026-12-14.md`;
  - `PROMPT-own-goods-coding-2026-12-14.md` (sha256 `4d41a5e9fa41e6ffae62cf5349c35ebbd2d7c4396996696bcfae5b22f678ec4d`);
  - `PRIORS-TEMPLATE-own-goods-2026-12-14.md`;
  - `BUNDLE-own-goods-INSTANCES-header-2026-12-14.csv`.
- **Manifest:** `MANIFEST-own-goods-bundle-2026-12-14.sha256`, with the third-party sources declared uncommitted.
- **Withheld until the coding is frozen:** the key, the build script and the build log in `proposed-of/`.
