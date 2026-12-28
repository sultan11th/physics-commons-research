import sys,numpy as np; from fractions import Fraction as Fr
d=np.load(sys.argv[1]); x=d['x']; i=d['i'];j=d['j'];P=d['P'];act=d['act']; m=np.repeat([0,1,2],act)
SI=((16,1,4),(4,16,1),(1,4,16)); L=lambda a,t: SI[a][0]*min(t,1)+SI[a][1]*max(0,min(t-1,1))+SI[a][2]*max(0,t-2)
q=lambda p:tuple(Fr(float(c)).limit_denominator(4000) for c in p)
print('position rounding error',max(abs(float(q(p)[c])-p[c]) for p in P for c in(0,1)))
e=np.where(x>1e-9)[0]; pts=sorted({q(P[k]) for k in np.r_[i[e],j[e]]}); H,D=(Fr(3),Fr(0)),(Fr(0),Fr(3)); free=[p for p in pts if p not in(H,D)]
E=[(q(P[i[k]]),q(P[j[k]]),int(m[k])) for k in e]
def fl(ed,p,c): f=L(ed[2],ed[0][c])-L(ed[2],ed[1][c]); return f if ed[0]==p else -f if ed[1]==p else Fr(0)
A=[[fl(ed,p,c) for ed in E]+[Fr(0)] for p in free for c in(0,1)]+[[-fl(ed,H,1) for ed in E]+[Fr(1)]]
A0=[r[:] for r in A]; piv=[]; r=0; n=len(E)
for c in range(n):
    k=next((k for k in range(r,len(A)) if A[k][c]),None)
    if k is None: continue
    A[r],A[k]=A[k],A[r]; t=A[r][c]; A[r]=[v/t for v in A[r]]
    for k in range(len(A)):
        if k!=r and A[k][c]: t=A[k][c]; A[k]=[a-t*b for a,b in zip(A[k],A[r])]
    piv.append(c); r+=1
w=[Fr(0)]*n
for k,c in enumerate(piv): w[c]=A[k][n]
ok=all(sum(a*b for a,b in zip(row[:n],w))==row[n] for row in A0); R=sum(a*fl(ed,H,0) for a,ed in zip(w,E))
print('rods',n,'free',len(free),'rank',r,'min weight',float(min(w)),'balances exact',ok,'R=',float(R),'R>9/2:',R>Fr(9,2))
with open(sys.argv[2],'w') as f:
    for ed,a in zip(E,w): f.write(' '.join(['ABC'[ed[2]],*map(str,ed[0]),*map(str,ed[1]),str(a)])+'\n')
