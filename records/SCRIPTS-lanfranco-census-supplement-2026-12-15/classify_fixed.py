"""Re-run the lanfranco-census frame rule on the repaired cut (2026-12-15).

classify.py of 2026-12-14, unchanged in its patterns, with one rule added ahead of the others: a regest
that says an accomendacio or societas is contracted ('contrae', 'contraggono') is a constitution even if
it also records a receipt. On the 2026-12-14 frame that rule moves one act, 1631 ("contrae una
accomendacio ... e gli rilascia quitanza"), which the receipt rule had taken first.

    python3 classify_fixed.py ACTS3_FIXED_JSON OLD_CLS_JSON OUT_DIR
Writes cls-fixed.json and supplement.json (acts in the repaired frame and not in the 2026-12-14 one)."""
import json, re, sys, collections, os
acts = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
old = set(json.load(open(sys.argv[2]))['constitution']); out = sys.argv[3]
ds = lambda s: re.sub(r'[\s\-­]+', '', s.lower())
term = re.compile(r'(?<!r)accomend|(?<!r)accomand|(?<!rac)commend|societ|compagni')
rules = [('constitution', r'contrae|contraggono'),
 ('receipt', r'quitanz|quietanz|assolv|libera'),
 ('debt-acknowledgement', r'riconosc\w*debitor|sidichiar\w*debitor|riconosc\w*laproprietà|riconosc\w*laproprieta'),
 ('settlement/accounts', r'liquid|rendicont|dichiar\w*lequote|divisione|scioglim|impegna'),
 ('constitution', r'contrae|contraggono|stipulan\w*contrattodisociet|costituisc\w*una?societ|ricev\w*inaccomend|prend\w*inaccomend|affid\w*inaccomend|consegn\w*inaccomend|diaver(contratto|ricevuto)'),
 ('other', r'.')]
cls = collections.defaultdict(list)
for n, v in acts.items():
    r = ds(v['reg'])
    if not term.search(r): continue
    for k, p in rules:
        if re.search(p, r): cls[k].append(n); break
cls = {k: sorted(v) for k, v in cls.items()}
new = set(cls['constitution'])
json.dump(cls, open(os.path.join(out, 'cls-fixed.json'), 'w'))
sup = sorted(new - old)
json.dump({'supplement': sup, 'dropped_from_old_frame': sorted(old - new)}, open(os.path.join(out, 'supplement.json'), 'w'))
print({k: len(v) for k, v in cls.items()}, '| frame', len(new), '| added', len(sup), '| dropped', len(old - new))
