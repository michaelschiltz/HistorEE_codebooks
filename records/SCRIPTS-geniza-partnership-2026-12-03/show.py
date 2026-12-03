import sys,re,difflib
p=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'all'
t=open(p,encoding='utf-8').read()
parts=re.split(r'(?m)^## ',t)
print(parts[0].strip())
SCRIPT=re.compile(r'[֐-׿؀-ۿ]')
def number(body):
    out=[];side='';n=0
    for ln in body.split('\n'):
        s=ln.strip()
        if not s: continue
        if s.startswith('- **'): out.append(('META',s));continue
        if (not SCRIPT.search(s) and len(s)<40 and not re.search(r'\d',s)) or re.match(r'^(Recto|Verso|Side|Margin|Right|Left|Top|Bottom|Page|Fol|Fragment|Upper|Lower|Recto margin|Verso margin)\b',s) and not SCRIPT.search(s):
            side=s;n=0;out.append(('SIDE',s));continue
        n+=1;out.append((f'{side[:6]}{n}',s))
    return out
eds=[];trs=[]
for pt in parts[1:]:
    head,_,body=pt.partition('\n')
    (eds if head.startswith('Digital Edition') else trs).append((head,body))
first=None
for i,(h,b) in enumerate(eds):
    rows=number(b)
    print('\n#### '+h)
    if i==0 or mode=='full':
        for k,s in rows:
            print(('    ' if k=='META' else (f'[{k}] ' if k!='SIDE' else '--- '))+s)
        if i==0: first=rows
    else:
        for k,s in rows:
            if k=='META': print('    '+s)
        A=[(k,w) for k,s in first if k not in('META','SIDE') for w in s.split()]
        B=[(k,w) for k,s in rows if k not in('META','SIDE') for w in s.split()]
        sm=difflib.SequenceMatcher(None,[w for _,w in A],[w for _,w in B],autojunk=False)
        print(f'    [diff vs Edition 1: ratio {sm.ratio():.3f}; {len(A)} vs {len(B)} words]')
        for op,a1,a2,b1,b2 in sm.get_opcodes():
            if op=='equal': continue
            la=A[a1][0] if a1<len(A) else 'end'; lb=B[b1][0] if b1<len(B) else 'end'
            print(f'    {op} ed1@{la}: «{" ".join(w for _,w in A[a1:a2])}» -> ed{i+1}@{lb}: «{" ".join(w for _,w in B[b1:b2])}»')
for h,b in trs:
    print('\n#### '+h)
    print(b.strip())
