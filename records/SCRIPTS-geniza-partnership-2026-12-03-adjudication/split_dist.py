import csv,collections
D='/mnt/user-data/uploads/_blind-geniza-partnership-2026-12-03/proposed-of/'
ch=list(csv.DictReader(open(D+'INSTANCE-CHARS-geniza-partnership-2026-12-03.csv',encoding='utf-8')))
A=['1103','2601','2719','4286','5353','7252','8872','9290']
B=['1774','2094','2180','2513','2717','2734','2981','3168','3524','5335','5351','9252']
A8={('1103','RB1'),('3430','MG2')}
chars=[]
for r in ch:
    if r['char_id'] not in chars: chars.append(r['char_id'])
ALL=['LP1','LP2','LP3','AP1','AP2','AP3','AP4','TS1','TS2','TS3','TS4','CI1','CI2','CI3','CI4','CI5','LR1','LR2','LR3','LR4','LR5','LR6','MG1','MG2','MG3','MG4','FP1','FP2','FP3','FP4','CF1','CF2','CF3','MC1','MB3','RB1','RB2','RB3','RB4','PR1','PY0','VF1','VF2']
for c in ALL:
    line=c
    for nm,V in (('A',A),('B',B)):
        d=collections.defaultdict(list); oth=collections.defaultdict(list)
        for r in ch:
            p=r['instance_id'][6:]
            if p in V and r['char_id']==c:
                if (p,c) in A8: oth['A8'].append(p)
                elif r['state'] in ('.NR','.IL'): oth[r['state']].append(p)
                else: d[r['state']].append(p)
        s=sorted(d.items(),key=lambda y:-len(y[1]))
        mode='-' if not s else (s[0][0] if len(s)==1 or len(s[0][1])>len(s[1][1]) else 'TIE')
        line+=f"\n  {nm}: mode={mode} n={sum(len(x) for x in d.values())}/{len(V)} | "+'; '.join(f"{k} {len(x)} ({','.join(x)})" for k,x in s)+(' | '+'; '.join(f"{k} {','.join(x)}" for k,x in oth.items()) if oth else '')
    print(line)
