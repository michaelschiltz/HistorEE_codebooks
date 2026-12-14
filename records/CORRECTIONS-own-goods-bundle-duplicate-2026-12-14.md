# Corrections: one act drawn twice into the own-goods bundle, 2026-12-14

**What happened.** The own-goods bundle (`_blind-own-goods-2026-12-14`) holds 91 items for 90 acts. OG-69 and OG-77 are both Amalric 1248 (Blancard), notula 41 (t. I, pp. 280–281), an act "ex causa comande vel societatis". The coding chat found it: same text, byte-identical page images, coded identically, both flagged `duplicate` (`NOTES-own-goods-coding-2026-12-14.md`).

**Cause.** An operator error. The commenda-primary pass records notula 41 as two instances, `AMA-0041-C` and `AMA-0041-S` (`INSTANCES-commenda-primary-2026-09-28.csv`, one per type of the alternative). Both meet the loss-frame rule. `BUILD-own-goods-bundle-2026-12-14.py` drew frame L by instance, not by act, so the act entered L twice (`KEY-own-goods-2026-12-14.csv`: OG-69 = `AMA-0041-C`, OG-77 = `AMA-0041-S`, both group L). The N sample of that corpus was drawn from `-C` instances only and is not affected. No other act appears twice: checked on the key (instance ids stripped of their type suffix) and on the coder's edition and act references.

**Consequence.** Frame L holds 30 distinct acts, not 31. Under `RULINGS-own-goods-adjudication-2026-12-14.md`, ruling 3, the act counts once, under OG-69; both copies are in L, so it is not excluded. Both copies are coded `land`, so the act is outside the sea sample and the test is unaffected. The SELECTION brief's frame count (L = 31) is left as written and is corrected here.

**For later batches.** A frame drawn from an instance file is deduplicated by act before sampling.
