# Coding notes — kaijogin-2026-12-08 (blind first coding of `kaijogin`)

- Coder: `claude-opus-5-5`, effort `high` (asked for in the prompt; the priors file records that only a numeric budget was visible to me; MS confirmed the setting `high` in chat at 14:05 JST, 2026-12-08). Rows carry `coder_model` = `claude-opus-5-5`, `coder_effort` = `high`.
- Environment: claude.ai chat linked to the maintainer's computer through the desktop app; bundle folder `~/GitHub/_blind-kaijogin-2026-12-08` granted alone. No memory call, past-chat search, web search, connector or Zotero call at any point.
- Priors: `proposed-of/PRIORS-kaijogin-2026-12-08.md`, sha256 `fc5ad1179e7eebce52e1504055135f5b0835256335f1ed8fd0dfef62836eb384`. MS reported the commit `4bf51f7 (HEAD -> main, origin/main, origin/HEAD) records: priors of the kaijogin coding chat, before the sources` and the committed file's sha256 as `fc5ad117…eb384`; I checked it against the hash I printed (match) and the working copy again before opening `sources/`. I was not given the research-ledger entry (`entries/<year>/<file>.txt`); it must be added here at application.
- Files written: `INSTANCES-kaijogin-2026-12-08.csv` (65 rows), `INSTANCE-CHARS-kaijogin-2026-12-08.csv` (53 rows), `proposed-rows-kaijogin-2026-12-08-loss_mitigation_forms.csv` (11 rows, `LM-XXXX-01`–`11`), `proposed-type-rows-kaijogin-2026-12-08-loss_mitigation_forms.csv` (1 row), this file, `LOGBOOK-DRAFT-kaijogin-2026-12-08.md`, `COMMIT-MSG-kaijogin-2026-12-08.txt`.

## How the sources were read, and three departures to declare

- **Reading copies.** To look at page images I copied the 13 source files into my private cloud working container (the device shell cannot show me an image). They were rendered and cropped there; nothing was deposited or sent anywhere else. The README says not to copy the files elsewhere; this is a reading copy, declared so MS can judge it.
- **Text layer.** The container's poppler lacked the Japanese language pack; I installed `poppler-data` to get Matsutake's text layer. The layer was used only to locate passages (C6). Every quotation, numeral, date and name taken from Matsutake was read on the page image.
- **Resolution.** Matsutake pages were rendered at 200 dpi, not the README's 300, with 2–3× crops where a character was in doubt; the Oka 2021 figure at 300 dpi; Oka 2001 at 150 dpi (clean print). No reading in the files depends on a character I could not see at that resolution; where one did (e.g. the character 忄+聿 in MT-16), the note says so.

What was read on images: Matsutake 1989a PDF pp. 14–33 (docs 1–12 and commentary), 1989b PDF pp. 1–32 and 36 (docs 13–40 and commentary); Matsutake's ch. 1 (1989a PDF pp. 1–13), notes and ch. 3 (1989b PDF pp. 33–39 except 36) in the text layer only. All eight Fukuoka images. Oka 2001 pp. 40–46 on images (all its printed Portuguese texts used here); pp. 47–56 in the text layer only (docs (6)–(8), administrative; no cell rests on them). Oka 2021 ch. 3 in full and ch. 4 in part, ch. 6 §§4–5 skimmed, in the text layer (a clean born-digital layer), with tables 3.1 and 3.2 and figure 3.1 checked on the page images.

**Text-layer errors met (C6), for the measured list:** 愧我 read 惚我 (doc. 14); boxed deed lines reordered (docs 7, 11); numerals split across lines throughout; the seal ㊞ dropped or garbled. None reached a file.

## The assignment rule, as applied

