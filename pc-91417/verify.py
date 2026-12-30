#!/usr/bin/env python3
"""Checker for the limit of C(r)=cosh(a r)M(r). Run: python3 -I verify.py   (needs numpy and mpmath)
What is rigorous here and what is only a numerical test is printed with every claim."""
import json, os, random, sys, time
from fractions import Fraction as Fr
import numpy as np, mpmath
from mpmath import mp, mpf, iv
HERE=os.path.dirname(os.path.abspath(__file__)); T0=time.time(); OK=True
mp.dps=50; iv.dps=50
CERT=json.load(open(os.path.join(HERE,'certificates.json')))
def say(n,ok,text):
    global OK; OK&=bool(ok); print('CLAIM %d: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',text,time.time()-T0),flush=True)

# ---------------------------------------------------------------- interval value of phi (proof.md, section 7)
def I(x): return iv.mpf(str(x)) if isinstance(x,(str,int)) else iv.mpf(x)
def lo(x): return mpf(x.a)
def hi(x): return mpf(x.b)
def h_of_y(y):                       # h(arsinh y), y>0 : 2 artanh(tanh(w/2)/sqrt3)
    E=y+iv.sqrt(y*y+1); z=(E-1)/(E+1); q=iv.sqrt(I(3)); return iv.log((q+z)/(q-z))
def phi_iv(k8):                      # phi(k pi/8), k in {1,2,3}; step 1/50, cut 35, strip half width pi/16
    th=iv.pi*k8/8; c2=iv.cos(2*th); s2=iv.sin(2*th); q3=iv.sqrt(I(3)); S=I(0)
    for n in range(0,1751):
        E=iv.exp(I(n)/50); ch=(E+1/E)/2; c2t=2*ch*ch-1
        S+=(1 if n==0 else 2)*s2/(c2t-c2)*h_of_y(q3*ch)
    T=S/50/iv.pi; a=iv.log(2+q3)
    M=a*s2/(2*iv.sin(iv.pi/16)); err=2*M/(iv.exp(2*iv.pi*iv.pi/16*50)-1)+4*a/iv.pi*iv.exp(I(-70))
    e=hi(err); return h_of_y(q3*iv.cos(th))-T+iv.mpf([-e,e])
def claim1():
    want={2:('1.19291078274722350512582','1.19291078274722350512583'),
          1:('1.11296712147655','1.11296712147656'),3:('1.16705044949488','1.16705044949489')}
    ok=True
    for k,(l,u) in want.items():
        C=iv.exp(phi_iv(k)); g=lo(C)>=hi(I(l)) and hi(C)<=lo(I(u))   # against the inner ends of the enclosures of the printed decimals
        ok&=g
        print('   rho=%d/4: computed [%s, %s], printed [%s, %s] %s'%(k,mp.nstr(lo(C),26),mp.nstr(hi(C),26),l,u,g))
    C=iv.exp(phi_iv(2)); bad=lo(C)>=mpf('1.1929107828'); ok&=not bad
    # second formula, plain quadrature, test only
    e0=mp.asinh(1/mp.sqrt(3)); K=lambda e:mp.atanh(mp.sqrt(3)/2*mp.tanh(mp.acosh(mp.sqrt(3)*mp.sinh(e))))
    v=mp.exp(2/mp.pi*mp.quad(lambda t:2*t*mp.sech(2*(e0+t*t))*K(e0+t*t) if t else mpf(0),[0,.5,1,2,4,7]))
    rng=random.Random(1); inside=True                    # the enclosure of h(arsinh y) against 50 digit values, also at extremes
    for y in [mpf(10)**-12,mpf(10)**-3,mpf(10)**14,mpf(10)**18]+[mpf(rng.uniform(0,60)) for _ in range(300)]:
        J=h_of_y(iv.mpf(y)); x=2*mp.atanh(mp.tanh(mp.asinh(y)/2)/mp.sqrt(3)); e=mpf(10)**-45*(1+x); inside&=lo(J)-e<=x<=hi(J)+e and hi(J)-lo(J)<mpf(10)**-25
    ok&=inside; print('   304 test arguments of the interval function h agree with mpmath:',inside)
    ok&=abs(v-mpf('1.192910782747223505125822'))<mpf(10)**-20
    print('   second formula (quadrature, not an enclosure):',mp.nstr(v,24),' negative control (value above 1.1929107828 rejected):',not bad)
    say(1,ok,'interval enclosure of exp(phi(pi rho/2)) for rho=1/4,1/2,3/4 as printed. That this is the limit is proved in proof.md.')

