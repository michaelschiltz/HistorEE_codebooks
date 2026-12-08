# Rulings — kaijogin-2026-12-08: adjudication at application

Ruled by MS on 2026-12-08, about 16:00 JST, at the application of the blind first coding of `kaijogin` (海上銀). The questions were put by the applying chat (`claude-opus-5-5`, effort `high`, confirmed by MS during the pass). The same chat had done the coding. The coding record was frozen in the bundle's `proposed-of/` before the live tree was approached. It was committed in two steps: the priors (`4bf51f7`) and the record (`98e6a22`). No cell was reconsidered after the freeze except as these rulings direct.

The record: `records/PRIORS-kaijogin-2026-12-08.md`, `records/NOTES-kaijogin-coding-2026-12-08.md`, the instance files `records/INSTANCES-kaijogin-2026-12-08.csv` and `records/INSTANCE-CHARS-kaijogin-2026-12-08.csv`, and the proposed rows `records/proposed-rows-kaijogin-2026-12-08-loss_mitigation_forms.csv` and `records/proposed-type-rows-kaijogin-2026-12-08-loss_mitigation_forms.csv`.

Research-ledger entries: priors commit `4bf51f7` at `entries/2026/20261208T050613Z-historee_codebooks-4bf51f77c17e.txt` (recorded 2026-12-08T05:06:13Z); record commit `98e6a22` at `entries/2026/20261208T055533Z-historee_codebooks-98e6a22f7809.txt` (recorded 2026-12-08T05:55:33Z).

## Ruling 1 — the lender's docket is an admissible ground of assignment

**Question.** The coding assigned a loan to `kaijogin` in three cases: the deed designates it 海上; the lender's own docket on the wrapper designates it 海上; or the deed puts the sea on the lender in any language. It declared the docket ground a departure from its priors (NOTES, «The assignment rule, as applied»). The docket ground alone carries two Chinese deeds, MT-8 (「船之海上也」) and MT-9 (「たかさこてんは二官船之海上也」), whose bodies are arrival-timed and silent on the sea.

**Ruling.** Admitted. MT-8 and MT-9 stay `kaijogin`, and the form has 16 loans. No value changes: neither instance answers `RB1` or `RB4`, and both are counted silent there. They do count among the 16 in every cell's denominator and in `PR1`'s rate list.

## Ruling 2 — `LS3` is not coded for `kaijogin`

**Question.** The proposal coded `LS3` `.NR` (LM-XXXX-11) and asked MS to confirm or withdraw the characteristic from this form's scope. It gave two reasons. First, in a bilateral loan 'member' has two referents: the lender, whose 0 is trivial, and the borrower, under the 2026-10-22 debtor route. Second, the census does not code `LS3` for the bilateral commenda rows on a locator ground.

**Ruling.** Withdrawn. `LS3` is not coded for `kaijogin`, and ten rows are applied, not eleven. The frozen `.NR` cell and its notes stay in the proposed-rows file as the record of what was proposed.

**Flagged after the ruling, not repaired.** The live definition of `LS3` (`vocabularies/loss_mitigation_characteristic.csv`, QUALIFIED 2026-08-18 (ii)) says the locator defect applies to bilateral capital-labour contracts. It also says the characteristic is exact for 'the sea-loan family', where the member is a single party facing outside creditors. The census codes it there: `sea_loan` 1/high (LM-0526), `bodemerij_amsterdam` 1/medium (LM-0515), `bottomry` 0/medium (LM-0525). The 2026-10-22 debtor route was written for the same family. In the blind bundle's copy of the definition, 'the sea-loan family, where it is exact' reads '[redacted: names a withheld row]': the redaction was marked, but it removed the clause that answers the question. So the coding chat argued from the commenda exclusion without seeing that the definition places sea loans on the other side. Its priors had inferred withheld sea-loan rows from other marked redactions (PRIORS §1.5) but not this one's content.

The question was therefore put to MS on an incomplete premise, and the applying chat saw this only after the ruling. On the definition, `kaijogin` is a sea loan and `LS3` would be coded by the debtor route. On the deeds that gives `.NR`: no deed charges the borrower's person or estate, and none confines him to a pledge (the frozen LM-XXXX-11 notes). MS may want to reopen ruling 2. If he does, the frozen cell can be applied as it stands with a new record_id. Nothing in this batch adds it.

