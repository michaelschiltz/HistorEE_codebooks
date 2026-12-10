# Acquisition brief — German credit cooperatives, 2026-08-30

Written because the batch could not run: the collection
`HistorEE — credit cooperatives` does not exist and the library holds no
material on either form. See
`credit-cooperatives-2026-08-30-adjudications.md` for the search.

**Every DOI below was resolved through the CrossRef API in this session, not from
memory.** Nothing here is held; nothing here has been read. Treat the whole list
as unverified against its files until the PDFs are in hand and the text layers
checked — a correct DOI does not certify an attachment.

## 1. The cheapest lead, and it is already inside the library

Zotero note **`4J8HWVFU`** is an untitled note holding a transcribed table of
contents for a German banking-history *Festschrift*. One chapter:

> **Timothy W. Guinnane** (aus dem Englischen von Claus Sprick), *"Die
> Raiffeisen-Kreditgenossenschaften 1864: die Expansion des genossenschaftlichen
> Kredits im 19. Jahrhundert"*

The note has **no parent item, no children, no attachment**. The volume itself is
not in the library as an item. Other contributors named in the same listing —
Häberlein, Volckart, Denzel, Rauscher, Tilly, Ziegler, Burhop — identify it as a
multi-author German banking-history collection of the *Schlüsselereignisse* type;
the containing volume's own metadata is **not recoverable from the note** and
must be established before anything is cited.

**This is the container trap the skill warns about**, in its pure form: the
chapter has its own authorship, its own pagination and its own translator, and
none of that survives in a contents transcription. If the volume is acquired,
create the chapter as a `bookSection` with its own page range, and put the
container warning and the measured page offset in `Extra`.

## 2. DOI-verified candidates

Ordered by which of the aimed cells each would move.

**Guinnane, T.W. 2001.** "Cooperatives as Information Machines: German Rural
Credit Cooperatives, 1883–1914." *Journal of Economic History* 61(2): 366–389.
`10.1017/s0022050701028042`
— The core `raiffeisen_kasse` source. Its subject is the monitoring and liability
structure, so it should reach `AP3`, `LR1`, `LR2`, `LR6`, `MG3` and `CF1`
directly. **It also treats the Schulze-Delitzsch urban cooperatives as the
comparison class**, which is what makes it a candidate for coding *both* rows
from one source — with the caveat that doing so risks the `mudaraba` problem
(two rows on one source manufacture agreement). Prefer it for `raiffeisen_kasse`
and find a Schulze-Delitzsch source of its own.

**Banerjee, A.V., Besley, T. & Guinnane, T.W. 1994.** "Thy Neighbor's Keeper:
The Design of a Credit Cooperative with Theory and a Test." *Quarterly Journal of
Economics* 109(2): 491–515. `10.2307/2118471`
— Peer monitoring under joint liability, with a model and a test on German data.
Bears on `LR2`/`LR6` (whether the *Vorstand*'s exposure is attenuated, and which
way it runs) and on `MG3` (whether restriction is what makes monitoring work).
**Caution: it is an economics paper with a designed model.** Its categories are
the analyst's, so most of what it yields is `analyst-imposed` in `articulation`,
never `articulated`. Use it for structure, not for what the tradition said.

**Guinnane, T.W. 2003.** "A 'Friend and Advisor': External Auditing and
Confidence in Germany's Credit Cooperatives, 1889–1914." *Business History
Review* 77(2): 235–264. `10.2307/30041145`
— Post-1889 statutory regime, auditing associations, and the *Genossenschafts-
gesetz*'s three liability forms. **This is the source that decides whether
`raiffeisen_kasse` and `schulze_delitzsch_verein` can each be one row**, or
whether either spans two values of `LR1` and must be split on the `voc` /
`ortoq` precedent. Acquire it *before* coding, not after — a split decided
afterwards is retrospective.

**Guinnane, T.W. 1994.** "A Failed Institutional Transplant: Raiffeisen's Credit
Cooperatives in Ireland, 1894–1914." *Explorations in Economic History* 31(1):
38–61. `10.1006/exeh.1994.1002`
— Not for coding the German rows, and worth saying why it is listed. A
transplanted form that failed is a **retention datum**, the same role
`tontine_en_1693` plays in the pooling census: it distinguishes what the
institution required from what it merely had. If `raiffeisen_kasse` is ever to
support a selection claim, this is the negative control. **Do not code it as a
third row without deciding the co-occurrence question first** — Irish Raiffeisen
societies are descent from the German form, not an independent case, and the
census would have to declare that.

**Guinnane, T.W. 2011.** "The Early German Credit Cooperatives and Microfinance
Organizations Today: Similarities and Differences," in *The Handbook of
Microfinance*, 77–100. `10.1142/9789814295666_0004`
— Lowest priority. A synthesis chapter aimed at a present-day audience; useful
for orientation, weak for cell-level evidence, and its comparative frame is built
for microfinance rather than for this matrix.

## 3. What is missing from this list, and it matters

**There is no Schulze-Delitzsch source here that is not also a Raiffeisen
source.** CrossRef on `Schulze-Delitzsch` returns chiefly De Gruyter reissues of
period material — an 1898 *Kreditgenossenschaften nach Schulze-Delitzsch*
(`10.1515/9783112467862`, front matter only in the index) and a 1913
commemorative volume (`10.1515/9783111694047`). Period sources are attractive
here because they would support `articulation=articulated`, which every modern
secondary work cannot; but they are German, long, and their DOIs resolve to
chapter-level front matter rather than to the substance, so what is actually
behind them needs checking before acquisition.

**The consequence for the batch design.** If both rows end up resting on
Guinnane, they are two rows on one source, which is exactly the situation the
`mudaraba` determination and the rejected `begijnhof` 1585 split were both
decided against. The pair would then **manufacture agreement on every cell where
Guinnane treats them together, and separate only where he contrasts them** — so
the separation on `AP3` and `LR1` that the brief predicts would be a fact about
his exposition, not about the institutions. A Schulze-Delitzsch source with its
own archive is what makes this pair a real test rather than a restatement.

## 4. Recommended order

1. Guinnane 2003 (`10.2307/30041145`) — settles whether either form is one row.
2. Guinnane 2001 (`10.1017/s0022050701028042`) — codes `raiffeisen_kasse`.
3. An independent Schulze-Delitzsch source — **acquisition target, not yet
   identified.** Without it, code `raiffeisen_kasse` alone and leave the second
   row for a later batch; a single well-sourced row beats a pair that agrees by
   construction.
4. The *Festschrift* chapter behind note `4J8HWVFU`, if the volume is locatable —
   German-language, and the only lead already inside the library.

Then create the collection, attach the files as **linked files** rather than
stored copies, measure and record each page offset in `Extra` as
`printed = pdf ± n`, and re-run this batch unchanged. The aimed-cell table in
`credit-cooperatives-2026-08-30-declined.md` is written to be reusable as-is.
