"""Adjudication of geniza-partnership-2026-12-03: derive the split rows (MS rulings 1-8, 2026-12-03) from the frozen instance files.
Usage: python3 split.py <dir holding the frozen INSTANCES-/INSTANCE-CHARS- files> <outdir>
Reads the frozen files only; writes placement, instance delta, proposed rows and type rows to <outdir>."""
import csv, collections, sys
IN, OUT = sys.argv[1], sys.argv[2]
ch = list(csv.DictReader(open(IN + '/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv', encoding='utf-8')))
ins = {r['pgpid']: r for r in csv.DictReader(open(IN + '/INSTANCES-geniza-partnership-2026-12-03.csv', encoding='utf-8'))}

# MS ruling 1: placement by the instance-level CF1 (A: 0; B: 1 or P); the rest are assigned-unplaced, counted in neither row.
A = ['1103', '2601', '2719', '4286', '5353', '7252', '8872', '9290']
B = ['1774', '2094', '2180', '2513', '2717', '2734', '2981', '3168', '3524', '5335', '5351', '9252']
ASG = [p for p, r in ins.items() if r['assigned'] == 'y' and p != '1421']
U = [p for p in ASG if p not in A + B]
assert len(ASG) == 30 and len(U) == 10, (len(ASG), U)
cf1 = {r['instance_id'][6:]: r['state'] for r in ch if r['char_id'] == 'CF1'}
assert all(cf1[p] == '0' for p in A) and all(cf1[p] in ('1', 'P') for p in B)
A8 = {('1103', 'RB1'), ('3430', 'MG2')}

# MS ruling 7: VF1 gains stipulated-trust. Instance recodes (the frozen file is not touched; these go in the delta file).
RECODE = {
    ('1774', 'VF1'): ('stipulated-trust', 'the declarant makes the investor "trusted like two valid witnesses" in all he says is due of the capital: a party\'s word made decisive by stipulation.'),
    ('2601', 'VF1'): ('stipulated-trust', 'mutual neʾemanut ("each of them is trusted as two valid witnesses"); the object of the trust is lost, so the clause is counted as general. Low.'),
    ('4286', 'VF1'): ('stipulated-trust', 'the managing father is believed as two witnesses on all his dealings, free of any oath.'),
}
HELD = {
    ('2734', 'VF1'): 'held at .NR (MS ruling 10): the clause trusts the working party "on the profit"; VF1 asks how a loss is established.',
    ('3445', 'VF1'): 'held at .NR: Yaḥyā\'s statement alone (C9/A6); unplaced in any case.',
}


def st(p, c):
    if (p, c) in RECODE: return RECODE[(p, c)][0]
    for r in ch:
        if r['instance_id'] == 'PGPID-' + p and r['char_id'] == c: return r['state']
    return None


def dist(c, V):
    d = collections.defaultdict(list); oth = collections.defaultdict(list)
    for p in V:
        s = st(p, c)
        if s is None: continue
        if (p, c) in A8: oth['excluded under A8'].append(p + '=' + s)
        elif s in ('.NR', '.IL'): oth[s + ' at instance'].append(p)
        else: d[s].append(p)
    return d, oth


def fmt(d, oth, V):
    tot = sum(len(v) for v in d.values()); nos = sum(len(v) for v in oth.values())
    s = '; '.join(f"{k} {len(v)} (PGPID {', '.join(v)})" for k, v in sorted(d.items(), key=lambda x: -len(x[1])))
    o = ''.join(f"; {k} {len(v)} ({', '.join(v)})" for k, v in oth.items())
    return f"{tot} state it: {s if s else 'none'}. Silent: {len(V) - tot - nos}{o}."


def counts(c, var):
    V = A if var == 'A' else B
    d, oth = dist(c, V); du, ou = dist(c, U)
    out = f"COUNTS over the {len(V)} instances of variant {var}: " + fmt(d, oth, V)
    if du or ou:
        out += f" UNPLACED (assigned, in neither row, not counted; MS ruling 1): " + fmt(du, ou, U)
    return out


def q(p, c):
    for r in ch:
        if r['instance_id'] == 'PGPID-' + p and r['char_id'] == c:
            return f"«{r['quote']}» ({r['locator']})"
    raise KeyError((p, c))


SRC = ('source_class: primary-transactional (Geniza deeds, court records and notes read in full in their digital editions; '
       'PGP dataset pgp-metadata commit 82678cbc, CC BY-NC 4.0). ')
