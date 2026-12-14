import json,re,os
acts={int(k):v for k,v in json.load(open('acts3.json')).items()}
fr=json.load(open('frame.json')); frame=fr['frame']; spans={int(k):v for k,v in fr['spans'].items()}
miss=json.load(open('missing_resolved.json'))
pages={1:open('t1.txt').read().split('\f'),2:open('t2.txt').read().split('\f')}
OFF={1:-14,2:2}
noise=re.compile(r'biblioteca digitale|^\s*LANFRANCO\s*\d*\s*$|^\s*\d*\s*H\.\s*C\.\s*KRUEGER|^\s*\d+\s*$')
def clean(t): return '\n'.join(l for l in t.split('\n') if not noise.search(l))
def seg(tomo,p0,p1,start,end):
    txt='\f'.join(pages[tomo][p0-1:p1])
    a=txt.find(start[:25]); a=0 if a<0 else a
    b=txt.find(end[:25],a+10) if end else -1
    return clean(txt[a:b if b>0 else len(txt)].replace('\f','\n'))
def nxt(n):
    k=n+1
    while k not in acts and k<n+8: k+=1
    return acts.get(k)
B=os.path.expanduser('~/lanb/bundle/sources'); out=[]
for n in frame:
    t,p0,p1=spans[n]; a=acts[n]; nx=nxt(n)
    end=nx['reg'] if nx and nx['tomo']==t else None
    p1b=nx['pdf_page'] if nx and nx['tomo']==t else p1
    body=seg(t,p0,max(p1,p1b),a['reg'],end)
    pv=acts.get(n-1); prev=''
    if pv and pv['tomo']==t: prev=seg(t,pv['pdf_page'],p0,pv['reg'],a['reg'])
    pp=[p+OFF[t] for p in range(p0,max(p1,p1b)+1)]
    d=f'{B}/LF-{n:04d}'; os.makedirs(d,exist_ok=True)
    hdr=(f"Lanfranco (1202–1226), ed. H. C. Krueger & R. L. Reynolds, Notai liguri del sec. XII e del XIII VI, Genova 1951–1953, tomo {'I' if t==1 else 'II'}.\n"
         f"ACT {n}. Printed page(s): {', '.join(map(str,pp))}. Page images: " + ', '.join(f'../pages/T{t}-p{p:03d}.png' for p in pp) + "\n"
         "Code ONLY act %d. The text below is the edition's OCR text layer (letter-spaced words and garbled numerals are common; read the image where it matters). The Italian regest at the head is the editors', not evidence.\n\n=== ACT %d (text layer) ===\n" % (n,n))
    tail=("\n\n=== For reference only: the act that precedes it (act %d), in case act %d continues it ('Item', 'similiter', 'eodem modo') ===\n" % (n-1,n) + prev) if prev else ''
    open(f'{d}/act.txt','w').write(hdr+body+tail)
    out.append((n,t,pp))
for k,v in miss.items():
    n=int(k); t=v['tomo']; p0,p1=v['pages']; pp=[p+OFF[t] for p in range(p0,p1+1)]
    d=f'{B}/LF-{n:04d}'; os.makedirs(d,exist_ok=True)
    txt=clean('\n'.join(pages[t][p0-1:p1]))
    open(f'{d}/act.txt','w').write(
      f"Lanfranco (1202–1226), ed. Krueger & Reynolds, tomo {'I' if t==1 else 'II'}.\nCHECK ITEM: ACT {n}. Its number was not found in the text layer; it lies on printed page(s) {', '.join(map(str,pp))}. Page images: "+', '.join(f'../pages/T{t}-p{p:03d}.png' for p in pp)+
      f"\nFind act {n} on the images. If it is a partnership contract (a commenda/accomendacio, a societas, or a mixed form), code it like any other act. If it is not, code what applies and flag `not-a-partnership`. If it continues an earlier act, see the rule on continuations.\n\n=== Text layer of the whole page(s) ===\n"+txt)
    out.append((n,t,pp))
json.dump(out,open('bundle_items.json','w'))
pg=sorted({(t,p) for _,t,pp in out for p in pp}); json.dump(pg,open('pages_needed.json','w'))
print('items',len(out),'pages',len(pg))
