# 50 to 80 digit tests of the error bounds for quadrature and rounding (Lemmas 8 to 10, surface term, lower norms) and of
# three analytic constants. Usage: python3 -I test_rounding.py ../verify.py PART, PART in eps, rec, gauss, rest
import importlib.util,sys,random
import numpy as np, mpmath as mp
sp=importlib.util.spec_from_file_location('V',sys.argv[1]); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
mp.mp.dps=50; m=mp.mpf; rnd=random.Random(11); bad=0; LD=np.longdouble; part=sys.argv[2]
def rpt(n,ok,x=''):
    global bad; bad+=not ok; print(('ok   ' if ok else 'BAD  ')+n,x,flush=True)
def big(x): a=float(x); return m(a)+m(float(x-LD(a)))          # exact value of an extended precision number
def plist(n,x):                                               # P_0..P_n at x by the recurrence with 50 digits
    p=[m(1),x]
    for l in range(1,n): p.append(((2*l+1)*x*p[l]-l*p[l-1])/(l+1))
    return p
def pend(n,x):
    a,b=m(1),x
    for l in range(1,n): a,b=b,((2*l+1)*x*b-l*a)/(l+1)
    return a,b
if part=='eps':   # |eps_l-eps^q_l| and the same for the x derivative. All H products in closed form or by tanh-sinh quadrature
    mp.mp.dps=80
    for N,pp,nq,ll in ((60,18.,40,(3,61)),(100,11.,40,(12,)),(60,3.5,8,(3,61))):      # panels as short as at N=6000, once with 8 nodes only so that the Gauss error dominates
        mq,wq,h0,pan=V.epsq(N,pp,nq); v,v1,d,d1=V.epserr(N,mq,wq,h0,pan); M=len(mq); mu=[big(z) for z in mq]; wt=[big(z) for z in wq]
        S=np.array(mu,object); T=1/(S[:,None]+S[None,:])
        for l in ll:
            c=mp.taylor(lambda x:mp.legendre(l,x),0,l); c=[m(round(float(z*2**l*2)))/2**(l+1) if l<20 else z for z in c]
            Pv=[plist(l,z)[l] for z in mu]; a=np.array([w*p for w,p in zip(wt,Pv)],object)
            def inner(u,der):     # int_0^1 P_l(v) K(u,v) dv, K=1/(u+v) for the derivative and uv/(u+v) for the value
                p=(-1)**l*plist(l,u)[l]; b=m(0); s=m(0); q=[]     # synthetic division of P_l(v)-P_l(-u) by v+u
                for j in range(l,0,-1): b=c[j]-u*b; q.append((j,b))
                s=p*mp.log((1+u)/u)+sum(b/j for j,b in q)
                if der: return s
                # uv/(u+v)=u-u^2/(u+v) and int P_l=0 or its value for l odd
                return u*mp.fsum(c[j]/(j+1) for j in range(l+1))-u*u*s
            for der,bd in ((0,v+(l+1)*v1),(1,d+(l+1)*d1)):
                mp.mp.dps=80+l; ex=mp.quad(lambda u:plist(l,u)[l]*inner(u,der),[0,m(2)**-20,m(1)/4,m(1)/2,m(3)/4,1]); cr=mp.fsum(a[i]*inner(mu[i],der) for i in range(M))
                K=T if der else T*S[:,None]*S[None,:]; qq=mp.fsum(a*(K@a)); e2=ex-2*cr+qq; e=mp.sqrt(abs(e2))/2; mp.mp.dps=80
                rpt('eps quadrature N=%d nq=%d l=%d %s'%(N,nq,l,'derivative' if der else 'value'),np.isfinite(bd) and e<=m(bd),'error/sqrt(2l+1) %s, bound %.3e'%(mp.nstr(e,4),bd))
if part=='rec':
    w=0; wl=0; n=12000
    for t in [V.TC,0.,1-1e-9,1-1e-6,-1+1e-7,.9995,-.97,.01]+[rnd.uniform(-1,1) for _ in range(4)]:
        T=np.array([t]); A=V.leg(n,T)[:,0]; B=V.legl(n,T)[:,0]; s=float((1-m(t))*(1+m(t))); b=V.rec(np.arange(n+1.),s); P=plist(n,m(t))
        for l in list(range(2,40))+list(range(40,n+1,37)): w=max(w,abs(float(m(A[l])-P[l]))/b[l]); wl=max(wl,abs(float(m(B[l])-P[l]))/(b[l]*V.UL/V.UU+V.UU))
    rpt('Lemma 8, double precision recurrence',w<=1,'max error/bound %.3f'%w); rpt('Lemma 8, extended precision recurrence',wl<=1,'max error/bound %.3f'%wl)
    n=6001; w=0                                               # R_l=(1-P_l)/(1-s), as computed in section 3 and for W(s)
    for y in [1e-9,1e-6,1e-3]+[10**rnd.uniform(-9,-3) for _ in range(4)]:
        a=np.zeros(n+1); a[1]=1; b=[m(0),m(1)]; ym=m(y)
        for l in range(1,n): a[l+1]=((2*l+1)*((1-y)*a[l]+1)-l*a[l-1])/(l+1); b.append(((2*l+1)*((1-ym)*b[l]+1)-l*b[l-1])/(l+1))
        w=max(w,max(abs(float(m(a[l])-b[l]))/(.55*V.UU*l*(l+1)*(l+2)**2) for l in range(2,n+1)))
    rpt('Lemma for R_l, recurrence against 50 digits',w<=1,'max error/bound %.3f'%w)