# ---------------------------------------------------------------- floating point tests of the lower bound lemmas
a=np.arccosh(2.0); S3=np.sqrt(3.0); w1=2+S3
gx,gw=np.polynomial.legendre.leggauss(60)
def gl(f,l,u,n):
    e=np.linspace(l,u,n+1); c=(e[:-1]+e[1:])/2; d=(e[1:]-e[:-1])/2
    return np.sum(gw*d[:,None]*f(c[:,None]+d[:,None]*gx))
def h(s): return 2*np.arctanh(np.tanh(s/2)/S3)
def w_of(u):
    x=2*np.cos(u); return x+np.sqrt(x-1+0j)*np.sqrt(x+1+0j)
def H(psi):
    th,et=psi.real,psi.imag
    if th<1e-12: return h(np.arcsinh(S3*np.cosh(et)))
    g=lambda b:h(np.arcsinh(S3*np.cosh(et+np.arctanh(np.clip(np.tan(b)*np.tan(th),-1+1e-16,1-1e-16)))))/np.pi
    return gl(g,-(np.pi/2-th),np.pi/2-th,12)
def w_psi(p): c=S3*np.cos(p); return np.sqrt(1+c*c+0j)+c
def A_right(p): w=w_psi(p); return np.log(abs((1+w1*w)/(w1+w)))-H(p)
def A_left(p): w=w_psi(p); return np.log(abs((1-w1*w)/(w1-w)))+H(p)
def psi_of(u):
    c=np.sqrt((4*np.cos(u)**2-1)/3+0j); c=c if c.real>=0 else -c; p=np.arccos(c); return complex(abs(p.real),p.imag)
def Ae(u):
    left=u.real<=np.pi/2; p=psi_of(u if left else np.pi-np.conj(u)); e=1-2*p.real/np.pi
    return (A_left(p),e) if left else (A_right(p),-e)
