# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
import sys,time,pickle,random; sys.path.insert(0,'work')
from R7big import *
from fractions import Fraction
q,th,pts,S=pickle.load(open('runs/R7big.pkl','rb'))
nzv=[j for j in range(len(V)) if any(s[j] for s in S)]; i0=V.index((0,0))
S=[[x*pow(s[i0],-1,q)%q for x in s] for s in S]
def fit(dz,dy,js):
    M=[(a,b) for a in range(dz+1) for b in range(dy+1)]; m=len(M); rows=[]
    for (z,y),s in zip(pts,S):
        mon=[pow(z,a,q)*pow(y,b,q)%q for a,b in M]
        for t,j in enumerate(js):
            r={e:-s[j]*mon[e]%q for e in range(m)}; r.update({(t+1)*m+e:mon[e] for e in range(m)}); rows.append(r)
    return M,null(rows,m*(len(js)+1))
js=random.sample(nzv,3)
for dy in (2,3,4,5):
    M,n=fit(4,dy,js); print('dy',dy,'null',len(n),flush=True)
    if n: break
D=n[0][:len(M)]
# LLL recognition in Q(theta)
def lll(B):
    from sympy.polys.matrices import DomainMatrix; from sympy import ZZ
    return DomainMatrix([[ZZ(x) for x in r] for r in B],(len(B),len(B[0])),ZZ).lll().to_Matrix().tolist()
def recog(x):
    x%=q
    if x==0: return (0,0,0,0,1)
    B=[[q,0,0,0,0]]+[[-pow(th,i,q)%q]+[int(i==j) for j in range(1,4)]+[0] for i in range(1,4)]+[[x,0,0,0,1]]
    r=min(lll(B),key=lambda r:sum(int(a)**2 for a in r)); r=[int(a) for a in r]; assert max(map(abs,r))<10**12,r
    if r[4]<0: r=[-a for a in r]
    return tuple(r)
lead=next(D[e] for e in range(len(M)-1,-1,-1) if D[e]); 
D=[x*pow(lead,-1,q)%q for x in D]
print('D',{M[e]:recog(D[e]) for e in range(len(M)) if D[e]})
dv=lambda z,y:sum(c*pow(z,a,q)*pow(y,b,q) for c,(a,b) in zip(D,M))%q
dz,dy=max(a for a,b in M),max(b for a,b in M)
zz=sorted({z for z,_ in pts})[:dz+1]; yy=sorted({y for _,y in pts})[:dy+1]; at={a:i for i,a in enumerate(pts)}
iz=inv([[pow(z,a,q) for a in range(dz+1)] for z in zz]); iy=inv([[pow(y,a,q) for a in range(dy+1)] for y in yy])
C={}
for j in nzv:
    F=[[S[at[z,y]][j]*dv(z,y)%q for y in yy] for z in zz]
    c=mul(mul(iz,F),[list(r) for r in zip(*iy)])
    ok=all((sum(c[a][b]*pow(z,a,q)*pow(y,b,q) for a in range(dz+1) for b in range(dy+1))-S[i][j]*dv(z,y))%q==0 for i,(z,y) in enumerate(pts)); assert ok,V[j]
    C[V[j]]={(a,b):c[a][b] for a in range(dz+1) for b in range(dy+1) if c[a][b]}
vals={x for d in C.values() for x in d.values()}; print('entries',len(C),'distinct coefs',len(vals),flush=True)
with ProcessPoolExecutor(12) as ex: rc=dict(zip(vals,ex.map(recog,vals,chunksize=8)))
print('max height',max(max(map(abs,r)) for r in rc.values()),'dens',sorted({r[4] for r in rc.values()}))
pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
