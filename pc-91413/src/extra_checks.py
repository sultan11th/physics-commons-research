"""Extra tests with random parameters (floating point). Run from out/: python3 -I src/extra_checks.py
1. phi_k_up is an upper bound (50 digits). 2. The bounds e(R), rho, W, e(rho) of proof.md against random M >= 2.
3. Lemma 8 pointwise for a test function g that is not the solution."""
import sys, random
sys.path.insert(0,'.')
import verify as v
from fractions import Fraction as F
from mpmath import mp, mpf, mpc, sqrt, polyroots, quad, pi, e, factorial, nsum, inf, binomial
mp.dps=50
random.seed(5)
assert mpf(v.E_UP.numerator)/v.E_UP.denominator>e
fr=lambda x:mpf(x.numerator)/x.denominator
for W in (F(1,50),F(1,20),F(1,10),F(1,8)):
    for k in (0,1,3,10,25):
        T=sum(binomial(n+k,k)*(n+k+1)*binomial(3*(n+k+1),n+k+1)/(2*(n+k+1)+1)*fr(W)**n for n in range(1500))
        u=v.phi_k_up(k,W)
        rel=None if u is None else fr(u)/T-1
        print('phi bound W',W,'k',k,'rel excess',None if rel is None else mp.nstr(rel,3))
        assert rel is None or rel>=-mpf(10)**-45
mp.dps=25
H=mpf(1)/2500; sH=mpf(1)/50; R=mpf(1)/20
def root(p,th,M): # root of cubic nearest p/2
    rs=polyroots([p-2+th,0,2*M,-M*p],maxsteps=200,extraprec=200) if p-2+th!=0 else [p/2]
    return min(rs,key=lambda z:abs(z-p/2))
def beta(q,z,th,M):
    p=2*q+z; r=root(p,th,M); return 2*r**4/(M*(3*p-4*r))
mx=dict(e=0,rho=0,W=0,er=0); mono=9
for _ in range(1500):
    M=mpf(2) if random.random()<.4 else 2*mpf(10)**random.uniform(0,3)
    d=R*mp.expjpi(random.uniform(0,2)); mx['e']=max(mx['e'],abs(M*beta(1+d,0,0,M)-1))
    d=mpf('.0292')*mp.expjpi(random.uniform(0,2)); mx['er']=max(mx['er'],abs(M*beta(1+d,0,0,M)-1))
    r=1+mpf(random.uniform(-.1,.1)); q=1+sH*mpf(random.uniform(-1,1)); A=M/r**3-1; qs=(M/r**2-1)/A
    mono=min(mono,1.5/r*(qs+q)-2)
    r=1+sH*mpf(random.uniform(-1,1)); A=M/r**3-1; kap=(M/r**3)/A; B=H-kap*(r-1)**2
    if B>0:
        qs=1+kap*(r-1); mx['rho']=max(mx['rho'],abs(qs-1+1j*sqrt(B/A)))
        tau=(H-(q-1)**2)*random.random(); 
        X=sqrt(tau)*mp.expjpi(random.uniform(0,2))
        a=sqrt(A)+(1-sqrt(A))*random.random()
        z=X/a; th=-a*mp.conj(X); p=2*q+z; mx['W']=max(mx['W'],abs((p-2+th)*p*p/(8*M))); mx['rho']=max(mx['rho'],abs(q+z-1))
print({k:mp.nstr(x,6) for k,x in mx.items()},'min monotone',mp.nstr(mono,5))
# contour lemma pointwise, with arbitrary analytic g (not the solution)
mp.dps=15
g=lambda q,t: mp.exp(3*q)*(1+40*t)+q*q*mp.cos(5*(q-1)+30*t)
for M in (mpf(2),mpf(7),mpf(60)):
    q=mpf('1.011'); tau=mpf('0.0002')
    Af=lambda r:M/r**3-1; qsf=lambda r:(M/r**2-1)/Af(r); xf=lambda r:sqrt(Af(r))*(qsf(r)-q)
    lo=mp.findroot(lambda r:xf(r)+sqrt(tau),1.0); hi=mp.findroot(lambda r:xf(r)-sqrt(tau),1.0)
    def S(r,t):
        if t<=0: return mpf(0)
        A=Af(r); st=sqrt(t)
        return quad(lambda w:mp.re(g(qsf(r)+1j*st*mp.sin(w)/sqrt(A),t*mp.cos(w)**2))*st*mp.cos(w),[-pi/2,pi/2],maxdegree=4)/sqrt(A)
    c,m=(lo+hi)/2,(hi-lo)/2
    L=quad(lambda w:S(c+m*mp.sin(w),tau-xf(c+m*mp.sin(w))**2)*m*mp.cos(w),[-pi/2,pi/2],maxdegree=4)
    n=24
    P=quad(lambda s:mp.re(sum(beta(q,sqrt(s)*mp.expjpi(2*mpf(j)/n),-sqrt(s)*mp.expjpi(-2*mpf(j)/n),M)*g(q+sqrt(s)*mp.expjpi(2*mpf(j)/n),tau-s) for j in range(n))/n)*pi,[0,tau],maxdegree=3)
    print('M',M,'TSg',mp.nstr(L,13),'P g',mp.nstr(P,13),'rel',mp.nstr(L/P-1,3))
assert mx['e']<=0.2220 and mx['er']<=0.1100 and mx['rho']<=0.0292 and mx['W']<=0.0206 and mono>0
print('ALL EXTRA CHECKS PASS')
