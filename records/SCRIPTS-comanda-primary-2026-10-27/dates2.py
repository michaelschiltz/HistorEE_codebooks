import json,re,glob,csv,itertools,collections
MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
MP='|'.join(MN+['setiembre'])
DR=re.compile(r'(?:[A-ZÀ-Ý][A-Za-zÀ-ÿ]+,\s+)?(\d{1,2}):?\s+('+MP+r')\s+(\d{4})',re.I)
idx=[]
for f in sorted(glob.glob('idx*.txt')):
    for ln in open(f).read().split('\n'):
        m=DR.search(ln)
        if m and re.search(r'\d{4}\s*$',ln) and len(ln)-len(ln.lstrip())>8: idx.append((m.group(1),m.group(2).lower().replace('setiembre','septiembre'),m.group(3)))
        elif re.search(r'Sin fecha',ln): idx.append(None)
D=json.load(open('docs.json'))
def parse(s):
    m=DR.search(s or ''); return (m.group(1),m.group(2).lower().replace('setiembre','septiembre'),m.group(3)) if m else None
H=[parse(d['hdr_date']) for d in D]
SW={'3':'389','8':'38','9':'2389','2':'29','4':'14','1':'14','6':'69'}
def var_digits(s,lo,hi):
    opts=[SW.get(c,c) for c in s]
    return {''.join(p) for p in itertools.product(*opts) if lo<=int(''.join(p))<=hi}
def variants(t):
    if not t: return set()
    ds=var_digits(t[0],1,31) or {t[0]}; ys=var_digits(t[2],1230,1505)
    return {(int(d),MN.index(t[1]),int(y)) for d in ds for y in ys}
VH=[variants(h) for h in H]; VI=[variants(x) for x in idx]
n,m=len(D),len(idx)
def s(i,j):
    if VH[i]&VI[j]: return 3
    if H[i] and idx[j] and H[i][1]==idx[j][1] and H[i][0]==idx[j][0]: return 1
    return -9
dp=[[0]*(m+1) for _ in range(n+1)]; bt=[[None]*(m+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,m+1):
        best,b=dp[i-1][j],'i'
        if dp[i][j-1]>best: best,b=dp[i][j-1],'j'
        sc=s(i-1,j-1)
        if sc>0 and dp[i-1][j-1]+sc>best: best,b=dp[i-1][j-1]+sc,'m'
        dp[i][j]=best; bt[i][j]=b
i,j=n,m; match={}
while i>0 and j>0:
    if bt[i][j]=='m': match[i-1]=j-1; i-=1; j-=1
    elif bt[i][j]=='i': i-=1
    else: j-=1
# candidates and monotone DP over docs
C=[]
for i in range(n):
    vi=VI[match[i]] if i in match else set()
    both=VH[i]&vi; cand={c:(2 if c in both else 1) for c in (VH[i]|vi)}
    C.append(cand)
# DP: choose one candidate (or None, score 0) per doc maximizing score with non-decreasing (y,m,d)
import math
states=[]  # list of dict cand->(score,prev)
prevbest=[((0,0,0),0,None)]
best_by=[]
layers=[]
for i in range(n):
    L={}
    for c,w in C[i].items():
        k=(c[2],c[1],c[0])
        # best previous with key <= k
        bs=-1;bp=None
        for pk,(ps,pp) in (layers[-1].items() if layers else [((0,0,0),(0,None))]):
            if pk<=k and ps>bs: bs,bp=ps,pk
        if bs>=0: L[k]=(bs+w,bp)
    # also allow skipping this doc: carry previous layer's states
    if layers:
        for pk,(ps,pp) in layers[-1].items():
            if pk not in L or L[pk][0]<ps: L[pk]=(ps,('skip',pk))
    layers.append(L if L else (layers[-1] if layers else {}))
# backtrack
k=max(layers[-1],key=lambda x:layers[-1][x][0]); pick=[None]*n
for i in range(n-1,-1,-1):
    sc,p=layers[i][k]
    if isinstance(p,tuple) and p and p[0]=='skip': pick[i]=None; k=p[1]
    else: pick[i]=k; k=p if p else k
out=[]
for i,d in enumerate(D):
    k=pick[i]; both = k and C[i].get((k[2],k[1],k[0]))==2
    out.append(dict(doc=d['doc'],page=d['page'],hdr_ocr=' '.join(H[i]) if H[i] else '',idx_ocr=' '.join(idx[match[i]]) if i in match and idx[match[i]] else '',
        date=(f"{k[2]} {MN[k[1]]} {k[0]}" if k else ''),year=(k[0] if k else ''),basis=('header+index' if both else ('one source, OCR-corrected' if k else 'unresolved'))))
with open('dates.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n'); w.writeheader(); w.writerows(out)
print('index entries',m,'matched',len(match)); print(collections.Counter(o['basis'] for o in out))
print('unresolved:',[(o['doc'],o['hdr_ocr'],o['idx_ocr']) for o in out if o['basis']=='unresolved'])
print('one-source:',[(o['doc'],o['hdr_ocr'],o['idx_ocr'],o['date']) for o in out if o['basis'].startswith('one')][:40])
