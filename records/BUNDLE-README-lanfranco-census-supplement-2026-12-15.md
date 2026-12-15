# Bundle: who bears the loss in a Genoese notary's partnership acts (Lanfranco, 1202–1226), supplement

A deed-level coding pass for HistorEE_codebooks. You code **seven variables** in each partnership act of one notarial cartulary: Lanfranco (1202–1226), edited by H. C. Krueger and R. L. Reynolds, *Notai liguri del sec. XII e del XIII* VI, Genova 1951–1953, tomo II. You code from the acts alone.

This bundle completes an earlier pass over the same cartulary. Its items are acts that the earlier pass should have contained and did not, because of an error in the operator's selection script. The earlier pass was coded under the rules below; the conventions its coders adopted where the rules leave a choice are in `CONVENTIONS.md`, and you follow them too, so that all the acts are coded alike.

## What is in the bundle

- **`sources/LF-<act number>/act.txt`**: one folder per item, 96 in all, every one an act of tomo II whose editorial regest names an *accomendacio* or a *societas* contracted. There are no check items.
  - `act.txt` gives the tomo, the act number and its printed page(s). Then comes the act's text from the edition's text layer. Last, **for reference only**, comes the text of the act before it.
  - Code only the act named in the first lines.
- **`sources/pages/T2-p<printed page>.png`**: the page images, grey, 110 dpi. `act.txt` names the ones for each act.
- **`CONVENTIONS.md`**: the earlier coders' reading and conventions, quoted from their notes. Read it before you write your priors.
- **`PRIORS-TEMPLATE.md`**: fill it **before you open `sources/`**.
- **`templates/INSTANCES-header.csv`**: the header of the file you hand back.
- **`proposed-of/`**: where everything you hand back goes.
- **`PROMPT-lanfranco-census-supplement-2026-12-15.md`**: the prompt as given to you.

The work runs in one session.

## The variables

**LN1, who bears the loss of the capital entrusted to the trading party.** The trading party is the one who trades: the agent, traveller, *tractator*, commendatary, factor or working partner.

| State | Code it when the act … |
|---|---|
| `investor` | places the loss or peril of the capital on the party who supplied it (e.g. *ad tuum risicum*, *ad risicum et fortunam* of the investor). |
| `agent` | obliges the trading party to restore the capital whatever befalls it: an unconditional promise to repay the capital, or an express guarantee. |
| `shared` | divides loss between the parties, pro rata or in fixed shares. |
| `not-stated` | does none of these. |
| `.IL` | the deciding passage is illegible on the image. |

**Reading convention for LN1 (ruled before this coding):**
- **A promise to *pay* the capital at a term counts as `agent`**: *dare* or *solvere promittit capitale*, with or without a penalty such as *sub pena dupli*. So does an express guarantee (*salvum in terra*, *super me*).
- **A duty to *bring back* or to account does not count as `agent`**: *reducere*, *portare et reducere*, *in potestatem … reducere et consignare*, *cum toto proficuo quod Deus dederit*. Code `not-stated` unless a peril clause in the act allocates the loss.
- **A general penalty does not turn a bring-back act into a debt.** A closing clause such as *Que omnia promitto tibi attendere et observare, sub pena dupli* secures all the act's terms. It is not a promise to pay the capital. Only a promise whose object is the capital itself (*dare/solvere … capitale*) is `debt` and `agent`.

**FORM, the formula by which the act deals with the return of the capital.**

| State | Code it when the act … |
|---|---|
| `debt` | promises to pay (*dare*, *solvere*) the capital at a term. |
| `bring-back` | promises to bring back or account (*reducere*, *portare*, *consignare*). |
| `explicit-peril` | allocates loss or peril in words (whatever else it says). |
| `other` | does something else; say what in `notes`. |
| `none` | says nothing about the return of the capital. |

**PC, whether the act treats total loss and partial loss or damage differently:** `yes | no | no-clause`.
- `yes`: the act gives total loss (the loss of the ship or of all the goods) a different consequence from partial loss or damage. An example is a duty that holds only if the ship arrives *cum maiore parte rerum*.
- `no`: the act has a loss or peril clause that makes no such distinction.
- `no-clause`: the act has no loss or peril clause.

