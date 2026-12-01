# Priors — compania-castilla-2026-12-01 (first coding of `compania_castilla`)

Filled as a copy of `PRIORS-TEMPLATE.md` **before anything in `sources/` was opened**. A directory listing of `sources/` was made and is declared in §1.3.

- Filled by (model identifier and effort): `claude-opus-5-5`, effort `high`.
- Finished at (UTC): 2026-12-01T06:10Z (approximately; `date -u` returned 2026-12-01T06:06:37Z when writing began).
- Files read before writing this: bundle `README.md`; `PRIORS-TEMPLATE.md`; `HistorEE_codebooks/CLAUDE.md`, `CONTRIBUTING.md` (whole), `CHARACTER-CODING.md`, `EDITING-CSV.md`; `vocabularies/organizational_form_characteristic.csv`, all 33 rows, every definition in full (the entity-locator block, identical on LP1, LP2, LP3, AP1, AP2, MG4, FP2, FP4, read once in full on LP1–AP2 and confirmed identical by script on the others); `vocabularies/organizational_form_type.csv`, the code/name/tradition/period columns of all 46 rows and the `key_source` of `compagnia`, `mudaraba` and `compagnie_antwerpen_1608` (first 1,500 characters each); `datasets/organizational_forms/datapackage.json`, field names, constraints and descriptions; the header and `type_id` set of `datasets/organizational_forms/data.csv` (no cell values read from it); the nine committed `views/organizational_forms--*.md`, matrices and form lists, read as files (no script run); term-sweep hits listed in §1.3 and §1.5. Nothing was run that writes into the bundle.
- Skills loaded: `code-a-form` (loaded after the doctrine files, before this file was written). `run-a-coding-batch` was not loaded; only its one-line description was in context.

## 1. Exposure, disclosed before any source is opened

### 1.1 Context at start

- The chat opened with the standard memory snapshot: the user profile (financial historian, Hokkaido; research on East Asian and Eurasian financial technologies; the two books), stored preferences on style and output, and a memory listing of file paths with one-line descriptions. Among the descriptions, `/areas/historee.md`, `/areas/clearing-and-settling-the-realm.md` and `/areas/erc-application.md` name the project but nothing in any description concerns Castile, the *compañía*, Hevia Bolaños or Seville. **No memory file was opened.**
- Skill descriptions for the session were in context, including `code-a-form` and `run-a-coding-batch` (descriptions only, until `code-a-form` was loaded).
- The chat is **not** inside a claude.ai Project (the system context states the user is outside any project).
- Not opened or used: the live repository, the live vault, `ZoteroFiles`, any other `_blind-*` or `_work-*` folder, Zotero, Google Drive or any other connector, the web, past-chat search, memory files. The only device folder requested and granted was `~/GitHub/_blind-compania-castilla-2026-12-01`.
- Nothing about Castilian partnership law, Hevia Bolaños or Seville companies from any of the forbidden sources was in context at the start.

### 1.2 Training

Recalled from general training, not from any source in this bundle. Confidence given per item; none of it will be used as evidence for a cell.

