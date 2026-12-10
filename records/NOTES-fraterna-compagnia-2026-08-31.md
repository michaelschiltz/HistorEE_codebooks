# `fraterna` and `compagnia` — proposal notes

**Batch** `proposed-of/proposed-fraterna-compagnia-2026-08-31.csv` · 64 rows · `OF-0580`–`OF-0643`
**Coded** 2026-08-31 by `ai`, unreviewed. First coding: no cell existed for either form.
**Worked from** the vault-blind bundle `~/GitHub/_blind-fraterna-compagnia-2026-08-31` only.
`~/GitHub/HistorEE_codebooks`, `~/GitHub/myfoamrepo` and the two project docs quoting the
withheld vault note were not opened. `git` was not run; `data.csv` was not edited.

---

## 0. What the batch is, in one paragraph

Both forms are coded on all 32 characteristics. The `fraterna` closes 14 cells and returns
16 `.NR`; the `compagnia` closes 17 and returns 12. **The pass falsifies half of the
prediction the logbooks disclose and cannot test the other half**: the two forms separate
cleanly on formation, exactly as logbook 2, 2026-08-31 anticipated — but three of the four
characteristics on which they visibly diverge carry `component=none` and may never enter a
comparative claim; and at the barrier the `fraterna` is `.NR` on `AP1`, `AP3`, `LR1`,
`LP1`–`LP3`, `CI3` and `CI4`, so **no convergence is demonstrable there**. The pair agrees on
exactly one entity-shielding cell, `AP2=0`, and that agreement is barred from use twice over.

---

## 1. Cells declined, and why

### `fraterna` — 16 `.NR`, 2 `.NA`

| char | why not coded |
|---|---|
| `LP1` | No source asks whether the fraterna was a person distinct from the brothers. Morche 2020 PDF 19/125 calls it "a legal entity"; that is a dissertation's functional phrase, not evidence of personhood, and was rejected. |
| `LP2` | Lane 179 has property "entered on the books of the fraterna" and Ryabova 2018 a capital account in its name. **Books are not title.** Ownership stayed joint and undivided; nothing addresses holding in the entity's name. |
| `LP3` | Standing to sue not addressed, including by González de Lara, whose chapter *is* about Venetian litigation. |
| `AP1` | **The pass's main negative result.** Nothing held asks whether fraterna creditors were prior to a brother's personal creditors in fraterna assets. |
| `AP3` | Same silence, other direction. Lane 183's modal clause is the closest text and does not carry it. |
| `TS1` | Whether the fraterna survived one brother's death is not stated. Lane's Pisani case ends when *all three* died. |
| `TS4` | Not addressed, and badly posed: the terms come from Venetian law and custom, not from a document the brothers could amend. |
| `CI3`, `CI4` | Alienation of a brother's interest to an outsider is never reported. Division extinguishes a share into severalty; it does not transfer it. |
| `LR1` | The census's most on-point fraterna source touches liability on two of nineteen pages and hedges on both. "unlimited" appears nowhere in Lane. See §3.1. |
| `LR4` | Not asked of the fraterna. Lane's risk-spreading pages are about the **joint venture, galley company and maona** — separate arrangements the fraterne entered. |
| `LR5` | `LR4=.NR` does not block `LR5` (only `LR4=0` does), so `.NR`, not `.NA`. |
| `LR6` | `LR2` is `coupled`, so the cell is applicable — but the direction is unestablished for the same reason `LR1` is. The upside is documented and the downside is not; that is an asymmetry in the **evidence** and must not be written in as `upside-only`, which is a claim about the **institution**. |
| `FP2` | No franchise held by the arrangement. The Pisani's shares in the wine-tax farm were taken through a temporary joint venture; reading them in was rejected. |
| `FP3` | Not addressed. Lane's fraterne are patrician and their members already hold the status. |
| `FP4` | No registration or enrolment reported. Notaries appear to establish title to credits in litigation, which is not registration of the entity. |
| `AP4` | `.NA` — no founder. See §3.4, which flags this one. |
| `CF2` | `.NA` — `CF1=0` blocks it. |

