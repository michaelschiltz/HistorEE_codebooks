import json,re,itertools,csv,collections
D=json.load(open('docs.json'))
SW={'3':'389','8':'38','9':'2389','2':'29','6':'69','1':'14','4':'14'}
def cands(s):
    m=re.search(r'(\d{4})',s or '')
    if not m: return {}
    y=m.group(1); out={}
    for p in itertools.product(*[SW.get(c,c) for c in y]):
        v=int(''.join(p))
        if 1230<=v<=1505: out[v]=2 if ''.join(p)==y else 1
    return out
C=[cands(d['hdr_date']) for d in D]
# DP: best[y] = (score, backpointer list) for last chosen year y
best={0:(0,[])}
for i,c in enumerate(C):
    new=dict(best)  # skip option keeps states
    for y,w in c.items():
        cand=[(s,path) for py,(s,path) in best.items() if py<=y]
        if not cand: continue
        s,path=max(cand,key=lambda t:t[0])
        if y not in new or new[y][0]<s+w: new[y]=(s+w,path+[(i,y)])
    best=new
score,path=max(best.values(),key=lambda t:t[0])
pick={i:y for i,y in path}
rows=[]
for i,d in enumerate(D):
    y=pick.get(i); raw=re.search(r'(\d{4})',d['hdr_date'] or '')
    basis='unresolved' if y is None else ('heading as read' if raw and int(raw.group(1))==y else 'heading, OCR-corrected')
    rows.append(dict(doc=d['doc'],page=d['page'],heading_ocr=d['hdr_date'] or '',year=y or '',basis=basis))
# interpolate unresolved from neighbours (bounds only)
for i,r in enumerate(rows):
    if r['year']=='':
        lo=next((rows[j]['year'] for j in range(i-1,-1,-1) if rows[j]['year']!=''),None)
        hi=next((rows[j]['year'] for j in range(i+1,len(rows)) if rows[j]['year']!=''),None)
        r['bounds']=f'{lo}-{hi}'
with open('years.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['doc','page','heading_ocr','year','basis','bounds'],lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(collections.Counter(r['basis'] for r in rows))
print('unresolved',[(r['doc'],r['heading_ocr'],r.get('bounds')) for r in rows if r['year']==''])
print('corrected sample',[(r['doc'],r['heading_ocr'],r['year']) for r in rows if r['basis'].endswith('corrected')][:30])
ys=[r['year'] for r in rows if r['year']!='']
bins=collections.Counter(); 
for y in ys: bins[(y//25)*25]+=1
print(sorted(bins.items()))