REF = ('records/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv, records/INSTANCES-geniza-partnership-2026-12-03.csv, '
       'records/INSTANCE-PLACEMENT-geniza-partnership-2026-12-03.csv and records/INSTANCE-CHARS-DELTA-geniza-partnership-2026-12-03-adjudication.csv; '
       'editions as cited per instance: Ackerman-Lieberman 2007; Goitein, unpublished editions; Weiss 1967; Weiss 1970; Gil 1983; '
       'Goitein and Friedman 2009; Khan 1993')
LANG = 'jrb'  # MS ruling 8
TAIL = ('Re-derived after adjudication under RULINGS-geniza-partnership-2026-12-03 (MS, 2026-12-03) from the frozen instance files; '
        'the cell itself is unreviewed. coder_effort high is the effort the maintainer asked for; the coding chat cannot see or set its own '
        'effort and has not verified it. source_lang jrb (MS ruling 8): the quoted passages are Judaeo-Arabic unless the quotation is marked '
        'Hebrew or Aramaic.')
C6 = 'FLAG C6/A11, RULED (MS ruling 5): .NR upheld; naming the arrangement or its fund is not holding property.'
THIN = 'THIN (MS ruling 6): rests on {n} instance(s); kept at low and barred from any comparative claim until the 20 held-back documents are coded.'
TIE = 'TIE (MS ruling 2): a tie is .TI, never P; CONTRIBUTING §4 governs over the tie clause of S5.'
F = ['record_id', 'type_id', 'char_id', 'value', 'confidence', 'articulation', 'source_ref', 'source_lang', 'coder',
     'source_read', 'reviewed_by', 'review_status', 'notes', 'coder_model', 'coder_effort']
TID = {('OF', 'A'): 'geniza_partnership_joint', ('OF', 'B'): 'geniza_partnership_capital_labour',
       ('LM', 'A'): 'geniza_partnership_joint_alloc', ('LM', 'B'): 'geniza_partnership_capital_labour_alloc'}
rows = []; seq = collections.Counter()


def row(ds, var, c, v, conf, art, ps, note, flags=()):
    seq[ds] += 1
    sref = ('PGPID ' + ', '.join(ps) + '; ' + REF) if ps else REF
    lang, sread = LANG, 'full'
    if v == '.NA': conf = art = lang = sref = sread = '.NA'
    if v == '.NR': conf = art = '.NR'
    n = SRC + ' '.join(flags) + (' ' if flags else '') + note
    if v != '.NA': n += ' ' + counts(c, var)
    n += ' ' + TAIL
    n = n.replace('\n- ', ' ').replace('\n', ' ')
    rows.append((ds, dict(record_id=f'{ds}-XXXX-{seq[ds]:02d}', type_id=TID[(ds, var)], char_id=c, value=v, confidence=conf,
                          articulation=art, source_ref=sref, source_lang=lang, coder='ai', source_read=sread, reviewed_by='none',
                          review_status='unreviewed', notes=n, coder_model='claude-opus-5-5', coder_effort='high')))