### `compagnia` — 12 `.NR`, 3 `.NA`

| char | why not coded |
|---|---|
| `LP2` | HKS speak of "partnership assets" and Hunt 113 shows a consolidated company balance, but neither says whether title ran to the firm or to the partners in common. Hunt 77's seal was used "to confirm the signature of a partner" — the opposite of the firm contracting as itself. |
| `LP3` | Not addressed. HKS 30's denial of **bankruptcy capacity** is adjacent and was refused: bankruptcy capacity is not litigating capacity. |
| `TS3` | Hunt 76's "lasted as long as it suited the partners" is collective. Reading it as `1` would turn a plural into a several right. |
| `TS4` | Sapori XLIV's loosening of the form over time is change across successive contracts, not a power in the entity to amend its own rules. |
| `CI2` | Two near-misses, both refused: Sapori XLIV's obligation to **deposit** other money at the firm (an obligation to place, not a bar on removing), and Hunt 76's clawback on **distributed profit** (not a lock on capital). Capital was in fact returned or realigned at each closure. `.NR`, not a compromise `P`. |
| `CI3`, `CI4` | Hunt 76 has closure used "to effect a new alignment of shareholdings" — renegotiation at term, not transfer *inter vivos*. Coding `0` from the absence of a reported sale is the `bazacle_mill AP1` mistake. |
| `LR4` | Not asked. The joint-and-several rule shifts a partner's insolvency risk from creditors **onto** the partners (HKS 33) — reallocation to the members, not pooling among them. |
| `LR5` | As above: `LR4=.NR` does not block. |
| `FP2` | HKS 31's guild rules constrain the members; they are not a franchise vested in the arrangement. |
| `FP3` | Papal and royal privileges went to the Peruzzi and Bardi by name, not to the form. |
| `FP4` | Hunt 77's seal, logo and style are marks of identity to counterparties, not enrolment. The registration regime at Sapori XLVI–XLVII is the **accomandita's** — a different form with no row here. |
| `AP4`, `MG3`, `CF2` | `.NA`: no founder; `MG1=contract` blocks `MG3`; `CF1=0` blocks `CF2`. |

### No new characteristic is proposed

Two candidates surfaced and both are recorded rather than proposed, on the standing rule that
a repair must not arrive inside the pass that motivates it (logbook 4, 2026-08-30 (ii)):
sub-pool partitioning (already considered and declined at logbook 1, 2026-08-31), and the
`CI1` gap at §3.3.

---

## 2. Verification

Run on a scratch copy in the cloud container. **The repository was not written to and `git`
was not run.**

| check | result |
|---|---|
| `frictionless validate datasets/organizational_forms/datapackage.json` | **VALID** (643 rows) |
| `check_dependence.py datasets/organizational_forms` | applicability: **no problems**; articulation: **no problems**; exit 0 |
| `check_vocabularies.py` | valid — 2 files, 69 codes, no ragged rows, all references resolve, all values within `allowed_values`, enums agree. **PARTIAL RUN:** only the two `organizational_form_*` vocabularies were staged, so this is not the full 6-file / 159-code check the maintainer should re-run in place. |
| `value` against `allowed_values`, by hand | 64/64 pass |
| enum sweep (`confidence`, `articulation`, `source_lang`, `source_read`, `review_status`), id pattern, `coder=ai`, `reviewed_by=none` | 64/64 pass |
| `.NA` propagation through `confidence`/`articulation`/`source_ref`/`source_lang` | 5/5 `.NA` rows pass |
| `build_views.py` regenerated for entity-shielding, legal-personality, capital-lock-in, transferable-claims, perpetual-succession | all build |

**Not run, and they must be before merge:** `build_codebook.py --check` (goes stale on data
change — it stood at 485 against 579 on 2026-08-30 and will now be 643) and
`build_views.py --check` against the committed views.

### What changed in the matrix