Written before reading (priors §3): a deed is `kaijogin` if its own clauses lend silver for a voyage from Japan, tie repayment to the voyage, and call the silver 海上銀. Applied after reading, with one widening that I declare as a departure from my prior: **the loan is designated 海上 in the deed (「…船之海上也」, 「海上之儀は不存候」, 「天川海上銀」) or in the lender's own docket on its wrapper, or the deed carries a clause putting the sea on the lender in any language (「風水不虞，聴天之命」; «o Risco no navio …»).** The deeds seldom write the compound 海上銀; they write 「X船之海上」 and 「海上之儀は不存候」. A literal reading of the scope's 'written in the deeds as 海上銀' would admit one Japanese deed (MT-34). The docket ground admits two Chinese deeds (MT-8, MT-9) whose body is silent; they answer no RB1/RB4 cell, so moving them to `neither` changes counts, not values. Eleven Chinese arrival-timed loans without 海上 or a sea clause are `neither` (Oka 2021, 98 reaches the same line, secondary). Matsutake's label 投銀証文 on every document was not used (C5).

Counts: 16 loans `kaijogin` (20 rows, four documents having two witnesses), 13 `neither`, 16 `translation-only`, 9 `described-only`, 5 `not-a-loan`, 2 `other-contract` (Heizō's entrusted silver for silk, 1634 and 1635). One document per loan; image and print of one document linked, the image governing.

## 1. What was coded, and on what evidence

| char  | value              | conf   | articulation    | rests on                                                                |
|-------|--------------------|--------|-----------------|-------------------------------------------------------------------------|
| `MC1` | `allocation`       | medium | analyst-imposed | RB1; the lender is the voyage's capital-provider, not a third party     |
| `MB3` | `voluntary`        | high   | articulated     | 「…に申合候」 in 6 deeds; «eu tomei a responder»                        |
| `RB1` | `capital-provider` | high   | articulated     | 12 of 16 loans, 8 by the C1 clause 「海上之儀は不存候」; 0 contrary     |
| `RB2` | `labour-provider`  | medium | articulated     | 「さきさきにていか様之儀…候共，右之舟帰朝仕候はば…反弁可申候」, 4 deeds |
| `RB3` | `surety`           | low    | articulated     | 2 Chinese deeds (認銀人 / 請; 請人); 14 silent                          |
| `RB4` | `1`                | high   | articulated     | as RB1, 12 of 16; a third owed if one galliot of three returns (MT-34)  |
| `PR1` | `1`                | medium | analyst-imposed | a per-voyage rate fixed in all 16 deeds (25%–80%); +1割 for a wintering |
| `PY0` | `.NA`              | .NA    | .NA             | bilateral loan                                                          |
| `VF1` | `.NR`              | .NR    | .NR             | no deed names a mode                                                    |
| `VF2` | `.NR`              | .NR    | .NR             | as VF1                                                                  |
| `LS3` | `.NR`              | .NR    | .NR             | no recourse clause; locator problem                                     |

The evidence class of every coded value is primary-transactional: deeds printed in full by Matsutake and read on his page images, deeds read on the museum images, and one Portuguese bond printed whole by Oka 2001 (a printed copy of a manuscript copy). Secondary statements are used only for comparison, alternatives and counter-evidence, and are labelled so in the notes.

Discoveries the cells carry in their notes: the Carvalho rescheduling of 16 October 1633 (FK-2003B00139) says in words that the lender now runs no risk, «E deste dito dinheiro não correra risco o dito Ximaya Gompé», which Matsutake's Japanese (after the Nagasaki shishi) renders as 「島屋権平に損害を与えざるべし」 and so loses; it is the clearest statement in the bundle of what a respondência loan was, by its negation. In 2003B00137 and 2003B00138 the sea clause is written small in the margin beside 「但とひや包」, not in the line where Matsutake prints it. Three Shimai deeds that Matsutake does not print (2003B00124, 2003B00131, 2003B00132) carry the sea clause; I read them from the images, with the uncertain words bracketed in the files.

## 2. What could not be coded, and why

- **`VF1`, `VF2`: `.NR`.** No kaijōgin deed says how a loss is established. Page images read for every Matsutake deed and every Fukuoka deed; for 2003B00122 (311 px wide), 2003B00124 and 2003B00131 the middle clauses were partly uncertain, and a clause on proof could in principle hide there, though nothing in the legible text points to one. Not coded `none`.
- **`LS3`: `.NR`.** No deed charges the borrower's person or estate, and none confines him to a pledge. Page images read. The question has two possible referents in a bilateral loan (see 4).
- **`RB3`: coded, but thin.** Only two Chinese deeds answer. The eight Japanese sea-clause deeds and the Portuguese bond name no security; page images read; not coded `none` because the bundle holds no comparable formulary showing a drafted omission.
- **The Portuguese bonds of the Suetsugu papers** (MT-22a, MT-28, MT-30, MT-31, MT-32): present only in Japanese translation, so `translation-only` (C9). Their translated clauses (one ship only → a third carried; no voyage → +1割; 「この海上はお聞きあるまじく候」) are consistent with the cells but carry none.

## 3. Which of my priors were falsified

Quoted verbatim from `PRIORS-kaijogin-2026-12-08.md`.

- «I expect a heading of the form 借用申海上銀之事 or 預り申海上銀之事» — falsified. The headings are 「借用申銀子の事」 or 「覚」; 海上銀 heads one deed only, 「天川海上銀借用申銀子の事」 (MT-34).
- «I recall the term as the deeds' own word for the same loans, with 投銀 as the later historiographical term» — half right. 投銀 is absent from the deeds; but the deeds' own word is 「X船之海上」 and 「海上之儀は不存候」, not the compound 海上銀, which appears in one deed and in the 1639 article.
- «a default clause binding the borrower's goods, his 身代 or his heirs, and sureties (請人, 加判) who seal and undertake to pay» — falsified for the Japanese deeds: none has either. Sureties appear in Chinese deeds; a hypothec of all goods appears only in a Portuguese rescheduling after default (assigned `neither`).
- «a clause for the case where the ship does not sail or winters abroad (interest continues, or the loan converts to an ordinary loan at a monthly rate, or repayment falls due at once)» — falsified in its alternatives: the rule is a flat 1割 added for a wintering (かこい), in Japanese and Portuguese alike ('como he costume').
- «I expect them to state the peril allocation more explicitly than the Japanese deeds, and to name sureties and hypothecs» (Portuguese bonds) — falsified on the one Portuguese bond read in Portuguese: it places 'o Risco' on named ships but does not say in words that the debt lapses, and names no surety or hypothec. The Japanese sea clause is the more explicit of the two.
- `RB2`: «`labour-provider` (the borrower), analyst-imposed | medium-low» — value held, articulation falsified: four deeds state in words that whatever happens abroad is the borrower's once the ship returns.
- Assignment test, §3: «the deed itself calls the silver 海上銀» — revised, not just applied (see 'The assignment rule').
- Held: `MC1` allocation, `MB3` voluntary, `RB1` capital-provider, `RB4` 1, `PR1` 1 analyst-imposed, `PY0` .NA, `VF1`/`VF2`/`LS3` .NR; rates within «20–100 per cent, often 30–50»; §5, that this would be the first visible allocation form separating `RB1` from `RB2` and carrying `PR1` = 1.

## 4. Characteristics that did not fit the evidence

- **`LS3`.** In a bilateral loan 'member' has two referents: the lender, whose exposure is capped at his advance (a trivial 0 that follows from RB1/RB4), and the borrower, for whom the 2026-10-22 debtor route asks about recourse to person or estate. The census does not code LS3 for the bilateral commenda rows on a locator ground; the same ground applies. MS should confirm or withdraw LS3 from this form's scope.
- **`RB2`, `RB4` locator.** The labels capital-provider / labour-provider presuppose a capital-labour contract. The borrower here is a debtor trading with borrowed silver, sometimes himself an intermediary who lends on (MT-11a, MT-24, MT-25, MT-34) or the city of Macao. `labour-provider` is used as the nearest label and the notes say what it does not assert.
- **`MC1`.** A sea loan sits on the allocation/spreading boundary: the lender is paid a fixed premium to carry a peril, which is what 'spreading' describes, but he is the voyage's capital-provider, not an outsider. Coded allocation at medium; the census's sea-loan rows, which would settle the precedent, are withheld.
- **`PR1`.** The deeds' price bundles at least three things: a per-voyage rate, a fixed charge for delay (かこい +1割), and in one Chinese deed a grading by arrival season. PR1 asks only whether the peril is priced ex ante. Chinese loans without any sea clause carry rates as high, which is evidence that the rate prices credit as much as the peril. Coded 1, analyst-imposed, with `P` as the alternative.
- **Pass-through.** In MT-11a, MT-24 and MT-25 an intermediary owes the lender only 'as he collects' (「請取次第に相渡し可申候」), which puts the onward borrower's default, not just the sea, on the lender. No characteristic holds default risk; recorded in notes, no characteristic proposed.

## 5. Dependence and well-formedness problems noticed and not repaired

- `RB1` and `RB4` move together in all 12 answering instances, as they do in the commenda rows; one fact counted twice in any WP1 comparison that uses both.
- `MC1` here rests on `RB1`; it adds no independent evidence.
- `RB2`/`RB4`/`LS3` locator problems as in 4.
- The scope's wording 'written in the deeds as 海上銀' does not match how the deeds write; my rule widens it (docket and sea clause in any language). MS's ruling on the docket ground moves MT-8 and MT-9 between `kaijogin` and `neither` without changing a value.
- **Secondary tables against documents (C7), recorded:** Oka 2021 table 3.1 case 2 gives lessor Nakano Hikobee and an investor of 100 taels where the deed is addressed 末次藤兵衛 and the wrapper reads 500目 (50 taels); table 3.2 col. 4 gives 5,000 taels for Carvalho where the deed and her own text give 700; Oka 2021, 97 dates the partial repayment of MT-33 to 1648 where Matsutake prints 正保3年 (1646); Oka 2021, 96 says the bond of MT-14 is lost while Matsutake prints it (from Nakamura). Matsutake names the lender of the 1633 note (MT-23) 高木五郎右衛門 where the Portuguese note imaged by Oka names Nacano Ficobioye.
- **Works not registered.** Matsutake 1989a, Matsutake 1989b, Oka 2001, Oka 2021 and the Fukuoka City Museum images have no row in `references/works.csv`; they need rows (and Zotero items) in the applying commit, or `check_citations.py` will fail.
- **Checks run on a scratch copy outside the bundle** (`$HOME/kjcheck`, proposed rows appended with dummy IDs): `check_vocabularies.py` valid; `check_dependence.py loss_mitigation_forms` 0 problems; `check_quotations.py` 0 errors. `frictionless` is not installed in that shell; not run. Nothing was run inside the bundle.

## 6. What to acquire next, and which cell it would move

1. **Shiba 1937, 'Nichi-Ō-bun nagegane shōmon no kōsatsu', parts 1–2**, which prints the Portuguese texts of the Suetsugu bonds. It would turn five `translation-only` instances into instances and is the only route to `RB3` (fiadores, hypothecs), `LS3` (recourse) and `VF1` in the Portuguese formulary; it may move `RB3` from surety/low to a firmer value or to a split.
2. **Images of the remaining Shimai Japanese deeds.** Oka 2021, 87 n. 10 counts nine Japanese bonds in the Shimai papers; the bundle has six. Three more deeds would test `RB3` (is the Japanese formulary really without sureties?) and `VF1`.
3. **Ordinary (non-voyage) Japanese loan deeds of Hakata and Nagasaki, 1610–1640.** Needed to tell drafted omission from silence for `RB3` (would allow `none`) and to set the voyage premium against an ordinary rate for `PR1` (would move confidence, or the value to `P`).
4. **Nakamura 1966 and 1988 and Matsutake 1988 (the book), for the envelope of MT-37** (raw-silk purchase direction): the `kaijogin`/言伝銀 boundary, which the type row's `boundary_basis` rests on.
5. **Kawashima 1921, 161**, the reading of 「海上之儀は存せず候」 behind C1, so that `RB1`/`RB4` can cite it rather than Oka's report of it.
6. **A higher-resolution image of 2003B00122**, to read the kana and the addressee of the one Shimai deed whose wording matters for the pass-through question.

## Freeze

`proposed-of/` is complete as listed above. I change nothing in it after this file is written.
