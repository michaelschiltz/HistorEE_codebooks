"""Classify Lanfranco acts by their Italian regest (frame of the lanfranco-census batch, 2026-12-14).
Reads acts3.json (regests cut at their date, from frame.py + fill.py); writes cls.json.
An act enters the frame if its regest names an accomendacio/societas (despaced match) and the
regest describes its constitution; receipts, debt acknowledgements and settlements are left out."""
import json,re,collections
acts={int(k):v for k,v in json.load(open('acts3.json')).items()}
ds=lambda s: re.sub(r'[\s\-­]+','',s.lower())
term=re.compile(r'(?<!r)accomend|(?<!r)accomand|(?<!rac)commend|societ|compagni')
hit={n:v for n,v in acts.items() if term.search(ds(v['reg']))}
rules=[('receipt',r'quitanz|quietanz|assolv|libera'),
 ('debt-acknowledgement',r'riconosc\w*debitor|sidichiar\w*debitor|riconosc\w*laproprietà|riconosc\w*laproprieta'),
 ('settlement/accounts',r'liquid|rendicont|dichiar\w*lequote|divisione|scioglim|impegna'),
 ('constitution',r'contrae|contraggono|stipulan\w*contrattodisociet|costituisc\w*una?societ|ricev\w*inaccomend|prend\w*inaccomend|affid\w*inaccomend|consegn\w*inaccomend|diaver(contratto|ricevuto)'),
 ('other',r'.')]
cls=collections.defaultdict(list)
for n,v in hit.items():
    r=ds(v['reg'])
    for k,p in rules:
        if re.search(p,r): cls[k].append(n); break
json.dump({k:sorted(v) for k,v in cls.items()},open('cls.json','w'))
print({k:len(v) for k,v in cls.items()})