| char | before | after |
|---|---|---|
| **`AP2`** | `0`×1 (isqa), `1`×6, `P`×1, `.NR`×8 | **`0`×3** — isqa, fraterna, compagnia |
| `MG4` | `customary`×1 (bazacle_mill) | `customary`×2 |
| `TS3` | `1`×1 (maona_chios) | `1`×2 |
| `LR1` | `unlimited-joint`×1 (nakai) | `unlimited-joint`×2 — the compagnia is the first European one |
| `MG2` | `single-principal`×1 (isqa) | `single-principal`×2 — the compagnia is the only *entity* form taking it |
| `CI1` | `common`×13 | `common`×15 — **no new value; see §3.3** |
| `TS1`/`TS2` | — | compagnia enters the `{1, fixed-term}` cell with maona_chios and voc_1602 |

**The finding is `AP2`.** Before this batch the only observed absence of liquidation
protection in the census was the *ʿisqa*, a bilateral contract; every coded entity form read
`1` or `.NR`. Two European commercial forms now read `0`, on entirely unrelated evidence —
the brothers' division right on one side, a partner's bankruptcy dissolving the firm on the
other. `AP2` was beginning to look like a characteristic that says `1` for entity forms and
nothing otherwise. It is not.

---

## 3. Adjudications for the maintainer

### 3.1 The predicted convergence is not established, and the one agreement is barred

Logbook 2, 2026-08-31 discloses that the withheld vault note is titled *The fraterna and
compagnia diverge in formation but converge at the barrier*, and instructs that agreement on
`AP1`/`AP2`/`LR1` be treated as needing **more** support, not less. Result:

- `AP1` — compagnia `1`, fraterna `.NR`. No agreement claimable.
- `LR1` — compagnia `unlimited-joint`, fraterna `.NR`. No agreement claimable.
- `AP2` — **both `0`.** This is the predicted agreement.

`AP2=0` is doubly prohibited from entering any comparative claim: by logbook 2, 2026-08-31
(the pair may not be treated as two independent cases on any entity-shielding component until
they take different values there) and, on the `compagnia` side, by logbook 1, 2026-08-31 (the
sub-pool recode audit has not been run and the compagnia has branches). It is also **not two
witnesses to one mechanism**: the fraterna's `0` rests on a co-heir's right to demand
division; the compagnia's rests on cross-infection of bankruptcy between partners. Same value,
unrelated cause.

**Recommendation:** record the co-occurrence, do not use it, and do not treat it as
corroboration of the vault note's title. The convergence half is untested, because the
fraterna's sources do not reach the barrier.

### 3.2 The divergence is real and almost invisible to the declared weighting

Comparing the pair cell by cell within each declared set:

| set | separate on | agree on | not comparable |
|---|---|---|---|
| **WP1** (8) | **nothing** | `LR2`, `LR3` | 6 |
| **WP2** (13) | **`TS2` only** (open / fixed-term) | `AP2` (barred) | 11 |
| `none` (11) | `MG1`, `MG2`, `MG4`, `FP1` | `CI1`, `CF1`, `CF3` | 4 |

The four characteristics that separate the two forms cleanly and on good evidence — entitlement
basis, governance mode, authorisation source, purpose orientation — are **all `component=none`,
description only**. On WP1 the pair is indistinguishable. On WP2 it is one characteristic away
from indistinguishable, and that one is on perpetual-succession rather than entity-shielding.

This is not an argument to promote anything into a component set — `CHARACTER-CODING.md` rule 3
forbids it and rule 2 forbids doing it after seeing this result. It is a report that **the
decision to keep two rows (logbook 2) is well founded on the evidence and yet buys almost
nothing for the WP1 and WP2 claims**, which is worth knowing before the pair is used.

### 3.3 `CI1` does not record the difference logbook 2 expected it to record

Logbook 2's case for two rows includes: *"Capital differs, and is now documented on both
sides. The compagnia has a named, quantified **corpo** with a **sopraccorpo** above it… The
fraterna has no firm capital distinct from the household estate. That is `CI1`."*

