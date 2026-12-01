# Coding notes — compania-castilla-2026-12-01 (first coding of `compania_castilla`, `organizational_forms`)

Coder: `claude-opus-5-5`, effort `high`, in a separate chat inside `~/GitHub/_blind-compania-castilla-2026-12-01`. Only that folder was opened on the maintainer's computer. No connector, web search, claude.ai Project, past-chat search or memory file was used.

Sequence:

- Doctrine files, vocabulary, views and vault were read first.
- Priors were written to `proposed-of/PRIORS-compania-castilla-2026-12-01.md` (sha256 `0ea6dd50472b150d88b1da2c9a2f52eb04034c74a6ac6e223f14153f595ce73c`).
- The maintainer confirmed the priors commit at 2026-12-01 15:12 JST. Only then was `sources/` opened.
- The priors commit id and its ledger entry (`entries/<year>/<file>.txt`) were not given to the coding chat; insert them here.

Files in `proposed-of/`:

- `INSTANCES-compania-castilla-2026-12-01.csv`: 51 rows, the *Sumario* and §§1–50.
- `INSTANCE-CHARS-compania-castilla-2026-12-01.csv`: 74 paragraph-level readings, with quotations.
- `proposed-rows-compania-castilla-2026-12-01-organizational_forms.csv`: 33 rows, `OF-XXXX-01` to `-33`.
- `proposed-type-rows-compania-castilla-2026-12-01-organizational_forms.csv`: one row.
- This file.
- `LOGBOOK-DRAFT-compania-castilla-2026-12-01.md`.
- `COMMIT-MSG-compania-castilla-2026-12-01.txt`.

**Ordering held.** Every cell was fixed, and the fragment written, before anything about the matrix was computed: new values, neighbours, coverage. Two things were read before fixing the cells, for format only:

- the `confidence`/`articulation`/`source_ref`/`source_read` conventions of existing `.NR` and `.NA` rows, counted without values;
- the `cooccurs_with` fill of the type file.

**Image checks.** Every page of the chapter, printed pp. 25–46 = full-copy PDF pp. 42–63 (bundle PDF pp. 1–22), was read against the page image at 250 dpi. That covers the *Sumario* (pp. 25–29) and all fifty paragraphs. The faded first lines of p. 40 (end of §30) were re-rendered and read at 400 dpi with contrast enhancement. So was the first block of p. 38 (§25). Offset confirmed: printed = full-copy PDF − 17 on every page, from the running heads.

The transcription agreed with the images throughout, with one divergence. §25 reads «comunicarla con **las** demas» on the image, where the transcription has «con **los** demas». It is a printer's slip without effect on sense, and the quotations follow the image. All 57 distinct quotations used in the fragment and the instance file were checked by script as substrings of the transcription, with that one image correction applied. Every one carrying a cell was then read on the page.

**Base case and a caveat the scope did not anticipate.** The cells code the rule that holds absent a pact (README; the `mudaraba`/`qirad` convention). But Hevia puts **merchant custom between pact and law**. Where the pact is unknown, the company follows the custom of the region, or among merchants their custom: «Sino consta del pacto con que se celebrò la compañia, se entiende ser celebrada, segun la costumbre de aquella region entre los que no son mercaderes: y entre los que lo son, segun la costumbre dellos» (§14, p. 34 [PDF 51]). The statutory division is stated «No auiendo pacto, ni costumbre» (§15). The row therefore codes the rule absent pact **and** custom. Any cell could be displaced by a local mercantile custom this source does not state. The type row says so.

## 1. What was coded, and on what evidence

All 33 characteristics. **21 substantive, 9 `.NR`, 3 `.NA`.** All substantive cells rest on `primary-normative` passages of Hevia, quoted in the cell notes in the transcription's spelling and checked on the page. `source_lang` is `es` throughout.

