import re,json,collections
acts={}
for tomo,fn,lo,hi in [(1,'t1.txt',1,916),(2,'t2.txt',917,1799)]:
    pages=open(fn).read().split('\f')
    for pi,pg in enumerate(pages,1):
        lines=pg.split('\n')
        for li,l in enumerate(lines):
            m=re.match(r'^\s*(\d{1,4})\s?\.\s+(\S.*)',l)
            if not m: continue
            n=int(m.group(1))
            if not (lo<=n<=hi): continue
            reg=' '.join(x.strip() for x in lines[li:li+4])
            # a regest is Italian prose ending in a date; require a month name within 4 lines
            if not re.search(r'(gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre)',reg.replace(' ','').lower()) and not re.search(r'(gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre)',reg.lower()): continue
            if n in acts: continue
            acts[n]={'tomo':tomo,'pdf_page':pi,'regest':reg[:400]}
ns=sorted(acts); missing=[n for n in range(1,1800) if n not in acts]
print('acts found',len(ns),'missing',len(missing))
json.dump({'acts':acts,'missing':missing},open('acts.json','w'))