**Both rows code `CI1=common`.** The difference is real and is documented in both cell notes —
a subscribed quantified fund against an inherited undivided estate — but `CI1`'s value set
(`common | several-accounts | none`) asks only how many pools there are, and the answer is one
in both cases. A pre-registered expectation is falsified.

This looks like a well-formedness question in Sereno's sense — *is the capital pooled?* and
*how did the pool come to exist?* are two questions — but **no characteristic is proposed
here**, because proposing it in the pass that motivates it is the retrospective selection
logbook 4, 2026-08-30 (ii) rules out. Recorded for a later session, with these two codings as
the evidence.

### 3.4 `AP4` on the fraterna: succession is not endowment

The fraterna is the closest case the census holds to a form whose corpus comes out of one
identifiable patrimony — the dead father's — and it is still `.NA`. The corpus arrives by
**succession**, and the arrangement is constituted by the sons' **non-partition**, not by
anything the father did. `AP4` asks whether a corpus was constituted by endowment rather than
arrived at by partitioning; being arrived at by *not* partitioning is a third thing the
founder-locked locator does not reach. Flagged because it is the nearest miss so far, and
because `AP4` still has two coded forms and one value between them.

### 3.5 The Sienese deviation on `LR1` — a scope decision the maintainer owns

`compagnia LR1=unlimited-joint` is coded on the **Florentine** form. Siena departs, within the
type row's declared period and tradition:

- Sapori 1978, XXXVII: at the Bonsignori failure the partners obtained from the government of
  the Nine the right to answer third parties *"non solidalmente"*, a provision of the
  *costituto* of 1310 *"non ripetendosi nei costituti posteriori"*.
- English 1988, 91–92, 98: the Sienese council in 1316–17 allocated Tolomei liability *pro
  rata* to capital while holding non-payers jointly liable for the remainder.
- English 1988, 101 n.2: the Mercanzia statute of 1342–43 restores it — *"Che ciascuno compagno
  sia tenuto en tutto"*.

Sapori XXXVII draws the contrast this row rests on: at Florence *"si rimase costanti anche per
ciò che attiene alla struttura giuridica della compagnia, mentre a Siena…"*.

**DECIDED BY MS, 2026-08-31: option (i).** The type row's `tradition` is narrowed from
"Italian (Latin)" to **"Tuscan (Florentine)"** and Siena is out of scope. Rejected: (ii) a
`compagnia_siena` row on the standing split rule (the `voc` precedent) — on present sources it
would rest almost entirely on English and would manufacture agreement on every other cell,
which is the `begijnhof` 1585 situation; (iii) leaving the row wide and carrying the caveat in
the cell note only.

**The cost of the narrowing, stated because it is real.** The Sienese evidence — Sapori XXXVII
and English 91–92, 98, 101 — is now out of scope *for the value* and is retained in the `LR1`
cell note as context. English 1988, a whole monograph on Sienese liability, thereby drops from
being a witness **to** `LR1` to being a witness that the Florentine rule was not universal in
Tuscany. **Falsification condition:** split when a second Sienese source gives a cell-level
value differing from the Florentine one. Senigaglia's edition of the Mercanzia statute (BSSP
14–17, 1907–10), which English cites throughout, is the acquisition that would do it.

### 3.6 A citation in HKS that does not check out at the page cited

HKS printed 33–34 report that "in 1310 the city of Sienna… enacted a statute that restored the
earlier regime of pro rata liability" and that the statute was repealed in 1342, citing English
1988, 91–92. **English 91–92 is about the Consiglio Generale's decisions of November 1316 and
January 1317 on the Tolomei failure**, not about a 1310 statute; English 98 mentions "statutes
passed in 1312, 1316, and 1319"; and the 1342 material is at English 101 n.2, where it is the
Mercanzia statute of 1342–43 *reasserting* joint liability. The substance of HKS's claim
survives — Siena did deviate and did come back — but the dates and the page do not sit
together as cited. Recorded because this repo's history includes citation errors carried
forward, not because the compagnia coding turns on it.

