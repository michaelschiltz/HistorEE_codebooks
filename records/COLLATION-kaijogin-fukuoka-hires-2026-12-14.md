# Collation — kaijogin-2026-12-08: the open readings on the museum's high-resolution scans

Read on 2026-12-14 by a claude.ai chat (`claude-opus-5-5`, effort `high`), at MS's request, the day the Fukuoka City Museum published high-resolution scans of the Shimai deeds in its database. It answered MS's enquiry. **No coded cell depends on any reading here.** This file succeeds, on the fields below, `records/COLLATION-kaijogin-fukuoka-names-2026-12-08.md` and `records/COLLATION-kaijogin-matsutake-book-2026-12-09.md`. The frozen instance files are not edited.

Ruled by MS on 2026-12-14 at 16:02 JST («Yes»), answering a proposal to record these readings.

## Conditions, which limit every reading below

- **The scans.** They are reached from each record's «拡大» link in the museum's image viewer (`jmapps.ne.jp/fukuokacity/pict_viewer.html`).
  - 2003B00122 (data_id 162667): 4254×10000 px.
  - 2003B00124 (162669): 7298×10000 px.
  - 2003B00132 (162677): 8915×10000 px.
  - The museum's letter of 2026-12-14 says they were digitised from film, so some passages may be less clear. The strokes read here are sharp.
- **How they were read.** In MS's Chrome, by drawing crops of the loaded image onto a canvas at about 1:1. Nothing was downloaded.
- **Rights.** All three records now carry the RightsStatements.org mark NoC-CR (no copyright, contractual restrictions); on 2026-12-07 they carried «no copyright». The museum's letter of 2026-12-11 settles how the scans may be used:
  - its image-use permission covers publishing images in media;
  - research viewing is to be done in its database, which it re-published at high resolution for this purpose;
  - MS withdrew his application for image data the same day, undertaking to apply through the usual procedure before publishing any image.
  
  The scans are therefore read in the database and not copied into the repository or Zotero.
- **Not independent.** The reader had seen the catalogue, Matsutake 1989a and 1989c, and both earlier collations. A reading that agrees with any of them is weak confirmation.

## Readings

| Document   | Field                    | Before (2026-12-08/09)                                          | On the scan                                                          | Confidence |
|------------|--------------------------|-----------------------------------------------------------------|----------------------------------------------------------------------|------------|
| 2003B00124 | after 御朱印             | 御朱印〔船〕: image 船, Matsutake 1989c, 33 omits it            | 御朱印船ニ: col. 3 ends 印 (cursive, 下-shaped); col. 4 opens 舩, ニ | high       |
| 2003B00124 | first glyph of 「?さ付」 | か (catalogue, Matsutake Table 2) or つ; undecided              | a single つ-shaped hook, no dot or vertical: つ as written           | medium-low |
| 2003B00132 | second glyph of surname  | 丸 or 尾 undecided; catalogue and Matsutake 丸; blind coding 尾 | 尾: 尸 frame, crossing stroke, 毛's hooked tail; no 九 with dot      | medium     |
| 2003B00122 | sender's given name      | 二郎(右)衛門 preferred, medium-low; Matsutake 又左衛門          | leans 又左衛門; no separate 右                                       | medium-low |

**2003B00124.**
- **御朱印船.** The glyph closing column 3, read on 2026-12-09 as a possible extra character, is the cursive 印 of 御朱印. Column 4 opens with 舩 and a small ニ. The deed therefore reads 「小浜民部殿御朱印／船ニ持渡申」, and Matsutake's print drops 船. This settles the divergence recorded in the 2026-12-09 collation.
- **「?さ付」.** The first glyph is one hooked stroke opening to the left, with no dot and no vertical. As written it is つ. A か from 可 can reduce to a hook in a fast hand, so the catalogue's かさ付 is not excluded.

**2003B00132.** The second glyph has three parts: a left-falling stroke under a hooked top, which is the 尸 frame; a crossing stroke; and a long tail hooked to the right, which is 毛. There is no 九-shaped hook with an inner dot, as 丸 would need. 力尾 is preferred, against the catalogue and Matsutake's Table 2. It agrees with the blind reading of 2026-12-08, «力尾…», which was made at 1054 px.

**2003B00122.** After 勝野 come four units:
1. a hooked フ-stroke descending far to the lower left;
2. a separate short tick to its lower right;
3. a vertical turning into a ろ-shape;
4. a long sweep ending in an open loop over the 花押 and seal.

- **右.** No unit is left for 右, so the catalogue metadata's 勝野二郎右衛門 is the least supported reading. Its own title, 勝野二郎衛門, has none either.
- **又 or 二.** Units 1 and 2 fit cursive 又 (フ with its crossing dot) better than 二, which is two short strokes, joined or not, and does not descend.
- **左 or 郎.** Unit 3 fits the エ of a cursive 左 as well as the 阝 of 郎, so it does not decide.
- **The lean.** The reading of 2026-12-08, made at 311 px, preferred 二郎 because of unit 3. With unit 1 now clear, the lean moves to Matsutake's 又左衛門. The body writes 高尾市左衛門 and 荒木惣右衛門, but neither gave a clean comparison for 左 or 衛門.
- **MS's own reading of the scan should decide.**

## Consequences

- **No cell changes.** No row of `data.csv` or `recodings.csv` names any of these people or the ship.
- **For these fields this file supersedes the earlier collations:**
  - FK-2003B00124: 御朱印船; borrower 〔つ/か〕さ付 忠右衛門;
  - FK-2003B00132: 力尾次兵衛 (given name as before, medium-low);
  - MT-11a, MT-11b, FK-2003B00122a/b: 勝野又左衛門, medium-low, against the catalogue's 勝野二郎右衛門.
- **`references/works.csv`:** the row for 2003B00122 points here.
- **Still open:**
  - MS's reading of 2003B00122;
  - the given name of 2003B00132 (次兵衛, not rechecked here);
  - the first glyph of 2003B00124;