OA = [
 ('LP1', '.NR', '', '', [], 'NOT RECORDED. No instance treats the arrangement as a person or states its standing; C5 bars filling it from Jewish or Islamic law.'),
 ('LP2', '.NR', '', '', [], 'NOT RECORDED. All eight designate the arrangement (שרכה; 5353 also מתפאוצאן, 7252 שותפות); none states that it holds property in its own name. 5353 calls the stock "ours together". The strongest passages of the corpus (2513, 5335) fall in variant B.', [C6]),
 ('LP3', '.NR', '', '', [], 'NOT RECORDED. No instance has the arrangement sue or be sued.', [C6]),
 ('AP1', '.NR', '', '', [], 'NOT RECORDED. No instance of variant A ranks the arrangement\'s creditors against a partner\'s.', [C6]),
 ('AP2', '.NR', '', '', ['4286'], 'NOT RECORDED. 4286 frees each partner from selling the shop for cash at the end and divides everything in halves (ll. 39-40): a rule on division among the partners, not protection from partition.', [C6]),
 ('AP3', '.NR', '', '', [], 'NOT RECORDED. No instance of variant A answers. The one instance that answered in the frozen coding (1111: the partners take the shop\'s debts upon themselves) is assigned but unplaced and is not counted (MS ruling 1).'),
 ('AP4', '.NA', '', '', [], 'INAPPLICABLE: there is no founder endowment; the arrangement arises by contract (AP4 locator fixed 2026-08-30).'),
 ('TS1', '.NR', '', '', [], 'NOT RECORDED. No instance states what happens on a partner\'s death.'),
 ('TS2', 'fixed-term', 'medium', 'articulated', ['1103', '2719', '7252', '8872', '4286'], 'Modal, four of five that answer. Example: ' + q('8872', 'TS2') + '. The terms run from one to two years. 4286\'s "until our capitals are recovered" is a term ending on a condition, coded open at instance level for want of a value; recorded as a vocabulary gap, no value added (MS ruling 7).'),
 ('TS3', 'P', 'low', 'articulated', ['7252'], 'One instance: dissolution before the term at a stated price: ' + q('7252', 'TS3') + '.', [THIN.format(n=1)]),
 ('TS4', '.NR', '', '', [], 'NOT RECORDED.'),
 ('CI1', 'common', 'medium', 'articulated', ['1103', '2601', '4286', '5353', '7252', '2719', '8872', '9290'], 'Modal, five of eight. Example: ' + q('1103', 'CI1') + '. several-accounts in 2719 and 8872 (each partner works his own locality or business, outcomes pooled); none in 9290, a labour-only partnership with no capital.'),
 ('CI2', 'P', 'low', 'articulated', ['7252'], 'One instance: withdrawal before the term at a penalty: ' + q('7252', 'CI2') + '.', [THIN.format(n=1)]),
 ('CI3', '.NR', '', '', ['2719'], 'NOT RECORDED. 2719 bars a partner from taking anyone into partnership in the locality he holds (ll. 14-16): a bar on sub-partnership, not on assignment; recorded, not coded.'),
 ('CI4', '.NR', '', '', [], 'NOT RECORDED.'),
 ('CI5', 'segregated', 'low', 'articulated', ['2601'], 'One instance: ' + q('2601', 'CI5') + '. The 2:2 tie of the frozen coding dissolves under the split: the two commingled instances (2180, 3524) are in B, the other segregated one (3084) is unplaced.', [THIN.format(n=1)]),
 ('LR1', '.NR', '', '', [], 'NOT RECORDED. No instance states the partners\' liability to third parties in terms. 5353\'s מתפאוצאן "in mufāwaḍa in all we have" is a scope word and not liability evidence (C4).'),
 ('LR2', 'coupled', 'high', 'articulated', ['1103', '2719', '8872'], 'Unanimous: every instance gives each deciding partner a share of the outcome.'),
 ('LR3', '1', 'high', 'articulated', ['1103', '2719', '8872'], 'Unanimous. Example: ' + q('1103', 'LR3') + '. Halves in the two-party deeds; thirds among the three washers of 9290.'),
 ('LR4', '1', 'low', 'articulated', ['2719', '5353', '8872'], 'Three instances: each partner exploits a separate locality (2719), makes a separate journey (5353) or runs separate agency business (8872), and the outcomes are pooled and halved: ' + q('2719', 'LR4') + '. LR4 counts this (ruling 10 of 2026-10-12, the Amalric 697 precedent). In 5353 the report is a witness\'s.', [THIN.format(n=3)]),
 ('LR5', '.NR', '', '', ['2719', '5353', '8872'], 'NOT RECORDED. LR4 is 1, so LR5 applies, but no instance says how the pooled outcomes move together; reading covariance off the geography would be the analyst\'s inference.'),
 ('LR6', 'symmetric', 'medium', 'articulated', ['1103', '2719', '7252', '8872'], 'Every instance that states both directions puts loss as well as gain on the deciding partners. .IL in 2601 and 4286.'),
 ('MG1', 'contract', 'high', 'articulated', ['1103', '7252'], 'Example: ' + q('1103', 'MG1') + '.'),
 ('MG2', 'collective', 'medium', 'articulated', ['8872', '1103', '2719', '4286'], 'Seven of eight. Example: ' + q('8872', 'MG2') + '. The exception is 4286, a father-and-son partnership in which the son may not oppose the father in buying or selling: ' + q('4286', 'MG2') + '. In the unsplit row this cell was single-principal, low, because B outnumbered A.'),
 ('MG3', '.NA', '', '', [], 'INAPPLICABLE: MG1 is contract, not membership.'),
 ('MG4', 'private-contract', 'medium', 'analyst-imposed', ['1103', '4286', '7252'], 'Every instance grounds the arrangement in the parties\' agreement. The court, the qinyan and the invocation of "Jewish or gentile law" are forum and formulary and are not used (C8).'),
 ('FP1', 'commercial-profit', 'high', 'articulated', ['1103', '2719', '9290'], 'Trade, shops, a tax farm (2719), and a paid corpse-washing service (9290).'),
 ('FP2', '1', 'low', 'analyst-imposed', ['2719'], 'One instance: ' + q('2719', 'FP2') + '. The partnership exploits an exclusive tax-farm concession held in one partner\'s name, its fee paid by both.', [THIN.format(n=1)]),
 ('FP3', '.NR', '', '', [], 'NOT RECORDED.'),
 ('FP4', '.NR', '', '', [], 'NOT RECORDED. The one instance that answered in the frozen coding (3084) is unplaced and not counted (MS ruling 1).'),
 ('CF1', '0', 'high', 'articulated', ['1103', '2719', '7252', '9290'], 'Eight of eight, BY CONSTRUCTION: CF1 = 0 at instance level is the criterion that places an instance in this variant (MS ruling 1), so the cell describes the partition, not a finding about it. Example: ' + q('1103', 'CF1') + '. 9290 is the limiting case: no one contributes capital and all three work.'),
 ('CF2', '.NA', '', '', [], 'INAPPLICABLE BY applicability_on CF1 (CF1 is 0).'),
 ('CF3', 'bilateral', 'medium', 'articulated', ['1103', '7252', '9290'], 'Seven of eight; 9290 has three partners.'),
]

