# test of the splitting theorem on RANDOM blocks (args n i eps seed, eps<0 means P>1). near-wall branches: solve blow-up system by continuation in delta for blocks L (beta<1), R (c>1); report profiles at a common rational P
import sys, itertools, mpmath as mp, json
mp.mp.dps=110
n,i=int(sys.argv[1]),int(sys.argv[2]); eps=mp.mpf(sys.argv[3]); b=mp.mpf(2); k=2*i; l=n-k; m=n//2
import random; rs=random.Random(int(sys.argv[4]))
def rblock(N):
    x=[mp.mpf(rs.randint(2,30))/10 for _ in range(N-1)]; return x+[1/mp.fprod(x)]
L0,R0=rblock(k),rblock(l)
def orders(P): return L0[:-1]+[L0[-1]*P]+[R0[0]/P]+R0[1:]
def poly(a,u):
    p0=[mp.mpf(1)];p1=[a[0],mp.mpf(1)]
    for j in range(1,len(a)):
        r=[mp.mpf(0)]*(j+2)
        for q,x in enumerate(p1): r[q+1]+=x; r[q]+=a[j]*x
        for q,x in enumerate(p0): r[q+1]-=u[j-1]*x
        p0,p1=p1,r
    return p1
def newton(a,u,tgt,it=60,tol=mp.mpf(10)**-45):
    N=len(u); u=list(u)
    for _ in range(it):
        base=poly(a,u); F=mp.matrix([base[q]-tgt[q] for q in range(1,N+1)])
        J=mp.matrix(N,N)
        for c in range(N):
            v=u[:]; v[c]+=1; pv=poly(a,v)
            for q in range(1,N+1): J[q-1,c]=(pv[q]-base[q])*u[c]   # log derivative
        d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); f=min(mp.mpf(1),mp.mpf('0.5')/s) if s else 1
        u=[x*mp.exp(f*y) for x,y in zip(u,d)]
        if s<tol:return u
    return None
def binom(k): return [mp.binomial(k,q)*(-1)**(k-q) for q in range(k+1)]
def block(a):
    N=len(a)-1; import random; rg=random.Random(1)
    for _ in range(400):
        w=[rg.expovariate(1) for _ in range(N)]; s=sum(w); u0=[x/s*(sum(a)+len(a)) for x in w]
        try: u=newton(a,u0,binom(len(a)),80)
        except ZeroDivisionError: u=None
        if u and min(u)>0:return u
a=orders(mp.mpf(1)); uL=block(a[:k]); uR=block(a[k:]); print('blocks',[mp.nstr(x,8) for x in uL],[mp.nstr(x,8) for x in uR])
def ev(p,t): return sum(c*t**q for q,c in enumerate(p))
Lp=ev(poly(a[:k-1],uL[:-1]),1) ; Rp=ev(poly(a[k+1:],uR[1:]),1); kap=Lp*Rp; print('kappa',mp.nstr(kap,10))
rho=kap**(mp.mpf(1)/n); P=1-eps; aP=orders(P); prof=[]
for B in itertools.combinations(range(1,m+1),i):
    s=2*rho*sum(mp.cos((2*j-1)*mp.pi/n) for j in B)
    if s*mp.log(P)<mp.mpf(10)**-20: continue
    d=mp.log(P)/s
    rt=lambda J:[rho*mp.expj(e*(2*j-1)*mp.pi/n) for j in J for e in (1,-1)]
    def mon(rs):
        p=[mp.mpc(1)]
        for r in rs:
            z=[mp.mpc(0)]*(len(p)+1)
            for q,c in enumerate(p): z[q+1]+=c; z[q]-=r*c
            p=z
        return [c.real for c in p]
    C=[j for j in range(1,m+1) if j not in B]
    x=mon(rt(B))[:k]+mon(rt(C))[:l]+[d]; st={'L':uL,'R':uR}
    def shift(p): # coefficients of p(1+x) in x
        return [sum(p[q]*mp.binomial(q,r) for q in range(r,len(p))) for r in range(len(p))]
    def res(x,keep=False):
        g=x[:k]+[mp.mpf(1)];h=x[k:n]+[mp.mpf(1)];de=x[n]
        fs=lambda g,k:[g[j]*de**(k-j) for j in range(k+1)]
        un=lambda p:[sum(p[q]*mp.binomial(q,r)*(-1)**(q-r) for q in range(r,len(p))) for r in range(len(p))]
        fL,fR=un(fs(g,k)),un(fs(h,l)); PL,PR=fL[0],fR[0]
        aL=L0[:-1]+[L0[-1]*PL]; aR=[R0[0]*PR]+R0[1:]
        vL,vR=newton(aL,st['L'],fL),newton(aR,st['R'],fR)
        if keep: st['L'],st['R']=vL,vR
        T=[mp.mpf(0)]*(n)
        A,Bb=poly(aL[:-1],vL[:-1]),poly(aR[1:],vR[1:])
        for p,c in enumerate(A):
            for q,z in enumerate(Bb): T[p+q+1]+=c*z
        T=shift(T); E=[mp.mpf(0)]*(n+1)
        for p,c in enumerate(g):
            for q,z in enumerate(h): E[p+q]+=c*z
        return mp.matrix([E[j]-T[j]*de**j for j in range(n)]+[(PL-P)/de]),vL,vR
    ok=False
    for it in range(25):
        F,vL,vR=res(x,True); J=mp.matrix(n+1,n+1); hh=mp.mpf(10)**-25
        for c in range(n+1):
            y=x[:]; y[c]+=hh*(d if c==n else 1); G,_1,_2=res(y)
            for r in range(n+1): J[r,c]=(G[r]-F[r])/hh
        dx=mp.lu_solve(J,-F); 
        x=[z+w*(d if c==n else 1) for c,(z,w) in enumerate(zip(x,dx))]
        if max(abs(w) for w in dx)<mp.mpf(10)**-22: ok=True;break
        if x[n]<=0 or x[n]>40*d:break
    if not ok: print(B,'lost',mp.nstr(s,6));continue
    F,vL,vR=res(x); u=newton(aP,vL+[x[n]**n]+vR,binom(n),20)
    if u is None: print(B,'polish failed');continue
    prof.append(u); print(B,'s',mp.nstr(s,6),'delta0',mp.nstr(d,5),'delta',mp.nstr(x[n],5),'min u',mp.nstr(min(u),5),flush=True)
res_=[max(abs(x-y) for x,y in zip(poly(aP,u),binom(n))) for u in prof]
def det_sign(u):
    base=poly(aP,u); J=mp.matrix(n-1,n-1)
    for c in range(n-1):
        v=u[:]; v[c]+=1; pv=poly(aP,v)
        for q in range(1,n): J[q-1,c]=pv[q]-base[q]
    return int(mp.sign(mp.det(J)))
D=[max(abs(mp.log(x/y)) for x,y in zip(p,q)) for p,q in itertools.combinations(prof,2)]
exp=sum(1 for B in itertools.combinations(range(1,m+1),i) if sum(mp.cos((2*j-1)*mp.pi/n) for j in B)*mp.log(P)>mp.mpf(10)**-20)
print('RESULT n',n,'i',i,'seed',sys.argv[4],'P',mp.nstr(P,6),'kappa',mp.nstr(kap,5),'expected',exp,'confirmed on the full chain',sum(r<mp.mpf(10)**-40 and min(u)>0 for r,u in zip(res_,prof)),'min log-dist',mp.nstr(min(D),3) if D else None,'det signs',[det_sign(u) for u in prof])