### 3.7 `compagnia MG2` — a nominal set with no cell between two readings

Coded `single-principal` at `low` on Hunt 77, "the chairman had complete authority". The
counter-evidence is on the same page: the chairman was a partner, came in **by election**, and
"many of the partners were active managers"; Hunt also says there is "no direct evidence" on
formal lines of authority in the large multibranch companies. A reviewer may reasonably prefer
`collective`. The value set has no cell between them and none is proposed.

### 3.8 `compagnia LP1=P` — the halves, stated

Against personhood: HKS 30, "In formal terms, only an individual merchant could be the subject
of bankruptcy, not a compagnia", and the derogation that followed worked by throwing **all
partners** into bankruptcy — aggregating the persons, not personifying the firm. For: Hunt
76–77's continuing company style, seal, logo and survival of a partner's death. `P` is coded
as a structural half-presence, not as a hedge; the alternative reading `0` is recorded and not
adopted.

### 3.9 Independence of witnesses, where it is thinner than it looks

- `compagnia LR1`: HKS 29 n.83 cites **Sapori 1955** for the joint-and-several rule. HKS and
  Sapori 1978 are one scholar twice. Hunt 76 and English 101 n.2 are independent.
- `compagnia TS2`: Hunt 76 and HKS 29 n.85 both describe the Florentine super-companies, and
  HKS n.85 cites Hunt & Murray alongside Favier.
- `fraterna AP2` / `CI2` / `TS3`: **one datum, three cells** — the division right. The
  `capital-immobility` group is collinear on this row by construction.
- `fraterna LR2` / `LR3`: both rest on Ryabova 231 plus Morche PDF 19.

### 3.10 The `compagnia` row's evidence base is in tension with its scope note by construction

Logbook 2 requires that where a source uses *compagnia* generically the coder must establish
the passage bears on the Tuscan contractual form **before** the cell takes a value. That
judgement is recorded in every cell note that rests on HKS. Where it could not be made
comfortably — `AP1`, whose paragraph cites Galgano and Lattes on Italian law generally — the
confidence is `low` and the note says why. Sources deliberately **excluded** on this rule:

- **Morche 2020** on the *compagnia*: his compagnia is the **Venetian** one, derived from the
  bilateral *colleganza* (PDF 144), and Ryabova 2019, 231 confirms that in Venice
  *compa(g)nia* means a short-term joint venture. Morche's "the compagnia enabled commercial
  cooperation based on a legal entity, much like the fraterna" (PDF 125) would have been a
  cheap `LP1` and was refused.
- **Fleischer & Agstner 2017**, **Kohn 2003**, **Weber/Kaelber**, **Televantos 2020**: not read
  for coding. See §4.

---

## 4. Sources: what was read, what was not, and two corrections to Zotero

**Read and coded from** (Zotero collection `HistorEE — fraterna and compagnia`, key `DIF56K5R`,
plus `P5DA9TQ3`):

| item | container / offset used | use |
|---|---|---|
| Lane 1944 `BKP6IHET` | article offprint, printed = PDF + 177 (verified: PDF 5 = 182) | fraterna, read in full |
| Ryabova 2019 `NVSPFVB6` | chapter offprint, printed = PDF + 228 | fraterna, printed 229–253 |
| Ryabova 2018 `CKHR57Q9` | offprint, printed = PDF − 1 | fraterna `CI1` corroboration |
| González de Lara 2011 `P7T4459J` | **whole volume**, chapter = PDF 113–134, printed = PDF − 12 | fraterna, printed 108–109 |
| Morche 2020 `NKBCBARG` | whole dissertation, **no offset — cited by PDF page** | fraterna, PDF 19, 125, 143–145 |
| Hunt 1994 `Q33XD6ZQ` | whole book, printed = PDF − 12 (verified at PDF 40, 100, 120, 125) | compagnia, printed 76–77, 113 |
| Sapori 1978 `3BCUQHDF` | whole book, **Roman folios — see correction below** | compagnia, printed XXXVI–XXXVIII, XLIV, XLVI–XLVII, LXXIII, LXXV, XCIII |
| English 1988 `9E49DMEK` | whole book, printed = PDF − 16 | compagnia `LR1`/`LR3`, printed 91–92, 98, 101 |
| HKS 2006 `P5DA9TQ3` | whole working paper, printed = PDF − 3 | compagnia, §V printed 27–35 |