OB = [
 ('LP1', '.NR', '', '', [], 'NOT RECORDED. No instance treats the arrangement as a person or states its standing; C5 bars filling it from Jewish or Islamic law.'),
 ('LP2', '.NR', '', '', ['2513', '5335'], 'NOT RECORDED. All twelve designate the arrangement or its fund; none states that it holds property in its own name. Strongest passages: ' + q('2513', 'LP2') + '; ' + q('5335', 'LP2') + '. In both, the same deed ascribes the capital or the title to a named partner: "the capital that is the elder Abū Saʿd\'s" (2513 l. 25); the factory "written in Joseph\'s name" (5335 ll. 16-17).', [C6]),
 ('LP3', '.NR', '', '', ['3524'], 'NOT RECORDED. Suits run between the parties: in 3524 the investor\'s attorney against the working party.', [C6]),
 ('AP1', '.NR', '', '', ['5335'], 'NOT RECORDED. 5335 protects the investors\' capital against the managing brothers\' personal debts and against government claims: ' + q('5335', 'AP1') + '. Under AP1\'s definition (ruling 7 of 2026-10-13) a member\'s protected claim is a partition in a member\'s favour: carried here, not coded.', [C6]),
 ('AP2', '.NR', '', '', [], 'NOT RECORDED.', [C6]),
 ('AP3', '.NR', '', '', [], 'NOT RECORDED. No instance of variant B answers (1111, which did, is unplaced; MS ruling 1).'),
 ('AP4', '.NA', '', '', [], 'INAPPLICABLE: there is no founder endowment; the arrangement arises by contract (AP4 locator fixed 2026-08-30).'),
 ('TS1', '.NR', '', '', [], 'NOT RECORDED. No instance states what happens on a partner\'s death.'),
 ('TS2', 'single-venture', 'medium', 'articulated', ['2094', '2180', '2717', '5351', '9252', '2513', '3168', '1774'], 'Modal, five of eight that answer: the journey or the venture. Example: ' + q('2180', 'TS2') + '. fixed-term in 2513 and 3168; open in 1774.'),
 ('TS3', '.TI', 'low', 'articulated', ['1774', '2513'], 'TIED 1:1. 1774 lets the investor dissolve at will: ' + q('1774', 'TS3') + '; 2513 bars separation before the term: ' + q('2513', 'TS3') + '.', [TIE, THIN.format(n=2)]),
 ('TS4', '.NR', '', '', [], 'NOT RECORDED.'),
 ('CI1', '.TI', 'low', 'articulated', ['1774', '2094', '2717', '2981', '3168', '5335', '2180', '2513', '2734', '3524', '5351', '9252'], 'TIED 6:6. common: ' + q('1774', 'CI1') + '. none (a single investor\'s capital): ' + q('2180', 'CI1') + '. The tie follows CF1: none in all five instances where CF1 is 1 (2180, 2734, 3524, 5351, 9252) and in 2513; common in six of the seven where CF1 is P. A further split of B on CF1 (1 against P; five and seven instances) would meet S4\'s count. Not made (MS ruling 11): beyond CI1, which follows from the partition, no characteristic divides the two groups, so S4\'s coherence test fails. The CF1-1 group is recorded as a sub-variant.', [TIE]),
 ('CI2', '.TI', 'low', 'articulated', ['1774', '2513'], 'TIED 1:1. In 1774 the investor may withdraw on demand, repaid within two months: ' + q('1774', 'CI2') + ' (0); 2513 bars separation before the term (1).', [TIE, THIN.format(n=2)]),
 ('CI3', '.NR', '', '', [], 'NOT RECORDED.'),
 ('CI4', '.NR', '', '', [], 'NOT RECORDED.'),
 ('CI5', 'commingled', 'low', 'articulated', ['2180', '3524'], 'Two instances. Example: ' + q('3524', 'CI5') + '.', [THIN.format(n=2)]),
 ('LR1', '.NR', '', '', [], 'NOT RECORDED. No instance states the partners\' liability to third parties in terms.'),
 ('LR2', 'coupled', 'high', 'articulated', ['2180', '2734', '3524'], 'Unanimous: every instance gives the deciding party a share of the outcome. Example: ' + q('2180', 'LR3') + '.'),
 ('LR3', '1', 'high', 'articulated', ['1774', '2180', '2734', '3524', '5351'], 'Ten of twelve; P in 2717 and 5335, where a fixed sum stands beside the share. The ratios vary:\n- halves in most;\n- 13/24 to 11/24, the extra qīrāṭs being "the wage of their work" (2180, 2734);\n- 3/4 to capital and 1/4 to labour (5351);\n- 2/3 and 1/3 (2981, 2094).\nProfit is often reckoned "after the capital is restored" (2513, 3168, 5351).'),
 ('LR4', '.NR', '', '', [], 'NOT RECORDED. No instance of variant B pools separate operations; all three that did are in A.'),
 ('LR5', '.NR', '', '', [], 'NOT RECORDED. LR4 is not recorded, so nothing here bears on the co-movement of pooled outcomes.'),
 ('LR6', 'symmetric', 'medium', 'articulated', ['2180', '2734', '3524', '1774'], 'Every instance that states both directions puts loss as well as gain on the deciding party: ' + q('2734', 'LR6') + '; ' + q('3524', 'LR6') + '. Locator decision-maker: the working party bears a defined share of the capital loss (CF2), not the upside-only position of a call.'),
 ('MG1', 'contract', 'high', 'articulated', ['1774', '2094'], 'Example: ' + q('1774', 'MG1') + '.'),
 ('MG2', 'single-principal', 'medium', 'articulated', ['3524', '2180', '1774', '2513'], 'Eleven of twelve. Example: ' + q('3524', 'MG2') + '. The exception is 2513, where both partners buy and sell: ' + q('2513', 'MG2') + '.'),
 ('MG3', '.NA', '', '', [], 'INAPPLICABLE: MG1 is contract, not membership.'),
 ('MG4', 'private-contract', 'medium', 'analyst-imposed', ['1774', '3168'], 'Every instance grounds the arrangement in the parties\' agreement. The court, the qinyan and the court deposit (3168) are forum and formulary and are not used (C8).'),
 ('FP1', 'commercial-profit', 'high', 'articulated', ['2180', '2513', '3524'], 'Trade and journeys (wheat, goods to Syria), a shop, a sugar factory (5335).'),
 ('FP2', '.NR', '', '', [], 'NOT RECORDED.'),
 ('FP3', '.NR', '', '', [], 'NOT RECORDED.'),
 ('FP4', '.NR', '', '', [], 'NOT RECORDED.'),
 ('CF1', 'P', 'low', 'articulated', ['1774', '2094', '2513', '2717', '2981', '3168', '5335', '2180', '2734', '3524', '5351', '9252'], 'Modal 7:5 (P against 1). That the value is not 0 holds BY CONSTRUCTION (MS ruling 1); the information is the split between P (the working partner also puts in capital) and 1 (all capital from one side). P: ' + q('1774', 'CF1') + '. 1: ' + q('2734', 'CF1') + '. LOW: a narrow mode, and the boundary that CI1 tracks (see CI1).'),
 ('CF2', 'P', 'medium', 'articulated', ['1774', '2180', '2734', '2981', '3168', '3524'], 'Six of six that answer: the working party bears a defined share of the investor\'s capital loss (a half, a third, 5/12, a computed share). Example: ' + q('2734', 'CF2') + '. Applicable because CF1 is P. In the unsplit row this finding was lost to CF1 = 0 and the applicability_on dependence; the split recovers it.'),
 ('CF3', 'bilateral', 'medium', 'articulated', ['1774', '2734', '3524', '2094', '2180'], 'Eight of twelve; multilateral in 2094, 2180, 3168 and 5335 (three or four parties).'),
]

