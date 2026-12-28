# Independent audit with other formulas (mpmath, scipy quadrature, the count chain, simulation). Diagnostics, not part of the proof.
import json, os, sys, numpy as np, mpmath as mp
from scipy.special import kve, gammaln, digamma, polygamma, ive
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); rng=np.random.default_rng(5); mp.mp.dps=40
load=lambda n: json.load(open(os.path.join(H,'cert',n)))
sys.path.insert(0,H); import verify as C
# 1. V from the count chain P_mn = 2 k^(m+n+1) K_|m+1-n|(2k)/(m! n!) with the tail put on the last state
def Vchain(t,N=1500):
    k=1/(4*t); n=np.arange(N); m=n[:,None]
    # log K for large order through mpmath-free uniform recursion: use log of integral by trapezoid
    u=np.linspace(-14,14,2801); h=u[1]-u[0]
    lx=np.log(k)+u; x=np.exp(lx)              # X = k e^u
    lg=(n+1)[:,None]*lx-x-gammaln(n+1)[:,None]                       # gamma density in u
    lp=n[:,None]*(2*np.log(k)-lx)-np.exp(2*np.log(k)-lx)-gammaln(n+1)[:,None]
    P=h*np.exp(lg)@np.exp(lp).T
    P[:,-1]+=1-P.sum(1); A=P.T-np.eye(N); A[-1]=1; b=np.zeros(N); b[-1]=1; pi=np.linalg.solve(A,b)
    g=((digamma(n+1)-np.log(k))**2+polygamma(1,n+1))/4
    # tail of g beyond the cutoff: pi_n ~ pi_0 k^2/n^2
    # summed up to M, then the rest as an integral of ((log q/k)^2/4 - g_last)/q^2 in closed form
    M=4000000; q=np.arange(N,float(M)); l=np.log((M-.5)/k)
    tail=pi[0]*k*k*(np.sum((((np.log(q)-np.log(k))**2/4)-g[-1])/q**2)+((l*l+2*l+2)/4-g[-1])/(M-.5))
    return pi@g+tail
cen=load('central.json')
for t in (.25,.3,.35,.4,.45):
    c=min(cen['cells'],key=lambda z:abs(z['tc']-t)); T=(t-c['tc'])/c['w']; vc=Vchain(t); vv=sum(a*T**m for m,a in enumerate(c['v'])); print('V chain %.3f: %.7f  certificate v: %.7f  difference %.1e (count cutoff 1500, leading tail term added, truncation error below 1e-6)'%(t,vc,vv,vc-vv)); assert abs(vc-vv)<1e-6
# 2. pointwise residuals at random points in 40 digits against the claimed cell bounds
def rho(x,t,b,c,T):
    s=mp.e**(2*mp.mpf(x)); t=mp.mpf(t); r=mp.mpf(x)**2
    for j,bj in enumerate(b):
        cj=sum(mp.mpf(c[p][j])*mp.mpf(T)**p for p in range(len(c))); bj=mp.mpf(bj)
        r-=cj*(bj/(bj+4*t)*mp.exp(-s/(bj+4*t))-mp.exp(-1/(s*bj)))
    return r
out=load('outer.json')['cells']; worst=9
for c in out:
    for _ in range(40):
        T=rng.uniform(-1,1); x=rng.normal()*2.5; t=(c['t1']+c['t2'])/2+T*(c['t2']-c['t1'])/2; worst=min(worst,rho(x,t,c['b'],c['c'],T))
print('outer residual, minimum over %d random points: %.6f (must be > 0.561)'%(40*len(out),worst))
kc=C.Kernel(11,8,6,32); wr=0
for c in cen['cells'][::3]:
    R=C.central(kc,np.array(cen['b']),c)
    for _ in range(12):
        T=rng.uniform(-.9,.9); x=rng.normal()*3; h=mp.mpf('1e-6'); e=lambda q: rho(x,mp.mpf(c['tc'])+mp.mpf(c['w'])*q,cen['b'],c['c'],q)-sum(mp.mpf(a)*q**m for m,a in enumerate(c['v']))
        a,b0,d=e(T-h),e(mp.mpf(T)),e(T+h); W=2*mp.cosh(x); w=c['w']
        q=[abs(b0)/W/R['eta'][0],abs(d-a)/(2*h*w)/W/R['eta'][1],abs(a-2*b0+d)/(h*w)**2/W/R['eta'][2]]; wr=max(wr,*q)