def claim2():
    rng=random.Random(5); g1=g2=1e9
    for _ in range(400):
        th=rng.uniform(.02,1.55); et=rng.choice([rng.uniform(.02,1),rng.uniform(1,6)])
        g1=min(g1,A_right(th+1j*et)-A_right(th+0j)); g2=min(g2,A_left(th+1j*et)-A_right(np.pi/2-th+0j))
    f=[A_right(t+0j) for t in np.linspace(.01,1.56,120)]; d2=max(np.diff(f,2))
    ineq=g1>-1e-9 and g2>0 and d2<0
    print('   400 random points: min(A_right-phi)=%.2e, min(A_left-phi)=%.2e, max second difference of phi=%.2e'%(g1,g2,d2))
    X=np.array([.4,1.7,2.9,3.5]); P=np.array([.1,.3,.35,.25]); r=3.5
    F=lambda u:np.cos(np.multiply.outer(u,X))@P; dF=lambda u:-np.sin(np.multiply.outer(u,X))@(P*X); one=lambda g,z:complex(g(np.array([z]))[0])
    fu=lambda u:r*np.log(abs(one(w_of,u)))-np.log(abs(2*one(F,u)))
    Z=[]
    for x0 in np.linspace(.02,np.pi-.02,30):
        for v0 in np.linspace(-3,3,31):
            z=complex(x0,v0)
            for _ in range(30):
                z-=one(F,z)/one(dF,z)
                if abs(z.imag)>9: break
            if abs(z.imag)<9 and -1e-9<z.real<np.pi+1e-9 and abs(one(F,z))<1e-11 and all(abs(z-q)>1e-6 for q in Z): Z.append(z)
    dl=.25; out=[z for z in Z if abs(one(w_of,z))>np.exp(dl)]
    cA=cE=0; x8,w8=np.polynomial.legendre.leggauss(10)
    for p in range(12):
        for x,wt in zip(x8,w8):
            v=p+.5+x/2; q=lambda d:np.array(Ae(np.pi-d+1j*v))+np.array([0,1]); s=(2*q(5e-4)/5e-4-q(1e-3)/1e-3)
            d=np.log(abs(one(F,1j*v)))-np.log(abs(one(F,np.pi+1j*v))); cA+=s[0]*d*wt/2/np.pi; cE+=s[1]*d*wt/2/np.pi
    TA=TE=0; M=160; ep=1e-3
    for t in (np.arange(M)+.5)*2*np.pi/M:
        val=lambda R:(lambda u:(fu(u),)+Ae(u))(complex(np.arccos((R*np.exp(1j*t)+np.exp(-1j*t)/R)/4)))
        R=np.exp(dl); f0,A0,e0=val(R); u_,l_=val(R*np.exp(ep)),val(R*np.exp(-ep)); df,dA,de=[-(b-c)/(2*ep) for b,c in zip(u_,l_)]
        TA+=(A0*df-f0*dA)/M; TE+=(e0*df-f0*de)/M
    cost=sum(Ae(z)[0] for z in out)+cA+TA; ch=sum(Ae(z)[1] for z in out)+cE+TE; f0=fu(0j)
    print('   explicit measure, r=3.5: f(0)=%.5f, sum of costs=%.5f. Charge=%.5f, r mod 1=0.5'%(f0,cost,ch))
    res=abs(f0-cost); wrong=abs(f0-(cost-2*cA))          # negative control: wrong sign of the defect term
    print('   negative control (defect term with the wrong sign): residual %.3f instead of %.5f'%(wrong,res))
    say(2,ineq and res<2e-3 and abs((ch-r+.5)%1-.5)<2e-3 and wrong>.1,'floating point test of signs and structure only (identities to 2e-3 because of finite differences, not a precision check). liminf C >= exp(phi) is proved in proof.md.')

# ---------------------------------------------------------------- rigorous range of cosine sums
mp_pad=mpf(10)**-38
def cos_max(freq,coef,l,u,bound,h0,K=10,depth=0):
    """True only if sum coef*cos(freq*x) <= bound on [l,u]. Taylor to order K-1 with remainder, exact quadratic part."""
    A=sum(abs(c) for c in coef); W=max(abs(f) for f in freq); pad=mp_pad*(1+A)*(1+W)**K*K*len(coef)
    n=int(mp.ceil((u-l)/(2*h0))); st=[(l+(u-l)*(2*i+1)/(2*n),(u-l)/(2*n)*(1+mpf(10)**-30),0) for i in range(n)]
    while st:
        c,hh,dp=st.pop(); t=[mpf(0)]*K
        for f,cf in zip(freq,coef):
            cc,ss=mp.cos_sin(f*c); d=(cc,-ss,-cc,ss); pw=cf
            for k in range(K): t[k]+=pw*d[k%4]; pw=pw*f/(k+1)
        rest=sum(abs(t[k])*hh**k for k in range(3,K))+A*(W*hh)**K/mp.factorial(K)+pad
        q=lambda x:t[0]+t[1]*x+t[2]*x*x; m=max(q(-hh),q(hh))
        if t[2]<0 and abs(t[1])<=-2*t[2]*hh: m=max(m,t[0]-t[1]*t[1]/(4*t[2])*(1+mpf(10)**-30)+mpf(10)**-35*abs(t[0]))
        if m+rest>bound:
            if dp>=16: return False
            st+=[(c-hh/2,hh/2*(1+mpf(10)**-30),dp+1),(c+hh/2,hh/2*(1+mpf(10)**-30),dp+1)]
    return True
B_LO,B_HI=mp.pi/3-mpf(10)**-40,2*mp.pi/3+mpf(10)**-40

