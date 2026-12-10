# Correction — chartered-corporation 2026-09-06: the prompt the coding chat was given is the bundle's copy, not PROMPT-chartered-corporation-coding-v2

`PROMPT-chartered-corporation-coding-v2-2026-09-06.txt` (90 lines, sha256 `ce9ed535dccbf699217ace858c88c688ef225a58becb725fad525a0e539f310a`, first committed in `e837efc` on 2026-09-08) has stood since then as what the blind coding chat of 2026-09-07 was given. It was not. The chat was given `PROMPT-chartered-corporation-coding-v2-bundle-copy-2026-09-06.txt` (145 lines, sha256 `d69a7c9b05314f99f40fc4ab68016c6ee5be0a97738891e56615c352d2664fef`), which was taken from the root of `~/GitHub/_blind-chartered-corporation-2026-09-06` on 2026-12-10 (`NOTES-bundle-rescue-2026-12-10.md`). Ruled by MS on 2026-12-10. Both files are kept as they are; this file corrects what the first is taken to be.

## The evidence

The coding chat's own record, `NOTES-chartered-corporation-coding-2026-09-07.md` (sha256 `4e79d9ef51975900678b35e17b564cacbea5e1a750735829632d0dbb7284cef6`), repeats four things that are in the bundle's copy and not in the tracked one:

1. **The offset's basis.** §1: "The operator handed over `printed = PDF − 18` and said it rested on 301 folio points plus eight structural checks." Only the bundle's copy states the 301 folio points and eight checks; the tracked copy tells the coder to derive the offset and gives no basis.
2. **The channels, by name.** §0: "No Zotero call, no web search or fetch, no other blind bundle, no prior chat". The bundle's copy forbids exactly these four. The tracked copy names the repository, the vault and the Zotero store only.
3. **The stale references to `codebook.md`.** §0 says the file is missing from every dataset, that `CLAUDE.md`, `CONTRIBUTING.md` and `README.md` still refer to it, and that it was not regenerated. That paraphrases a paragraph of the bundle's copy ("Two you will certainly meet") which the tracked copy lacks.
4. **Placeholder ids.** The deliverables use `OF-XXXX-01`…`-32`, as the bundle's copy instructs ("use PLACEHOLDER ids").

The timing fits. The bundle's copy has the modification time 2026-09-07 07:01 UTC (16:01 JST); the coder's deliverables in the bundle's `proposed-of/` are dated 07:28 UTC the same day. The tracked copy entered the history a day later. Where it came from (an earlier draft of v2 kept in `proposed-of/`, or a later condensation) is not established.

## What the correction does and does not change

- **The blind is not weakened by it.** A term check of the bundle's copy against the ten predictions withheld in `NOTES-chartered-corporation-england-2026-09-06.md` (`creditor`, `priority`, `AP1`–`AP3`, `LR1`, "128", the count of 13, the owner-shielding thesis) finds none of them, as for the tracked copy. The correction of 2026-09-06 (iv) in that brief, that v2 "names no page and no conclusion", holds for the prompt actually given.
- **One statement in the given prompt was wrong about the source.** Declaration (iii) told the coder that Harris rejects the reading of `Dari-Mattiacci et al. 2013` "by name". The coder found 0 hits for `Dari-Mattiacci` across the full text (§6 of its notes). This is a claim about the source's content made in the prompt, and it was false for this book; it is not one of the withheld predictions, and the coder did not rely on it.
- **Who cites `PROMPT-chartered-corporation-coding-v2-2026-09-06.txt` as the prompt given** should read it with this file. The channel-check for this batch is to be read against the bundle's copy.
