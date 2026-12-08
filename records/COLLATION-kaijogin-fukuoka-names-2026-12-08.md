# Collation — kaijogin-2026-12-08: four signatures on the Fukuoka images against the museum catalogue

The image check flagged in `records/RULINGS-kaijogin-adjudication-2026-12-08.md` ("Seen in Zotero after the freeze") and logbook 5 (2026-12-08). The applying chat (`claude-opus-5-5`) did it on 2026-12-08 at MS's request. **No coded cell depends on any of these names.** The frozen instance files are not edited; this file is their successor on these four name fields.

## Conditions, which limit every reading below

- **Not independent.** The reader had seen the museum catalogue's names, and Matsutake's reading of 2003B00122, before looking. A reading that agrees with the catalogue is therefore weak confirmation. Where this file prefers the catalogue, it says which strokes carry that preference.
- **Resolution.** The museum images in the bundle are 2003B00122 311×1200 px, 00124 858×1200, 00131 1414×1200 and 00132 1054×1200. Each signature was cropped, contrast-stretched and enlarged 3–9×. The museum's larger media files could not be fetched from the maintainer's machine. Enlargement adds no information.
- **The blind coding's readings were not independent either.** Where a document is printed by Matsutake, the coder read the image with his transcription beside it (FK-2003B00122a, notes).

## Readings

| Document   | Instance files (frozen)                           | Catalogue                                       | This reading                                       | Confidence                                     |
|------------|---------------------------------------------------|-------------------------------------------------|----------------------------------------------------|------------------------------------------------|
| 2003B00124 | borrower '忠右衛門 (surname not securely read)'   | かさ付忠右衛門                                  | 「?さ付」 written small above 「忠右衛門」         | 忠右衛門 high; さ付 high; the first glyph low  |
| 2003B00131 | borrower 'not securely read'                      | 本山助右衛門                                    | 「本山助右衛門」, the catalogue's reading          | medium                                         |
| 2003B00132 | borrower 'not securely read (力尾…左衛門?)'       | 力丸次兵衛                                      | 「力[丸/尾]次兵衛」                                | 力 high; 丸 or 尾 undecided; 次兵衛 medium-low |
| 2003B00122 | borrower and sender 勝野又左衛門 (with Matsutake) | 勝野二郎右衛門 (metadata); 勝野二郎衛門 (title) | 「勝野二郎(右)衛門」 preferred to 「勝野又左衛門」 | medium-low                                     |

**2003B00124.** Three small glyphs stand above the given name. The second is a clear さ and the third a clear 付. The first is a single hooked stroke. It fits the variant kana か written from 可, as the catalogue reads it, and it fits つ; the image does not decide between them. 「かさ付」 may be a style or a place rather than a surname. The given name 忠右衛門 is clear, and the addressee 嶋井権平 is legible.

**2003B00131.** 山 and 助 are clear, and 本 stands at the head of the column. 右 and 左 cannot be told apart at this resolution. Nothing in the image goes against the catalogue.

**2003B00132.**
- **Surname.** The first glyph is a clear 力. The second has a cross-stroke inside its top, which suggests 尾, and a hooked tail ending in a dot, which suggests 丸; the image does not decide.
- **Given name.** The given name reads as three units: an 'し'+'ヒ' form, then a form with a crossing stroke, then a box with a vertical running into a long sweep. That fits 次 (two dots and 欠), 兵 and 衛 (its middle part drawn as a box, then the sweep). 左衛門 would need a separate 門 after the 衛, and none is written. The blind reading '力尾…左衛門?' took the 'し'+'ヒ' unit as part of the surname. This reading prefers 次兵衛, with the caveat on independence above.

**2003B00122** (= Matsutake 1989a doc. 11).
- **What is written.** After 勝野 come a hooked '7'-shaped stroke; a vertical with a tick to the right, followed by a 'ろ'-shaped stroke; and a long sweep ending in a loop beside the seal and signature mark.
- **Why 二郎 is preferred.** The 'ろ' form is the usual cursive of 阝 in 郎. 左 in cursive is written as ナ with エ, not as ろ. The sequence therefore fits 二 (two strokes run together into the hook) and 郎 better than 又 and 左.
- **右.** Whether 右 is written cannot be told. The sweep has room for 衛門 alone, as in the museum's title 「勝野二郎衛門」, or for 右衛門 run together, as in its metadata.
- **Matsutake.** His 又左衛門 is therefore in doubt.
- **The blind coding.** Its «勝野又左衛門 read» on the image was made with his print beside it, and does not count as a second witness.

## Consequences

- **No cell changes.** No `data.csv` or `recodings.csv` row names any of these people.
- **The frozen instance files keep their readings** (`records/` is append-only). For these four name fields this file supersedes them:
  - MT-11a, MT-11b and FK-2003B00122a/b, borrower or lender: 勝野二郎(右)衛門, medium-low, against Matsutake's 勝野又左衛門;
  - FK-2003B00124: かさ付 忠右衛門;
  - FK-2003B00131: 本山助右衛門;
  - FK-2003B00132: 力[丸/尾]次兵衛.
- **What would settle the open points:**
  - a larger image from the museum, under its image-use procedure (museum.city.fukuoka.jp/about/photo.html);
  - or a reading of the documents themselves;
  - or a reader who has not seen the catalogue.
  - The open points are 2003B00122's 二郎/又左, 2003B00132's 丸/尾, and the first glyph of 2003B00124.
