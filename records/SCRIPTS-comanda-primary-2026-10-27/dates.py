import json,re,glob,csv
MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
MP='|'.join(MN+['setiembre'])
DR=re.compile(r'(?:[A-ZÀ-Ý][A-Za-zÀ-ÿ]+,\s+)?(\d{1,2}):?\s+('+MP+r')\s+(\d{4})\s*$',re.I)
idx=[]
for f in sorted(glob.glob('idx*.txt')):
    for ln in open(f).read().split('\n'):
        if 'ÍNDICE' in ln: continue
        m=DR.search(ln)
        if m and len(ln)-len(ln.lstrip())>15 or (m and re.match(r'^\s*\d{0,3}\s{5,}',ln)): idx.append((int(m.group(1)),m.group(2).lower().replace('setiembre','septiembre'),int(m.group(3))))
        elif 'Sin fecha' in ln: idx.append(None)
print('index dates',len(idx))
D=json.load(open('docs.json'))
def parse(s):
    m=DR.search(s or '')
    return (int(m.group(1)),m.group(2).lower().replace('setiembre','septiembre'),int(m.group(3))) if m else None
def key(t): return (t[2],MN.index(t[1]),t[0]) if t else None
H=[parse(d['hdr_date']) for d in D]
# pad/align index by order (assume same length)
out=[];prev=(1200,0,0)
for i,d in enumerate(D):
    h=H[i]; x=idx[i] if i<len(idx) else None
    nxt=[k for k in [key(H[i+1]) if i+1<len(H) else None, key(idx[i+1]) if i+1<len(idx) else None] if k]
    nmax=max(nxt) if nxt else (1600,0,0)
    cands=[c for c in [h,x] if c and prev<=key(c)<=(nmax[0]+1,12,31) and 1230<=c[2]<=1510]
    status='agree' if h and x and key(h)==key(x) else ('disagree' if h and x else 'single')
    pick=None
    if status=='agree': pick=h
    elif cands:
        # prefer index if both plausible (index set once, less OCR noise in year?) -> prefer the one closer to prev
        pick=min(cands,key=lambda c:(key(c)[0]-prev[0]))
    if d['doc']==255: pick=None; status='undated'
    if pick: prev=key(pick)
    out.append(dict(doc=d['doc'],page=d['page'],hdr=h and f"{h[0]} {h[1]} {h[2]}",idx=x and f"{x[0]} {x[1]} {x[2]}",date=pick and f"{pick[0]} {pick[1]} {pick[2]}",year=pick and pick[2],status=status))
with open('dates.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n'); w.writeheader(); w.writerows(out)
import collections
print(collections.Counter(o['status'] for o in out))
print('unresolved:',[(o['doc'],o['hdr'],o['idx']) for o in out if not o['date'] and o['doc']!=255])
dis=[(o['doc'],o['hdr'],o['idx'],o['date']) for o in out if o['status']=='disagree']
print('disagreements',len(dis)); [print('  ',x) for x in dis[:60]]
ys=[o['year'] for o in out if o['year']]
print('monotone:',all(a<=b for a,b in zip(ys,ys[1:])))