| char  | value               | conf   | art.            | rests on                                                                                                                  |
|-------|---------------------|--------|-----------------|---------------------------------------------------------------------------------------------------------------------------|
| `LP2` | 0                   | medium | articulated     | §33: dominion and possession of capital and gains belong to the contributor «por la parte que le toca»                    |
| `LP3` | P                   | low    | articulated     | §30: sued «en nombre de la compañia» through the administrator; §31: partners sue each for his share                      |
| `AP2` | 0                   | medium | articulated     | §33: a partner's creditor executes on his share during the company; §37: a member may renounce and end it                 |
| `TS1` | 0                   | high   | articulated     | §34: death ends the company as to all; §3: heirs do not succeed absent stated exceptions                                  |
| `TS3` | 1                   | medium | articulated     | §37: renunciation against the others' will, with damages                                                                  |
| `CI1` | several-accounts    | low    | analyst-imposed | §§13, 23, 33, 15, 48: each contribution remains its contributor's; pulled by §§29, 46, 47 («caxa comun», «bienes comunes») |
| `CI2` | P                   | medium | articulated     | §12: no withdrawal during a term, «por pacto, ni sin el»; §§37, 40: exit by renunciation and on death                     |
| `CI3` | 0                   | high   | articulated     | §39: no cession of the company right against the others' will                                                             |
| `CI4` | 0                   | high   | articulated     | §39: the right is tied to «la fe, è industria del compañero»                                                              |
| `CI5` | segregated          | medium | articulated     | §§25–26, 19: company money distinct from own; other business and its gains the partner's own                              |
| `LR2` | coupled             | high   | articulated     | §§15–16, 18                                                                                                               |
| `LR3` | 1                   | high   | articulated     | §15 equal or proportional shares; §11 leonine company void                                                                |
| `LR4` | 0                   | high   | articulated     | §26: a partner's other business is not pooled; pooling by pact only with loss participation                              |
| `LR6` | symmetric           | medium | analyst-imposed | §§13, 15, 12                                                                                                              |
| `MG1` | contract            | high   | articulated     | §§2, 10                                                                                                                   |
| `MG2` | collective          | low    | analyst-imposed | §§2, 27, 32, 45                                                                                                           |
| `MG4` | private-contract    | high   | articulated     | §§2, 4                                                                                                                    |
| `FP1` | commercial-profit   | high   | articulated     | §§1, 4                                                                                                                    |
| `CF1` | P                   | low    | articulated     | §§13, 15, 30, 45: administering and non-administering partners; money-and-industry admitted, not required                |
| `CF2` | 0                   | medium | articulated     | §13: loss of the money stays with its owner absent custom or express pact; §12: safe-capital pact void                   |
| `CF3` | multilateral        | medium | articulated     | §2 «dos, tres, ò mas»; §34                                                                                                |

`.NA`: `AP4` (no founder), `LR5` (`LR4`=0), `MG3` (`MG1`=contract).

The paragraph-level evidence is in `INSTANCE-CHARS`. The paragraphs are parts of one statement of law, and no cell is a count over them. Paragraphs pull against the coded value in three cells, and each pull is in that cell's notes and in the instance file:

