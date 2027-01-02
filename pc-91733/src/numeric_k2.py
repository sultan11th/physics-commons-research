# Floating-point test of the main theorem at k=2: d=3, D=12, K=7, full 1716-dimensional moment matrix (Weyl-ordered basis).
# L = sum_m s_m N_m, s_m = lam^(m^2), N_m = (point evaluations at the 40 zeros) x (Gaussian in p) + corrections that solve all rows.
import numpy as np, itertools, sys, time
from fractions import Fraction as Fr
from math import factorial, comb
k=2; D=6*k; K=4*k-1; e=4*k
eps=Fr(sys.argv[1]); lam=Fr(sys.argv[2]); E=Fr(sys.argv[3]); ce=Fr(sys.argv[4]) if len(sys.argv)>4 else Fr(1)
def mul(A,B):
    o={}
    for a,x in A.items():
        for b,y in B.items():
            q=tuple(i+j for i,j in zip(a,b)); o[q]=o.get(q,0)+x*y
    return {a:x for a,x in o.items() if x}
def add(*L):
    o={}
    for c,A in L:
        for a,x in A.items(): o[a]=o.get(a,0)+c*x
    return {a:x for a,x in o.items() if x}
def pw(A,n):
    r={(0,)*len(next(iter(A))):Fr(1)}
    for _ in range(n): r=mul(r,A)
    return r
X=[{tuple(int(i==j) for i in range(3)):Fr(1)} for j in range(3)]
Ta=add((2,mul(X[0],X[0])),(-1,mul(X[2],X[2]))); Tb=add((2,mul(X[1],X[1])),(-1,mul(X[2],X[2]))); Tc=mul(X[2],X[2])
ph=[add((Fr(1,2),Ta)),add((Fr(1,6),Tc),(Fr(-1,4),Ta)),add((Fr(1,2),Tb))]
def R(a,b,c):
    a2,b2,c2=[mul(t,t) for t in (a,b,c)]
    S=lambda u,v,w: mul(u,mul(add((1,u),(-1,v)),add((1,u),(-1,w))))
    return add((1,S(a2,b2,c2)),(1,S(b2,a2,c2)),(1,S(c2,a2,b2)))
sc=Fr(6)**6
F0=add((sc,R(*ph)))
r2=add(*[(1,mul(x,x)) for x in X])
F=add((1,F0),(eps,pw(r2,3*k)))
P=mul(mul(ph[0],ph[1]),add((1,mul(ph[0],ph[0])),(-1,mul(ph[1],ph[1]))))
Ve=add((ce*6**4,P))
lift=lambda A:{a+(0,0,0):x for a,x in A.items()}
V=add((1,lift(F)),(1,lift(Ve)))
kin={(0,0,0)+tuple(2*int(i==j) for i in range(3)):Fr(1,2) for j in range(3)}
H=add((1,V),(1,kin))
def ff(n,j):
    r=1
    for i in range(j): r*=n-i
    return r
def moyal(A,B):  # returns (even part: real, odd part: coefficient of i)
    re,im={},{}
    for a,x in A.items():
        for b,y in B.items():
            for t in itertools.product(*[range(min(a[j],b[j+3])+1) for j in range(3)],*[range(min(a[j+3],b[j])+1) for j in range(3)]):
                n=sum(t); u,v=t[:3],t[3:]
                c=x*y*Fr((-1)**sum(v),2**n)
                for j in range(3): c*=Fr(ff(a[j],u[j])*ff(b[j+3],u[j])*ff(a[j+3],v[j])*ff(b[j],v[j]),factorial(u[j])*factorial(v[j]))
                q=tuple(a[j]+b[j]-u[j]-v[j] for j in range(3))+tuple(a[j+3]+b[j+3]-u[j]-v[j] for j in range(3))
                s=[1,1,-1,-1][n%4]; o=re if n%2==0 else im
                o[q]=o.get(q,0)+s*c
    return re,im
def urow(O1,O2):  # i[H,O2] + (HO1+O1H)/2 - E O1, as a real symbol
    u={}
    if O2: u=add((-2,moyal(H,O2)[1]))
    if O1: u=add((1,u),(1,moyal(H,O1)[0]),(-E,O1))
    return u
def mono(x,y): return {tuple(x)+tuple(y):Fr(1)}
def ex(n): return [t for t in itertools.product(range(n+1),repeat=3) if sum(t)==n]
t={(1,0,0,1,0,0):Fr(1),(0,1,0,0,1,0):Fr(1),(0,0,1,0,0,1):Fr(1)}
t0=time.time()
rows={8:[],10:[],12:[],14:[]}
rows[8].append(urow({(0,)*6:Fr(D)},t))
for a in ex(2): g=mono(a,(0,0,0)); rows[10].append(urow(add((D,g)),mul(g,t)))
for a in ex(1):
    for b in ex(1): rows[12].append(urow(None,mono(a,b)))
for (i,j) in ((3,1),(1,3)):
    for a in ex(i):
        for b in ex(j): rows[14].append(urow(None,mono(a,b)))
for b in ex(2): rows[14].append(urow(mono((0,0,0),b),None))
deg=lambda u:max(sum(a) for a in u)
for M in rows: assert all(deg(u)==M for u in rows[M]),(M,[deg(u) for u in rows[M]])
print("rows",{M:len(r) for M,r in rows.items()},"top degrees as predicted, %.0fs"%(time.time()-t0),flush=True)
# zeros
Z=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
pts=[]
for x,y,z in Z:
    c=3*x+6*y; A,B=2*x/c,2*z/c
    for s in (1,-1):
        for q in (1,-1): pts.append((s*np.sqrt((1+A)/2),q*np.sqrt((1+B)/2),1.0))
