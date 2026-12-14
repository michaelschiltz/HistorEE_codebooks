import re,json
d=json.load(open('acts.json')); acts={int(k):v for k,v in d['acts'].items()}; missing=d['missing']
pages={1:open('t1.txt').read().split('\f'),2:open('t2.txt').read().split('\f')}
def pat(n):
    s=str(n); cls={'1':'[1lIi]','0':'[0Oo]','5':'[5S]','8':'[8B]'}
    return r'^\s*'+r'\s*'.join(cls.get(c,c) for c in s)+r'\s*[\.,]\s*(\S.*)'
still=[]
for n in missing:
    tomo=1 if n<=916 else 2
    prev=max([k for k in acts if k<n and acts[k]['tomo']==tomo],default=None)
    nxt=min([k for k in acts if k>n and acts[k]['tomo']==tomo],default=None)
    p0=acts[prev]['pdf_page'] if prev else 1; p1=acts[nxt]['pdf_page'] if nxt else len(pages[tomo])
    found=False
    for pi in range(p0,p1+1):
        lines=pages[tomo][pi-1].split('\n')
        for li,l in enumerate(lines):
            if re.match(pat(n),l):
                acts[n]={'tomo':tomo,'pdf_page':pi,'regest':' '.join(x.strip() for x in lines[li:li+4])[:400],'recovered':True}; found=True;break
        if found:break
    if not found: still.append((n,tomo,p0,p1))
print('recovered',len(missing)-len(still),'still missing',len(still)); print(still[:40])
json.dump({'acts':acts,'missing':[s[0] for s in still],'missing_span':still},open('acts2.json','w'))