# ---------------------------------------------------------------- explicit screens for all large N
def mulcos(A,B):
    R={}
    for f,x in A.items():
        for g,y in B.items():
            for e in (f+g,abs(f-g)): R[e]=R.get(e,0)+x*y/2
    return R
def classes(p,q,d,st):
    m=int(2/st); n=int(d)+2; g=[[[Fr(0)]*(n+1),[Fr(0)]*(n+1)] for _ in range(m)]
    for part,(co,sh) in enumerate(((p,0),(q,1))):
        for i,c in enumerate(co):
            f=i*st
            for x in ((f,-f) if i else (f,)):
                e=(d-sh-x)/st; assert e.denominator==1 and e>=0
                g[int(e)%m][part][int(e)//m]+=c*(Fr(1,2) if i else 1)
    return g
def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for k,y in enumerate(b): r[i+k]+=x*y
    return r
def ppow(a,n):
    r=[Fr(1)]
    for _ in range(n): r=pmul(r,a)
    return r
def class_positive(g):
    """Exact. s=(2x-1)/(1-x^2) gives sqrt(1+s+s^2)=(1-x+x^2)/(1-x^2), and s in [0,1] is x in [1/2,sqrt3-1].
    The numerator polynomial in x is shown positive on [1/2,0.73205081] by Bernstein coefficients with bisection."""
    from math import comb
    l,u=Fr(1,2),Fr(73205081,10**8); worst=None
    for A,B in g:
        dg=len(A)-1; tot=[Fr(0)]*(2*dg+3)
        for n in range(dg+1):
            base=pmul(ppow([Fr(-1),Fr(2)],n),ppow([Fr(1),Fr(0),Fr(-1)],dg-n))
            for co,fac in ((A[n],[Fr(1),Fr(0),Fr(-1)]),(B[n],[Fr(1),Fr(-1),Fr(1)])):
                if co:
                    for i,x in enumerate(pmul(base,fac)): tot[i]+=co*x
        N=len(tot)-1; q=[Fr(0)]*(N+1)                      # shift to x=l+(u-l)y
        for i,x in enumerate(tot):
            for k in range(i+1): q[k]+=x*comb(i,k)*l**(i-k)*(u-l)**k
        b=[sum(Fr(comb(i,k),comb(N,k))*q[k] for k in range(i+1)) for i in range(N+1)]; st=[(b,0)]
        while st:
            b,dp=st.pop()
            if min(b[0],b[-1])<=0 or dp>30: return False,float(min(b[0],b[-1]))
            if min(b)>0: worst=float(min(b)) if worst is None else min(worst,float(min(b))); continue
            L_,R_=[b[0]],[b[-1]]; w=b
            while len(w)>1: w=[(x+y)/2 for x,y in zip(w,w[1:])]; L_.append(w[0]); R_.append(w[-1])
            st+=[(L_,dp+1),(R_[::-1],dp+1)]
    return True,worst
def lmul(A,B):
    R={}
    for i,x in A.items():
        for j,y in B.items(): R[i+j]=R.get(i+j,0)+x*y
    return R
def family(key,bound):
    """returns data, exact positivity of all class functions, certified sup|R| e^{aD}/R(0) <= bound, level S"""
    fam=CERT[key]; d,st=Fr(fam['d']),Fr(fam['step']); p=[Fr(x) for x in fam['p']]; q=[Fr(x) for x in fam['q']]
    pos,worst=class_positive(classes(p,q,d,st))
    P={i*st:c for i,c in enumerate(p)}; Q={i*st:c for i,c in enumerate(q)}; G=mulcos(P,P)
    for f,c in mulcos(mulcos(Q,Q),{Fr(0):Fr(1),Fr(2):Fr(2)}).items(): G[f]=G.get(f,0)-c      # P^2-Q^2(4cos^2u-1)
    fr=[mpf(f.numerator)/f.denominator for f in G]; co=[mpf(c.numerator)/c.denominator for c in G.values()]
    q3=iv.sqrt(I(3)); fi=lambda x:iv.mpf(x.numerator)/x.denominator
    S=lo(I(bound)*(fi(sum(p))+q3*fi(sum(q)))*iv.exp(-iv.log(2+q3)*fi(d)))
    sup=S>0 and cos_max(fr,co,B_LO,B_HI,S*S*(1-mpf(10)**-30),mpf('0.004'))
    print('   %s: d=%s step=%s, class functions positive on [0,1] (exact): %s (smallest Bernstein coefficient %.1e), bound %s certified: %s'%(key,d,st,pos,worst,bound,sup))
    return p,q,d,st,pos and sup,S
def claim4():
    p,q,d,st,good,_=family('family','1.21')
    g=classes(p,q,d,st); bad=list(p); bad[-1]-=2*(g[0][0][0]+g[0][1][0]+1)                 # makes one edge weight negative
    neg=not class_positive(classes(bad,q,d,st))[0]
    p,q,d,st,good2,S=family('family_small','1.2455')
    N=60; z={1:1,-1:1}; T=[{0:1},dict(z)]; U=[{0:1},{1:2,-1:2}]                             # Laurent form of T_k, U_k at 2cos u
    for k in range(2,N+1):
        for L_ in (T,U):
            n={i:2*c for i,c in lmul(z,L_[k-1]).items()}
            for i,c in L_[k-2].items(): n[i]=n.get(i,0)-c
            L_.append(n)
    y2={2:1,0:1,-2:1}; h8=int(1/st)
    cosd=lambda c:{s*i:(x/2 if i else x) for i,x in enumerate(c) for s in ((1,-1) if i else (1,))}
    blow=lambda A:{i*h8:c for i,c in A.items()}
    F=lmul(cosd(p),blow(T[N]))
    for i,c in lmul(cosd(q),blow(lmul(y2,U[N-1]))).items(): F[i]=F.get(i,0)+c
    F={i:c for i,c in F.items() if c}; mn=min(F.values()); tot=sum(F.values()); top=max(F)*st
    al=iv.log(2+iv.sqrt(I(3))); rr=I(int(2*(N+d)))/2
    Cb=hi((iv.exp(al*rr)+iv.exp(-al*rr))/2*iv.mpf(S)/(iv.mpf(tot.numerator)/tot.denominator)); fin=mn>0 and top==N+d and Cb<=mpf('1.2456')
    print('   small family at N=60: %d atoms, all weights positive (exact): %s, radius %s, C(62.5) <= %s'%(len(F),mn>0,top,mp.nstr(Cb,8)))
    print('   negative control (one edge weight made negative) rejected:',neg)
    say(4,good and good2 and fin and neg,'limsup C_n <= 1.21 from one explicit family of screens (its two hypotheses are checked rigorously, large N rests on Lemma 9 in proof.md, whose threshold is not explicit), and C(62.5) <= 1.2456 from one explicit measure.')
def claim3():
    rng=np.random.default_rng(3); s0=rng.uniform(0,1,200000); s0[:50000]**=4; t=rng.uniform(-np.pi,np.pi,200000)
    u=t/2-.5j*np.log(s0); lam=np.log(abs(w_of(u))); lam0=np.log(abs(w_of(-.5j*np.log(s0)+0*t)))
    gap=np.min((lam0-lam)-s0*(1-np.cos(t))/8); weak=np.min((lam0-lam)-3*(1-np.cos(t)))
    # coefficients of Lambda^N, exact, N=40: positive up to n=(N+3)/2
    N=40; c=[Fr(1)]+[Fr(0)]*30; b=[Fr(1),Fr(1,2)]
    r=[Fr(1)]                                     # sqrt(1+s+s^2)
    for k in range(1,31): r.append(((Fr(1) if k<=2 else 0)-sum(r[i]*r[k-i] for i in range(1,k)))/2)
    Lm=[r[0]+1,r[1]+1]+r[2:]
    for _ in range(N): c=[sum(c[i]*Lm[k-i] for i in range(k+1)) for k in range(31)]
    good=all(x>0 for x in c[:22])
    print('   200000 random points: min slack of the Lambda bound %.2e, negative control (a bound that is too strong) slack %.2f'%(gap,weak))
    say(3,gap>-1e-12 and weak<0 and good,'floating point test of Lemma 8 and exact test of coefficient signs at N=40. limsup C <= exp(phi) is proved in proof.md (Bishop-Mergelyan and Royden theorems cited).')

# ---------------------------------------------------------------- finite radius certificates
PRINTED={'3.5': ('1.23463433', '1.23463434'), '6.5': ('1.21594043', '1.21594044'), '9.5': ('1.20872992', '1.20872993'), '10.5': ('1.20723407', '1.20723408'), '13.5': ('1.20406800', '1.20406801'), '15.5': ('1.20263469', '1.20263470'),
 '6.25': ('1.13006460', '1.13006461'), '10.25': ('1.12352942', '1.12352943'), '6.75': ('1.17876758', '1.17876759'), '10.75': ('1.17447730', '1.17447731')}
def finite(c,l,u):
    r=mpf(c['r']); x=[mpf(v) for v in c['x']]; p=[mpf(v) for v in c['p']]; t=[mpf(v) for v in c['t']]; y=[mpf(v) for v in c['y']]
    tiny=mpf(10)**-30; ch=mp.cosh(mp.acosh(2)*r); sp=sum(p); sy=sum(abs(v) for v in y)
    if min(p)<0 or min(x)<0 or max(x)>r or min(t)<B_LO+2*mpf(10)**-40 or max(t)>B_HI-2*mpf(10)**-40: return False,False
    U=mpf(u)/ch*sp*(1-tiny); V=mpf(l)/ch*sy*(1+tiny); h0=mpf('0.02')/r
    prim=cos_max(x,p,B_LO,B_HI,U,h0) and cos_max(x,[-v for v in p],B_LO,B_HI,U,h0)
    dual=cos_max(t,[-v for v in y],mpf(0),r,-V,mpf('0.01')); return dual,prim
def one(k): return finite(CERT['finite'][k],*PRINTED[CERT['finite'][k]['r']])
def claim5():
    ok=True
    for k,c in enumerate(CERT['finite']):
        d,p=one(k); ok&=d and p; print('   r=%s: C(r) in [%s, %s]  dual %s primal %s'%((c['r'],)+PRINTED[c['r']]+(d,p)),flush=True)
    rng=random.Random(2); good=True                      # the range bound against dense sampling
    for _ in range(20):
        fr=[mpf(rng.uniform(0,12)) for _ in range(6)]; co=[mpf(rng.uniform(-1,1)) for _ in range(6)]
        x=np.linspace(0,2,40001); top=float(np.max(np.cos(np.outer(x,[float(f) for f in fr]))@np.array([float(c) for c in co])))
        good&=cos_max(fr,co,mpf(0),mpf(2),mpf(top)+mpf(10)**-6,mpf('0.02')) and not cos_max(fr,co,mpf(0),mpf(2),mpf(top)-mpf(10)**-6,mpf('0.02'))
    ok&=good; print('   20 random cosine sums: range bound accepts max+1e-6 and rejects max-1e-6:',good)
    b=json.loads(json.dumps(CERT['finite'][1])); b['x'][2]=str(float(b['x'][2])+1e-2); b['t'][2]=str(float(b['t'][2])+1e-2)
    n=finite(b,*PRINTED['6.5']); print('   negative control (one atom and one band point moved by 0.01):',n); ok&=n==(False,False)
    say(5,ok,'two-sided certificates for ten radii (Taylor bounds with remainder). C(9.5) contains the published 1.208729927870391.')
if __name__=='__main__':
    print('python',sys.version.split()[0],'numpy',np.__version__,'mpmath',mpmath.__version__)
    for f in (claim1,claim2,claim3,claim4,claim5): f()
    print('ALL PASS' if OK else 'SOME CLAIM FAILED'); sys.exit(0 if OK else 1)