LA = [
 ('MC1', 'allocation', 'high', 'analyst-imposed', ['1103', '2719', '8872'], 'Gain and loss are assigned to named parties by the contract; no fund, no premium.'),
 ('MB3', 'voluntary', 'high', 'articulated', ['1103', '2719', '7252', '9290'], 'Every instance that says so states the agreement in the body of the deed, not only in the duress formula.'),
 ('RB1', 'shared', 'medium', 'articulated', ['2719', '5353', '7252', '8872'], 'Modal, three of four counted. Peril is seldom named. The one clause that names the peril of roads and seas puts it on whichever partner holds the funds: ' + q('8872', 'RB1') + ' (labour-provider at instance level; the holder rule has no value and is recorded as a vocabulary gap, MS ruling 7). 1103 is excluded under A8; counted, it adds a shared.'),
 ('RB2', 'shared', 'medium', 'articulated', ['1103', '2719', '7252', '8872'], 'Four of four that answer.'),
 ('RB3', '.NR', '', '', [], 'NOT RECORDED. No instance of variant A answers.'),
 ('RB4', '.NR', '', '', [], 'NOT RECORDED. The locator labour-party has no referent here: in no instance of A does one party give labour against another\'s capital (CF1 0). If RB4 is conditioned on CF1 in the schema, the cell is .NA; the blind chat could not check.'),
 ('PR1', '0', 'high', 'analyst-imposed', ['1103', '2719', '8872'], 'No instance prices the bearing of peril.'),
 ('PY0', '.NA', '', '', [], 'INAPPLICABLE: a contract allocating gain and loss, not a fund with an output.'),
 ('VF1', 'stipulated-trust', 'low', 'articulated', ['2601', '4286'], 'Two instances, under the value added by MS ruling 7: a party\'s statement made decisive by stipulation (neʾemanut, "as two valid witnesses", without oath). 4286: ' + q('4286', 'VF1') + '. 2601: mutual neʾemanut, its object lost. Recoded from .NR in INSTANCE-CHARS-DELTA.', [THIN.format(n=2)]),
 ('VF2', '.NR', '', '', [], 'NOT RECORDED.'),
]