- **Partidas 5.10** is the title on *compañías* «que facen los mercaderes e los otros omes» (high). It defines the *compañía* as an association of two or more made with the intention of gain (medium on the wording, high on the substance). It allows unequal shares by agreement and equal shares absent agreement (medium). It voids a pact giving one partner the gain and the other the loss, the Roman *societas leonina* (high). It treats a partner who brings only *industria* (labour, skill) as a partner (medium-high).
- **Duration and exit in the Partidas and the *ius commune*** (D. 17.2, *pro socio*): the *societas* ends by the death of a partner, and heirs do not succeed absent pact, with an exception for companies farming the king's revenues (medium on the Castilian exception, high on the Roman rule). It ends by renunciation, which is allowed but not in bad faith or untimely, the renouncer then answering for the loss (*socium a se, non se a socio liberat*) (high for Roman law, medium for the Partidas wording); by expiry of the term or completion of the business; by confiscation or ruin of a partner (medium).
- ***Socius mei socii meus socius non est*** (D. 17.2.20): a partner cannot introduce a third into the company without the others' consent, though he may share his own portion with a third, who does not become a partner of the others (high for Roman law; medium that the Partidas or Hevia say it).
- **Liability.** In Roman law and, I believe, in the Partidas, a partner who contracts binds himself, and the others are bound only where the contract was authorised or for the company's benefit, and then *pro parte* rather than *in solidum* (medium). Later mercantile doctrine, drawing on the Genoese Rota *decisiones de mercatura* (1582) and Italian commentators, made partners trading under a common name liable *in solidum* to company creditors (medium-low that Hevia states this; low on which *decisiones*).
- **Internal standards**: a partner answers for the diligence he uses in his own affairs (*diligentia quam suis*) (high, Roman); a partner condemned to another partner enjoys the *beneficium competentiae*, condemned only in what he can pay (high Roman; medium Castilian reception). Actions are *pro socio* and, for partition, *communi dividundo* (high).
- **Capital and industry.** A recurrent doctrinal dispute: where one partner brings money and the other industry, whether at dissolution the capital returns first to its contributor or is part of the common stock divided between both, and whether capital lost by fortuitous case falls on its owner alone (medium that the dispute exists; low on Castilian majority opinion). I do not recall Hevia's position.
- **Kinds of company**: the universal company of all goods (*omnium bonorum*), the company of gains, and the singular company of a particular business or thing (high for the *ius commune* typology; medium that Hevia follows it).
- **Gregorio López** glossed the Partidas (Salamanca 1555) (high). I recall no specific gloss on 5.10 (none).
- **Hevia Bolaños**: Juan de Hevia Bolaños, Asturian, active in Lima; *Curia Philipica* (Lima 1603) on procedure; *Labyrintho de comercio terrestre y naval* (Lima 1617), later reprinted as the second part of the *Curia filipica*; died 1623 (high on the outline; the bundle README confirms Lima 1617, the 1629 reprint and his death in 1623). His attribution has been doubted in the literature (low; I do not recall the argument). I recall nothing of the structure or content of the chapter on *compañeros* beyond the general doctrine above (none).
- **Creditor priority** (company creditors against a partner's personal creditors in company goods) in Castilian doctrine: I recall later doctrine and the eighteenth-century commentators (Casaregis) ranking company creditors first, but nothing specific to the Partidas or Hevia (low).
- **Registration**: I recall that Castile required no registration or public deed for an ordinary *compañía* before the Bilbao Ordinances of 1737 and later codification, though notarial deeds were usual in practice (low-medium).

### 1.3 The bundle

- `sources/` was **listed, not opened**: it holds `Hevia-1629-cap3-PDF42-64.pdf` (5,130,447 bytes, sha256 `67660a8e…` truncated in this file) and `TRANSCRIPTION-hevia-1629-cap3-2026-12-01.md` (46,873 bytes, sha256 `6a51b53b94…`-prefix `6a51b53b`).
- `organizational_form_characteristic.csv`: the 33 characteristics, locators and applicability rules. What bears on this form: `AP3`, `LR1`, `CF2` take the labour-party locator where `CF1` is 1 or P, members otherwise; `AP4` is `.NA` where there is no founder; `MG3` applies only where `MG1=membership`; `LR5` is `.NA` where `LR4` is 0; `CI3`→`CI4` dependence; `AP2`'s increment over `CI2` is the creditor limb; `AP1`'s entity creditors are third parties who dealt with the arrangement (ruling of 2026-10-13); `LR3` codes a share against a fixed claim; `LR4` counts pooling of members' separate outcomes, not division of one venture's outcome; `CF2` has an evidence rule (a duty to restore capital is not evidence; silence on risk is a question of default law and stays `.NR` in an act).
- Committed views: the nearest existing forms are the general partnerships `compagnia` (Florentine) and `compagnie_antwerpen_1582` / `_1608`, which read `LP1–LP3` 0/P/.NR, `AP3`=0, `LR1`=unlimited-joint (view code 0), `LR2`=coupled, `LR6`=symmetric, `TS1`=0 for Antwerp and 1 for `compagnia`, `TS3`=1 for Antwerp; `AP1`=1 for all three; `CI2`=P (Antwerp) and .NR (`compagnia`); `CI3`/`CI4` .NR on all three. The Islamic juristic rows (`mudaraba`, `qirad`) are the precedent for coding a default rule from doctrine.
- `organizational_form_type.csv` has no Castilian *compañía* row. It has `asiento_averia` (Spanish, 17c) and the umbrella `nacion_cofradia` (Spanish, Habsburg, uncoded in this view).
- `datapackage.json` (v0.13.0): `source_lang` enum includes `es` and `la`; `articulation` is `articulated|analyst-imposed`; `coder_model`/`coder_effort` required on `ai` rows.
- Vault (`myfoamrepo/`): a term sweep for *Hevia*, *Curia fil*, *Labyrint/Laberint*, *Partida*, *Gregorio L*, *D. 17.2*, *pro socio* returned **no hits**. *compañía/compania* returned archive notes (AHPS, AGI, AHN, Cádiz, Bilbao, Real Chancillería de Valladolid) and the *asiento de avería* notes, none stating Castilian partnership doctrine. Read lines: the AGI note says the *bienes de difuntos* files show «whether partnership creditors were paid ahead of heirs and personal creditors»; the Valladolid note says *compañías* reach the Chancillería on appeal; the Bilbao note calls the 1737 Ordinances «a codified statement of the law of *companias*». The opening of `notes/Martinez Gijon on the comenda in Spanish law.md` was read: it concerns the Catalan comanda, not the *compañía*.

### 1.4 Leaks the operator knows of

Acknowledged as listed in the template: the Seville notarial example in `CONTRIBUTING.md` §3 (Martínez Gijón 1970, ten Seville deeds 1516–1550), which concerns practice; the «2 of 3: docs 3, 9 = 0; doc 8 = P» example in `code-a-form`, which I read on loading the skill; and that the transcription was made by a reader who had studied this doctrine.

### 1.5 Leaks you found

1. **A byte-identical copy of the source transcription sits in the repository working copy, outside `sources/`**: `HistorEE_codebooks/records/TRANSCRIPTION-hevia-1629-cap3-2026-12-01.md` (46,873 bytes, mtime 05:48 against 06:01 for the bundle's own files). It was seen in a recursive file listing. I did **not** open it. I ran `sha256sum` on it alongside `sources/`, which reads its bytes without displaying them: both hash `6a51b53b…`. Its content is unknown to me. A later term sweep was run with `--exclude='TRANSCRIPTION-hevia*'`. One earlier repo-wide `grep -ril` that would have included it was **refused by the session's permission layer before running**, so nothing from it entered context. The operator should remove this copy from future bundles: a coder that greps the repo for the form's terms would read the source before the priors.
2. **The withheld form is named in the bundle**: `logbook/1` (line 11) and `logbook/4` (rows `compania-sevilla-operator-2026-11-19` and `compania-sevilla-coding-2026-11-19`) name `compania_factoria_sevilla`, coded blind on 2026-11-19 from the ten Martínez Gijón 1970 deeds, with «MS's ruling on doc. 8's loss clause» and «`CF2` counts over 30 cells». `logbook/1` says its 33 cells were the first reviewed by MS. The vault MOC `MOC - HistorEE.md` carries an emptied heading «Notes — Seville compañía y factoría (2026-11-19)». Combined with the `code-a-form` example (doc 8 = P), this suggests that the Seville practice row's `CF2` (or another cell) was coded from a split of docs 3, 9 and 8. I read no cell of that row; it is absent from the bundle's `data.csv` and views.
3. **`logbook/5`** lists «Hevia Bolaños» among «ordinances and doctrine» found in the Carrera de Indias sweep of 2026-11-18. It says nothing of the text's content.
4. `logbook/2` line 539 and `logbook/1` line 250 (read as grep hits) concern the Antwerp *compagnie* («blindaje débil como fuerte para las compañías»), not Castile.
5. The `code-a-form` skill names «the Seville batch» as the occasion of the instance-file rule.

None of these tells me what Hevia's chapter says. Item 2 tells me the census has a practice row for Seville companies whose values I do not know.

## 2. The source as a whole, before you read it

I expect a chapter of the *Labyrintho* on *compañeros* to be a compilation in numbered paragraphs, each a proposition of law with marginal authorities (Partidas 5.10, Gregorio López, Baldus, Bartolus, the Genoese Rota, Spanish jurists such as Covarrubias, Molina, Salgado or Matienzo). The likely order:

- definition and the consensual nature of the contract;
- kinds (universal of all goods, of gains, singular);
- contributions of money and industry;
- shares of gain and loss, equality absent pact, the void leonine pact;
- capital and industry: return of capital, fortuitous loss;
- administration, diligence and fault, use of company money for oneself;
- accounts and expenses;
- obligations to third parties and the liability of the non-contracting partners;
- renunciation and dissolution: death, term, business completed, ruin;
- heirs;
- *beneficium competentiae*;
- actions and procedure between partners.

I expect it to state defaults and the pacts that vary them explicitly, often in the form «salvo si otra cosa se pactó» or «aunque se pacte», with exceptions keyed to doctrinal authority and with disagreement among doctors reported («según algunos … pero lo contrario es más cierto»). I expect almost nothing on entity-level attributes (personhood, registration, transferable shares, franchise), because a sixteenth-century civilian treatise frames the *compañía* as a contract between persons, not as a thing. I expect the universal company to take several paragraphs, as the README's §§5–9 implies.

## 3. How you will turn a normative text into cells

- **The cell codes the rule for the singular company that holds absent a pact.** A rule is a default where the text states it as the law's own position, or as what holds where the parties said nothing («no habiendo pacto», «si no se declaró»). A pact is admissible where the text says the parties may agree otherwise or reports a pact as valid; it is void where the text says it does not hold («no vale», «es nulo»). Admissible and void pacts go to `notes` and never move the cell.
- **Exceptions.** Where the text states a rule and a narrower exception that applies without any pact (by operation of law: a kind of company, a cause of renunciation, a category of creditor), the cell codes the general rule; the exception goes to `notes`. Where the exception is the only rule stated for the singular merchant company, the exception is the rule for the row. Where rule and exception are of equal standing within one arrangement (one limb present, one structurally absent), that is `P`. It is not `P` because doctors disagree.
- **Disagreement among doctors.** Where Hevia reports opinions and takes a side («lo más cierto», «se ha de seguir»), the cell codes his side, with confidence lowered and the other opinion in `notes`. Where he reports a dispute without deciding, the cell is `.NR`, with the dispute recorded in `notes`; the vocabulary's `mixed` exists only on `FP1`.
- **Paragraphs that pull different ways.** They are parts of one statement of law, not instances to count. I will first ask whether they speak to different kinds of company (universal against singular), different relations (partners *inter se* against third parties) or different moments (during the company against at dissolution). Most apparent conflicts should dissolve on one of these. Where one survives, I code the paragraph that speaks to the singular company and the default, say so in the cell's `notes` and in the coding notes, and lower confidence.
- **Universal-company paragraphs** are evidence for a cell only where the text applies the rule to companies generally or to the singular company too.
- **Silence is `.NR`.** An attribute the text never asks (personhood, registration, franchise, entity-creditor priority) is `.NR`, never `0`, however confident general knowledge is about the answer. An attribute that follows only by implication from a stated rule is coded only where the implication is the characteristic's own question; otherwise `.NR` with the implication in `notes`.
- **Two-limb characteristics** (`AP2`, `FP2`, `FP4`) need both limbs evidenced; one limb answered and the other silent is `.NR`.
- **Marginal authorities** are Hevia's sources and cited where useful, not counted as further witnesses.
- **Image check.** Every quotation carrying a cell value and every coded absence is checked against the page image before freezing; where the image reads otherwise, the image governs.
- **Articulation.** A rule Hevia states in terms is `articulated`; a value reached by reading a stated rule through the characteristic's question is `analyst-imposed`.

## 4. Per-cell expectations

Value, confidence, and what would change it. Locator for `AP3`/`LR1`/`CF2` depends on `CF1`.

- `LP1` juridical personhood: `.NR` (0.6), else `0` (0.35). The text will treat the company as a contract between partners and is unlikely to ask the question. A statement that the company acts or owes «como persona» or is distinct from the partners would move it.
- `LP2` property in own name: `0` (0.5) if the text says company goods are common to the partners (*communio*); else `.NR`. A statement that goods belong «a la compañía» as such would move it toward P.
- `LP3` capacity to sue: `.NR` (0.6), `0` (0.3). Suits between partners (*pro socio*) are not the entity suing. A rule that the company sues or is sued in its name, or through its administrator as such, would move it.
- `AP1` entity shielding weak: `.NR` (0.55), `1` (0.35). A rule preferring company creditors over a partner's personal creditors in company goods would make it 1.
- `AP2` liquidation protection: `.NR` (0.6), `P` or `0` (0.4). Needs the creditor limb; I expect only the members' limb (renunciation, partition) to be stated.
- `AP3` owner shielding (labour-party, else members): `0` (0.65), `.NR` (0.3). A rule that non-contracting partners are bound beyond their contribution gives 0; a rule confining a partner's exposure to his contribution would falsify.
- `AP4` separation from founder estate: `.NA` (0.95). No founder endowment.
- `TS1` perpetual succession: `0` (0.8). Death dissolves; heirs do not succeed absent pact. A rule that the company continues with heirs by law would move it.
- `TS2` venture horizon: no firm expectation; `fixed-term` (0.35), `single-venture` (0.3), `open` (0.2), `.NR` (0.15). The scope («a particular business or thing») leans to single-venture, but the default may be that the company lasts as agreed or for life.
- `TS3` revocability: `1` (0.5), `P` (0.35). Renunciation at will, but not fraudulently or untimely. If untimely renunciation is void or the term binds, P.
- `TS4` mutability of purpose: `.NR` (0.85).
- `CI1` capital structure: `common` (0.7), `.NR` (0.2). Contributions form a common stock. Capital held as distinct shares would give several-accounts.
- `CI2` capital lock-in: `P` (0.5), `0` (0.25), `1` (0.2). Capital is retrievable by renunciation, constrained by timing and term.
- `CI3` transferable interest: `0` (0.45), `P` (0.3), `.NR` (0.25). *Socius mei socii* rule. A partner may share his portion with a third without making him a partner, which could argue for P.
- `CI4` depersonalised interest: `0` (0.5), `.NR` (0.45). Follows CI3; never higher than CI3.
- `CI5` segregation from holder's capital: `.NR` (0.55), `segregated` (0.35). A rule that a partner who uses company money in his own business restores it with interest or profit would give segregated.
- `LR1` liability extent: `unlimited-joint` (0.45), `unlimited-several` (0.35), `.NR` (0.2). Solidary under mercantile doctrine against *pro parte* under Roman/Partidas default; I expect the text to discuss both and may have to choose by which it states as the rule for merchants.
- `LR2` outcome coupling (decision-maker): `coupled` (0.85).
- `LR3` profit-and-loss sharing: `1` (0.95). Leonine pact void.
- `LR4` risk pooling: `0` (0.6) for the singular company, `.NR` (0.3). The universal company may pool, but is out of scope.
- `LR5` pooling correlation: `.NA` (0.6), following `LR4`=0.
- `LR6` coupling symmetry: `symmetric` (0.75). An industry partner who shares gains and bears no capital loss would argue upside-only for the labour party, but the locator is the decision-maker and the column records the form's managing party.
- `MG1` entitlement basis: `contract` (0.9).
- `MG2` governance mode: `collective` (0.5), `single-principal` (0.25), `.NR` (0.25). A default that each partner may administer, or that the majority decides, gives collective; a default that one administers gives single-principal.
- `MG3` entry restriction: `.NA` (0.85), following `MG1`=contract.
- `MG4` authorization source: `private-contract` (0.85).
- `FP1` purpose orientation: `commercial-profit` (0.9).
- `FP2` monopoly franchise: `.NR` (0.85). Revenue-farming companies might appear but are not the merchant form.
- `FP3` identity wrapper: `.NR` (0.85).
- `FP4` legibility registration: `.NR` (0.7), `0` (0.25) if the text says the contract binds by consent alone with no formality. Consent alone is not, by itself, evidence that there was no register; I would code 0 only if the text speaks to registration or public deed.
- `CF1` capital-labour asymmetry: `P` (0.5), `1` (0.2), `0` (0.15), `.NR` (0.15). The form admits a money partner and an industry partner, but this is a variant within the form rather than its structure. This is the cell I am least sure how to code under the base-case convention: the default rule is not «one supplies capital, the other labour» but «each contributes what is agreed».
- `CF2` agent bears capital loss: `0` (0.5), `.NR` (0.3), `P` (0.15). Default: capital lost by fortuitous case falls on the money partner; the industry partner loses his labour. Applicability follows `CF1`.
- `CF3` principal count: `multilateral` (0.5), `bilateral` (0.3), `.NR` (0.2). «Dos o más»: I would code multilateral only if the default is stated for several partners; a text written around two partners is weak evidence either way.

## 5. Row-level expectations

On the WP1 owner-shielding and outcome-coupling sets, I expect the row to sit with the general partnerships: `compagnia`, `compagnie_antwerpen_1582` and `_1608` (`AP3`=0, `LR2` coupled, `LR6` symmetric, `LR3`=1). On `LR1` it may separate from them if Hevia keeps the *pro parte* default (several against joint). On WP2, I expect it to sit lower than all three on legal personality and entity shielding by silence rather than by asserted absence: mostly `.NR` on `LP1`–`LP3`, `AP1`, `AP2`. That distinguishes it from Antwerp's `AP1`=1, but only by a gap, which licenses no difference claim. On perpetual succession I expect `TS1`=0 with the Antwerp rows and against `compagnia`'s 1. I expect it to resemble `compagnie_antwerpen_1582` most, as a statement of default partnership law, and the juristic rows `mudaraba`/`qirad` in method rather than values, with the difference that the *compañía* is not structurally a capital-labour contract. I expect the row to add few or no new value-instances to any column; its contribution should be a juristic Castilian case beside Antwerp's customary one.
