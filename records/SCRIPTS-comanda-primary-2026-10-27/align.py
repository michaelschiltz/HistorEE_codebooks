import json
C=json.load(open('hdr2.json')); N=254
def sc(num,e):
    a,b=str(num),str(e)
    if a==b: return 3
    if len(a)==len(b) and sum(x!=y for x,y in zip(a,b))==1: return 1
    return -99
n=len(C); import sys
sys.setrecursionlimit(10000)
# DP over (i candidates, j docs): best score aligning prefixes
dp=[[0]*(N+1) for _ in range(n+1)]; bt=[[None]*(N+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,N+1):
        best=dp[i-1][j]; b='skipc'
        if dp[i][j-1]>best: best=dp[i][j-1]; b='skipd'
        s=sc(C[i-1]['num'],j)
        if s>0 and dp[i-1][j-1]+s>best: best=dp[i-1][j-1]+s; b='match'
        dp[i][j]=best; bt[i][j]=b
i,j=n,N; A={}
while i>0 and j>0:
    b=bt[i][j]
    if b=='match': A[j]=C[i-1]; i-=1; j-=1
    elif b=='skipc': i-=1
    else: j-=1
miss=[j for j in range(1,N+1) if j not in A]
fuzzy=[(j,A[j]['num']) for j in A if str(A[j]['num'])!=str(j)]
print('matched',len(A),'missing',miss); print('fuzzy',fuzzy)
pages=[A[j]['page'] for j in sorted(A)]
print('page monotone:',all(a<=b for a,b in zip(pages,pages[1:])))
json.dump({str(k):v for k,v in A.items()},open('aligned.json','w'),ensure_ascii=False)
