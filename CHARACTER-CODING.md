# Adding and coding characteristics

CONTRIBUTING §5 says schema growth is additive. That is a rule about *how* to grow the schema. This file is about *whether* to — when a new characteristic is warranted, when it is a mistake, and why the dependence columns in `vocabularies/organizational_form_characteristic.csv` exist.

The short version: **discriminating power is free, so it is worthless as a justification.** Adding characteristics until forms separate is not a finding.

## The problem, stated formally

Watanabe's **ugly duckling theorem** (*Knowing and Guessing*, 1969): given a finite set of objects and the set of all possible predicates over them, any two objects satisfy exactly the same number of shared predicates. Similarity is constant across every pair unless the predicates are *weighted*, and no weighting can be derived from the objects themselves. Classification without bias makes everything equally similar and equally dissimilar.

For a Zwicky matrix this is not an abstraction. With *k* binary characteristics there are 2^*k* possible configurations. When the number of coded forms is far below that — and it always is — every form occupies its own cell **by construction**. "These forms differ" then reports how many characteristics were used, not anything about the forms.

Systematics has fought this out at length. Rieppel's *Similarity* (2002) and *The Poverty of Taxonomic Characters* (2007) are the discipline arguing with itself about exactly this.

## Five tests before adding a characteristic

The first three can be applied from the desk. The last two cannot be applied at all without more forms.

### 1. Well-formedness — does the existing characteristic contain two variables?

Sereno (2007) decomposes a character statement into locator, variable, variable qualifier and state, and shows that most classic coding controversies are symptoms of **incomplete character statements**. If one characteristic silently asks two questions, its values are uninterpretable and splitting is *mandatory*, not optional.

Worked case: `LR2 outcome coupling` returned `coupled` for the *muḍāraba*, the *commenda* and the *ʿisqa* alike. It was bundling *is the decision-maker bound to outcomes?* with *in which direction?* — so an agent holding a call option bounded below at zero and a manager holding a debt read identically. `LR6 coupling symmetry` is the repair, not an embellishment.

### 2. Ontological dependence — is the characteristic conditional on another?

Some characteristics are meaningful only given another's state. `LR5` asks the correlation of pooled baskets, which is senseless where `LR4` says there is no pooling. Record the dependency in `applicability_on`; do not treat the characteristic as a free dimension.

Vogt (2018) is directly on this. Strong & Lipscomb (1999) and Maddison (1993) are on the associated missing-data problem, and Maddison's distinction between *missing data* and *missing characters* is the ancestor of this repo's `.NR`/`.NA` split (CONTRIBUTING §4).

**The dependency runs backwards as well as forwards.** If a child characteristic is inapplicable, that is evidence about the parent's value. `waqf_khayri` was coded `LR4=P` (partial pooling) with `LR5=.NA`; since there were no baskets whose correlation could be asked about, the `.NA` was diagnostic and the `P` was the error. `LR4` is now `0`.

### 3. Comparative-concept hygiene — whose category is this?

Haspelmath (2010) distinguishes **comparative concepts**, built by the analyst for comparison and belonging to no particular tradition, from **descriptive categories**, which are internal to one tradition and cannot be exported. Equating a descriptive category across traditions is illegitimate; comparison requires concepts defined in substantive terms available to all of them.

Several characteristics here fail this now and are flagged in the vocabulary rather than quietly fixed:

- `AP4` is written around a *founder* and a *corpus* — a waqf-shaped category, which is why it fitted the *asiento* badly and needed a note.
- `MG4=religious` for the *ʿisqa* was coded "for consistency with `waqf_khayri`", which is precisely the prohibited move.
- `FP4`'s "political authority" does not map onto a corporate minority community.

**Calling a characteristic functional does not exempt it.** Đoàn and Đoàn (2023) show French scholars classifying the Vietnamese *điển* through the categories of French security law: sale, mortgage, pledge, antichresis, *vente à réméré*. The scholars treated the local practices as full equivalents of those categories and set aside as inessential whatever did not fit (71–72). The categories were offered as functions, but they were the functions French law recognised. This is the failure `AP4` and `MG4=religious` show, made under a functionalist label. The remedy the authors propose matches this file's. Allow a *partial* functional equivalent, a practice with functions its counterpart lacks (80). And expect one local term to cover a cluster of instruments (70) that may answer a characteristic differently. In this matrix the first is a cell note. The second is the variation rule of `CONTRIBUTING.md` §4: modal state with the counts in `notes`, or a split row for a coherent variant. Never a value forced onto the whole cluster.