print('central |eps|,|eps_t|,|eps_tt| over claimed bounds, largest ratio %.3f (must be < 1)'%wr)
# 3. rounding model: table() against exact values
y=np.r_[10**rng.uniform(-20,2.3,300),0,199.99]; A,B=kc.table(y,11); m=0
F=C.fpolys(11,8)
for i in range(0,302,6):
    yy=mp.mpf(float(min(y[i],200)))
    for n in (0,3,7,11):
        for k in (0,4,8):
            cs=mp.taylor(lambda h:mp.exp(-yy*mp.e**(2*h)),0,k)[k] if n==0 else None
            ex=mp.exp(-yy)*sum(mp.mpf(float(a))*yy**j for j,a in enumerate(F[n,k])) if cs is None else cs
            if B[n,k,i]>1e-250: m=max(m,abs(ex-mp.mpf(float(A[n,k,i])))/mp.mpf(float(B[n,k,i])))
print('table error / majorant = %.1f U (allowed 2000 U in total)'%float(m*2**53))
s,h=.23,.31; print('generating function check',float(np.exp(-1.7*np.exp(2*h*.1)/(1+s*.1))/(1+s*.1)-np.exp(-1.7)*sum(np.polyval(F[n,k][::-1],1.7)*(s*.1)**n*(h*.1)**k for n in range(12) for k in range(9))))
# 4. constants of Lemma 9 against simulation of the transition and its t derivatives
for t in (.25,.35,.45):
    K=C.constants(t,t); Z=rng.standard_normal((2,400000)); xi=(Z**2).sum(0)/2; q1=q2=g=0
    for s in 10**np.linspace(-3,3,25):
        r=np.hypot(s+np.sqrt(2*t)*Z[0],np.sqrt(2*t)*Z[1]); W=r+1/r; q1=max(q1,(abs(xi-1)*W).mean()/t/(s+1/s)); q2=max(q2,(abs(xi**2-4*xi+2)*W).mean()/t**2/(s+1/s))
    r=np.ones(400000)
    for _ in range(30): Z=rng.standard_normal((2,400000)); r=np.hypot(1/r+np.sqrt(2*t)*Z[0],np.sqrt(2*t)*Z[1])
    print('t %.2f: sup ratios q1 %.3f <= %.3f, q2 %.3f <= %.3f, pi W %.3f <= %.3f, simulated V %.4f +- %.4f'%(t,q1,K['q1'],q2,K['q2'],(r+1/r).mean(),K['p'],(np.log(r)**2).mean(),(np.log(r)**2).std()/632))
    lap=mp.quad(lambda z:mp.exp(-z)*mp.erf(1/(8*t*mp.sqrt(z))),[0,.1,1,10,60]); print('   E erf %.10f, 1-exp(-1/(4t)) %.10f'%(lap,1-mp.exp(-1/(4*mp.mpf(t)))))
# 5. small t certificate: residual computed directly by two dimensional quadrature of the heat semigroup
sm=load('small.json'); den=sm['den']; from numpy.polynomial import legendre as L
def ser(d):
    a=np.zeros(max(map(int,d))+1)
    for n,v in d.items(): a[int(n)]=v/den
    return a
Gs,Hs=ser(sm['G']),ser(sm['H']); gx,gw=np.polynomial.hermite_e.hermegauss(60); gw=gw/gw.sum(); lo=9
zf=lambda r2:(r2-1)/(r2+1)
for t in (1/2000,1/4000,1/20000):
    for x in np.linspace(-6,6,241):
        r=np.exp(x); r2=(r+np.sqrt(2*t)*gx[:,None])**2+2*t*gx[None,:]**2; w=gw[:,None]*gw
        z=np.tanh(x); val=x*x-((w*(L.legval(zf(r2),Gs)-L.legval(z,Gs))).sum())/t-(w*L.legval(zf(r2),Hs)).sum()+L.legval(-z,Hs); lo=min(lo,val)
print('small t residual by quadrature, minimum %.5f (must be > 0.561)'%lo)
