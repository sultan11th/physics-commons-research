RD=10**12
def _scale(x): return F(2)**(60-(abs(x.numerator).bit_length()-x.denominator.bit_length()))
def up(x):                                                # round up, relative error below 2^-58
    if x==0: return F(0)
    q=_scale(x); y=x*q; return F(-((-y.numerator)//y.denominator))/q
def dn(x): return -up(-x)
def sqrt_up(x):                                           # rational upper bound of sqrt(x)
    n=x.numerator*RD*RD; d=x.denominator; r=F(isqrt(n//d)+1,RD); assert r*r>=x; return r
KAPPA=F(22732396,10**7)                                   # > 1+4/pi, because pi > 3.14159265
assert 1+4/F(314159265,10**8)<KAPPA
NMAX=60
def tails(b1,z2,r,MM):
    """r_m for MM<m<=NMAX, a geometric bound beyond, and ring remainders (all for the A-scaled operators)"""
    A=Aup(b1);B=up(Bup(b1));x=3*b1/4;y=up(expup(x)-1-x+A-1);g=up(KAPPA*b1/4)
    v=(up(x),y);rI=dict((m,up(a[0])) for m,a in r.items());rS=dict((m,up(a[1])) for m,a in r.items())
    n=(F(3),F(0));Bm=B;hist={}                            # n: 1-norm counts of base strings ending unprimed / primed
    for m in range(1,NMAX+1):
        hist[m]=v
        if m>MM: rI[m]=up(v[0]+v[1]+Bm*n[0]);rS[m]=F(0)
        v=(up(v[0]*g+v[1]*x),up((v[0]+v[1])*y));n=(up(n[0]+2*n[1]),up(2*z2*n[0]));Bm=up(Bm*B)
    # growth rates: mu for the transfer matrix ((g,y),(x,y)), nu for the base strings
    mu=next(F(k,1000) for k in range(1,1000) if (F(k,1000)-g)*(F(k,1000)-y)>=x*y and F(k,1000)>max(g,y))
    nu=B*next(F(k,1000) for k in range(1000,3000) if F(k,1000)*(F(k,1000)-1)>=4*z2)
    # right vector u=(1,w)^T with T u <= mu u gives (row vector).T^j.(1,1)^T <= mu^j * C
    w=x/(mu-y); assert g+y*w<=mu and x+y*w<=mu*w
    vN=hist[NMAX]; Cv=(vN[0]+vN[1]*w)/min(1,w)
    w2=2*z2/(nu/B); assert 1+2*w2<=nu/B
    ln=(F(3),F(0))
    # base strings: count_{m} <= 3*(nu/B)^(m-1)/1, unprimed component at most the weighted sum
    tail=lambda m:Cv*mu**(m-NMAX)+3*B*nu**(m-1)           # bound for r_m, m>=NMAX
    ring={}
    M=(F(1),F(0),F(0),F(1)); T=(g,y,x,y)
    def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
    P={q:(F(1),F(0),F(0),F(1)) for q in (2,-1)}
    for L in range(1,NMAX+1):
        M=tuple(up(t) for t in mul(M,T)); P={q:mul(P[q],(F(1),z2*q,F(q),F(0))) for q in P}
        ring[L]=up(M[0]+M[3]+9*KAPPA**(L-2)*(b1/4)**L+B**L*sum(k*(P[q][0]+P[q][3]) for q,k in ((2,1),(-1,2))))
    ringtail=lambda L:2*mu**L+9/KAPPA**2*g**L+6*nu**L
    return dict(rI=rI,rS=rS,mu=mu,nu=nu,tail=tail,ring=ring,ringtail=ringtail,Cv=Cv,B=B)
def geo(C,z,m0,lin=False):                                # sum_{m>=m0} C z^m  or  sum (m+1) C z^m
    assert z<1
    return C*z**m0/(1-z) if not lin else C*z**m0*((m0+1)/(1-z)+z/(1-z)**2)
def ledger(c,q2,q3,s,rho1,t):
    """lower bounds rho_n (E_n[.;0] >= rho_n E_{n-1}[.;0] x I) and the suprema of the shift sums"""
    rI,rS=t['rI'],t['rS'];rho=[None,rho1];sI={};sS={}
    for n in range(2,NMAX+1):
        a=b=F(0);p=F(1)
        for m in range(1,n):
            p=dn(p*rho[n-m])
            if m>1: a+=up(rI[m]/p);b+=up(rS[m]/p)
        strength=q2 if n==2 else q3 if n==3 else s
        rho.append(dn(1-3*c/strength-a-b)); sI[n],sS[n]=a,b
        if rho[-1]<=0: return None
    # n>NMAX: windows that stay in n0..; earlier rho_j are corrected by the factor corr
    n0=8; cut=NMAX-n0
    for delta in (F(1,10**5),F(1,10**4),F(1,1000),F(1,300),F(1,100)):
        rinf=min(rho[n0:])-delta; corr=F(1)
        for j in range(1,n0): corr*=max(F(1),rinf/rho[j])
        if t['mu']>=rinf or t['nu']>=rinf: continue
        SI=sum(rI[m]/rinf**m*(1 if m<=cut else corr) for m in range(2,NMAX+1))
        SS=sum(rS[m]/rinf**m*(1 if m<=cut else corr) for m in range(2,NMAX+1))
        SI+=corr*(geo(t['Cv']/t['mu']**NMAX,t['mu']/rinf,NMAX+1)+geo(3*t['B']/t['nu'],t['nu']/rinf,NMAX+1))
        if 1-3*c/s-SI-SS>=rinf: break
    else: return None
    return dict(rho=rho,rinf=rinf,sI=sI,sS=sS,supI=max(max(sI.values()),SI),supS=max(max(sS.values()),SS))
def start_ok(q,gr,eta):
    """|b+b'+b'xg+bxg'| <= 1+eta b.b' for b,b' of length q and g,g' of length gr (all angles)"""
    for e in (eta,F(1)):
        a2=e*e*q**4+4*q*q*gr*gr; a1=2*e*q*q-2*q*q; a0=1-2*q*q-4*q*q*gr*gr   # a2 C^2+a1 C+a0 >= 0 on [-1,1]
        C=max(F(-1),min(F(1),-a1/(2*a2)))
        if a2*C*C+a1*C+a0<0 or 1-q*q<0: return False
    return True
def rat_angle(p): d=1+p*p; return (1-p*p)/d,2*p/d         # cos, sin
def split(RI,RS):
    """for b along z the last letters x,y (two thirds of R_S by symmetry) take the tilted shift, the letter z takes the flat one"""
    return RI+RS/3,2*RS/3
def step_targets(c,eta_e,z2,src,dst,nu,RS):
    (q,gq),(s,g)=src,dst
    amp=[up(c/q*sqrt_up(1+(g+t*z2*s*q/gq)**2)) for t in (1,-1)]
    return [s*(1-nu*RS)]+amp+[-c/q/2]*2+[-c*eta_e*s/q/2]*2
def atom_cols(sign,pa,ps):
    ca,sa=rat_angle(pa);cp,sp=rat_angle(ps)
    z=F(0);o=lambda v:[v,z] if sign==0 else [z,v]
    return [ca]+o(sa*cp)+o(ca*sp)+o(sp)
def check_step(c,eta,z2,src,dst,nu,RI,RS,cert):
    """exact check of a decomposition certificate for the boundary step src -> dst; returns the slack"""
    RI,RS=split(RI,RS); om=sqrt_up(1+nu*nu*dst[0]**2); room=1-RI-om*RS; worst=None
    if s_bad(dst[0]*(1-nu*RS),room): return None
    for eta_e,atoms in zip((eta,F(1)),cert):
        tg=step_targets(c,eta_e,z2,src,dst,nu,RS);S=[F(0)]*7;mass=F(0)
        for sign,pa,ps,v in atoms:
            v=F(v); assert v>=0; col=atom_cols(sign,F(pa),F(ps)); mass+=v
            for i in range(7): S[i]+=v*col[i]
        if not all(S[i]==tg[i] for i in (0,3,4,5,6)) or not all(S[i]>=tg[i] for i in (1,2)): return None
        if mass>room: return None
        worst=room-mass if worst is None else min(worst,room-mass)
    return worst
def s_bad(w,room): return w<0 or w>room
def ring_check(c,z2,q,gr,L0,t):
    """returns the smallest slack of the ring inequality over all L>=4"""
    x=3*c/q;tt=c*c*z2/(q*gr);M0=sqrt_up(2*x*x+36*tt*tt);p=3*c*c/(q*q)
    if not (p<=x and sqrt_up(2*(x-p)**2+36*tt*tt)<=M0-p): return None
    rho=[None,F(1)]+L0['rho'][2:];rI,rS=t['rI'],t['rS'];worst=None
    for L in range(4,NMAX+1):
        a=F(0);pr=F(1)
        for m in range(1,L):
            pr=dn(pr*rho[L-m])
            if m>1: a+=up((m+1)*(rI[m]+rS[m])/pr)
        sl=1-M0-a-t['ring'][L]/pr; worst=sl if worst is None else min(worst,sl)
    r=min(L0['rinf'],min(rho[1:]))                        # L>NMAX
    a=sum((m+1)*(rI[m]+rS[m])/r**m for m in range(2,NMAX+1))+geo(t['Cv']/t['mu']**NMAX,t['mu']/r,NMAX+1,True)+geo(3*t['B']/t['nu'],t['nu']/r,NMAX+1,True)
    L=NMAX+1; assert max(t['mu'],t['nu'])<r
    return min(worst,1-M0-a-t['ringtail'](L)/r**(L-1))
def criterion(b1,kap,z2,r,MM,cert,log=print):
    P={k:F(v) for k,v in cert['params'].items()}
    ex=expup(b1); c=up((ex-1)/(ex+3)); eta=1-kap*b1; t=tails(b1,z2,r,MM)
    q,gr,s2,g2,s,g=(P[k] for k in ('q','gr','s2','g2','s','g')); out={}
    L1=ledger(c,q,s2,s,1-q,t); L0=ledger(c,s,s,s,F(1),t)
    if not L0 or not L1: log("  recursion for rho_n breaks down");return None
    if not (gr<=g2 and gr<=g and q<=s2 and q<=s): return None
    out['start']=start_ok(q,gr,eta)
    out['step n=2']=check_step(c,eta,z2,(q,gr),(s2,g2),F(0),F(0),F(0),cert['step2'])
    RI,RS=P['RI'],P['RS']                                 # declared bounds for the shift sums
    if L1['sI'][3]>P['RI3'] or L1['sS'][3]>P['RS3'] or max(L0['supI'],L1['supI'])>RI or max(L0['supS'],L1['supS'])>RS:
        log("  declared shift sums are too small");return None
    log(f"  shift sums, computed supremum / declared: R_I {float(max(L0['supI'],L1['supI'])):.6f} / {float(RI)}, R_S {float(max(L0['supS'],L1['supS'])):.6f} / {float(RS)}, at n=3 R_I {float(L1['sI'][3]):.6f} / {float(P['RI3'])}, R_S {float(L1['sS'][3]):.6f} / {float(P['RS3'])}")
    out['step n=3']=check_step(c,eta,z2,(s2,g2),(s,g),P['nu3'],P['RI3'],P['RS3'],cert['step3'])
    out['steady step']=check_step(c,eta,z2,(s,g),(s,g),P['nu'],RI,RS,cert['steady'])
    out['ring']=ring_check(c,z2,q,gr,L0,t)
    log(f"  c<={float(c):.6f} eta>={float(eta):.4f} mu={float(t['mu'])} rho_inf(open)={float(L0['rinf']):.4f} rho_inf(left field)={float(L1['rinf']):.4f} R_I={float(RI):.4f} R_S={float(RS):.4f}")
    for k,v in out.items(): log(f"  {k}: "+("FAIL" if v is None or v is False else "ok" if v is True else f"slack {float(v):.5f}"))
    return out if all(v is True or (v is not None and v is not False and v>=0) for v in out.values()) else None
