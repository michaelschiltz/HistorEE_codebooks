# Bundle: the trading party's own goods in commercial partnership acts (2026-12-14)

A deed-level coding pass for HistorEE_codebooks. You code **two variables** in each of **91 acts**, drawn from six printed or digital editions of medieval and early modern commercial partnerships. Nothing else is asked of you. You code from the acts alone.

## What is in the bundle

- `sources/OG-01` … `sources/OG-91`: one folder per act. The order and the ids are random.
  - `act.txt` names the edition, the act's number and the printed page or pages. It then gives the act's text: the edition's text layer, or for the Geniza documents the edition and translation in `edition-and-translation.html`.
  - `page-<printed page>.png` holds the page images: grey, 110 dpi. For the Geniza documents the images are in `images.pdf`.
  - Where `act.txt` holds the text layer of whole pages, other acts on those pages appear too. **Code only the act named in the first lines of `act.txt`.**
- `PRIORS-TEMPLATE.md`: fill it **before you open `sources/`**.
- `templates/INSTANCES-header.csv`: the header of the file you hand back.
- `proposed-of/`: where everything you hand back goes.
- `PROMPT-own-goods-coding-2026-12-14.md`: the prompt as given to you.

## The two variables

**OG1, the trading party's own capital.** Does the party who trades (the agent, traveller, *tractator*, commendatary, factor or working partner) have capital of his own (goods, money, or a share in a ship's cargo) in the same venture as the capital he trades for the other party?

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

**Rules for both variables:**
- Code from the act, not from the editors. **Editorial headings, regests and notes are not evidence of roles or of terms.** One edition here has headings that reverse the parties in places.
- Quote the deciding words verbatim, in the edition's language, with a locator (printed page and line, or line of the Geniza edition).
- `not-stated` is a claim about the act. **An absence read off a text layer is a claim about the layer.** Before coding `not-stated`, read the act on the page image, and set `image_checked` to `y`.
- If an act is an abbreviated register entry whose clauses were left to a house formula, code what is written. Add `abbreviated` to `flags`.
- If an act is not a partnership or commission at all (a sale, a release, an exchange), still code what applies. Add `not-a-partnership` to `flags` and say why in `notes`.

## The editions' text layers

These were measured in earlier passes. Expect the following:

| Edition | What to expect |
|---|---|
| Genoa, *Giovanni Scriba* (Chiaudano & Moresco 1935) and *Guglielmo Cassinese* (Hall, Krueger & Reynolds 1938) | OCR text with misread letters and numerals. Scriba numbers its acts in Roman numerals, which the OCR breaks ("D CLXX.IY." for DCLXXIV). Each act is preceded by the editors' Italian regest and followed by their notes. |
| Marseille, Amalric 1248 (Blancard 1884–85) | Latin only. Blancard abridges the standard renunciation and closing formulae to "etc.", so the absence of a formula is never evidence that the notula lacked it. The OCR has "&" for "et", "rn" for "m", and "1." for "l." (libras). |
| Venice (Morozzo della Rocca & Lombardo 1940) | Latin, with the editors' writing removed. OCR misreadings ("l" for "t", "e" for "c") and, rarely, a line lost at an act's opening. |
| Barcelona (Madurell Marimón & García Sanz 1973) | Latin, with the editors' regest removed. Many acts are abbreviated register entries. |
| Seville (Martínez Gijón 1970, Apéndice documental) | Spanish deeds of the sixteenth century, in OCR over 1-bit scans. |
| Cairo Geniza (Princeton Geniza Project) | Judaeo-Arabic or Hebrew edition with an English translation. The translation is the project's; where it decides a state, check the edition's wording. |

## What you hand back, into `proposed-of/`

1. **`PRIORS-own-goods-2026-12-14.md`**, written from `PRIORS-TEMPLATE.md` before you open `sources/`. Print its sha256 in the chat.
2. **`INSTANCES-own-goods-2026-12-14.csv`**: one row per act, all 91, with the header in `templates/`.
3. **`NOTES-own-goods-coding-2026-12-14.md`**: how you read, what was hard, the acts you are unsure of, and why.
4. **The sha256 of the prompt as you received it**, printed in the chat at the start.
5. **These six answers**, at the end of the notes:
   - what was coded, and on what evidence;
   - what could not be coded, and why, saying for each absence whether the page image was read;
   - which of your own priors were falsified;
   - any state that did not fit the evidence;
   - any problem noticed and not repaired;
   - what you would read next.
