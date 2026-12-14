# Notes: Lanfranco partnership census, coding

Session 1 (tomo I: acts ≤ 916 and the 22 check items among them), 2026-12-14/15. Begun here; to be finished in session 2 (tomo II), which also gives the six answers.

## Session record

- **Prompt.** Saved as `proposed-of/PROMPT-as-received.md`, sha256 `8df5967b9e94247d1b127feb5cee6a83f2b277bf564112d36682cdc418e26cce`. It is identical in text to the root copy `PROMPT-lanfranco-census-2026-12-14.md` but has no final newline (1,215 vs 1,216 bytes), so the two hashes differ.
- **Priors.** `PRIORS-lanfranco-census-2026-12-14.md`, sha256 `2e41edac8cf787efb80de6e053f3103bd2053d3fb2cb542dc35b076e13a0c419`. Written before `sources/` was opened, committed by the maintainer (5b44a2d), and the repository hash was checked against mine before any act was read. The file has not been changed since.
- **Scope.** All 196 items with act number ≤ 916 are coded: 174 regest items and 22 check items. Rows were written to the CSV after every batch of at most seven acts.
- **Sources used.** Only `README.md`, `PRIORS-TEMPLATE.md`, `templates/` and `sources/` in this folder. No other folder, repository, note collection or web page was consulted. To compute line numbers I OCR'd the tomo I page images with tesseract into the session's scratch space, outside the bundle. Nothing from that scratch space is part of the hand-back.

## How I read

- **Order.** For each act I read the text layer of `act.txt`, then the act on the page image(s), read on screen. Where the two differed (numerals, damaged words, headings) I coded from the image. Regests and editors' notes were not used as evidence of roles, terms or destinations. I report editors' notes on cancellation, postillas and interlinear additions in `notes` as facts about the manuscript, and only after checking each against the image.
- **Image check.** `image_checked = y` on every row. Each act's deciding clauses were read on the image. Where a short opening or closing of an act lies on a page I did not open (acts 272, 288, 372, 589, 598, 619, 630, 662, 700, 734, 839), `notes` says so; none of those lines decides a state.
- **Locators** are `p. <printed page>, l. <line>` and mark the line where the quoted words begin. Lines are counted on the printed page from the first line below the running head, counting regest lines and the marker lines ('6].', '4,2].'), excluding footnotes. To make them reproducible I matched each quote's opening words against OCR lines, restricted to the act's own span, then re-derived every locator from the start of its quote. On pages where the OCR is skewed or has noise lines (pp. 57, 121, 365, 369, 375, 377, 379) the lines were counted by eye on the image and the locators set by hand. FORM has no locator column, so its locator is appended to `FORM_quote` in square brackets. Multi-line quotes use `ll.`.
- **Quotes** are as read on the image, with hyphenated line breaks joined; Roman numerals are capitalised (.LXXXX.); '...' marks an omission.
- **`date_as_read`** gives the act's own dating clause where it has one. Where the act says only 'predicto die', the regest date is given in brackets as a finding aid, not as evidence.
- **Non-partnerships.** Items that entrust no capital for trade (sales, leases, debts, dowry quittances, a deposit, a will, an indemnity) have all five variables blank and are flagged `not-a-partnership`, since none of them applies. Items that are not partnership contracts but allocate the risk of entrusted capital (act 307; the sea loans 649 and 838) are coded on what they say and also flagged.

## Conventions I adopted where the README leaves a choice