The redaction defect is recorded in logbook 4 (2026-12-08), against the bundle README's statement that «a redaction never removes a rule, only an instance of it». It is not repaired here.

## Ruling 3 — `RB2` keeps the label `labour-provider`

**Question.** The census's party labels presuppose a capital-labour contract. The `kaijogin` borrower is a debtor trading with borrowed silver, sometimes an intermediary who lends on (MT-11a, MT-24, MT-25, MT-34) or the city of Macao. The proposal used `labour-provider` as the nearest label, with a note saying what it does not assert.

**Ruling.** Kept. `RB2` = `labour-provider` (LM-0875), and the LOCATOR PROBLEM note stands. The withheld `sea_loan`, `bottomry` and `respondentia` rows, seen by the applying chat only after the freeze, use the same label for the borrower (`RB2` labour-provider, high).

## Ruling 4 — `MC1` = `allocation`

**Question.** A sea loan sits on the allocation/spreading boundary. The lender is paid a fixed premium to carry a peril, which is close to MC1's 'transfers it to third parties for a premium'. But he is the voyage's capital-provider, not a third party to it. The proposal coded allocation at medium and recorded spreading as the alternative.

**Ruling.** Allocation (LM-0872). The withheld `sea_loan`, `bottomry` and `respondentia` rows, seen after the freeze, code `MC1` allocation at high.

## Edits at application

These edits carry the frozen rows into the live tree. None changes a value, confidence or articulation.

- record_ids LM-0872 to LM-0881, taken from the live maximum (LM-0871) + 1, in the order of the proposed rows with LS3 omitted.
- In `source_ref`, the six Fukuoka museum documents, written in the proposal as 'Fukuoka City Museum 2003B00122, 2003B00124, …', are written as six `;`-separated segments ('Fukuoka City Museum 2003B00122; Fukuoka City Museum 2003B00124; …'). `check_citations.py` anchors one registered label per segment.
- The words ' (on application)' are dropped from `source_ref` and `key_source`; the instance files are now in `records/`.
- Each row's notes end with an adjudication marker naming this file. The `MC1` and `RB2` notes add that the ruling upheld the coded value.
- `key_source` of the type row ends with a sentence naming these rulings.
- Eleven rows are added to `references/works.csv`: Matsutake 1989a, Matsutake 1989b, Oka 2001, Oka 2021, and Fukuoka City Museum 2003B00122, 00124, 00131, 00132, 00137, 00138 and 00139. All are `resolved`, with keys and citation keys read from the Zotero items. 2003B00139 is cited in notes and `key_source` but in no `source_ref`, so `check_citations.py` gives W3 for it. The W3 is expected and left standing.

## Seen in Zotero after the freeze, recorded and not applied

- **FK-2003B00139 (Carvalho).** The Zotero item (A7GBSDPA) carries MS's own reading of 2026-12-07. It agrees with the blind reading: 700 taels, «não correrá risco», Oka 2021 table 3.2 wrong. The coding chat saw it only after the freeze, and nothing in the record depends on it.
- **FK-2003B00122.** The museum catalogue names the sender 勝野二郎右衛門. Matsutake (1989a doc. 11) and the blind reading of the image give 勝野又左衛門. MS's note on the item says to check this on the image. Recorded for image review; no cell depends on the name.
- **Catalogue names for three deeds the blind reading could not secure.** 2003B00124 has かさ付忠右衛門, where the blind reading gives '忠右衛門, surname not securely read'. 2003B00131 has 本山助右衛門, where it gives 'not securely read'. 2003B00132 has 力丸次兵衛, where it gives '力尾…左衛門?', which disagrees. Catalogue metadata is not evidence under C5. These are flagged for image review and do not change the frozen instance files.
- **Acquisition list.** NOTES §6 item 4 lists Matsutake 1988 (the book) among works to acquire; it is already in the library (8JDBJD35). Oka and Gipouloux 2013, «Pooling Capital and Spreading Risk» (KKYNF8JL), is also held; it is not named in NOTES. Neither was in the bundle.