pts=np.array(pts); pts/=np.linalg.norm(pts,axis=1)[:,None]
def gm(b): return float(np.prod([factorial(n)/(2**(n//2)*factorial(n//2)) for n in b])) if all(n%2==0 for n in b) else 0.0
ell={}   # scaled moments by total degree
wgt={}
ex6=lambda n:[a+b for i in range(n+1) for a in ex(i) for b in ex(n-i)]
for m in range(0,K+1):
    for a in ex6(2*m):
        if sum(a[3:])%2: continue
        g=gm(a[3:])*float(3.0**(-sum(a[3:])/2)) if True else 0
        ell[a]=float(np.mean(np.prod(pts**np.array(a[:3]),axis=1)))*g
        wgt[a]=np.prod([np.sqrt(gm((2*n,))) for n in a])*3.0**(-m)
ls=float(np.log(float(lam)))
S=lambda m:lam**(m*m)
maxc=0
NIT=22
PI={}
for it in range(NIT):
  for M in (8,10,12,14):
    idx=[a for a in ex6(M) if a in ell]; pos={a:i for i,a in enumerate(idx)}
    A=np.zeros((len(rows[M]),len(idx))); rhs=np.zeros(len(rows[M]))
    for r,u in enumerate(rows[M]):
        res=Fr(0)
        for a,x in u.items():
            if a in ell: res+=x*Fr(ell[a])*S(sum(a)//2)
            if a in pos: A[r,pos[a]]=float(x)
        rhs[r]=-float(res/S(M//2))
    W=np.array([wgt[a] for a in idx])
    if M not in PI:
        sv=np.linalg.svd(A*W,compute_uv=False); PI[M]=np.linalg.pinv(A*W)
        print("M",M,"rank",(sv>1e-9*sv[0]).sum(),"of",len(rhs),"sv ratio %.1e"%(sv[-1]/sv[0]),"rel residual before correction %.2e"%np.abs(rhs).max())
    sol=PI[M]@rhs
    if it==NIT-1: print("last iteration M",M,"absolute residual before it %.2e"%float(abs(Fr(float(np.abs(rhs).max()))*S(M//2))),flush=True)
    for a,i in pos.items(): ell[a]=Fr(ell[a])+Fr(float(sol[i]*W[i]))
fl={a:float(x) for a,x in ell.items()}
# moment matrices
n1=2*K+1; tab=np.zeros((n1,)*6)
for a,x in fl.items(): tab[a]=x
def coef(a,b,c,dd,n): # (q^a p^b)*(q^c p^d), contraction order n, without i^n
    s=0.0
    for u in range(n+1):
        v=n-u
        if u<=min(a,dd) and v<=min(b,c): s+=(-1)**v*ff(a,u)*ff(dd,u)*ff(b,v)*ff(c,v)/factorial(u)/factorial(v)
    return s/2**n
ct=np.zeros((K+1,)*5)
for a in range(K+1):
    for b in range(K+1-a):
        for c in range(K+1):
            for dd in range(K+1-c):
                for n in range(K+1): ct[a,b,c,dd,n]=coef(a,b,c,dd,n)
out=[]
for par in (0,1):
    B=np.array([a for m in range(par,K+1,2) for a in ex6(m)]); N=len(B); dg=B.sum(1); yb=B[:,3:].sum(1)
    M=np.zeros((N,N))
    I,J=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
    for n in itertools.product(range(K+1),repeat=3):
        nt=sum(n)
        if nt>K: continue
        c=np.ones((N,N))
        for j in range(3): c*=ct[B[I,j],B[I,j+3],B[J,j],B[J,j+3],n[j]]
        ok=c!=0
        if not ok.any(): continue
        ii,jj=I[ok],J[ok]; q=B[ii]+B[jj]; q[:,:3]-=n; q[:,3:]-=n
        val=tab[tuple(q.T)]; yy=yb[jj]-yb[ii]+nt   # basis i^{|b|} x^a y^b
        ph_=np.where(yy%4==0,1,np.where(yy%4==2,-1,0))
        sexp=(-(dg[ii]-dg[jj])**2/4-nt*(dg[ii]+dg[jj])/2*2/2+nt*nt-0*nt)*ls
        # exponent: ((|a|+|b|)/2-n)^2-(|a|^2+|b|^2)/2
        sexp=(((dg[ii]+dg[jj])/2-nt)**2-(dg[ii]**2+dg[jj]**2)/2)*ls
        M[ii,jj]+=c[ok]*val*ph_*np.exp(sexp)
    asym=np.abs(M-M.T).max(); Dg=1/np.sqrt(np.diag(M)); Mn=Dg[:,None]*M*Dg
    w=np.linalg.eigvalsh((Mn+Mn.T)/2); print("parity",par,"size",N,"asym %.1e"%asym,"min diag>0",np.diag(M).min()>0,"eig min",w[:3],"max %.2f"%w[-1],flush=True)
P2=[fl[(0,0,0)+tuple(2*int(i==j) for i in range(3))]*float(lam) for j in range(3)]
print("L(p_j^2)=",P2,"L(H)-E=",float(sum(x*Fr(ell[a])*S(sum(a)//2) for a,x in H.items() if a in ell)-E), "normalised L(1)=",fl[(0,)*6])
