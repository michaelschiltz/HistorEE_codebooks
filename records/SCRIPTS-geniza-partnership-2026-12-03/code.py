"""Derive the form-level cells of geniza_partnership and geniza_partnership_alloc from the instance files (S5, A8, A9).
Usage: python3 code.py <dir holding INSTANCES-... and INSTANCE-CHARS-...>. Writes the two proposed-rows files into the same dir."""
import csv, collections, sys
OUT = sys.argv[1]
ch = list(csv.DictReader(open(OUT + '/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv', encoding='utf-8')))
ins = {r['pgpid']: r for r in csv.DictReader(open(OUT + '/INSTANCES-geniza-partnership-2026-12-03.csv', encoding='utf-8'))}
ASG = [p for p, r in ins.items() if r['assigned'] == 'y' and p != '1421']  # 1421 is one instance with 2180 (C10)
A8 = {('1103', 'RB1'), ('3430', 'MG2')}


def dist(c):
    d = collections.defaultdict(list); il = []; nr = []; a8 = []
    for r in ch:
        p = r['instance_id'][6:]
        if p not in ASG or r['char_id'] != c:
            continue
        if (p, c) in A8:
            a8.append(p + '=' + r['state']); continue
        if r['state'] == '.IL': il.append(p)
        elif r['state'] == '.NR': nr.append(p)
        else: d[r['state']].append(p)
    return d, il, nr, a8


def counts(c):
    d, il, nr, a8 = dist(c); tot = sum(len(v) for v in d.values())
    s = '; '.join(f"{k} {len(v)} (PGPID {', '.join(v)})" for k, v in sorted(d.items(), key=lambda x: -len(x[1])))
    out = (f"COUNTS over the {len(ASG)} assigned instances (31 documents; PGPID 1421 is one instance with 2180, C10): "
           f"{tot} state it: {s if s else 'none'}. Silent: {len(ASG) - tot - len(il) - len(nr) - len(a8)}")
    if nr: out += f"; quoted without a state (.NR at instance) {len(nr)} (PGPID {', '.join(nr)})"
    if il: out += f"; .IL {len(il)} (PGPID {', '.join(il)})"
    if a8: out += f"; excluded under A8 {len(a8)} ({', '.join(a8)}), and with them counted the distribution adds these states"
    return out + '.'


def q(p, c):
    for r in ch:
        if r['instance_id'] == 'PGPID-' + p and r['char_id'] == c:
            return f"«{r['quote']}» ({r['locator']})"
    raise KeyError((p, c))


SRC = ('source_class: primary-transactional (Geniza deeds, court records and notes read in full in their digital editions; '
       'PGP dataset pgp-metadata commit 82678cbc, CC BY-NC 4.0). ')
REF = ('records/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv and records/INSTANCES-geniza-partnership-2026-12-03.csv '
       '(at application; now in proposed-of/); editions as cited per instance: Ackerman-Lieberman 2007; Goitein, unpublished '
       'editions; Weiss 1967; Weiss 1970; Gil 1983; Goitein and Friedman 2009; Khan 1993')
JA = 'ar'  # Judaeo-Arabic is Arabic in Hebrew script; ISO 639-3 jrb is not in the enum
EFF = ('coder_effort high is the effort the maintainer asked for; the coding chat cannot see or set its own effort and has not '
       'verified it. source_lang ar: the quoted passages are Judaeo-Arabic (Arabic in Hebrew script; jrb not in the enum) '
       'unless the quotation is marked Hebrew or Aramaic.')
F = ['record_id', 'type_id', 'char_id', 'value', 'confidence', 'articulation', 'source_ref', 'source_lang', 'coder',
     'source_read', 'reviewed_by', 'review_status', 'notes', 'coder_model', 'coder_effort']
rows = []


def row(ds, i, c, v, conf, art, ps, lang, note, flag=''):
    tid = 'geniza_partnership' if ds == 'OF' else 'geniza_partnership_alloc'
    sref = ('PGPID ' + ', '.join(ps) + '; ' + REF) if ps else REF
    sread = 'full'
    if v == '.NA':
        conf = art = lang = sref = sread = '.NA'
    if v == '.NR':
        conf = art = '.NR'
    n = (flag + ' ' if flag else '') + SRC + note
    if v != '.NA':
        n += ' ' + counts(c)
    n += ' ' + EFF
    n = n.replace('\n- ', ' ').replace('\n', ' ')  # CSV cells stay on one line
    rows.append((ds, dict(record_id=f'{ds}-XXXX-{i:02d}', type_id=tid, char_id=c, value=v, confidence=conf,
                          articulation=art, source_ref=sref, source_lang=lang, coder='ai', source_read=sread,
                          reviewed_by='none', review_status='unreviewed', notes=n, coder_model='claude-opus-5-5',
                          coder_effort='high')))