**PCT and PCP, only where PC = `yes`.** Who bears total loss (PCT), and who bears partial loss or damage (PCP): each `investor | agent | shared | not-stated`.

**OG1, the trading party's own capital.** Does the trading party have capital of his own (goods, money, or a share in a ship's cargo) in the same venture as the capital he trades for the other party?

| State | Code it when the act shows that … |
|---|---|
| `joint-stock` | the trading party's own capital is contributed to the capital traded under this act: a common stock, *societas*, or joint fund to which both parties contribute. |
| `alongside` | the trading party's own goods or money travel in the same venture (the same voyage, ship or caravan) **outside** the capital traded under the act. Examples: his other goods traded together with it, with expenses or profit reckoned *per libram*; goods of his own kept and invested separately; goods of his own loaded with it. |
| `both` | both of the above. |
| `none-carried` | the act states that the trading party carries, or may carry, nothing of his own, or forbids him to add his own goods. |
| `not-stated` | the act says nothing on the point. |
| `.IL` | the passage that would decide is illegible on the image. |

**OG2, terrain.** Does the venture go by sea?

| State | Code it when … |
|---|---|
| `sea` | the act names a voyage by sea, a ship or galley, or an overseas destination. |
| `land` | the act names an overland journey, a local shop or workshop, or trade with no voyage. |
| `not-stated` | neither. |

## Rules for every variable

- **Code from the act, not from the editors.** The Italian regests that head the acts, and the editors' notes, are not evidence of roles, terms or destinations.
- **Quote and locate.** Quote the deciding words verbatim, in Latin, with a locator: printed page and line.
- **`not-stated` and `no-clause` are claims about the act.** An absence read off a text layer is a claim about the layer. Before coding either, read the act on the page image, and set `image_checked` to `y`.
- **Continuations are coded by reference to the act they continue** (ruled before this coding). An act drafted *Item a …*, *similiter*, *eodem modo* or *ut supra* under an earlier act incorporates that act's terms. Code its states from the earlier act where it does not state its own; put that act's number in `continuation_of`; quote the earlier act where it decides a state.
- **Abbreviated entries.** If an act is an abbreviated register entry whose clauses were left to a house formula, code what is written and add `abbreviated` to `flags`.
- **Not a partnership.** If an act is not a partnership contract at all (a receipt, a sale, a loan, a procuration), still code what applies. Add `not-a-partnership` to `flags` and say why in `notes`.
- **Duplicates.** If two items are the same act, code both identically and add `duplicate` to `flags` on both.

## The text layer

Measured by the operator against the page images (tomo I, printed pp. 203 and 348; tomo II, printed p. 57):
- **Words are often split by spaces**, heavily in tomo I and less in tomo II: "W ilielm o", "te rm inu m", "o m n ia p r o m itto". Search loosely.
- **Names misread, in the regests too:** the regest of act 1037 reads "Cista" for *Gisla*.
- **Numerals, fractions and Roman numerals are garbled:** ".clI½." reads ".cuV2."; ".vII." reads ".vu.". Act numbers are sometimes broken ("4'5." for 455). Amounts need the image.
- **Letters are otherwise reliable, and the structure is preserved:** regest, Latin act, then the editors' footnotes ("(1) In sopralinea: …").
- **The text of an act can run on** into the next act's regest. Stop at the next act's number.

## What you hand back, into `proposed-of/`

1. **`PRIORS-lanfranco-census-supplement-2026-12-15.md`**, written from `PRIORS-TEMPLATE.md` before you open `sources/`. Print its sha256 in the chat, and wait for the maintainer's commit before opening any act.
2. **`INSTANCES-lanfranco-census-T2S-2026-12-15.csv`**: one row per item, with the header in `templates/`. Save every twenty acts.
3. **`NOTES-lanfranco-census-coding-supplement-2026-12-15.md`**: how you read, any convention you add where neither the rules nor `CONVENTIONS.md` decides, what was hard, the acts you are unsure of, and why.
4. **The sha256 of the prompt as you received it**, printed in the chat at the start of the session.
5. **These six answers**, at the end of the notes:
   - what was coded, and on what evidence;
   - what could not be coded, and why, saying for each absence whether the page image was read;
   - which of your own priors were falsified;
   - any state that did not fit the evidence;
   - any problem noticed and not repaired;
   - what you would read next.