### 4. Discriminant validity — is it one construct or two?

Campbell & Fiske (1959) on the multitrait–multimethod matrix: whether two purported constructs are distinct **cannot be settled analytically**. You must observe cases where they come apart.

This repo has a worked instance. `AP3`, `LR1`, `CF2` and `LR6` were grouped as `agent-loss-exposure` on the argument that for bilateral capital-labour contracts they all record one fact — the agent is a debtor. Coding `asiento_averia`, which is multilateral and has no capital-labour asymmetry, separated them on substantive values: `LR1=limited` now occurs with `LR6=symmetric` *and* with `LR6=upside-only`. Limited liability does not determine the direction of exposure. One form settled what no amount of reasoning could.

### 5. Diversity budget — can you afford it?

Characteristics are paid for in forms. Marx & Duşa (2011) simulated over five million random datasets to find where configurational analysis starts returning apparently meaningful results from noise, and produced benchmark tables; their guidance is roughly **five cases per condition**. This dataset is nowhere near that and will not be soon.

Treat the benchmark as contested rather than settled — Thiem & Mkrtchyan (2024) attack the case-to-factor framing and Duşa & Marx reply in the same issue. Cite the dispute; it is more defensible and more interesting than either side.

## The declared component sets

The answer to the ugly duckling theorem is not a smaller characteristic set. It is a **declared weighting, fixed in advance**. That is what the `component` and `work_package` columns record, and it is the only thing that licenses a similarity or difference claim across forms.

Two sets, one per work package, because the project's mechanism operates on two units:

- **WP2 / Objective 2 — continuity of capital.** The application's five: entity shielding, capital lock-in, transferable claims, legal personality, perpetual succession. Thirteen characteristics. These remove the absorbing barrier from the **entity's** trajectory.
- **WP1 / Objective 1 — management of loss.** Four: owner shielding, outcome coupling, loss sharing, risk pooling. Eight characteristics. These remove it from the **individual's**.

Both sets are **comparative concepts** in Haspelmath's sense (test 3): built by this project for comparison, not categories any actor held. WP2 was declared one on 2026-08-29, WP1 on 2026-12-09 (logbook 1; `records/RULINGS-wp1-concept-and-milieu-2026-12-09.md`). WP1's components are defined by what happens to a member's trajectory, so it is more openly theory-laden than WP2, and a claim on WP1 says so.

Twelve characteristics carry `none` in both (`CI5`, split from `CI1` on 2026-10-11, is the twelfth). They are description. They may be coded as richly as the sources allow and must never enter a comparative claim.

**Rules that follow, and they are not optional:**

1. **No comparative claim runs on the full 33.** State which component set it runs on. A claim spanning both sets must say so and say why.
2. **The set is declared before the coding it will be used on**, not assembled afterwards from whatever separated well. This is the falsifiability commitment; retrospective selection destroys it.
3. **`none` is not a holding pen.** A characteristic is `none` because the theory makes no prediction about it, and moving one into a component set is a theoretical claim requiring the same justification as adding a characteristic.
4. **A facet is a filing address, not a weighting.** The two-letter prefixes (`LP`, `AP`, `TS`, `CI`, `LR`, `MG`, `FP`, `CF`) name the facet a characteristic is filed in, a rough anatomy that carries no theory. Components cut across facets: owner shielding is `AP3` and `LR1`, loss sharing `LR3` and `CF2`. No comparative claim may group, sum, count or cluster by facet, since that is an undeclared weighting. Codes are numbered in order of entry, so adjacency means nothing (`LR6` was added after `LR2`–`LR5`). Logbook 1, 2026-12-09.