C6 = 'FLAG C6/A11 (for MS, whatever the value):'
SPLIT = ('SPLIT PROPOSED (S4; see NOTES question 4): the assigned instances fall into a both-capital, both-labour variant '
         '(CF1 0: 1103, 2601, 2719, 4286, 5353, 7252, 8872, 9290) and a capital-labour variant (CF1 1 or P: 1774, 2094, 2180, '
         '2513, 2717, 2734, 2981, 3168, 3524, 5335, 5351, 9252), each with more than three instances and coherent on MG2, CI1, CF2 and TS2.')
O = [
 ('LP1', '.NR', '', '', [], JA, 'NOT RECORDED. No instance treats the arrangement as a person or states its standing. This is a default-law question, and C5 bars filling it from Jewish or Islamic law.', ''),
 ('LP2', '.NR', '', '', ['2513', '5335', '1111', '3084', '3430', '5353'], JA,
  'NOT RECORDED. Thirty instances designate the arrangement or its fund (שרכה, שותפות, קראץ, עיסקא, אלוסט, מאל אלשרכה). None states that the arrangement holds property in its own name. Strongest passages: '
  + q('2513', 'LP2') + '; ' + q('5335', 'LP2') + '. In both, the same deed ascribes the capital or the title to a named partner: "the capital that is the elder Abū Saʿd\'s" (2513 l. 25); the factory "written in Joseph\'s name" (5335 ll. 16-17). 3430 and 5353 call the stock "ours together". Read under LP2\'s definition (capacity to hold property as the entity), designation is not holding: .NR. A 0 resting on the deeds\' ascription of the stock to the partners (the compania_factoria_sevilla reasoning) was considered and not taken: beneficial ascription in a deed does not answer a question of capacity.', C6),
 ('LP3', '.NR', '', '', [], JA, 'NOT RECORDED. No instance has the arrangement sue or be sued. Suits are between partners (3445) or by an investor\'s attorney against the working party (3524).', C6),
 ('AP1', '.NR', '', '', ['5335', '1111'], JA,
  'NOT RECORDED. No instance ranks the arrangement\'s creditors against a partner\'s personal creditors. 5335 protects the investors\' capital against the managing brothers\' personal debts and against government claims: ' + q('5335', 'AP1') + '. Under AP1\'s definition (ruling 7 of 2026-10-13), a member\'s protected claim is a partition in a member\'s favour: it is carried here and not coded. 1111 ascribes debts to the shop, but in the same deed the partners assume them.', C6),
 ('AP2', '.NR', '', '', ['4286'], JA, 'NOT RECORDED. No instance bars a partner\'s creditors from forcing division. 4286 frees each partner from having to sell the shop for cash at the end and divides everything in halves (ll. 39-40). That is a rule on how the partners divide, not protection from partition.', C6),
 ('AP3', '0', 'low', 'analyst-imposed', ['1111'], JA,
  'One instance answers, at locator members (the form-level CF1 is 0): ' + q('1111', 'AP3') + '. The partners take the shop\'s debts to third parties upon themselves and split any excess beyond the known 800 dirhams: the venture\'s debts reach their own estates beyond what they put in. The creditors\' own recourse is not stated. LOW: one instance of 30.', ''),
 ('AP4', '.NA', '', '', [], JA, 'INAPPLICABLE: there is no founder endowment; the arrangement arises by contract (AP4 locator fixed 2026-08-30).', ''),
 ('TS1', '.NR', '', '', [], JA, 'NOT RECORDED. No instance states what happens on a partner\'s death. Releases by heirs (3439, not assigned) presuppose dissolution but state no rule.', ''),
 ('TS2', 'fixed-term', 'low', 'articulated', ['1103', '2513', '6430', '8872', '15739', '2094', '2180', '5351'], JA,
  'Modal. Example: ' + q('8872', 'TS2') + '. The single-venture instances are mostly the capital-labour journeys (2094, 2180, 2717, 5351, 9252), plus one season\'s wine-making (3084). The fixed terms run from six months to two years. 4286\'s "until our capitals are recovered" was coded open at instance level for want of a better value (question 4).', SPLIT),
 ('TS3', 'P', 'low', 'articulated', ['3451', '7252', '1774', '2513'], JA,
  'Modal of four. The P is structural: dissolution before the term is allowed at a stated price: ' + q('3451', 'TS3') + '. 1774 lets the investor dissolve at will (1); 2513 bars separation before the term (0).', ''),
 ('TS4', '.NR', '', '', [], JA, 'NOT RECORDED. No instance provides for changing the arrangement\'s purpose by internal decision.', ''),
 ('CI1', 'common', 'medium', 'articulated', ['1103', '1774', '4286', '2180', '8872'], JA,
  'Modal. Example: ' + q('1774', 'CI1') + '. The value is none (a single investor\'s capital) in the capital-labour instances 2180, 2513, 2734, 3524, 5351 and 9252, and in the labour-only 9290; several-accounts in 2719 and 8872.', SPLIT),
 ('CI2', 'P', 'low', 'articulated', ['3451', '7252', '1774', '2513'], JA, 'Modal of four: withdrawal before the term at a stated penalty (3451, 7252). In 1774 the investor may withdraw on demand, repaid within two months (0); in 2513 there is no separation before the term (1).', ''),
 ('CI3', '.NR', '', '', ['2719'], JA, 'NOT RECORDED. No instance states whether a partner\'s interest may be assigned. 2719 bars a partner from taking anyone into partnership in the locality he holds (ll. 14-16). That bars sub-partnership, not assignment; it is recorded, not coded.', ''),
 ('CI4', '.NR', '', '', [], JA, 'NOT RECORDED.', ''),
 ('CI5', '.TI', 'low', 'articulated', ['2180', '3524', '2601', '3084'], JA,
  'TIED 2:2 among the four instances that answer. Commingled: ' + q('3524', 'CI5') + '. Segregated: ' + q('3084', 'CI5') + '. Under S5 a tie is coded P where the characteristic allows it; CI5 is nominal and does not, so the tie is reported for MS\'s ruling. The token .TI (CONTRIBUTING §4; RULINGS-tie-across-instances-2026-11-19) is entered pending that ruling. It is not yet in the schema\'s missingValues, so it must be added at application or the cell changed.', 'FLAG TIE (S5, for MS):'),
 ('LR1', '.NR', '', '', ['1111'], JA, 'NOT RECORDED. No instance states the partners\' liability to third parties in terms. 1111 (the partners assume the shop\'s debts) is an internal allocation (CF2/AP3 territory), not LR1 sense 1 or 2. Scope words are never liability evidence (C4); 5353\'s מתפאוצאן "in mufāwaḍa in all we have" is one such. In 35686 (not assigned), "each of us is bound by what his fellow did with counterparties" binds the partners to each other.', ''),
 ('LR2', 'coupled', 'high', 'articulated', ['1103', '2180', '2734', '3524'], JA, 'Unanimous: every assigned instance gives the deciding party a share of the outcome. Example: ' + q('2180', 'LR3') + '.', ''),
 ('LR3', '1', 'high', 'articulated', ['1103', '1774', '2180', '2734', '3524', '5351'], JA,
  'Example: ' + q('1103', 'LR3') + '. The ratios vary:\n- halves in most instances;\n- 13/24 to 11/24, the extra qīrāṭs being "the wage of their work" (2180, 2734, 3451);\n- 3/4 to capital and 1/4 to labour (5351);\n- thirds (3096);\n- 2/3 and 1/3 (2981, 2094).\nP in 2717 and 5335, where a fixed sum stands beside the share. Profit is often reckoned "after the capital is restored" (2513, 3168, 3451, 5351, 7252, 4286).', ''),
 ('LR4', '1', 'low', 'articulated', ['2719', '5353', '8872'], JA,
  'Three instances answer, all in the both-capital variant; the other 27 are silent. ' + q('2719', 'LR4') + '. Each partner exploits a separate locality (2719), makes a separate journey (5353) or runs separate agency business (8872), and the outcomes are pooled and halved. LR4 counts this (ruling 10 of 2026-10-12, the Amalric 697 precedent). Silent instances are not 0. LOW: rests on 3 of 30, and in 5353 on a witness\'s report.', ''),
 ('LR5', '.NR', '', '', ['2719', '5353', '8872'], JA, 'NOT RECORDED. LR4 is 1, so LR5 applies, but no instance says how the pooled outcomes move together: neighbouring localities (2719), a sea route to al-Andalus and another route (5353), separate agency business (8872). Reading covariance off the geography would be the analyst\'s inference.', ''),
 ('LR6', 'symmetric', 'medium', 'articulated', ['1103', '2180', '2734', '3524', '1774'], JA,
  'Every instance that states both directions puts loss as well as gain on the deciding party. Examples: ' + q('2734', 'LR6') + '; ' + q('3524', 'LR6') + '. Locator decision-maker: in the capital-labour instances the working party bears a defined share of the capital loss (CF2 P at instance level), not the upside-only position of a call.', ''),
 ('MG1', 'contract', 'high', 'articulated', ['1103', '1774', '2094'], JA, 'Example: ' + q('1103', 'MG1') + '.', ''),
 ('MG2', 'single-principal', 'low', 'articulated', ['1774', '2180', '3451', '4286', '1103', '8872'], JA,
  'Modal. Single-principal: ' + q('3451', 'MG2') + '. Collective: ' + q('8872', 'MG2') + '. The values divide by variant: single-principal in 11 of 12 capital-labour instances, collective in 7 of 8 both-capital instances. 3430 is excluded under A8 (ed. 1 "my choice", ed. 2 "his choice"). On the image, recto l. 10 appears to read אכתיארה, but the last letter is not certain. Under either reading 3430 is single-principal.', SPLIT),
 ('MG3', '.NA', '', '', [], JA, 'INAPPLICABLE: MG1 is contract, not membership.', ''),
 ('MG4', 'private-contract', 'medium', 'analyst-imposed', ['1103', '1774', '3168'], JA, 'Every instance that constitutes or restates the arrangement grounds it in the parties\' agreement. The court, the qinyan, the invocation of "Jewish or gentile law" and the court deposit (3168) are forum and formulary, and are not used (C8). religious was not considered, on that ground; CHARACTER-CODING l. 40 records it as the prohibited move.', ''),
 ('FP1', 'commercial-profit', 'high', 'articulated', ['1103', '2513', '9290'], JA, 'Trade, shops, workshops (glass, sugar, wine, weaving), a tax farm, and a paid corpse-washing service (9290, low within the count).', ''),
 ('FP2', '1', 'low', 'analyst-imposed', ['2719'], JA, 'One instance answers: ' + q('2719', 'FP2') + '. The partnership exploits an exclusive tax-farm concession held in one partner\'s name, its fee paid by both. The other 29 are silent. LOW: one instance of 30, and the concession is a member\'s.', ''),
 ('FP3', '.NR', '', '', [], JA, 'NOT RECORDED. Nothing in the deeds states an advantage of status or access. The community of the other partners in 31585 (not assigned) is not stated and was not inferred.', ''),
 ('FP4', 'P', 'low', 'analyst-imposed', ['3084'], JA, 'One instance answers: ' + q('3084', 'FP4') + '. The partners are entered by name with the concession; the arrangement as such is not shown registered. LOW: one of 30.', ''),
 ('CF1', '0', 'low', 'articulated', ['1103', '2719', '8872', '1774', '2180', '2734'], JA,
  'S5 MODAL BY STATE, AND MISLEADING: 0 in 8, P in 7, 1 in 5. Twelve of 20 have a capital-labour asymmetry (1 or P), but they are split over two states. 0: ' + q('1103', 'CF1') + '. 1: ' + q('2734', 'CF1') + '.', SPLIT + ' FLAG DEPENDENCE: with CF1 at 0, CF2 is .NA by applicability_on, and the six P instances of CF2 drop out of the row.'),
 ('CF2', '.NA', '', '', [], JA, 'INAPPLICABLE BY applicability_on CF1, because the form-level CF1 is 0. At instance level, CF2 is P in all six capital-labour instances that state it (1774, 2180, 2734, 2981, 3168, 3524): the working party bears a defined share of the investor\'s capital loss (a half, a third, 5/12, a computed share). .NR 2 (2094, 2513); .IL 2 (3451, 5351). Under the split proposed in the NOTES, the capital-labour row would carry CF2 = P (6 of 6).', 'FLAG DEPENDENCE (question 5):'),
 ('CF3', 'bilateral', 'medium', 'articulated', ['1103', '2094', '3096'], JA, 'Modal.', ''),
]
L = [
 ('MC1', 'allocation', 'high', 'analyst-imposed', ['1103', '2734', '3524'], JA, 'Gain and loss are assigned to named parties by the contract; no fund, no premium.', ''),
 ('MB3', 'voluntary', 'high', 'articulated', ['1103', '1774', '3096'], JA, 'Every instance that says so states the agreement in the body of the deed, not only in the duress formula.', ''),
 ('RB1', 'shared', 'medium', 'articulated', ['1774', '2180', '2734', '3168', '8872'], JA,
  'Modal. Example: ' + q('2180', 'RB1') + '. Peril is seldom named: the clauses speak of "loss" or "the opposite of profit", whatever its cause. The one clause that names the peril of roads and seas puts it on whichever partner holds the funds: ' + q('8872', 'RB1') + ' (coded labour-provider at instance level; question 4). 1103 is excluded under A8: ed. 1 restores loss "with the counterparties", ed. 2 "in the dealing", and the image (recto l. 15) is abraded at that point and does not settle it. Counted, 1103 would add a shared.', ''),
 ('RB2', 'shared', 'medium', 'articulated', ['1103', '3524', '8872', '1774'], JA, 'Example: ' + q('3524', 'RB2') + '.', ''),
 ('RB3', 'real-estate', 'low', 'articulated', ['5335', '15739', '2513'], JA,
  'One instance answers in terms: ' + q('5335', 'RB3') + '. 15739\'s aḥrayut clause charges both partners\' whole estates, "even the cloak", as surety for performance of the partnership deed; it was coded general-estate at instance level. Counted, RB3 ties 1:1 (real-estate against general-estate) and goes to MS under S5. Similar aḥrayut clauses in 2094 and 4286 name no property and were not coded. 2513\'s pledge of house deeds secures a separate loan. LOW.', 'FLAG (C8/RB3, for MS):'),
 ('RB4', '0', 'low', 'analyst-imposed', ['2180', '2734', '3168', '3524'], JA, 'Four capital-labour instances: the working party stays bound for a share of a loss. ' + q('3524', 'RB4') + '. None speaks of total loss of the venture in terms. The locator is labour-party, which at the form level (CF1 0) is the minority variant (question 5).', ''),
 ('PR1', '0', 'high', 'analyst-imposed', ['1103', '2180', '3451'], JA, 'No instance prices the bearing of peril. The extra qīrāṭs (2180, 3451) are stated to be the wage of work, not a premium.', ''),
 ('PY0', '.NA', '', '', [], JA, 'INAPPLICABLE: a contract allocating gain and loss, not a fund with an output. NOTE OF EXPOSURE: after the priors were committed, the coder read the PY0 cells of commenda_alloc and comanda_alloc in data.csv (.NA) while checking the row format. The reasoning here is the structural one, but the exposure is declared.', ''),
 ('VF1', 'claimant-oath', 'low', 'articulated', ['3524', '1774', '2601', '4286'], JA,
  'One assigned instance states how a loss is established: ' + q('3524', 'VF1') + '. Five others carry clauses the value set does not hold:\n- the counterparty believed "as two witnesses" (1774);\n- mutual neʾemanut (2601);\n- the managing partner believed without an oath (4286);\n- the worker "trusted on the profit" (2734);\n- a trust clause stated by one party only (3445).\nNot assigned: 6683 releases "the partners\' oath" owed in the partnership. Question 4.', ''),
 ('VF2', 'mixed', 'low', 'articulated', ['3524'], JA, 'One instance: the market loss is established by the notorious wheat price, and the agent\'s dealing by the partners\' oath.', ''),
]
for i, t in enumerate(O, 1): row('OF', i, *t)
for i, t in enumerate(L, 1): row('LM', i, *t)
for ds, name in (('OF', 'organizational_forms'), ('LM', 'loss_mitigation_forms')):
    with open(f'{OUT}/proposed-rows-geniza-partnership-2026-12-03-{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=F, lineterminator='\n'); w.writeheader()
        for d, r in rows:
            if d == ds: w.writerow(r)
print(sum(1 for d, r in rows if d == 'OF'), sum(1 for d, r in rows if d == 'LM'))
