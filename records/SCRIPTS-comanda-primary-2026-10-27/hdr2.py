import re,glob,json
MN='enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre'
DATE=re.compile(r'(?:([A-ZÀ-Ý][A-Za-zÀ-ÿ]+),\s+)?(\d{1,2})\s+('+MN+r')\s+(\d{4})\s*$',re.I)
C=[]
for f in sorted(glob.glob('p[0-9][0-9][0-9].txt')):
    L=open(f).read().split('\n'); pg=int(f[1:4])+1
    for k,ln in enumerate(L):
        m=re.match(r'^\s{0,12}[:|.]?\s{0,3}(\d{1,4})\s?[.\-]?(\s|$)',ln)
        if not m: continue
        rest=ln[m.end():]
        rest2=re.sub(r'[A-ZÀ-Ý][A-Za-zÀ-ÿ]+,\s+(?=\d{1,2}\s+('+MN+r'))','',rest,flags=re.I)
        words=[w for w in re.findall(r'[A-Za-zÀ-ÿ]{3,}',rest2) if not re.fullmatch(MN,w,re.I)]
        if words: continue
        d=DATE.search(rest)
        if not d:  # date on one of next 3 lines, right-aligned
            for j in (1,2,3):
                if k+j<len(L):
                    dd=DATE.search(L[k+j])
                    if dd and len(L[k+j])-len(L[k+j].lstrip())>20: d=dd; break
        if not d: 
            # or date on one of the previous 2 lines (layout merged)
            for j in (1,2):
                if k-j>=0:
                    dd=DATE.search(L[k-j])
                    if dd: d=dd; break
        C.append(dict(page=pg,line=k,num=m.group(1),date=((d.group(1)+", " if d.group(1) else "")+f"{d.group(2)} {d.group(3).lower()} {d.group(4)}" if d else None)))
json.dump(C,open('hdr2.json','w'),ensure_ascii=False)
print('candidates',len(C),'without date',sum(c['date'] is None for c in C))
# align: walk expected 1..254, accept candidate if num==expected or (num digits close & page monotone)
def close(a,b):
    a=str(a);b=str(b)
    if a==b: return True
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))<=1
    return False
out=[];e=1;skipped=[]
for c in C:
    if e>254: break
    if close(c['num'],e) or (c['date'] and not close(c['num'],e) and False):
        out.append(dict(doc=e,**c)); e+=1
    else: skipped.append(c)
print('aligned up to',e-1)
print('skipped candidates:',[(s['num'],s['page'],s['date']) for s in skipped][:40])
json.dump(out,open('aligned.json','w'),ensure_ascii=False)