5. **A similarity or distance claim uses the declared distance rule, fixed before the claim is run.** Choosing how to compare forms after seeing what a rule separates is the retrospective selection rule 2 forbids, moved from the set to the metric. Ruled by MS on 2026-12-09 (ruling 3 of `records/RULINGS-instrument-gaps-2026-12-09.md`). The rule:
   - **Scope.** Distances are computed within one declared component set, or one component, never across the full characteristic set (rule 1). The claim, the set and the forms are stated before computation.
   - **Per characteristic.** Ternary values score `1` = 1, `P` = 0.5, `0` = 0, and the distance is the absolute difference. The one ordinal, `LR2` (`coupled` | `attenuated` | `veiled`), scores 0, 0.5, 1 in that order, likewise. Nominal values score 0 if equal and 1 otherwise.
   - **Missingness.** A characteristic is left out of a pair's comparison when either form's cell is `.NR`, `.NA`, `.IL`, `.TI` or `.NV`, or has no row. Nothing is imputed.
   - **Joint absence.** In the primary rule, two `0`s count as agreement (distance 0).
   - **Weighting.** Each component in the set carries equal weight. Within a component, the characteristics compared for that pair share its weight equally. A component with no characteristic compared for the pair drops out, and the remaining components are reweighted.
   - **Coverage.** Each distance is reported with the number of characteristics and components it rests on. No distance is reported for a pair compared on fewer than half the set's characteristics; the pair is reported as not comparable.
   - **Sensitivity.** A claim stands only if its stated conclusion survives two alternatives: equal weight per characteristic instead of per component, and joint absences dropped instead of counted. A claim that fails either is reported with the failure, not without it.
   - **Milieu, for WP1 claims.** A claim on the WP1 set, or one of its components, must also hold on pairs of forms that share an `MB1` value and on pairs whose `MB1` values differ. A pair with a missing `MB1` enters neither subset, and if either subset is empty the claim says so. For a claim about one pair, the test reduces to stating whether the two forms share `MB1`; if they do, milieu is not ruled out as the explanation. `MB1` is coded only in `loss_mitigation_forms`, so a claim resting on `organizational_forms` rows states that the test could not be run there. Ruled by MS on 2026-12-09 (ruling 2 of `records/RULINGS-wp1-concept-and-milieu-2026-12-09.md`), after Fauquet (1939); see "What the sets leave out".

   The rule is Gower-type and comes from the literature on comparative datasets, not from this census's results (CBR-LRI on weighting by domain; Toossi et al. 2024 on missing values in similarity measures; logbook 1, 2026-12-09 (iii)). No code computes it yet. The first claim that needs it will implement it as a script, tested against this text.

**What the sets leave out.** Governance, meaning who decides for the fund, is in neither set: `MG1`–`MG4` are `none`, and only outcome coupling (`LR2`, `LR6`) touches the decision-maker. Standard definitions of the corporation count governance as defining (delegated management in the *Anatomy of Corporate Law*, managerial hierarchy in Harris), so this is where the census departs furthest from them. It is a choice, because the theory predicts nothing about governance mode as such, and `MG2` cannot yet express managerial hierarchy (logbook 1, 2026-09-07 and 2026-12-09).

**Milieu is in neither set either.** Fauquet (1939, 544–545) held that the primary explanation of cooperative diversity is the members' milieu, the surroundings and social group they come from, and that classification by function comes second. The census codes milieu as `MB1` (kinship, locality, occupation, confession, contract, territorial-subject), and `MB1` is `none`. This follows Fauquet's own distinction: he allowed function its place in theoretical analysis, and the component sets are an instrument of that kind, built to test what the theory predicts from mechanism, not to describe institutions. Two consequences. The census cannot claim his authority for a descriptive classification. And a similarity found on WP1 may track milieu rather than mechanism, so rule 5 tests it on pairs that share `MB1` and on pairs that do not (ruled by MS on 2026-12-09).

## What comparable datasets have learned

Two published reversals make the case for rules this repository already follows. Neither is cited for its subject matter; each is cited for what one coding decision did to a published finding. A third, older lesson comes from the first international statistics of cooperatives.

**Missing is not absent.** Whitehouse et al. (2019) used the Seshat databank to argue that beliefs in moralizing gods follow the rise of "megasocieties". Beheim et al. (2021) found that 61% (490) of the moralizing-god observations passed to the statistical tests were labelled "Unknown" in Seshat. The authors' scripts had recoded them as known absences, and the published methods did not report it. Missingness and coded absence then correlated at *r* = 0.97, so the study amounted to an analysis of where Seshat's gaps lay (accepted manuscript, 3). Run on the known observations alone, or under standard imputation, the result reversed. The authors retracted the letter, and their corrected reanalysis maintains its headline result (Whitehouse et al. 2023, 124). The lesson here does not depend on which side is right. One undocumented recoding of unknown into absent decided a finding in *Nature*. That is the conflation the separation of `.NR` from `0` exists to prevent, and the reason the rule is not open to negotiation (`AGENTS.md`, "Missing values").

