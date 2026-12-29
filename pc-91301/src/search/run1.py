import sys; sys.path.insert(0,sys.argv[1])
from lift import *
random.seed(7); rp=lambda:[random.randrange(-3,4) for _ in range(10)]
CK=[(0,0),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,8),(0,9)]
def cubics(f): return {(a,c):tv(tv(f,f,a),f,c) for a in range(0,10,2) for c in range(0,min(18-2*a,9)+1)}
pts=[rp() for _ in range(8)]; cs=[cubics(f) for f in pts]; by={}
for key in cs[0]: by.setdefault(len(cs[0][key])-1,[]).append(key)
sel=[]
for o,keys in sorted(by.items()):
    M=[[v for c in cs for v in c[k]] for k in keys]
    _,pv=rref([list(x) for x in zip(*M)]); sel+=[(o,keys[i]) for i in pv]
print(sel)
gens=[(L,i,j) for L in (1,2,3) for i in range(15) for j in range(i,15) if abs(sel[i][0]-sel[j][0])<=2*L<=sel[i][0]+sel[j][0]]
def G(T,A,B,L,i,j):
    o1,o2=sel[i][0],sel[j][0]; return tv(T,tv(A[i],B[j],(o1+o2-2*L)//2),2*L)[0]
def row(f,g):
    ca,cb=cubics(f),cubics(g); A=[ca[k] for _,k in sel];B=[cb[k] for _,k in sel]; r=[]
    T={L:tv(f,g,9-L) for L in (1,2,3)};S={L:tv(g,f,9-L) for L in (1,2,3)}
    for L,i,j in gens: r.append((G(T[L],A,B,L,i,j)+G(S[L],B,A,L,i,j))%p)
    N=tv(f,g,9)[0]
    q=lambda f:(lambda s:(tv(s,tv(f,f,2),11),tv(s,tv(f,f,4),9)))(tv(f,f,0))
    a,b=q(f),q(g); h=lambda x,y:tv(x,y,10)[0]
    r+=[h(a[0],b[0]),(h(a[0],b[1])+h(a[1],b[0]))%p,h(a[1],b[1]),pow(N,4,p)]
    return r
rows=[row(rp(),rp()) for _ in range(110)]
ng=len(gens); print('sym gens',ng)
R,pv=rref(rows); print('rank ideal',sum(c<ng for c in pv),'total',len(pv))
for r,c in zip(R,pv):
    if c>=ng: print([str(rat(v)) for v in r[ng:]])
sub={}
for S in [(1,2),(1,3),(2,3),(1,),(2,),(3,)]:
    idx=[k for k in range(ng) if gens[k][0] in S]
    R2,p2=rref([[r[k] for k in idx]+r[ng:] for r in rows]); m=len(idx)
    print(S,'ideal rank',sum(c<m for c in p2),'total',len(p2))
# greedy sparse support
import pickle; pickle.dump((sel,gens,rows),open(sys.argv[1]+'/rows.pkl','wb'))
