# Priors: the trading party's own goods (2026-12-14)

Written before opening `sources/`. Only README.md, PRIORS-TEMPLATE.md, templates/INSTANCES-header.csv and the top-level directory listing (which shows that `sources/` exists, nothing inside it) were read. The split of the 91 acts across the six editions is unknown to me; the priors below assume a rough spread in which the Genoese notaries (Scriba, Cassinese) and Marseille supply the largest blocks, Venice and Barcelona a middling number each, and Seville and the Geniza a handful each.

## 1. Expected share of each OG1 state across the 91 acts

| State | Expected share |
|---|---|
| `joint-stock` | ~25% |
| `alongside` | ~10% |
| `both` | ~3% |
| `none-carried` | ~2% |
| `not-stated` | ~58% |
| `.IL` | ~2% |

Reasoning: the plain unilateral commenda / *accomendatio* / unilateral colleganza is the commonest notarial form in Genoa, Marseille and Venice, and in its standard wording it says nothing about the traveller's own goods. The bilateral *societas* (Genoa) and bilateral colleganza (Venice), where the traveller puts in about a third, give the bulk of `joint-stock`. Explicit statements about separate goods of the traveller (`alongside`) should appear mostly as expense-sharing clauses (*per libram*, *ad soldum et libram*, "cum aliis rebus suis") or as permission to load his own goods, and I expect them to be a minority. Explicit prohibitions on carrying anything of his own (`none-carried`) I expect to be rare in medieval Latin acts, somewhat less rare in the Seville deeds and Geniza letters/contracts, where exclusivity of the factor's effort or capital is sometimes spelled out.

## 2. Differences by edition

- **Genoa, Scriba and Cassinese**: highest share of `joint-stock` (the *societas* with the tractator's third, "in societate ... de quibus ... habet ... et ... de suo"). `alongside` should show up mainly in Cassinese, through *per libram* expense clauses and multiple commendas carried together. Heavy `not-stated` for the plain *accomendatio*.
- **Marseille, Amalric 1248**: dominated by unilateral *comanda* "ad quartum lucri" or "ad fortunam maris", mostly `not-stated`; some acts may say the goods travel "cum aliis rebus" of the receiver. Blancard's "etc." abridgement may hide clauses, so `not-stated` here is weaker evidence than elsewhere.
- **Venice**: bilateral colleganza (2:1) gives `joint-stock`; unilateral colleganza `not-stated`. Possible *ad libram* sharing language giving `alongside`.
- **Barcelona**: many abbreviated register entries, so `not-stated` with the `abbreviated` flag should be the highest share of any edition.
- **Seville**: sixteenth-century *compañías* and factor contracts; I expect more `joint-stock` (both partners put in capital) and more explicit clauses about the factor not trading on his own account (`none-carried`) than in the medieval editions.
- **Cairo Geniza**: mix of *shirka* (joint-stock) and *qirāḍ* (commenda); the traveller's own goods are often mentioned in letters and accounts, so I expect a higher share of `alongside` / `both` here than in the Latin notarial acts, though the documents may be few.

## 3. Share by sea

About 70% `sea`, ~15% `land`, ~15% `not-stated`. Genoa, Marseille, Venice and Barcelona acts typically name a destination overseas or a ship; Seville acts should name the Indies or a fleet; Geniza documents split between Indian Ocean / Mediterranean voyages and local shops or overland trade. Some Genoese and Venetian acts name only "quo voluerit" or a town reachable by land or sea, which will be `not-stated` or arguable.

## 4. Hardest distinctions

- **`joint-stock` vs `alongside`**: a clause saying the traveller's own money or goods go "cum" the commenda, or that profit and expenses are shared *per libram* with his other goods, can be read either as pooling into one stock or as separate goods in the same venture. The test will be whether the traveller's money is counted into the sum traded under the act (and shares in its profit split) or kept as his own and only reckoned pro rata for expenses.
- **`alongside` vs `not-stated`**: an expense clause like "expensas ... per libram" implies other goods are carried, but they may be other investors' commendas, not the traveller's own goods. I will code `alongside` only where the goods are said to be his.
- **Which party trades**: where the headings reverse the parties, and in Latin forms where "confiteor me accepisse" sits with the receiver, identifying the trading party from the act's own verbs will matter.
- **`not-stated` vs `.IL`**: on 110 dpi grey images, some deciding passages may be unreadable; I will separate a passage I cannot read from an act that lacks the passage.

## 5. Other expectations

- Some acts will turn out not to be partnerships (receipts, quittances, sales on credit, sea loans) and need the `not-a-partnership` flag; I expect perhaps 3-8 of these.
- OCR errors will break Roman act numbers in Scriba and may misplace act boundaries; I expect a few acts where locating the named act on its pages takes effort, and possibly one or two that cannot be found.
- I expect the text layer to miss or garble some deciding words (numerals, "de suo", "per libram"), so image reading will change a few codings from what the text layer suggests.