**A legal coding that does not document its sources cannot be audited.** La Porta et al.'s (1998) antidirector rights index was used in more than a hundred published papers. Its variable definitions were ambiguous, and the statutes and precedents behind each value were not recorded. So claims that particular values were wrong could not be checked one by one (Spamann 2010, 469). Spamann re-collected the law for 46 countries from primary materials with local lawyers, documented every value, and coded under a written protocol. Thirty-three countries needed correction. Corrected and original values correlate at only 0.53, and three of the index's most influential claims fail on the corrected data (467, 470). The correction was a documented re-collection, not a blind one, so it supports documentation and audit-by-recoding rather than blinding as such. For this census, every cell carries a `source_ref` and a locator so that it can be audited. Definitions state their rulings so that an ambiguity is not resolved silently, case by case. And re-coding (`recodings.csv`, the blind and primary passes) is how the census audits itself, not an optional extra.

**Types break on hybrids; profiles do not.** Fauquet (1939), who headed the ILO's Co-operative Service from 1920 to 1933, met this census's problem while compiling international totals. Sorting cooperatives by function (production, marketing, credit, service) failed: more than half of them performed two or three typical operations, from foundation or as they grew, so the scheme separated "not so much between types of co-operative institutions as between types of co-operative activities" (544). Hybrid and transitional forms were the principal obstacle to comparison, and could be overcome only by conventions fixed in advance and adopted by every classifier (548). The ILO's 1934 compilation accordingly merged the national headings into four wide groups, with a residual "various" of about one per cent (547). The census takes both lessons in a form his statistics could not. It assigns no form to a type: each form is a profile of characteristics, so a society that lends, buys and insures carries all three without a choice among headings. Its conventions are the declared component sets and the distance rule (rules 1, 2 and 5). And its residual is kept at the level of the cell, as `.NV`, reported rather than forced into the nearest value. Fauquet also held that the way cooperatives federate shows how they classify themselves (549); the type vocabularies' `term` columns record a tradition's own name for a form, though not yet its own grouping of forms.

## What this means in practice

**Add forms, not features.** Tests 4 and 5 both say so, and the *asiento* demonstrated it in an afternoon: one new form falsified a dependence claim, gave the pooling facet its first variance, and exposed two characteristics as waqf-shaped.

Before opening a PR that adds a characteristic, state in the PR which of tests 1–3 it passes. If the answer is "it lets us distinguish X from Y", that is the ugly duckling theorem talking, and the answer is no.

## Running the check

```sh
python scripts/check_dependence.py [datasets/organizational_forms]
```

Enforces applicability (non-zero exit on violation); reports redundancy without enforcing, since collinearity within a declared group is the expectation rather than an error. It distinguishes separation on substantive values from separation via `.NA`, which is weaker — inapplicability is a fact about scope, not evidence that two characteristics vary independently.

Note that counting **distinct signatures** does not test redundancy: *n* forms with *n* signatures is equally consistent with total collinearity and with total independence. The test is whether the mapping between members is a function.

## References

Full records, DOI-verified, in the Zotero collection `HistorEE — coding categories and their legitimation / 6 typology and character coding`.

**Character individuation and independence**

- Sereno, P.C. 2007. Logical basis for morphological characters in phylogenetics. *Cladistics* 23: 565–587. `10.1111/j.1096-0031.2007.00161.x`
- Vogt, L. 2018. The logical basis for coding ontologically dependent characters. *Cladistics*. `10.1111/cla.12209`
- Vogt, L. 2017. Assessing similarity: on homology, characters and the need for a semantic approach to non-evolutionary comparative homology. *Cladistics*. `10.1111/cla.12179`
- Hawkins, J.A., Hughes, C.E. & Scotland, R.W. 1997. Primary homology assessment, characters and character states. *Cladistics* 13: 275–283. `10.1111/j.1096-0031.1997.tb00320.x`
- Pleijel, F. 1995. On character coding for phylogeny reconstruction. *Cladistics* 11: 309–315. `10.1016/0748-3007(95)90018-7`
- Brazeau, M.D. 2011. Problematic character coding methods in morphology and their effects. *Biological Journal of the Linnean Society* 104: 489–498. `10.1111/j.1095-8312.2011.01755.x`
- Strong, E.E. & Lipscomb, D. 1999. Character coding and inapplicable data. *Cladistics* 15: 363–371. `10.1111/j.1096-0031.1999.tb00272.x`
- Maddison, W.P. 1993. Missing data versus missing characters in phylogenetic analysis. *Systematic Biology* 42: 576–581. `10.1093/sysbio/42.4.576`
- Felsenstein, J. 1985. Phylogenies and the comparative method. *The American Naturalist* 125: 1–15. `10.1086/284325`

**Similarity and the limits of classification**