1. **Guarantee clauses → FORM `explicit-peril`, LN1 `agent`, PC `no`.** Clauses such as *semper salvos debent manere* (253), *salvo tamen semper dicto capitali* (435) and *ab omnibus periculis salvas* (662, 834, 886) allocate the loss in words, so FORM follows 'whatever else it says'. A reader who codes FORM from the return verb would get 253 `debt`, 834 `debt`, and 435, 662, 886 `bring-back`.
2. ***dare et consignare* the capital at a term → `agent` / `debt`** (act 383): the object is the capital and the verb includes *dare*. Likewise *reddere et dare promitto* at a term (873).
3. **Fault-only loss clauses → LN1 `not-stated`, FORM `explicit-peril`, PC `no`** (326, 338: *si dictas libras ultra modum negotiandi mea culpa devastavero sit dampnum super me*). LN1 has no state for fault-based liability.
4. **Fixed-share or parity peril → `shared`:** *quarum tercia pars porto ad meam fortunam* (288); half of the loss *sicut medietatem proficui* (224); half of any damage (32); the investor's goods *ad illam condicionem que erit alie que portamus* (633).
5. **Sea loans** (*mutuo ... sana eunte nave ... vel maiore parte rerum illius navis*: 649, 838) are coded as LN1 `investor`, FORM `explicit-peril`, PC `yes`, PCT `investor`, PCP `agent`, and flagged `not-a-partnership`. Loss of the ship releases the borrower; arrival of the greater part of the cargo leaves him liable for everything.
6. **Oath excuses are not loss clauses.** *nisi quantum Dei iuditio vel tuo verbo steterit* excuses performance of the oath and is not treated as allocating capital loss (60, 338, 384, 619).
7. **Closing penalties** (*Que omnia promitto tibi attendere et observare, sub pena dupli*; *alioquin penam dupli*) are general penalties and leave FORM `bring-back`, as the README rules. This matters for nearly every 1210 act.
8. **OG2.** I code `sea` for islands and places overseas (Sardinia, Corsica/Bonifacio, Sicily, Ceuta, Bougie, Tunis, Oran, 'Barbaria', Alexandria, Satalia, Outremer, Crete). I also code `sea` wherever a ship or galley is named (327, 378, 598, 652, 666, 747, 862) or the venture begins *postquam de portu Janue exiero* (557, 558, 734, 736, 767, 768). Mainland destinations reachable by either route with no ship or voyage named are `not-stated`: Provence, Montpellier, Marseille, Barcelona, the Maremma, Pisa, 'Brancagnanum', the Principato (120, 127, 252, 288, 375, 376, 381, 730, 745, 792). This is strict and under-counts sea ventures. I code `land` for *in terra ista* shop or craft work, *per terram* to Troyes (403), inland fairs (Troyes 612; Vercelli 420, 421), and mules driven *ubicumque voluero* (32). Open destinations (*quo iero*) are `not-stated`.
9. **OG1.** The standard *Simul debent implicari et pro libra expendere et lucrari cum aliis que porto* is `alongside`, as are its variants (*separatim sunt implicite ... et pro libra expendere*, *implicari in reditu*, *implicitas cum meis*, *mutuate cum meis*). Capital put *nomine societatis* is `joint-stock`, and so is an investor's declaration that part of the traded sum belongs to the agent himself (452, 454). An act with both is `both` (407, 815). Licence to trade *sicut de aliis que porto* without the pro libra clause (694, 751, 765, 771) is `not-stated`. So is pooling pro libra with another investor's goods carried by another agent (451), and so is a societas to which only the investor contributes (441, 472).
10. **Gratuitous accomendaciones** (*gratis*, no profit share: 381, 421, 473, 722, 812, 867) are coded like any other on their return clause (`bring-back`).
11. **Redrafts are not duplicates.** Act 338 redrafts 326 and voids 'alia carta'; 557/558 and 800/802 share agent, terms or parties but differ in investor or sum. No item was flagged `duplicate`.
12. **Continuations.** No tomo I item is drafted *Item*, *similiter*, *eodem modo* or *ut supra* under an earlier act, so `continuation_of` is empty throughout.

## What the check items turned out to be (tomo I)

Of the 22 check items, 2 are partnerships: 642, a local accomendacio, and 793, an accomendacio for Outremer. The other 20 are not:

| Kind | Acts |
|---|---|
| Sales | 45, 471, 629, 690 |
| Quittances and dowry acts | 83, 630, 817, 827 |
| Debts | 409, 463, 466, 839 |
| Lease | 455 |
| Custody acknowledgement | 272 |
| Rent receipt | 550 |
| Will | 806 |
| Deposit | 833 |
| Indemnity | 837 |
| Sea loans | 649, 838 |

In every case the number was lost to printing or OCR damage to the heading, and each act was found on the image by its heading: double '46.' and '84.' in the edition (45, 83); '4[.]5.'; and garbled headings such as '(>29.', '<S33.', '7J3.'.

## What was hard

- **Line numbers.** The text layer's line breaks and the OCR's do not always agree with the print. Some pages carry noise lines or a marker printed out of order, and identical formulas recur from act to act on the same page, so a naive phrase search lands in the wrong act. I re-derived every locator from the start of its quote within the act's own span, then checked the doubtful ones by eye (see 'How I read'). Locators on pp. 57, 121, 365, 369, 375, 377 and 379 rest on hand counts.
- **Bundle page ranges** often include a page the act does not reach (120, 159, 169, 340, 376, 403, 405, 408, 454, 471, 566, 575, 591, 609, 672, 704, 720, 722, 736, 754, 784, 792, 800, 813, 849, 855, 862, 865, 873, 886 and others). `printed_pages` gives the pages the act is actually on.
- **Editors' notes** are numbered by page and sometimes sit under the next act (the cancellation note under 403 belongs to 402; the notes under 672 belong to 671).
- **Text-layer numerals** are as unreliable as warned ('.cuV2.' = .CLI½., 454; 'xvii' = .LVII., 346). Every numeral quoted was read on the image.

