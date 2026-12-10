# Cells declined — `raiffeisen_kasse`, `schulze_delitzsch_verein`, 2026-08-30

## The blanket reason

**All 32 characteristics are declined on both forms, on one reason: no source was
consulted, because none is held.** See the adjudications file for the search that
established that.

This is **not** `.NR`. `.NR` says a source was read and was silent on the
question — the state `bazacle_mill AP1` and `asiento_averia AP1` are in. Here no
source exists to be silent. The schema has no token for that and should not
acquire one; the correct representation is the absence of a row, which is what
the census already uses for the 21 uncoded cells of `commenda` and the 30 of
`joint_stock`.

No `.NA` is claimed either. Inapplicability runs backwards and is evidence about
a parent characteristic (`waqf_khayri LR4`); asserting `.NA` here would smuggle
in a structural claim about forms nothing has been read about.

## The aimed cells — what a source would have to establish

The nine reachable targets (`LR5=na` is unreachable; see adjudications §2),
with the question each turns on. Written so that the next pass can be aimed
rather than re-derived, and so that a **miss stays legible**.

| target | characteristic | what the source must show for the target value | the likelier alternative, and why |
|---|---|---|---|
| `FP1=mutual-provision` | purpose orientation | the statutes' **declared** purpose is provision to members, not profit and not charity | `mixed`. Both models distributed a dividend and Schulze-Delitzsch defended profit expressly; `mixed` already holds 8 of 20 coded rows and is the census's sink for exactly this ambiguity. **A `mixed` here is a real result** — it would say the entity census has no pure cooperative because the institutions were not pure, not because the census cannot see them. |
| `LR4=P` | risk pooling | member-specific hazard mutualised **in part** — e.g. a reserve fund absorbing individual defaults up to a bound, beyond which liability reverts to members severally | `0` or `1`. `LR4` has never taken `P` in 18 coded forms, and the 08-29 criterion is binary by construction: *does the form mutualise a member-specific hazard, or divide one common exposure?* A `P` needs a bound visible in the statutes, not a judgement that pooling is "partial". |
| `LR3=P` | profit-and-loss sharing | returns shared proportionally to stake for **some** classes and as a fixed claim for others, within one entity | `1`. And if the two do differ by class, the standing rule is **split the type**, not code `P` — the `hegu_yingu`/`hegu_shengu` precedent. `P` here would be the error that rule exists to prevent. |
| `MG3=P` | entry restriction | membership open in principle but bounded by a stated numerical or territorial cap in the rules | `0` with the parish or district recorded in `notes`. See the hygiene note in the adjudications: awkward fit is not half-presence. |
| `LR4=P` co-target `MG3=P` | — | — | Both are `P` values on ternaries that have never taken `P`. Five `P` values are unused across the census and the vault's own note says "which may be honest". **Two of the nine targets being unused `P`s is worth knowing about the target list itself.** |
| `LR2=attenuated` | outcome coupling | decision-makers bound to outcomes **at one remove** — a salaried or elected board whose own exposure is capped or indirect | `coupled`. 16 of 18 rows are `coupled`; the one `veiled` is `waqf_khayri`. An unpaid Raiffeisen *Vorstand* under joint liability is as coupled as it gets. Schulze-Delitzsch's **paid** management is the better candidate of the pair. |
| `LR6=downside-only` | coupling symmetry | the decision-maker bears losses **without** a corresponding share of gains | Available only where `LR2 ≠ veiled`. An unpaid *Vorstand* member liable jointly for the *Kasse*'s debts and taking no dividend beyond his own share is the cleanest `downside-only` candidate this census has had. **This, not `FP1`, may be the pair's real contribution.** |
| `LR1=none` | liability extent | members bear **no** liability to third parties for the venture's obligations | Neither model. Raiffeisen is unlimited by construction; Schulze-Delitzsch is `limited` or `unlimited-joint` depending on regime and date. `none` is a value for a form where members are not obligors at all — a beneficiary form, not a cooperative. **This target is probably misaimed and should be expected to miss.** |
| `MG3=P` / `TS1=P` | perpetual succession | the entity persists across member death or exit **in part** — e.g. continuing but with a compulsory payout that can force dissolution below a member floor | `1`. 13 of 17 rows are `1`. A cooperative with a statutory minimum membership is the only route to `P`. |
| `TS4=1` | mutability of purpose | the general meeting can alter the entity's own **purpose**, not merely its rules, by internal decision | `0` or `P`. `TS4=1` has no instance in 13 coded rows and the registered-cooperative statutes were amendable but within a purpose fixed by registration. `P` is the honest landing spot and would still be the census's first non-`0`, non-`.NR` movement on that cell besides `bazacle_mill` and `casa_san_giorgio`. |

**Read the table as a set of falsifiable expectations, not a coding plan.** On
the reasoning above I would expect the pass to land `FP1=mixed` (a miss),
`LR1=unlimited-joint` and `limited` (a separation, but on values that already
have instances), and to have a real chance at **`LR6=downside-only`** and
**`LR2=attenuated`** — neither of which the brief singled out. If that is how it
falls, the pair will have been worth acquiring for cells nobody aimed at, which
is the same shape of result as `partenrederij` filling WP1 and `begijnhof` WP2.

## The comparative view this pass would have been coded against

`build_views.py` cannot produce it (adjudications §1), so it is reproduced here
from `data.csv` directly, for the four WP1 components. 26 forms; `--` = no row.

### `owner-shielding` — `AP3`, `LR1`

| form | AP3 | LR1 |
|---|---|---|
| asiento_averia | 1 | limited |
| bazacle_mill | P | limited |
| begijnhof | .NR | .NR |
| casa_san_giorgio | .NR | .NR |
| commenda | 0 | unlimited-several |
| hegu_yingu | .NR | .NR |
| isqa | 0 | unlimited-several |
| joint_stock | P | -- |
| maona_chios | .NR | .NR |
| maona_corsica | .NR | .NR |
| nakai_fictive_household | 0 | unlimited-joint |
| ortoq_equity | .NR | .NR |
| ortoq_loan | 0 | unlimited-several |
| partenrederij | P | limited |
| qirad | .NR | .NR |
| societas_maris | 0 | unlimited-several |
| voc_1602 | 0 | unlimited-several |
| voc_1612 | 0 | unlimited-several |
| voc_1623 | 1 | limited |
| waqf_khayri | .NA | .NA |

`unlimited-joint` has **one** instance. Both target forms bear on it.

### `risk-pooling` — `LR4`, `LR5`

`LR4`: `0`×15, `1`×3 (`asiento_averia`, `begijnhof`, `nakai_fictive_household`).
`LR5`: `.NA`×15, `diversifying`×2, `synchronising`×1. No `P`, no literal `na`.

### `loss-sharing` — `LR3`, `CF2`

`LR3`: `1`×18, `0`×3 (`begijnhof`, `ortoq_loan`, `waqf_khayri`). No `P`.
`CF2`: `.NA`×8, `0`×7, `1`×2, `P`×1, `.NR`×1.

### `outcome-coupling` — `LR2`, `LR6`

`LR2`: `coupled`×16, `veiled`×1, `.NR`×1. No `attenuated`.
`LR6`: `symmetric`×11, `upside-only`×3, `.NA`×1, `.NR`×3. No `downside-only`.

**The two facets the brief aimed at are the two that are nearest to constant.**
`LR2` and `LR3` each carry one value across almost every coded form, which is the
`VF1` situation the pooling-census scheme note describes: a characteristic with
one value across the census is carrying no information. That is the strongest
argument for acquiring this pair, and it is stronger than the `FP1` argument the
brief leads with.