- Rieppel, O. 2002. Similarity. *Biological Journal of the Linnean Society* 75: 59–82. `10.1046/j.1095-8312.2002.00006.x`
- Rieppel, O. 2007. The poverty of taxonomic characters. *Biology and Philosophy* 22: 95–113. `10.1007/s10539-006-9024-z`
- Watanabe, S. 1969. *Knowing and Guessing: A Quantitative Study of Inference and Information.* Wiley. Pre-DOI; in Zotero since 2026-12-09, pagination unverified.
- Goodman, N. 1972. Seven strictures on similarity, in *Problems and Projects.* **Not yet in Zotero.**

**Typology construction**

- Haspelmath, M. 2010. Comparative concepts and descriptive categories in crosslinguistic studies. *Language* 86: 663–687. `10.1353/lan.2010.0021`
- Collier, D., LaPorte, J. & Seawright, J. 2012. Putting typologies to work. *Political Research Quarterly* 65: 217–232. `10.1177/1065912912437162`
- Sartori, G. 1970. Concept misformation in comparative politics. *American Political Science Review* 64: 1033–1053. `10.2307/1958356`
- Campbell, D.T. & Fiske, D.W. 1959. Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin* 56(2): 81–105. `10.1037/h0046016`
- Lazarsfeld, P. 1937, and Barton, A. 1955, on property space and its reduction. **Not yet in Zotero; citations unverified.**

**Diversity budget**

- Marx, A. & Duşa, A. 2011. Crisp-set qualitative comparative analysis (csQCA), contradictions and consistency benchmarks for model specification. *Methodological Innovations Online* 6(2): 103–148. `10.4256/mio.2010.0037`
- Thiem, A. & Mkrtchyan, L. 2024. Case-to-factor ratios and model specification in qualitative comparative analysis. *Field Methods.* `10.1177/1525822X231159458`
- Duşa, A. & Marx, A. 2024. Comment on the above. *Field Methods.* `10.1177/1525822X231159462`

**Comparable datasets and functional comparison**

- Beheim, B. et al. 2021. Treatment of missing data determined conclusions regarding moralizing gods. *Nature.* `10.1038/s41586-021-03655-4` Read in the accepted manuscript (LSE Research Online); pages cited are the manuscript's.
- Whitehouse, H. et al. 2023. Testing the Big Gods hypothesis with global historical data: a review and "retake". *Religion, Brain & Behavior* 13(2): 124–166. `10.1080/2153599X.2022.2074085`
- Spamann, H. 2010. The "antidirector rights index" revisited. *Review of Financial Studies* 23(2): 467–486. `10.1093/rfs/hhp067`
- Đoàn Thanh Hải & Đoàn Thị Phương Diệp. 2023. What is wrong with the functionalist approach used by French scholars in studying 'điển'? *Comparative Legal History* 11(1): 45–81. `10.1080/2049677X.2023.2207381`

All four are in the Zotero collection `HistorEE — coding categories and their legitimation` (subcollections 3 and 5).

**Classifying co-operative institutions**

- Fauquet, G. 1939. The diversity of co-operative institutions and their classification. *International Labour Review* 39(4): 435–458; reprinted in *Annals of Public and Cooperative Economics* 15(3): 528–549. `10.1111/j.1467-8292.1939.tb00901.x` Read in the *Annals* reprint; pages cited are the reprint's, and the quotations were checked against its page images.
- International Labour Office. 1934. An attempt to compile international statistics of co-operative societies. *International Labour Review* 29(6): 866–886. Not yet read; cited through Fauquet's quotation (1939, 547).
- Šalčius, P. 1936. Report on the classifications of co-operative institutions to the Fourth Session of the International Institute for Co-operative Studies, Budapest, October 1936, *Revue des études coopératives*, October–November 1936. Known only from Fauquet (1939, 543 n. 2); title and pages unverified.

All three are in the same Zotero collection (subcollections 5 and 6; Šalčius tagged `metadata-unverified`).

**Unverified leads, not yet consulted.** Archaeology had this argument sixty years ago over material forms with no direct access to descent, which is closer to our case than biology is: the Ford–Spaulding debate (*American Antiquity*, 1953; Ford's statement, "On the Concept of Types", *American Anthropologist* 56, 1954, is in Zotero but unread), Dunnell's *Systematics in Prehistory* (1971), Adams & Adams' *Archaeological Typology and Practical Reality* (1991). Also Ritchey on cross-consistency assessment in general morphological analysis, which exists to prune exactly the combinatorial explosion described above.