LB = [
 ('MC1', 'allocation', 'high', 'analyst-imposed', ['2734', '3524'], 'Gain and loss are assigned to named parties by the contract; no fund, no premium.'),
 ('MB3', 'voluntary', 'high', 'articulated', ['1774', '2094', '2180', '2513', '2981'], 'Every instance that says so states the agreement in the body of the deed, not only in the duress formula.'),
 ('RB1', 'shared', 'medium', 'articulated', ['1774', '2180', '2734', '2981', '3168'], 'Five of five that answer. Example: ' + q('2180', 'RB1') + '. The clauses speak of "loss" or "the opposite of profit", whatever its cause.'),
 ('RB2', 'shared', 'medium', 'articulated', ['1774', '2180', '3524'], 'Six of six that answer. Example: ' + q('3524', 'RB2') + '.'),
 ('RB3', 'real-estate', 'low', 'articulated', ['5335'], 'One instance: ' + q('5335', 'RB3') + '. 15739\'s aḥrayut clause (both estates, "even the cloak") is formulary under C8 (MS ruling 3) and is unplaced in any case. 2513\'s pledge of house deeds secures a separate loan (.NR).', [THIN.format(n=1)]),
 ('RB4', '0', 'low', 'analyst-imposed', ['2180', '2734', '3168', '3524'], 'Four instances: the working party stays bound for a share of a loss. ' + q('3524', 'RB4') + '. None speaks of total loss of the venture in terms.'),
 ('PR1', '0', 'high', 'analyst-imposed', ['2180', '2734', '3524'], 'No instance prices the bearing of peril. The extra qīrāṭs (2180, 2734) are stated to be the wage of work, not a premium.'),
 ('PY0', '.NA', '', '', [], 'INAPPLICABLE: a contract allocating gain and loss, not a fund with an output.'),
 ('VF1', '.TI', 'low', 'articulated', ['1774', '3524', '2734'], 'TIED 1:1. stipulated-trust (MS ruling 7): ' + q('1774', 'VF1') + '. claimant-oath: the loss taken on the agent\'s statement against the notorious wheat price, the partners\' oath reserved to the investor (3524, recto ll. 12-13, 27-28). 2734 ("he is trusted on the profit") is held at .NR (MS ruling 10): VF1 asks how a loss is established, and the clause speaks of profit.', [TIE, THIN.format(n=2)]),
 ('VF2', 'mixed', 'low', 'articulated', ['3524'], 'One instance: the market loss is established by the notorious wheat price, the agent\'s dealing by the partners\' oath.', [THIN.format(n=1)]),
]