- `CI1`: §§29, 46, 47 against §§13, 23, 33.
- `CF2`: §15 against §13.
- `AP2`: §34 (a partner's *quiebra* does not end the company) against §33.

**Per-component coverage** (substantive / total), declared sets only:

| component            | coded | of |
|----------------------|-------|----|
| legal-personality    | 2     | 3  |
| entity-shielding     | 1     | 3  |
| owner-shielding      | 0     | 2  |
| outcome-coupling     | 2     | 2  |
| loss-sharing         | 2     | 2  |
| risk-pooling         | 1     | 2  |
| capital-lock-in      | 1     | 1  |
| transferable-claims  | 2     | 2  |
| perpetual-succession | 2     | 4  |
| none (description)   | 8     | 12 |

**Owner-shielding learned nothing**, and not for want of evidence. The text's liability rule falls outside the locator; see answer 4.

**What the row adds, computed after the cells were fixed** (scratch copy of `data.csv` with the fragment appended):

- **No new value-instance in any column.** Every substantive value already had instances.
- `CI5`=segregated gets its second instance (before: segregated 1, commingled 3).
- `CI1`=several-accounts gets its fourth.
- `CI3`/`CI4`=0 are the first values on these two cells for a general commercial partnership. `compagnia` and both Antwerp rows are `.NR` there. That is a new case, not a new state.
- The row is identical to no other form on `legal-personality` (`.NR`/0/P) or on `perpetual-succession` (0/`.NR`/1/`.NR`).
- On `capital-lock-in` it reads with both Antwerp rows (P).
- On `outcome-coupling` and `risk-pooling` it sits in the large modal groups.

These are coverage observations on declared sets, not similarity claims.

## 2. What could not be coded, and why

Every `.NR` below rests on the whole chapter, and **every page image was read** (pp. 25–46 [PDF 42–63]).

- `LP1` `.NR`: the text never asks whether the company is a person. Its rules on ownership (§33) and suit (§§30–31) are coded where they belong, in `LP2` and `LP3`. Inferring personhood from them would be the analyst's question, not the text's.
- `AP1` `.NR`: no paragraph ranks company creditors against a partner's personal creditors in company goods. §33 lets a personal creditor execute on the partner's share during the company, which says nothing of rank. §46 pays company debts «del comun della, antes de su diuision», which orders the partners among themselves at partition. §33 cross-cites Hevia's own *Curia Filipica*, 2.ª p., §11, n. 6. A ranking rule may sit there; it is not in this chapter.
- `AP3` `.NR` and `LR1` `.NR`: the text states the liability rules for the non-administering partners. It does not state the extent of the administering partner's own exposure, and the locator asks about him. See answer 4. §30 says he alone «es obligado, y puede ser conuenido en nombre de la compañia, y por ella, y no en el suyo propio, ni por el». That states the capacity in which he is sued, not whether his own estate answers beyond his stake.
- `TS2` `.NR`: three durations are offered and none is the default: «por cierto tiempo, ò por toda la vida» (§3), or until the business is done (§41). The split test fails, because the choice turns on each contract at every date.
- `TS4` `.NR`: no internal-decision rule; terms are set and varied by pact.
- `FP2` `.NR`: revenue-farm companies (§3) and companies of jurisdictions (§23) are named, but neither is the merchant company, and franchise-as-property is not addressed.
- `FP3` `.NR`: not addressed.
- `FP4` `.NR`: the company is contracted by bare consent, even tacitly (§2), and a public instrument is optional (§§17, 44). Registration with any authority is never mentioned. Coding 0 would read the absence of a validity formality as the absence of a register.

## 3. Priors falsified

Quoted verbatim from `PRIORS-compania-castilla-2026-12-01.md`.

- «- `CI1` capital structure: `common` (0.7), `.NR` (0.2). Contributions form a common stock. Capital held as distinct shares would give several-accounts.» **Falsified**, at low confidence. The text keeps each contribution the contributor's absent custom or express pact (§§13, 23, 33), and the cell is `several-accounts`.
- «- `AP2` liquidation protection: `.NR` (0.6), `P` or `0` (0.4). Needs the creditor limb; I expect only the members' limb (renunciation, partition) to be stated.» **Falsified.** The creditor limb is stated, in both §33 and its *Sumario* line: a partner's creditor has execution on his share «durante ella».
- «- `LP3` capacity to sue: `.NR` (0.6), `0` (0.3). Suits between partners (*pro socio*) are not the entity suing. A rule that the company sues or is sued in its name, or through its administrator as such, would move it.» **Falsified, on the condition I named.** §30 has the company sued «en nombre de la compañia» through its administrator, so the cell is P.
- «- `AP3` owner shielding (labour-party, else members): `0` (0.65), `.NR` (0.3). A rule that non-contracting partners are bound beyond their contribution gives 0; a rule confining a partner's exposure to his contribution would falsify.» **Falsified in substance.** The text confines the non-administering partners' exposure to their stake (§30, «sino solo por el puesto que puso en la compañia»). The cell is `.NR` only because the labour-party locator asks about the administrator.
- «- `LR1` liability extent: `unlimited-joint` (0.45), `unlimited-several` (0.35), `.NR` (0.2). Solidary under mercantile doctrine against *pro parte* under Roman/Partidas default; I expect the text to discuss both and may have to choose by which it states as the rule for merchants.» **Falsified.** Solidary liability appears only in named cases: pact, two partners each trading in a different town, one partner put in charge by the others (§29). The default is *pro parte*, and the non-administering partners are limited to their stake (§30). Neither answers the labour-party locator, so the cell is `.NR`, my lowest-weighted value.
- «Later mercantile doctrine, drawing on the Genoese Rota *decisiones de mercatura* (1582) and Italian commentators, made partners trading under a common name liable *in solidum* to company creditors (medium-low that Hevia states this; low on which *decisiones*).» **Falsified as a general rule for this text.** Hevia cites the Genoese *decisiones* 14, 15, 30 and 161 for solidary liability only in the named cases of §29.
- «- `TS2` venture horizon: no firm expectation; `fixed-term` (0.35), `single-venture` (0.3), `open` (0.2), `.NR` (0.15).» My modal value is **falsified**; the cell is `.NR`, my lowest weight.
- «- `CI5` segregation from holder's capital: `.NR` (0.55), `segregated` (0.35). A rule that a partner who uses company money in his own business restores it with interest or profit would give segregated.» **Modal falsified**, cell segregated. The evidence is not the one I named. It is §25 (company money against «su propia pecunia») and §26 (other business his own), together with §19, where a partner who trades in a forbidden place keeps the gain and owes interest.
- «I expect almost nothing on entity-level attributes (personhood, registration, transferable shares, franchise), because a sixteenth-century civilian treatise frames the *compañía* as a contract between persons, not as a thing.» **Partly falsified.** Personhood, registration and franchise are indeed absent. But transferability is ruled (§39), suit in the company's name is ruled (§30), and creditor execution on a share is ruled (§33).
- Not anticipated anywhere in the priors: the merchant-custom layer of §14, and the administering/non-administering distinction that carries the liability rules (§30).

Confirmed, for the record: `LP1` `.NR`, `LP2` 0, `TS1` 0, `TS3` 1, `CI2` P, `CI3` 0, `LR3` 1, `LR4` 0, `MG2` collective, `CF1` P, `CF2` 0, `CF3` multilateral, `FP4` `.NR`, «I expect the row to add few or no new value-instances to any column».

## 4. Characteristics that did not fit the evidence

1. **`AP3` and `LR1`: the labour-party locator excludes the text's liability rule.** Hevia's rule is about the partners who do **not** administer: «Y qualquiera de los [demas] compañeros, por si mismo no es obliga[d]o, ni pue[de] ser conuenido, sino solo por el puesto que puso en la compañia» (§30, p. 40 [PDF 57], after Decio, Ancarano and Alexander). That is limited liability for the capital partners of an ordinary *compañía*, in the default, with no pact and no separate form. Because `CF1`=P, the locator fallback points both cells at the administering partner, about whom the text is silent on extent. The finding therefore sits in two notes and no cell.

   This is the asymmetry the `AP3` definition already names for the commenda (Harris's «asymmetric owners' shielding»). The locator was chosen on purpose, and I have not proposed a change. But this row is the clearest case so far in which the capital party's shielding is the text's own explicit rule, while the labour party's exposure is silent.

   If `CF1` were coded 0, the locator would fall back to members, and the members are not alike here, so there would still be no single value. Any comparison on the owner-shielding set must say that this row's `.NR` hides a positive rule.
2. **`CI1`: pro-indiviso co-ownership of one stock.** The text keeps ownership of each contribution with its contributor (§33, «por la parte que le toca»), and the money sits in a «bolsa, ò caxa comun» (§29). The definition's «ownership halves within it» seems to cover this, which gives `several-accounts`. But if pro-indiviso shares of one merged stock count as «common», most partnerships read `common` and the row moves. This needs a ruling on how co-ownership by shares is coded, not a new value.
3. **`TS2`: a duration set by contract.** The vocabulary asks for the intended duration, and the law leaves it to the contract (term, life or business), giving no default. `.NR` here is a result about the form, not a gap in the source.
4. **`LP3`: suit through a representative in the company's name.** The value set has no state for «sued as a company through its administrator, but suing only as partners». P is the nearest structural state (one limb present, one absent), and confidence is low. The `.NR`/0 alternative is in the note.
5. **The base-case convention against a custom layer** (§14). The convention «rule absent pact» assumes two layers, pact and law. This text has three: pact, then custom, then law. The cells code law absent both. That is not a defect of any characteristic, but the convention should say which layer a juristic row codes when the source names custom.

## 5. Dependence and well-formedness problems noticed and not repaired

- **`AP3` under `CF1`=P asks about one party only.** When the source's rule concerns the other party, the column records silence. This is a locator choice (logbook 1, 2026-08-18), not a conflation, and I do not propose a characteristic. I record it because it decides what the owner-shielding component can see for every form with a managing partner and capital partners.
- **`agent-loss-exposure` group**: `AP3` `.NR`, `LR1` `.NR`, `CF2` 0, `LR6` symmetric. `check_dependence.py` reports the row as separating within the group, but two of the four members are `.NR`. The separation therefore runs via missing tokens and is weak, as the script says.
- **`capital-immobility`**: `AP2`=0 with `CI2`=P, the same pair as `compagnie_antwerpen_1608`. That is consistent with `AP2`'s creditor limb doing the separating work, as its definition says it should.
- **`legal-personhood`**: `LP1` `.NR`, `LP2` 0, `LP3` P. This separates the three as the definition allows. The P on `LP3` beside a 0 on `LP2` is a substantive separation inside the group, resting on §§30–31 against §33.
- **Instance level, invisible to `check_dependence.py`**: §15 (losses divided by stakes, industry counted) and §13 (loss of the money stays with its owner) bear on `CF2` and `LR3` in different directions. The row reconciles them as division of trading outcome (§15) against loss of the contributions themselves (§13). A reader who took §15 as governing would read `CF2`=P. The pull is recorded in `INSTANCE-CHARS`.
- **Well-formedness of `CI1`**: see answer 4.2. The definition may be asking two questions, how the stock is held and who owns the shares in it, for forms without legal personality.
- **Reference not registered**: Hevia 1629 has no row in `references/works.csv`. The transcription head gives Zotero `PUWHPTGJ` (attachment `PDH5KA48`), and `B2PVIY3V` for the 1617 work. I could not verify these; register them before application, or `check_citations.py` will fail.
- **Bundle defect**: a byte-identical copy of the source sat in `HistorEE_codebooks/records/` (disclosed in the priors, §1.5). It was not opened.

Checks run on a scratch copy outside the bundle (the repo's `data.csv` and type vocabulary, with the fragment appended under temporary ids `OF-0951` to `OF-0983`):

- `frictionless validate`: VALID.
- `check_dependence.py`: 0 problems.
- `check_vocabularies.py`: valid, all values within `allowed_values`.
- `check_quotations.py`: 0 errors.
- Hand sweep of `value` against `allowed_values`: no violations.
- All CSVs written with LF line endings.

Nothing was run inside the bundle except reads, hashes and listings.

## 6. What to acquire next, and which cell it would move

1. **Hevia's *Curia Filipica*, 2.ª parte, §11, n. 6**, which §33 cross-cites for execution by a partner's creditor during the company. It may rank company creditors against personal creditors, which would move **`AP1`** from `.NR`, and could qualify **`AP2`**.
2. **Morquecho, *De divisione bonorum*, lib. 2, cap. 4 (nn. 3, 19–21, 27)**, Hevia's authority for §§29 and 31, with **Decio, cons. 510**, and **Angelo on l. *eandem*, D. *de duobus reis***, his authorities for §30. Together they say whether the administering partner's own estate answers company creditors beyond his stake. That would move **`AP3`** and **`LR1`** off `.NR`, and confirm or reverse **`LP3`**=P.
3. **Partidas 5.10 with Gregorio López's gloss** (ll. 4, 10 gl. 5, 11, 14), read directly. It would raise or lower confidence on **`CF2`** (the «varias opiniones» on loss of capital and industry), **`TS3`** and **`CI2`** (renunciation and the one-year rule), and **`CI1`** (whether the contributions are communicated). These are Hevia's sources, so they test his compilation, not the law independently.
4. **The Genoese Rota *decisiones de mercatura* 14, 15, 30, 161**, for the solidary cases of §29. They would bear on **`LR1`** if the census ever codes it on a members locator.
5. **A statement of Castilian merchant custom**, which §14 puts ahead of the statute: consulado ordinances of Burgos, Seville or Bilbao that touch the *compañía*. That is the layer this row cannot see. It could move any cell coded here, **`FP4`** (registration) and **`LR1`** above all, and it would be a separate source class (ordinance), not doctrine.

---

**Record frozen.** Once these files were committed to `proposed-of/`, nothing in it was changed.