if part=='gauss':
    for n in (24,40,206,1500,6006):
        x,w,eta=V.gaussx(n); k=n if n<50 else 14; we=0; mx=0
        for i in ([*range(n)] if n<50 else [0,1,2,n//2,n-2,n-1]+[rnd.randrange(n) for _ in range(8)]):
            z=big(x[i]); y=z
            for _ in range(3): a,b=pend(n,y); dp=n*(a-y*b)/(1-y*y); y-=b/dp
            a,b=pend(n,y); dp=n*(a-y*b)/(1-y*y); W=2/((1-y*y)*dp*dp); mx=max(mx,abs(float(z-y))); we=max(we,abs(float(big(w[i])/W-1))/float(eta[i]))
        rpt('Gauss rule n=%d'%n,mx<=1e-16 and we<=1,'node error %.1e, max weight error/bound %.3f, sum of weights-2 %.1e'%(mx,we,float(w.sum()-2)))
if part=='rest':
    # surface term against exact polynomial integration
    w=0
    for k in range(40):
        n=rnd.choice([4,13,30]); c=np.array([rnd.gauss(0,1)/(1+l)**2 for l in range(n)]); bE=np.array([10.**rnd.uniform(-14,-6)]*n); ct=[m(c[l])+m(bE[l])*rnd.uniform(-1,1) for l in range(n)]
        f=lambda x:(lambda P:x*(x-mp.fsum(ct[l]*mp.sqrt(2*l+1)*P[l] for l in range(n)))**2)(plist(n,x)); mp.mp.dps=30; ex=mp.quad(f,[0,.25,.5,.75,1]); mp.mp.dps=50; S,dS=V.surf(c,bE,n); w=max(w,float(abs(m(S)-ex)/m(dS)))
    rpt('surface term error bound',w<=1,'max error/bound %.3f'%w)
    w=0
    for k in range(60):
        n=rnd.randint(2,9); ex=np.array([10.**rnd.uniform(-.5,4) for _ in range(n)]); G=V.Hn(ex); A=np.array([[rnd.gauss(0,1) for x in ex]]); cu=rnd.choice([0.,8.,1e4])
        if k%2: A[0]-=A[0].mean()
        B=[m(A[0,i])*(1+m(cu*V.UU)*rnd.uniform(-1,1)) for i in range(n)]; t=mp.sqrt(sum(B[i]*B[j]/(m(ex[i])+m(ex[j])) for i in range(n) for j in range(n))); T=abs(A); lo,hi=G.lo(A,T,cu)[0],G.nm(A,T,cu)[0]; w=max(w,float(m(lo)-t),float(t-m(hi)))
    rpt('two sided H norms with coefficient errors',w<=0,'max violation %.1e'%w)
    # (1/pi) int_0^{pi/2} (c sin f)^(-1/2) (1-c^2 sin^2 f)^(-1/4) df : with f=u^2 the integrand is a product of increasing functions
    t=V.TC; c2=1-t*t; u=np.linspace(0,np.sqrt(np.pi/2),200001); g=np.empty_like(u); g[0]=2; g[1:]=2*u[1:]/np.sqrt(np.sin(u[1:]**2)); g*=(1-c2*np.sin(u*u)**2)**-.25; h=u[1]
    U,Lw=[z*h/np.pi*c2**-.25 for z in (g[1:].sum(),g[:-1].sum())]; rpt('half range integral of kappa_0 W',np.all(np.diff(g)>-1e-12) and U*(1+1e-9)<1.05,'in [%.5f, %.5f]'%(Lw,U))
    # gradient of one mode: sup_mu of (1-mu^2)(P_l^2+(1-mu^2)P_l'^2/lambda) against the envelope 2/(pi(l+1/2))
    w=0
    P0=V.leg(5001,0.)[:,0]; l=np.arange(1,5001.); f0=np.where(l%2==0,P0[1:-1]**2,l/(l+1)*P0[:-2]**2); w=np.max(np.sqrt(f0*np.pi/2*(l+.5))); rpt('size at mu=0 against the envelope <=1.09',w<=1.09,'%.4f'%w)
    w=0
    for l in list(range(1,60))+[200,1001]:
        z=np.linspace(-.42,.42,2001); P=V.leg(max(l,2),z); D=l*(P[l-1]-z*P[l])/(1-z*z); w=max(w,np.max((1-z*z)*D*D/(l*(l+1))))
    rpt('sup of (1-mu^2)P_l^2/lambda on |mu|<=.42 is at most (1/(1-mu^2))',w<=1/(1-.42**2),'%.4f'%w)
    x,_=np.polynomial.legendre.leggauss(400); w=0
    for l in range(1,400):
        P=V.leg(max(l,2),x); D=l*(P[l-1]-x*P[l])/(1-x*x); w=max(w,np.max((P[l]**2+(1-x*x)*D*D/(l*(l+1)))*(1-x*x)))
    rpt('(1-mu^2)(P_l^2+(1-mu^2)P_l^2/lambda)<=1',w<=1+1e-12,'%.4f'%w)
    # rows beyond K near mu=-1: 1-P_l(-|t|)>=.35 for odd l>=800 where the envelope exceeds .65
    w=9.
    for l in (801,1201,3601):
        th=np.linspace(0,8/np.pi/(l+.5)*1.2,400); th=th[th>0]; P=V.leg(l,np.cos(th))[l]; b=np.sqrt(2/np.pi/(l+.5)/np.sin(th)); w=min(w,np.min((1+P)[b>=.65]))
    rpt('1-P_l at negative t, odd l beyond K, small angles',w>=.35,'min %.3f'%w)
if part=='rest':   # Lemma 11: norm of the errors of the stored exponentials, exponents as in the checker (1 to 2^55)
    w=0; Ym=0
    for j in range(4):
        ex=np.sort(np.r_[.9,2.**55,np.exp(np.array([rnd.uniform(0,38) for _ in range(12)]))]); H=V.Hn(ex); c=np.array([10**rnd.uniform(-3,3) for _ in ex])*(ex**rnd.uniform(0,.5)); l0,hy=H.y0; num=den=m(0); Ym=max(Ym,H.Y)
        for i in range(H.E.shape[1]):
            y=m(l0)+m(hy)*i; T=[mp.exp(-m(k)*mp.exp(y)+y/2)*mp.sqrt(m(hy)) for k in ex]; num+=sum(m(z)*abs(m(e)-t) for z,e,t in zip(c,H.E[:,i],T))**2; den+=sum(m(z)*t for z,t in zip(c,T))**2
        w=max(w,float(mp.sqrt(num/den))/((1.21*H.Y+40)*V.UU))
    rpt('Lemma 11, stored exponentials',w<=1,'max error/bound %.3f, Y %.0f'%(w,Ym))
if part=='rest':   # section 4.4 (g): |K eps_x|_H<=1.4 and |K eps|_H<=1 for complex mu' within 1/4 of [-.13,.13], |grad K eps|_H<=4 for real |mu|<=.1
    gx,gw=np.polynomial.legendre.leggauss(160); th=(gx+1)*np.pi/4; tw=gw*np.pi/4; t0=V.TC
    def kv(z):   # nodes nu and weights of K at z on the segment from 0 to nu_+, nu=nu_+ sin^2(theta)
        z=complex(z); r=np.sqrt((1-t0*t0)*(1-z*z)); a,b=t0*z+r,t0*z-r; nu=a*np.sin(th)**2; return nu,2/np.pi*np.sqrt(a)*np.sin(th)/np.sqrt(nu-b)*tw
    def nrm(nu,c,k): S=nu[:,None]+nu.conj()[None,:]; G=1/S if k else nu[:,None]*nu.conj()[None,:]/S; return float(np.sqrt(abs(np.sum(c[:,None]*c.conj()[None,:]*G))))
    P=[m0+.25*r*np.exp(1j*f) for m0 in np.linspace(-.13,.13,14) for r in (0,.5,1) for f in np.linspace(0,2*np.pi,33)]
    a=max(nrm(*kv(z),1) for z in P); b=max(nrm(*kv(z),0) for z in P); e=1e-4; g=0
    for x in np.linspace(-.1,.1,21):
        (n1,c1),(n2,c2)=kv(x+e),kv(x-e); g=max(g,nrm(np.r_[n1,n2],np.r_[c1,-c2]/(2*e),0)*np.sqrt(1-x*x))
    rpt('4.4 (g), contour bounds',a<=1.4 and b<=1 and g<=4,'|K eps_x| %.3f (1.4), |K eps| %.3f (1), |grad K eps| %.3f (4)'%(a,b,g))
print('failures',bad); sys.exit(bad>0)