def emit(ds, var, T):
    for t in T:
        c, v, conf, art, ps, note = t[:6]; flags = t[6] if len(t) > 6 else ()
        row(ds, var, c, v, conf, art, ps, note, flags)


emit('OF', 'A', OA); emit('OF', 'B', OB); emit('LM', 'A', LA); emit('LM', 'B', LB)
assert seq['OF'] == 66 and seq['LM'] == 20, seq
for ds, name in (('OF', 'organizational_forms'), ('LM', 'loss_mitigation_forms')):
    with open(f'{OUT}/PROPOSED-ROWS-geniza-partnership-2026-12-03-adjudicated-{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=F, lineterminator='\n'); w.writeheader()
        for d, r in rows:
            if d == ds: w.writerow(r)

# check every derived value against S5 on the placed instances (ties -> .TI)
for ds, r in rows:
    var = 'A' if r['type_id'] in (TID[('OF', 'A')], TID[('LM', 'A')]) else 'B'
    d, _ = dist(r['char_id'], A if var == 'A' else B)
    s = sorted(d.items(), key=lambda x: -len(x[1]))
    exp = '.NR' if not s else ('.TI' if len(s) > 1 and len(s[0][1]) == len(s[1][1]) else s[0][0])
    if r['value'] not in (exp, '.NA'):
        print('CHECK', r['type_id'], r['char_id'], r['value'], 'expected', exp)

with open(f'{OUT}/INSTANCE-PLACEMENT-geniza-partnership-2026-12-03.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['instance_id', 'documents', 'row', 'cf1_at_instance', 'basis'])
    for p in sorted(ASG, key=int):
        docs = 'PGPID ' + p + (' + 1421 (C10)' if p == '2180' else '')
        rw = TID[('OF', 'A')] if p in A else TID[('OF', 'B')] if p in B else 'unplaced'
        basis = ('CF1 0 at instance' if p in A else f'CF1 {cf1[p]} at instance' if p in B else
                 f'CF1 {cf1.get(p, "not coded")} at instance: contribution or labour clauses lost or one-sided; assigned, counted in neither row')
        w.writerow(['PGPID-' + p, docs, rw, cf1.get(p, ''), basis + ' (MS ruling 1)'])

with open(f'{OUT}/INSTANCE-CHARS-DELTA-geniza-partnership-2026-12-03-adjudication.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['instance_id', 'char_id', 'state_frozen', 'state_adjudicated', 'quote', 'locator', 'notes'])
    for (p, c), (s, why) in list(RECODE.items()) + [(k, ('.NR', v)) for k, v in HELD.items()]:
        r = [x for x in ch if x['instance_id'] == 'PGPID-' + p and x['char_id'] == c][0]
        w.writerow(['PGPID-' + p, c, r['state'], s, r['quote'], r['locator'], 'MS ruling 7 (VF1 stipulated-trust): ' + why])

# type rows
PER = {'A': ('1061-1207 (dated instances: earliest 9290, 1061; latest 1103, 1207). Undated in the surviving text: 2601, 2719, 8872'),
       'B': ('1086-1239 (dated instances: earliest 1774, 1086; latest 5335, 1239). Undated in the surviving text: 2717, 2734, 3168, 5351')}
TRAD = ("Jewish communities of Fatimid and Ayyubid Egypt: Fustat, Cairo, Alexandria, Bilbays, Qalyūb and Minyat Ashna. Deeds drawn "
        "before Rabbanite Jewish courts and witnesses, in Judaeo-Arabic with Hebrew and Aramaic formulary")
COMMON = ("SCOPE (S0, S1): partnership as practised in the legal documents of the Cairo Geniza, coded from 67 documents, the PGP's own selection "
          "(pgp-metadata commit 82678cbc: every legal document tagged partnership, commenda, qirad, investment, muslim partners or non-jewish "
          "partners, with a digital edition, dated or inferred before 1300; 87 documents, 20 held back for replication, S2). Every count "
          "inherits that tagging and what survived. ASSIGNMENT (C1, A9, A10; upheld, MS ruling 4): 31 documents form 30 instances. SPLIT (S4; "
          "MS ruling 1, 2026-12-03): placed by CF1 at instance level, 8 instances with CF1 0 (both contribute, both work) and 12 with CF1 1 or "
          "P (capital-labour); 10 assigned instances whose contribution or labour clauses are lost or one-sided are counted in neither row "
          "(records/INSTANCE-PLACEMENT-geniza-partnership-2026-12-03.csv). The frozen single row geniza_partnership is superseded. "
          "NON-INDEPENDENCE: most instances rest on one editor (Ackerman-Lieberman 2007); persons and court clerks' formularies recur. "
          "Editions: Ackerman-Lieberman 2007; Goitein, unpublished; Weiss 1967, 1970; Gil 1983; Goitein and Friedman 2009; Khan 1993 "
          "(works.csv rows to be added before application). Coded 2026-12-03, blind, ai (claude-opus-5-5; effort high as asked, not verified); "
          "re-derived after adjudication; unreviewed. Records: NOTES-geniza-partnership-coding-2026-12-03.md, RULINGS-geniza-partnership-2026-12-03.md.")
KSA = ("THIS ROW: the joint variant, 8 instances (1103, 2601, 2719, 4286, 5353, 7252, 8872, 9290); all call the arrangement shirka "
       "(שרכה), 5353 also mufāwaḍa, 7252 also shutafut; 9290 is a labour-only partnership. " + COMMON)
KSB = ("THIS ROW: the capital-labour variant, 12 instances (1774, 2094, 2180, 2513, 2717, 2734, 2981, 3168, 3524, 5335, 5351, 9252): "
       "5 with all capital from one side (CF1 1), 7 with the working partner also contributing (CF1 P). SUB-VARIANT (MS ruling 11): the 5 instances with "
       "CF1 1 have no common fund (CI1 none); they are not split off, because nothing else divides them from the 7. BOUNDARY (MS ruling 12, "
       "deferred to application): three instances call themselves qirāḍ (2180, 3524, 9252; 9252 'by the law of ʿisqa, under the rule of "
       "qirāḍ'), all in the CF1-1 group; the rest shirka or nothing. The census's qirāḍ and ʿisqa forms were not read in the blind pass; "
       "the row enters as a distinct form unless MS rules otherwise on the application chat's boundary note. " + COMMON)
org = [dict(code=TID[('OF', 'A')], name='Geniza partnership, joint variant (both partners contribute and both work; Cairo Geniza legal documents)',
            tradition=TRAD, period=PER['A'], key_source=KSA, cooccurs_with=TID[('LM', 'A')] + '@loss_mitigation_forms', cooccurrence_basis='same-institution'),
       dict(code=TID[('OF', 'B')], name='Geniza partnership, capital-labour variant (one side\'s capital worked by the other, with or without a smaller stake; Cairo Geniza legal documents)',
            tradition=TRAD, period=PER['B'], key_source=KSB, cooccurs_with=TID[('LM', 'B')] + '@loss_mitigation_forms', cooccurrence_basis='same-institution')]
lm = [dict(code=TID[('LM', v)], name=f'{o["name"].split(" (")[0]} (loss-allocation aspect)', tradition=TRAD, period=PER[v],
           key_source=(f"CROSS-REFERENCE: coded as an entity question in organizational_forms '{TID[('OF', v)]}'; scope, assignment, split and "
                       "non-independence are stated there. Here only the ten cells of S7: MC1, MB3, RB1-RB4, PR1, PY0, VF1, VF2. The split "
                       "of the _alloc row follows the split of the form (MS ruling 9). Coded 2026-12-03, blind, ai "
                       "(claude-opus-5-5); re-derived after adjudication; unreviewed."),
           cooccurs_with=TID[('OF', v)] + '@organizational_forms', cooccurrence_basis='same-institution',
           boundary_basis='documented-instance', boundary_confidence='medium') for v, o in (('A', org[0]), ('B', org[1]))]
for name, ds, cols in (('organizational_forms', org, ['code', 'name', 'tradition', 'period', 'key_source', 'cooccurs_with', 'cooccurrence_basis']),
                       ('loss_mitigation_forms', lm, ['code', 'name', 'tradition', 'period', 'key_source', 'cooccurs_with', 'cooccurrence_basis', 'boundary_basis', 'boundary_confidence'])):
    with open(f'{OUT}/PROPOSED-TYPE-ROWS-geniza-partnership-2026-12-03-adjudicated-{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(ds)
print('rows', dict(seq))