## Acts I am unsure of

- **60:** FORM `other` (the investor withdraws his capital first and the rest is halved); the oath excuse is not treated as a loss clause.
- **253, 435, 662, 834, 886:** FORM from the guarantee clause (convention 1).
- **307:** not a contract; LN1 `investor` from *ad meam fortunam* between the nominal and the real investor.
- **326, 338:** fault-only loss (convention 3).
- **383, 873:** `agent`/`debt` on *dare et consignare* and *reddere et dare*. 873 may be better flagged `not-a-partnership`: it reads as a societas wound up into a debt.
- **384:** *salvabo et custodiam* is read as a duty of care, giving FORM `other` and LN1 `not-stated`.
- **633:** *ad illam condicionem que erit alie que portamus debent manere et salve fieri tue* is read as parity (`shared`), not as a guarantee (`agent`).
- **841:** retrospective act; the promisor (Henricus) is not the trading party (Bartholomeus).
- **863:** no profit share stated; flagged `abbreviated`. **262:** no return clause; FORM `none`, flagged `abbreviated`.
- **878:** capital *mutuate cum meis* on a Bougie exchange; OG1 `alongside`. Whether the exchange shifts the risk is not stated.
- **OG2 `not-stated`** for mainland coastal destinations (convention 8): the largest single source of possible disagreement.

## Interim tallies (tomo I only; for session 2)

Of the 174 regest items, 173 are partnership contracts (act 307 is a declaration about one). Of the 22 check items, 2 are partnerships. So 175 partnerships are coded, 63 from the 1203 register (acts ≤ 494) and 112 from the 1210 register (acts ≥ 495).

| Variable | Counts (n = 175) |
|---|---|
| LN1 | not-stated 163, agent 7, shared 4, investor 1 |
| FORM | bring-back 158, explicit-peril 12, debt 2, other 2, none 1 |
| PC | no-clause 163, no 12, yes 0 |
| OG1 | alongside 128, not-stated 39, joint-stock 6, both 2 |
| OG2 | sea 129, land 24, not-stated 22 |

The 1210 acts are almost uniform: *in accomendatione*, quarter of the profit *et tu tres*, the pro libra clause, licence to send to Genoa, and a closing *sub pena dupli*. Every societas with joint stock (and one of the two `both` acts) dates from 1203. Against my priors, so far:

- **Bring-back** is far commoner than I expected (90% vs 60%).
- **Peril clauses, debt forms and `none`** are rarer.
- **`alongside`** is much commoner (73% vs 14%) and **`joint-stock`** much rarer (3% vs 28%).
- **Continuations:** none, against an expected 10–15%.
- **Check items:** only 2 of 22 are partnerships, below my range.

These are interim figures; the six answers belong to session 2.

## After the hand-back (2026-12-15)

- **What I opened.** The CSV and these notes were finished, and their sha256 printed, before I opened anything outside this folder. The maintainer then asked me to help stage the files and to find out why the commit was refused. With read-only access that he granted, I opened the HistorEE_codebooks repository and did three things:
  - read `.githooks/pre-commit` and `scripts/check_counts.py`;
  - listed the file names in `records/`;
  - ran a copy of `check_counts.py` against the repository. The copy was kept outside both folders and differed from the original only by one STANDALONE entry for the T1 record.
- **What I saw.** The script's output gave instance and row counts for six other passes, and the C8 holdback warning. I read no other file in the repository. I ran no git command; the script reads `.git/index` itself.
- **Lanfranco records.** The file names in `records/` include the bundle's own records (`SELECTION-`, `MANIFEST-`, `SCRIPTS-` and `BUNDLE-README-lanfranco-census-2026-12-14`). I saw their names only, not their contents.
- **Hashes.** No value in the CSV was changed afterwards, and its sha256 is still `04680d213af2f121cb8ab1b9ecd40d2d91fc72bebd1a75629af944ffb0990b77`. This section is the only change to these notes. It means their sha256 differs from the one printed at the end of session 1 (`b918d4cbed57039868cda4d50394d4d8d2f381f203a81b07f10c2fc0bfb7a941`).
- **For session 2.** What carries into session 2 from this is the repository's file names and the hook's checks. Nothing about the selection or the tomo II acts was seen.