**Held, not read for this pass, and why.** Padgett & McLean 2006 and Padgett 2012 (Florentine
partnership systems — would bear on `MG1`, `MG4`, `CF3`, all of which closed on Hunt and HKS);
de Roover 1948 `BJ8TSRTA` and de Roover 1963 `LZEYDF2J` (the Medici, which is the **holding**
structure and outside this row's scope); Kuehn 2008 (Florentine inheritance — the nearest
unread item to the fraterna/compagnia formation contrast and the best candidate for a second
pass); Punta 2018 (Italian firms in England, bankruptcy); Televantos 2020 (the Zotero note is
right — English law c.1780–1830, analytic vocabulary only, no medieval Italian evidence);
Fleischer & Agstner 2017, Kohn 2003, Weber/Kaelber, Carboni & Fornasari (generic or
out-of-scope users of *compagnia*); Certin, Melis, Henning (**no PDF held**).

**Zotero corrections — the maintainer should fix these in the library.**

1. **Sapori 1978 `3BCUQHDF`: the page offset is not constant and the recorded one is wrong past
   PDF 73.** The `Extra` asserts `printed = PDF − 6`, measured at PDF 13, 21, 30, 45 — all of
   which check out. But the folios jump at the plate between PDF 73 (LXVII) and PDF 74 (LXX):
   from PDF 74 onward **`printed = PDF − 4`**. Verified at PDF 70 = LXIV, 73 = LXVII, 74 = LXX,
   75 = LXXI, 77 = LXXIII, 79 = LXXV, 80 = LXXVI, 90 = LXXXVI. Consequently the `Extra`'s own
   content-check is misattributed: the section *L'evoluzione della «compagnia»* and the
   *"responsabilità illimitata e solidale"* sentence are at **printed XLIV (PDF 50)**, not at
   printed LXXIII; PDF 79 is printed LXXV and is about the Medici. All Sapori citations in this
   batch are to folios verified individually against the page.
2. **Lane 1944 `BKP6IHET`, Hunt 1994 `Q33XD6ZQ`, English 1988 `9E49DMEK`, Sapori 1978
   `3BCUQHDF`: Zotero's reader reports "No text layer on this page — it is a scanned image" and
   is wrong on all four.** `pdftotext` extracts clean text from every one. The `Extra` fields
   asking for OCR and for attachment replacement are stale — the readable copies **are** the
   attached files (English is the 156-page copy; Lane is 19 pages and extracts fully). Nothing
   in this batch was OCR'd.

**Source-base calibration, recorded because it is the honest headline.** The `fraterna`'s
principal source is nineteen pages long, uses *fraterna* on eight of them, uses *liabilit\** on
two, and uses *unlimited* on none. Ryabova 2018 and 2019 between them use *creditor* three
times and *third part\** never. The `.NR` on `AP1`, `AP3` and `LR1` is a fact about the
literature the census holds on the Venetian family partnership, not a coding failure — and it
is what makes the withheld note's "converge at the barrier" untestable from this bundle.
**The acquisition that would change it** is Lane 1944b, *Andrea Barbarigo, Merchant of Venice,
1418–1449* (Johns Hopkins), which Ryabova 2018 cites at printed 202–205 for the Soranzo
*fraterna* and which is not in the library; Pertile, *Storia del diritto italiano* III,
274–284, which both Lane and Morche name as the standard legal account; and Fumagalli, *Il
diritto di fraterna* (1912), which Ryabova 2019, 231 n.16 cites.
