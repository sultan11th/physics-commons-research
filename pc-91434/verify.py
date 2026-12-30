"""Checker for the silent convex tank. Self-contained: python3 -I verify.py  (numpy, mpmath). See proof.md for every formula.
Claims 1-5 use exact fractions and outward rounded interval arithmetic. Claim 6 is a numerical cross-check with the original logarithm."""
import sys, os, json, bisect, time
import numpy as np
from fractions import Fraction as Fr
from math import isqrt
np.seterr(all='ignore')
INF=np.inf
dn=lambda a:np.nextafter(a,-INF); up=lambda a:np.nextafter(a,INF)

class I:
    """Real interval array, every operation rounded outward by one ulp."""
    __slots__=('lo','hi'); __array_ufunc__=None
    def __init__(s,lo,hi=None): s.lo=np.asarray(lo,float); s.hi=s.lo.copy() if hi is None else np.asarray(hi,float)
    def __add__(a,b): b=iv(b); return I(dn(a.lo+b.lo),up(a.hi+b.hi))
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): b=iv(b); return I(dn(a.lo-b.hi),up(a.hi-b.lo))
    def __rsub__(a,b): return iv(b)-a
    def __mul__(a,b):
        b=iv(b); p,q,r,s=a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi
        return I(dn(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def inv(a):
        if not np.all((a.lo>0)|(a.hi<0)): raise ZeroDivisionError('interval contains 0')
        return I(dn(1/a.hi),up(1/a.lo))
    def __truediv__(a,b): return a*iv(b).inv()
    def __rtruediv__(a,b): return iv(b)*a.inv()
    def sq(a):
        l,h=a.lo*a.lo,a.hi*a.hi; m=np.where((a.lo<=0)&(a.hi>=0),0.,np.minimum(l,h)); return I(np.maximum(dn(m),0.),up(np.maximum(l,h)))
    def sqrt(a):
        if not np.all(a.lo>=0): raise ValueError('sqrt of negative')
        return I(np.maximum(dn(np.sqrt(a.lo)),0.),up(np.sqrt(a.hi)))
    def mag(a): return np.maximum(np.abs(a.lo),np.abs(a.hi))
    def mig(a): return np.where((a.lo<=0)&(a.hi>=0),0.,np.minimum(np.abs(a.lo),np.abs(a.hi)))
    def __getitem__(a,k): return I(a.lo[k],a.hi[k])
    def mid(a): return (a.lo+a.hi)/2
def iv(x): return x if isinstance(x,I) else I(x)
def hull(a,b): return I(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))
def where(c,a,b): return I(np.where(c,a.lo,b.lo),np.where(c,a.hi,b.hi))
def cat(L): return I(np.concatenate([np.atleast_1d(a.lo) for a in L]),np.concatenate([np.atleast_1d(a.hi) for a in L]))
def isum(a,axis=-1):
    """Rigorous sum along the last axis by pairwise interval addition."""
    lo,hi=a.lo,a.hi
    while lo.shape[-1]>1:
        n=lo.shape[-1]
        if n%2: lo=np.concatenate([lo,np.zeros(lo.shape[:-1]+(1,))],-1); hi=np.concatenate([hi,np.zeros(hi.shape[:-1]+(1,))],-1)
        lo=dn(lo[...,0::2]+lo[...,1::2]); hi=up(hi[...,0::2]+hi[...,1::2])
    return I(lo[...,0],hi[...,0])
def icum(a):
    lo=[];hi=[];l=h=0.
    for x,y in zip(a.lo,a.hi): l=float(dn(l+x)); h=float(up(h+y)); lo.append(l); hi.append(h)
    return I(np.array(lo),np.array(hi))

# exact rational intervals (pairs of fractions) for the few constants
def f2i(lo,hi=None):
    hi=lo if hi is None else hi; a,b=float(lo),float(hi)       # float(Fraction) is correctly rounded
    return I(a if Fr(a)<=lo else dn(a), b if Fr(b)>=hi else up(b))
def rsqrt(q,dig=80):
    s=10**dig; r=isqrt((q.numerator*s*s)//q.denominator); return Fr(r,s),Fr(r+1,s)
class Q:
    """Interval with Fraction endpoints."""
    def __init__(s,lo,hi=None): s.lo=Fr(lo); s.hi=s.lo if hi is None else Fr(hi)
    def __add__(a,b): b=q_(b); return Q(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a): return Q(-a.hi,-a.lo)
    def __sub__(a,b): return a+(-q_(b))
    def __rsub__(a,b): return q_(b)-a
    def __mul__(a,b): b=q_(b); p=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]; return Q(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=q_(b)
        if b.lo<=0<=b.hi: raise ZeroDivisionError
        return a*Q(1/b.hi,1/b.lo)
    def __rtruediv__(a,b): return q_(b)/a
    def fl(a): return f2i(a.lo,a.hi)
def q_(x): return x if isinstance(x,Q) else Q(x)
SQ2=Q(*rsqrt(Fr(2)))
def cdiv(a,b,c,d):   # (a+ib)/(c+id)
    n=c*c+d*d; return (a*c+b*d)/n,(b*c-a*d)/n

def tank(al,be,ga):
    """Half-plane poles (p+ib) and weights of the three Poisson kernels in the three charts theta=0, pi/2, 3pi/4.
    Chart variable x=tan((phi-theta)/2). Kernel j contributes 2 w b dx/((x-p)^2+b^2) to r dphi."""
    al,be,ga=q_(al),q_(be),Fr(ga); t1=(-al,be)
    # mirror image phi -> -pi/2-phi: tau -> -(1+conj tau)/(1-conj tau)
    x,y=cdiv(1+t1[0],-t1[1],1-t1[0],t1[1]); t2=(-x,-y)
    # disc point zeta1=(1+i tau)/(1-i tau); zeta1+zeta2=e^{-i pi/4} sqrt2 (Re-Im)(zeta1)
    zx,zy=cdiv(1-t1[1],t1[0],1+t1[1],-t1[0]); w3=SQ2*(zx-zy)*Q(1+ga)/Q(1-ga)
    T3=1+SQ2; X,Y=cdiv(Q(0)+T3,Q(ga),Q(1),-ga*T3); t3=(X,Y)      # inverse chart map (x+T)/(1-xT)
    out=[]
    for T in (Q(0),Q(1),T3):
        L=[]
        for (p,b),w in ((t1,Q(1)),(t2,Q(1)),(t3,w3)):
            if T is T3 and w is w3: P,B=Q(0),Q(ga)
            else: P,B=cdiv(p-T,b,1+p*T,b*T)
            L.append((P,B,w))
        out.append(L)
    return out

def edges(al,be,ga,k):
    """Cell edges in the three charts (floats) and special centred cells. k = relative step."""
    def march(x,sgn,end,step):
        E=[x]
        while True:
            h=step(E[-1]); y=E[-1]+sgn*h
            if sgn*(end-y)<=0.3*h: break
            E.append(y)
        return E
    al,be=[float(q_(v).lo+q_(v).hi)/2 for v in (al,be)]; ga=float(ga)
    st=lambda x:k*min(np.hypot(x+al,be),abs(x)*1.0,.8)
    h0=k*.6*np.hypot(al,be)
    L=march(-h0,-1,-np.sqrt(2)+1,st)[::-1]; Rr=march(h0,1,.4,st)
    c0=(L,Rr); st1=lambda x:k*min(.45,abs(x)*1.) ; h1=k*.3
    c1=(march(-h1,-1,-3/7,st1)[::-1],march(h1,1,.2,st1))
    st2=lambda x:k*min(np.hypot(x,ga),.45)
    e2=float((.2-(np.sqrt(2)-1))/(1+.2*(np.sqrt(2)-1))); c2=[-v for v in march(0.,1,-e2,st2)][::-1]
    return c0,c1,c2
def cells(al,be,ga,k):
    """Edge intervals per chart. Chart boundaries match exactly: phi=-pi/4, x=2/5 (chart 0) = -3/7 (chart 1), x=1/5 (chart 1), phi=3pi/4."""
    (L,Rr),(L1,R1),L2=edges(al,be,ga,k); T=SQ2-1
    a0=(1-SQ2).fl(); b0=f2i(Fr(2,5)); a1=f2i(Fr(-3,7)); b1=f2i(Fr(1,5)); a2=((Fr(1,5)-T)/(1+Fr(1,5)*T)).fl()
    E0=cat([a0,I(np.array(L+Rr)),b0]); E1=cat([a1,I(np.array(L1+R1)),b1]); E2=cat([a2,I(np.array(L2))])
    return [E0,E1,E2]

def jet_mul(a,b,n): return [sum((a[i]*b[k-i] for i in range(1,k+1)),a[0]*b[k]) for k in range(n)]
def jet_sqrt(a,n):
    s=[a[0].sqrt()]; d=s[0]*2.
    for k in range(1,n):
        t=a[k]
        for i in range(1,k): t=t-s[i]*s[k-i]
        s.append(t/d)
    return s
def jet_div(a,b,n):
    q=[]
    for k in range(n):
        t=a[k]
        for i in range(1,k+1): t=t-b[i]*q[k-i]
        q.append(t/b[0])
    return q
# majorant versions: nonnegative floats, only + * / sqrt, so relative error is a few hundred ulps, covered by the factor SAFE
SAFE=1+1e-9
trap_underflow=lambda:np.errstate(under='raise')      # the relative error argument needs that no majorant underflows: an inexact subnormal result stops the program
@trap_underflow()
def maj_sqrt(a,low,n):
    s=[np.sqrt(a[0])]; d=2*np.sqrt(low)
    for k in range(1,n):
        t=a[k]*1.
        for i in range(1,k): t=t+s[i]*s[k-i]
        s.append(t/d)
    return s
@trap_underflow()
def maj_div(a,b,low,n):
    q=[]
    for k in range(n):
        t=a[k]*1.
        for i in range(1,k+1): t=t+b[i]*q[k-i]
        q.append(t/low)
    return q

def geometry(al,be,ga,k,m):
    """Taylor data of the boundary on all cells: centre jets (intervals), cell majorants."""
    par=tank(al,be,ga); E=cells(al,be,ga,k); G=[]
    trig=[(Q(1),Q(0)),(Q(0),Q(1)),(-1/SQ2,1/SQ2)]
    for ch in range(3):
        e=E[ch]; a,b=e[:-1],e[1:]; cx=(a.mid()+b.mid())/2; n=len(cx)
        spec=(a.hi<0)&(b.lo>0) if ch<2 else np.zeros(n,bool); cx=np.where(spec,0.,cx); X=I(cx)
        hl=X-a; hr=b-X; assert np.all(hl.lo>0) and np.all(hr.lo>0)
        h=np.maximum(hl.hi,hr.hi); cell=I(a.lo,b.hi)
        S=2.**np.ceil(np.log2(h)); assert np.all(h<=S); hl,hr,h=hl/S,hr/S,h/S   # exact scaling, x=c+S t, |t|<=h<=1
        # centre jets of kernel sum
        ker=[iv(np.zeros(n)) for _ in range(m+1)]; mk=[np.zeros(n) for _ in range(m+2)]; klo=np.zeros(n)
        for P,B,w in par[ch]:
            p,bb,ww=P.fl(),B.fl(),w.fl(); c2=ww*2.*bb; q1=X-p; q0=q1.sq()+bb.sq(); q1=q1*2.
            q1=q1*S; S2=S*S; Qj=[1/q0]; Qj.append(-(q1*Qj[0])/q0)
            for i in range(2,m+1): Qj.append(-(q1*Qj[i-1]+Qj[i-2]*S2)/q0)
            for i in range(m+1): ker[i]=ker[i]+c2*Qj[i]
            dd=(cell-p); D2=I(dd.mig(),dd.mag()).sq()+bb.sq(); d=dn(np.sqrt(D2.lo))
            with trap_underflow():
                pw=np.ones(n); cc=np.maximum(c2.hi,1e-60)    # (S/d)^i by repeated products, cc>=c2 also for a kernel of weight zero (circle)
                for i in range(m+2): mk[i]=mk[i]+cc*np.minimum((i+1)/d,1/bb.lo)/d*pw; pw=pw*(S/d)
            klo=dn(klo+(c2/D2).lo)
        # e^{i psi}=(1-x^2)/(1+x^2)+ 2ix/(1+x^2);  jets of 1/(1+x^2)
        q0=X.sq()+1.; XS=X*S; z=[1/q0]; z.append(-(XS*2.*z[0])/q0)
        for i in range(2,m+1): z.append(-(XS*2.*z[i-1]+z[i-2]*S2)/q0)
        co=[z[0]*2.-1.]+[v*2. for v in z[1:]]; si=[X*2.*z[0]]+[(X*z[i]+z[i-1]*S)*2. for i in range(1,m+1)]
        ct,stt=trig[ch][0].fl(),trig[ch][1].fl()
        sn=[ct*si[i]+stt*co[i] for i in range(m+1)]; cs=[ct*co[i]-stt*si[i] for i in range(m+1)]
        fS=[v*S for v in jet_mul(ker,sn,m+1)]; fC=[-v*S for v in jet_mul(ker,cs,m+1)]      # I_x=fS, M_x=fC
        # cell enclosures of sin, cos
        zc=1/(cell.sq()+1.); xz=cell*2.*zc; coc=zc*2.-1.
        snc=(xz if ch==0 else coc if ch==1 else ct*xz+stt*coc); csc=(coc if ch==0 else -xz if ch==1 else ct*coc-stt*xz)
        kerc=I(klo,mk[0]*SAFE); tw=[2.*S]
        for i in range(m): tw.append(tw[-1]*S)      # exact, S is a power of two
        ms=[snc.mag()]+tw; mc=[csc.mag()]+tw
        with trap_underflow(): mS=[S*sum(mk[i]*ms[j-i] for i in range(j+1)) for j in range(m+2)]; mC=[S*sum(mk[i]*mc[j-i] for i in range(j+1)) for j in range(m+2)]
        lowS=kerc*snc*S; lowC=-(kerc*csc)*S          # cell enclosures of I_x and M_x
        ratio=kerc*zc*2.*S2                        # (I_x)/x in chart 0, (M_x)/x in chart 1
        # cell integrals: left part [a,c], right part [c,b]
        def integ(f,mf,hh,s):
            t=iv(np.zeros(n)); pw=hh
            for i in range(m+1):
                t=t+f[i]*pw*(1. if s>0 or i%2==0 else -1.)/(i+1.); pw=pw*hh
            with trap_underflow(): r=up(mf[m+1]*SAFE*pw.hi/(m+2)*SAFE)
            return t+I(-r,r)
        G.append(dict(ch=ch,cx=cx,h=h,hl=hl,hr=hr,cell=I(cell.lo/S,cell.hi/S),spec=spec,fS=fS,fC=fC,mS=mS,mC=mC,Sx=lowS,Cx=lowC,ratio=ratio,
            SL=integ(fS,mS,hl,-1.),SR=integ(fS,mS,hr,1.),CL=integ(fC,mC,hl,-1.),CR=integ(fC,mC,hr,1.)))
    # glue the charts
    n=[len(g['cx']) for g in G]; N=sum(n)
    J=lambda key:cat([g[key] for g in G]); F=lambda key:np.concatenate([g[key] for g in G])
    JL=lambda key,c:[cat([g[key][i] for g in G]) for i in range(c)]; FL=lambda key,c:[np.concatenate([g[key][i] for g in G]) for i in range(c)]
    o=dict(N=N,h=F('h'),hl=J('hl'),hr=J('hr'),ch=np.concatenate([np.full(k_,i) for i,k_ in enumerate(n)]),cx=F('cx'),spec=F('spec'),
        fS=JL('fS',m+1),fC=JL('fC',m+1),mS=FL('mS',m+2),mC=FL('mC',m+2),Sx=J('Sx'),Cx=J('Cx'),ratio=J('ratio'),m=m,cell=J('cell'))
    SL,SR,CL,CR=J('SL'),J('SR'),J('CL'),J('CR')
    i0=int(np.where(o['spec'][:n[0]])[0][0]); i1=n[0]+int(np.where(o['spec'][n[0]:n[0]+n[1]])[0][0])
    def fromzero(L,R,z):
        """|integral| from the special centre z to centres, left edges and right edges. L,R signed cell halves; sign + right of z, - left."""
        sg=np.where(np.arange(N)<z,-1.,1.); l,r=L*sg,R*sg
        cen=np.zeros((2,N)); le=np.zeros((2,N)); re=np.zeros((2,N))
        # right side
        acc=I(0.)
        for j in range(z,N):
            if j>z: le[:,j]=acc.lo,acc.hi; acc=acc+l[j]; cen[:,j]=acc.lo,acc.hi
            acc=acc+r[j]; re[:,j]=acc.lo,acc.hi
        acc=I(0.)
        for j in range(z,-1,-1):
            if j<z: re[:,j]=acc.lo,acc.hi; acc=acc+r[j]; cen[:,j]=acc.lo,acc.hi; acc=acc+l[j]
            else: acc=acc+(-L[j])
            le[:,j]=acc.lo,acc.hi
        return I(*cen),I(*le),I(*re)
    Ic,Il,Ir=fromzero(SL,SR,i0); Mc,Ml,Mr=fromzero(CL,CR,i1)
    # complements. J(phi)=int_phi^pi r sin, N(phi)=int_{-pi/2}^phi r cos. Mirror symmetry supplies the outer parts.
    Jc=np.zeros((2,N));Jl=Jc.copy();Jr=Jc.copy();acc=Mr[N-1]
    for j in range(N-1,-1,-1):
        Jr[:,j]=acc.lo,acc.hi; acc=acc+SR[j]; Jc[:,j]=acc.lo,acc.hi; acc=acc+SL[j]; Jl[:,j]=acc.lo,acc.hi
    Nc=np.zeros((2,N));Nl=Nc.copy();Nr=Nc.copy();acc=Il[0]
    for j in range(N):
        Nl[:,j]=acc.lo,acc.hi; acc=acc-CL[j]; Nc[:,j]=acc.lo,acc.hi; acc=acc-CR[j]; Nr[:,j]=acc.lo,acc.hi
    o.update(I=(Ic,Il,Ir),M=(Mc,Ml,Mr),J=(I(*Jc),I(*Jl),I(*Jr)),Nn=(I(*Nc),I(*Nl),I(*Nr)),i0=i0,i1=i1)
    return o

def halfangle(o,first):
    """Jets of the local half-angle tangent for s (first) or for the mirrored angle s~=-t-pi (not first).
    Returns chart flag (0 or pi), centre jets, cell enclosure, cell majorants, lower bound of |ds/dx|, upper bound of |ds/dx|."""
    m=o['m']; N=o['N']; sp=np.arange(N)==(o['i0'] if first else o['i1'])
    (Ac,Al,Ar),(Bc,Bl,Br)=(o['I'],o['J']) if first else (o['M'],o['Nn'])
    f,mf,fx=(o['fS'],o['mS'],o['Sx']) if first else (o['fC'],o['mC'],o['Cx'])
    sg=np.where(np.arange(N)<(o['i0'] if first else o['i1']),-1.,1.); ratio=o['ratio']
    xm=o['cell'].mag()
    # signed sqrt A
    one=iv(np.ones(N))
    a=[where(sp,one,Ac)]+[where(sp,f[i],f[i-1]/float(i)) for i in range(1,m+1)]
    P=jet_sqrt(a,m+1); P=[p*sg for p in P]
    g=[f[i+1]/(i+2.) for i in range(m)]; g=[where(sp,v,one) for v in g]; sG=jet_sqrt(g,m)
    P=[where(sp,iv(np.zeros(N)),P[0])]+[where(sp,sG[i-1],P[i]) for i in range(1,m+1)]
    b=[Bc]+[-f[i-1]/float(i) for i in range(1,m+1)]; Qs=jet_sqrt(b,m+1)
    # cell bounds
    Ahi=np.maximum(Al.hi,Ar.hi); Alo=np.where(sp,1.,np.minimum(Al.lo,Ar.lo)); Bhi=np.maximum(Bl.hi,Br.hi); Blo=np.minimum(Bl.lo,Br.lo)
    assert np.all(Alo>0) and np.all(Blo>0)
    with trap_underflow():
        ma=[Ahi]+[mf[i-1]/i for i in range(1,m+1)]; mP=maj_sqrt(ma,Alo,m+1)
        rl,rh=ratio.lo/2,ratio.hi/2; mg=[np.where(sp,rh,1.)]+[mf[i+1]/(i+2) for i in range(1,m+1)]; mG=maj_sqrt(mg,np.where(sp,rl,1.),m+1)
        mP=[np.where(sp,xm*mG[0],mP[0])]+[np.where(sp,xm*mG[i]+mG[i-1],mP[i]) for i in range(1,m+1)]
        mb=[Bhi]+[mf[i-1]/i for i in range(1,m+1)]; mQ=maj_sqrt(mb,Blo,m+1)
    c0=np.where(sp,True,Ac.mid()<Bc.mid())             # chart in which A is the small quantity
    u=jet_div(P,Qs,m+1)                                 # sgn sqrt(A/B)
    P_=[where(sp,one,p) for p in P]; w=jet_div([-v for v in Qs],P_,m+1)        # -sqrt(B)/sgn sqrt(A)
    U=[where(c0,u[i],w[i]) for i in range(m+1)]
    mu=maj_div(mP,mQ,dn(np.sqrt(Blo)),m+1); mw=maj_div(mQ,mP,dn(np.sqrt(Alo)),m+1); MU=[np.where(c0,mu[i],mw[i])*SAFE for i in range(m+1)]
    rt=(I(Alo,Ahi)/I(Blo,Bhi)).sqrt(); cu=where(sp,I(-1.,1.)*up((I(Ahi)/I(Blo)).sqrt().hi),rt*sg); cw=-1/where(sp,one,rt*sg)
    CU=where(c0,cu,cw)
    # |ds/dx| = |A_x|/sqrt(AB), and ratio/sqrt(G B) in the special cell
    d1=I(fx.mig(),fx.mag())/(I(Alo,Ahi)*I(Blo,Bhi)).sqrt(); d2=ratio/(ratio*.5*I(Blo,Bhi)).sqrt(); d=where(sp,d2,d1)
    if not first: U=[-v for v in U]; CU=-CU; c0=~c0     # tan(t/2) -> -tan(t/2) is chart pi for s~; -1/tan(t/2) -> chart 0
    return dict(pi=~c0,U=U,CU=CU,MU=MU,dlo=d.lo,dhi=d.hi)

# ----- certificate for K -----
def atan_iv(v):
    """Enclosure of arctan for an interval array, exact integer arithmetic (argument halving and alternating series)."""
    B=120; one=1<<B
    def at(x,sgn):   # lower (sgn=-1) or upper (sgn=+1) bound of atan(x), x a float
        if x==0: return 0.
        if x<0: return -at(-x,-sgn)
        f=Fr(x); inv=f>1
        if inv: f=1/f
        t=(f.numerator<<B)//f.denominator            # t<=f*2^B<t+1
        t2=t
        # atan t = 2 atan( t/(1+sqrt(1+t^2)) ), three halvings
        for _ in range(3): t2=(t2<<B)//(one+isqrt((one*one)+t2*t2)+1)
        s=0;p=t2;q=(t2*t2)>>B;k=0
        while p: s+=(p//(2*k+1))*(1 if k%2==0 else -1); p=(p*q)>>B; k+=1
        val=Fr(8*s,one); er=Fr(1<<14,one)           # all truncations together are far below 2^14 units
        if inv: lo,hi=PIQ.lo/2-val-er,PIQ.hi/2-val+er
        else: lo,hi=val-er,val+er
        return float(f2i(lo,hi).hi if sgn>0 else f2i(lo,hi).lo)
    return I(np.array([at(float(x),-1) for x in v.lo]),np.array([at(float(x),1) for x in v.hi]))
def _pi():
    B=300; 
    def a(n):
        s=0;p=(1<<B)//n;k=0
        while p: s+=(p//(2*k+1))*(1 if k%2==0 else -1); p//=n*n; k+=1
        return s
    v=4*(4*a(5)-a(239)); e=1<<20; return Q(Fr(v-e,1<<B),Fr(v+e,1<<B))
PIQ=_pi(); PI=PIQ.fl()

def outer(side,pol,m):
    """Taylor coefficients at the centre and majorant of order m of A(u)+V*(u) composed with u(x).
    pol: list of (chart, a, b, cr, ci): V* = sum b(cr+i ci)[1/(u-a-ib) - 1/(-i-a-ib)] in its own chart."""
    U=side['U']; N=len(U[0].lo); n=len(U)
    pc=np.array([q[0] for q in pol]); a,b,cr,ci=[np.array([q[i] for q in pol],float) for i in (1,2,3,4)]
    Hr=[iv(np.zeros(N)) for _ in range(m+1)]; Hi=[iv(np.zeros(N)) for _ in range(m+1)]; MH=[np.zeros(N) for _ in range(m+1)]
    for chart in (0,1):
        idx=np.where(side['pi']==bool(chart))[0]
        if not len(idx): continue
        A,B=I(a),I(b); rr,ri=I(b)*cr,I(b)*ci
        # poles stored in the other chart: p -> -1/p, residue r -> r/p^2 (constants are fixed by the mean condition)
        ot=pc!=chart; n2=A.sq()+B.sq(); ipr,ipi=A/n2,-B/n2; q2r=ipr.sq()-ipi.sq(); q2i=ipr*ipi*2.
        A=where(ot,-ipr,A); B=where(ot,-ipi,B); rr,ri=where(ot,rr*q2r-ri*q2i,rr),where(ot,rr*q2i+ri*q2r,ri)
        # mean value: 1/(-i-p), -i-p=-(a+i(1+b)); 1/that = -(a-i(1+b))/(a^2+(1+b)^2)
        d=A.sq()+(B+1.).sq(); gr,gi=-A/d,(B+1.)/d; cr0,ci0=isum(rr*gr-ri*gi),isum(rr*gi+ri*gr)
        u=U[0][idx]; x=I(u.lo[:,None],u.hi[:,None])-A; d=x.sq()+B.sq(); zr,zi=x/d,(B*1.)/d
        pr,pi=zr,zi
        for k in range(m+1):
            s=1. if k%2==0 else -1.
            tr,ti=isum(rr*pr-ri*pi)*s,isum(rr*pi+ri*pr)*s
            if k==0: tr,ti=tr-cr0,ti-ci0
            Hr[k].lo[idx],Hr[k].hi[idx]=tr.lo,tr.hi; Hi[k].lo[idx],Hi[k].hi[idx]=ti.lo,ti.hi
            pr,pi=pr*zr-pi*zi,pr*zi+pi*zr
        c=side['CU'][idx]; x=I(c.lo[:,None],c.hi[:,None])-A; dist=dn(np.sqrt((I(x.mig(),x.mag()).sq()+B.sq()).lo)); mr=up(np.sqrt((I(rr.mag()).sq()+I(ri.mag()).sq()).hi))
        with trap_underflow():
            pw=mr/dist
            for k in range(1,m+1): pw=pw/dist; MH[k][idx]=np.sum(pw,1)
    # 2 atan(u): coefficient k>=1 is 2(-1)^{k-1}/k Im (u-i)^{-k}
    u=U[0]; d=u.sq()+1.; zr,zi=u/d,1./d; pr,pi=zr,zi; qw=np.ones(N); dq=dn(np.sqrt((side['CU'].sq()+1.).lo))
    for k in range(1,m+1):
        Hr[k]=Hr[k]+pi*(2. if k%2 else -2.)/float(k)
        pr,pi=pr*zr-pi*zi,pr*zi+pi*zr
        with trap_underflow(): qw=qw/dq; MH[k]=MH[k]+2./k*qw
    # composition: Horner in delta=sum_{i>=1} u_i t^i
    def comp(H):
        r=[H[m]]+[iv(np.zeros(N))]*m
        for k in range(m-1,-1,-1):
            new=[H[k]]
            for j in range(1,m+1):
                t=iv(np.zeros(N))
                for i in range(1,j+1):
                    if j-i<=m-k-1: t=t+U[i]*r[j-i]
                new.append(t)
            r=new
        return r
    MU=side['MU']; r=[MH[m]]+[np.zeros(N)]*m
    with trap_underflow():
        for k in range(m-1,-1,-1): r=[MH[k]]+[sum(MU[i]*r[j-i] for i in range(1,j+1)) for j in range(1,m+1)]
    return comp(Hr),comp(Hi),r[m]*SAFE

@trap_underflow()
def final_bounds(ab,o,s1,s2,c):
    """e0, e1 and the error of Lemma 7 from the coefficient bounds ab. Nonnegative arithmetic only."""
    m=o['m']; h=o['h']; S0=ab[m]*1.; S1=m*ab[m]                      # Horner sums of nonnegative terms
    for k in range(m-1,-1,-1): S0=S0*h+ab[k]
    for k in range(m-1,0,-1): S1=S1*h+k*ab[k]
    S0,S1=S0*SAFE,S1*SAFE
    wd=2*h*SAFE; ip=up(1/(2*PI).lo)
    e0=np.sum(S0**2*(s1['dhi']+s2['dhi'])*wd)*ip*SAFE; e1=np.sum(S1**2*(1/s1['dlo']+1/s2['dlo'])*wd)*ip*SAFE
    e0,e1=np.sqrt(e0)*SAFE,np.sqrt(e1)*SAFE
    e=e0*e1*SAFE
    # y<=c1+e0+sqrt(2 y e): largest root of y-sqrt(2e)sqrt(y)-(c1+e0)=0
    q=np.sqrt(2*e)*SAFE; ry=(q+np.sqrt(q*q+4*(c[1]+e0)))/2*SAFE
    err=(e0+q*ry)*SAFE
    return e0,e1,err,ry

def certificate(o,pol,c):
    if not all(q[0] in (0,1) and q[2]>0 for q in pol): raise ValueError('a pole of V* is not in the upper half-plane')
    m=o['m']; s1=halfangle(o,True); s2=halfangle(o,False); N=o['N']
    r1,i1,m1=outer(s1,pol,m); r2,i2,m2=outer(s2,pol,m)
    # D=s-t, t=-s~-pi (mod 2 pi), centre values
    at1,at2=atan_iv(s1['U'][0])*2.,atan_iv(s2['U'][0])*2.
    s=where(s1['pi'],at1+PI,at1)
    t=where(s2['pi'],-at2,where(np.arange(N)<o['i1'],-at2-PI,-at2+PI))
    D0=s-t
    Rr=[r1[k]+r2[k] for k in range(m)]; Ri=[i1[k]+i2[k] for k in range(m)]
    Rr[0]=Rr[0]+D0-c[0]; Ri[0]=Ri[0]-c[1]
    ab=[up(np.sqrt((I(Rr[k].mag()).sq()+I(Ri[k].mag()).sq()).hi)) for k in range(m)]+[(m1+m2)*SAFE]
    e0,e1,err,ry=final_bounds(ab,o,s1,s2,c)
    return dict(e0=e0,e1=e1,err=err,lo=float(dn(c[0]-err)),hi=float(up(c[0]+err)),ylo=float(dn(c[1]-err)),yhi=float(up(c[1]+err)),dmin=float(D0.lo.min()),dmax=float(D0.hi.max()),cells=N)

# ----- chess billiard -----
def billiard(alo,ahi,ga,k,m,beta=None):
    """Enclosures of the chess billiard, uniform for alpha in [alo,ahi], beta=alpha/10. Returns the number n of cells of the circle,
    the keys S,T of s,t at the edges, and cube(i,j,inverse), the image of the arc of cells i..j-1 under b^3 or b^-3."""
    al=Q(Fr(alo),Fr(ahi)); be=al*Fr(1,10) if beta is None else Q(Fr(beta)); o=geometry(al,be,ga,k,m); N=o['N']; i0,i1=o['i0'],o['i1']
    s1,s2=halfangle(o,True),halfangle(o,False)
    # edge values: key = 2c+v, angle=c pi+2 atan v, |v|<=1 (c mod 2), monotone along the circle
    def key(A,B,i):
        sg=np.where(np.arange(N)<i,-1.,1.)
        small=A.mid()<=B.mid(); r=where(small,A,B)/where(small,B,A); r=r.sqrt()*sg      # signed ratio, sg is the sign of the half angle
        return small,r
    def angle_s(i):   # half range, edge arrays index (I,J)[left/right]
        small,r=key(o['I'][i],o['J'][i],i0+(1 if i==1 else 0)); return where(small,r,2.-r)      # near pi: v=-1/u
    def angle_st(i):  # s~: near pi v=-tan(t/2), near 0 (mod 2 pi) v=cot(t/2)
        small,r=key(o['M'][i],o['Nn'][i],i1+(1 if i==1 else 0)); return where(small,2.-r,r)
    # full circle of edges: half range edges 0..N (last edge = right edge of last cell), then mirrored back to 0
    sl,sr=angle_s(1),angle_s(2); tl,tr=angle_st(1),angle_st(2)
    ES=cat([sl,sr[N-1:N]]); ET=cat([tl,tr[N-1:N]])          # s and s~ at the N+1 half-range edges
    # s~ decreases from ~0 (=4) to 1 along the half range -> lift: values below are in (-1,3); add 4 where negative chart 0 side
    lift=ET.mid()<0; ET=where(lift,ET+4.,ET)
    S=cat([ES,I(ET.lo[::-1][1:],ET.hi[::-1][1:])])           # s at the 2N+1 edges of the circle, S[2N]=S[0]+4
    # t=-s~-pi -> key t = -key(s~)-2, +8 to normalise; mirrored edges: s~ is s of the partner
    ESr=I(ES.lo[::-1][1:],ES.hi[::-1][1:]); T=cat([-ET+6.,-ESr+6.])
    n=2*N
    # the true edge values increase, so running extrema tighten the enclosures and make them monotone
    mono=lambda V:I(np.maximum.accumulate(V.lo),np.minimum.accumulate(V.hi[::-1])[::-1]); S,T=mono(S),mono(T); assert np.all(S.lo<=S.hi) and np.all(T.lo<=T.hi)
    assert abs(S.lo[n]-S.lo[0]-4)<1e-3 and abs(T.lo[n]-T.lo[0]-4)<1e-3
    # dt/ds on cells (upper and lower), circle order
    a,b=s2['dlo']/s1['dhi'],s2['dhi']/s1['dlo']; rl=np.concatenate([a,1/b[::-1]])/SAFE; rh=np.concatenate([b,1/a[::-1]])*SAFE
    def refl(V,i,j):
        """cells i..j-1 (edges i<=j, lifted indices) -> edge range covering {-v}. Works with lifts of the index by n and of the key by 4."""
        def lohi(e): q,r=divmod(e,n); return dn(V.lo[r]+4*q),up(V.hi[r]+4*q)
        a=-lohi(j)[1]; b=-lohi(i)[0]
        def below(x):   # largest edge e with hi(e)<=x
            q=int(np.floor((x-V.hi[0])/4)); y0=x-4*q
            e=bisect.bisect_right(HL[id(V)],float(dn(y0)))-1; return e+n*q
        def above(x):
            q=int(np.floor((x-V.lo[0])/4)); y0=x-4*q; e=bisect.bisect_left(LL[id(V)],float(up(y0))); return e+n*q
        return below(a),above(b)
    HL={id(S):S.hi.tolist(),id(T):T.hi.tolist()}; LL={id(S):S.lo.tolist(),id(T):T.lo.tolist()}
    def rng(i,j):
        if j-i>=n: return rl.min(),rh.max()
        ix=np.arange(i,j)%n; return rl[ix].min(),rh[ix].max()
    def cube(i,j,inverse):
        """edge range of b^3 (or b^-3) of cells i..j-1 and an upper bound of the derivative in the angle s (b) or t (b^-1)."""
        d=1.
        for _ in range(3):
            if not inverse:       # s->-s, then t->-t : derivative (dt/ds)(q')/(dt/ds)(q'')
                i,j=refl(S,i,j); u=rng(i,j)[1]; i,j=refl(T,i,j); d=d*u/rng(i,j)[0]
            else:                 # t->-t, then s->-s : derivative in t: (ds/dt)(q')/(ds/dt)(q'')
                i,j=refl(T,i,j); u=1/rng(i,j)[0]; i,j=refl(S,i,j); d=d*u*rng(i,j)[1]
            if j-i>=n: return i,j,INF
        return i,j,d*SAFE
    return n,S,T,cube

def morse_smale(alo,ahi,ga,k,m,beta=None):
    """Uniform check: b^3 has a fixed point and every fixed point of b^3 is hyperbolic."""
    n,S,T,cube=billiard(alo,ahi,ga,k,m,beta)
    def meets(i,j,a,b):   # closed ranges mod n
        if b-a>=n-1: return True
        q=(a-j)//n; return any(i+n*w<=b and a<=j+n*w for w in range(q-1,q+4))
    cnt=dict(moved=0,contract=0,expand=0,fail=0,rate=0.); C=[];EX=[]; F=[]
    for c in range(n):
        f=cube(c,c+1,False); g=cube(c,c+1,True)
        if not meets(c,c+1,*f[:2]) or not meets(c,c+1,*g[:2]): cnt['moved']+=1
        elif f[2]<1: cnt['contract']+=1; C.append(c); cnt['rate']=max(cnt['rate'],float(f[2]))
        elif g[2]<1: cnt['expand']+=1; EX.append(c); cnt['rate']=max(cnt['rate'],float(g[2]))
        else: cnt['fail']+=1; F.append(c)
    # existence: an arc of contracting cells mapped into itself
    trap=None
    if C:
        for pad in (1,2,4,8):
            A=(C[0]-pad,C[0]+pad+1); f=cube(*A,False)
            q=round((f[0]-A[0])/n)
            if A[0]<f[0]-n*q and f[1]-n*q<A[1]: trap=(A,(f[0]-n*q,f[1]-n*q),f[2]); break
    return cnt['fail']==0 and trap is not None,cnt,trap

# ----- claim 1: exact data of the tank -----
def closed(al,be,ga):
    """zeta1+zeta2+w3*zeta3 in exact rational intervals, and the bounds |zeta1|<1, w3>=0."""
    al,be,ga=Fr(al),Fr(be),Fr(ga); (t1,t2,t3)=[(p,b,w) for p,b,w in tank(al,be,ga)[0]]
    z=[]
    for p,b,w in (t1,t2,t3):
        x,y=cdiv(1-b,p,1+b,-p); z.append((x*w,y*w))
    mx,my=z[0][0]+z[1][0]+z[2][0],z[0][1]+z[1][1]+z[2][1]
    ok=mx.lo<=0<=mx.hi and my.lo<=0<=my.hi and max(mx.hi-mx.lo,my.hi-my.lo)<Fr(1,10**60)
    return ok and all(b.lo>0 for _,b,_ in (t1,t2,t3)) and t3[2].lo>=0, float(t3[2].lo)

# ----- claim 6: the original logarithm, independent geometry (closed form, 50 digits), quadrature -----
def direct(tk,lam=(3,5),shift=1.):
    import mpmath as mp
    mp.mp.dps=50; al,be,ga=[mp.mpf(tk[q]) for q in ('alpha','beta','gamma')]
    t1=mp.mpc(-al,be); z1=(1+1j*t1)/(1-1j*t1); z2=-1j*mp.conj(z1); rho=(1-ga)/(1+ga); z3=rho*mp.expjpi(mp.mpf(3)/4); w3=abs(z1+z2)/rho
    B=[(z1,mp.mpf(1)),(z2,mp.mpf(1)),(z3,w3)]
    def curve(ph):
        z=mp.expj(ph); g=mp.mpc(0)
        for c,w in B: g+=w*(-mp.log(1-mp.conj(c)*z)/mp.conj(c)+c*mp.log(1-c/z))
        return g
    def rad(ph):
        z=mp.expj(ph); return sum(w*(1-abs(c)**2)/abs(z-c)**2 for c,w in B)
    PI_=mp.pi; xr,xl=curve(mp.mpf(0)).real,curve(PI_).real; yt,yb=curve(PI_/2).imag,curve(-PI_/2).imag
    A=(xr-xl)/2; x0,y0=(xr+xl)/2,(yt+yb)/2; assert abs(A-(yt-yb)/2)<mp.mpf(10)**-40
    p0=np.array([q[1]+1j*q[2] for q in tk['poles']]); ch=np.array([q[0] for q in tk['poles']]); res=np.array([q[2]*(q[3]+1j*q[4]) for q in tk['poles']])
    pp=[np.where(ch==0,p0,-1/p0),np.where(ch==1,p0,-1/p0)]; rr=[np.where(ch==0,res,res/p0**2),np.where(ch==1,res,res/p0**2)]
    def node(ph):
        """position (X/A,Y/B) and density p*(s) ds/dphi, p*=1+dV*/ds."""
        g=curve(ph); X=(g.real-x0)/A; Y=(g.imag-y0)/A; sn=mp.sin(ph); sg=1 if sn>0 else -1
        a,b=1-X,1+X; k=0
        u=sg*mp.sqrt(a/b)
        if abs(u)>1: k,u=1,-1/u
        ds=rad(ph)*abs(sn)/(A*mp.sqrt(a*b)); u=float(u)
        return X,Y,float(ds)*(1-np.sum(rr[k]/(u-pp[k])**2)*(1+u*u)/2)
    # base breakpoints: geometric grading at the three bumps, and the four extrema
    P2=2*PI_; br=[]
    for c,wd in ((mp.arg(z1),2*be),(mp.arg(z2),2*be),(3*PI_/4,2*ga)):
        br.append(c); q=wd/2
        while q<1: br+=[c+q,c-q]; q*=mp.mpf('2.2')
    for c in (mp.mpf(0),PI_/2,PI_,-PI_/2):
        br.append(c); q=al/8 if c in (0,-PI_/2) else mp.mpf('.02')
        while q<.3: br+=[c+q,c-q]; q*=mp.mpf('2.2')
    st=-PI_/4; br=sorted(set([st+mp.fmod(mp.fmod(b-st,P2)+P2,P2) for b in br]+[st,st+P2]))
    gx,gw=np.polynomial.legendre.leggauss(14)
    def panel(a,b):
        h=(b-a)/2; c=a+h; return [node(c+h*mp.mpf(float(x)))+(float(h)*w,) for x,w in zip(gx,gw)]
    base=[panel(a,b) for a,b in zip(br[:-1],br[1:])]
    mass=sum(q[2]*q[3] for p in base for q in p)/(2*np.pi)
    lm=mp.mpf(lam[0])/lam[1]; mu=mp.sqrt(1-lm*lm); y=mp.mpf(tk['c'][1]); half=2*mp.exp(y/2)*shift        # A=B=2 exp(Im K/2) makes the field vanish
    out=[]
    for px,py in ((.1,-.2),(.5,-.5),(-.3,-.6),(.7,.1),(.8,-.85)):
        px,py=mp.mpf(px),mp.mpf(py)
        # physical point and the coordinates recomputed from it
        X=px*half; Y=py*half; x1=lm*(X-Y)/2; x2=mu*(X+Y)/2; X=x1/lm+x2/mu; Y=-x1/lm+x2/mu
        F=[(lambda ph,v=X/half:(curve(ph).real-x0)/A-v,mp.mpf(0),PI_),(lambda ph,v=X/half:(curve(ph).real-x0)/A-v,-PI_,mp.mpf(0)),
           (lambda ph,v=Y/half:(curve(ph).imag-y0)/A-v,-PI_/2,PI_/2),(lambda ph,v=Y/half:(curve(ph).imag-y0)/A-v,PI_/2,3*PI_/2)]
        cr=[]
        for f,a,b in F:
            sa=f(a)>0
            for _ in range(110):
                c=(a+b)/2
                if (f(c)>0)==sa: a=c
                else: b=c
            cr.append(st+mp.fmod(mp.fmod(a-st,P2)+P2,P2))
        tot=0j
        def add(nodes):
            t=0j
            for Xn,Yn,d,w in nodes:
                q=(X-Xn*half)*(Y-Yn*half); t+=w*d*(float(mp.log(abs(q)))+(1j*np.pi if q<0 else 0))
            return t
        for (a,b),nodes in zip(zip(br[:-1],br[1:]),base):
            near=[c for c in cr if a-(b-a)*mp.mpf('.7')<c<b+(b-a)*mp.mpf('.7')]
            if not near: tot+=add(nodes); continue
            cut={a,b}
            for c in near:
                if a<c<b: cut.add(c)
                q=(b-a)
                for _ in range(16):
                    q*=mp.mpf('.22')
                    for v in (c-q,c+q):
                        if a<v<b: cut.add(v)
            cut=sorted(cut)
            for u,v in zip(cut[:-1],cut[1:]): tot+=add(panel(u,v))
        out.append(tot/(2*np.pi))
    return mass,out

def out(lo,hi,d=7):
    """Decimal interval rounded outward to d places (exact integer arithmetic)."""
    a=Fr(lo)*10**d; b=Fr(hi)*10**d; l=a.numerator//a.denominator; h=-((-b.numerator)//b.denominator)
    f=lambda k:'%s%d.%0*d'%('-' if k<0 else '',abs(k)//10**d,d,abs(k)%10**d)
    return '[%s,%s]'%(f(l),f(h))
def upper(x):
    """Three significant digits, rounded up."""
    t='%.2e'%x
    return t if Fr(t)>=Fr(x) else '%.2e'%(float(t)+10.**(int(t[-3:])-2))
def main():
    t0=time.time(); here=os.path.dirname(os.path.abspath(__file__)); C=json.load(open(os.path.join(here,'certificate.json'))); T=C['tanks']; ok=[]
    def say(n,p,msg): ok.append(bool(p)); print('CLAIM %s: %s  %s'%(n,'PASS' if p else 'FAIL',msg),flush=True)
    run=lambda q,pol=None,c=None:certificate(geometry(q['alpha'],q['beta'],q['gamma'],q['k'],q['m']),pol or q['poles'],c or q['c'])
    r=[closed(q['alpha'],q['beta'],q['gamma']) for q in T.values()]
    say(1,all(v[0] for v in r),'boundary data: kernels and weights positive, first moment encloses 0 (width < 1e-60) at the four tanks used, w3 = %s. Positive curvature on the whole family: proof.md, Lemma 1'%', '.join('%.6f'%v[1] for v in r))
    a=run(T['neg']); say(2,-0.00015<=a['lo'] and a['hi']<=-0.00009,'alpha=%s: Re K in [-0.00015,-0.00009]  (enclosure %s, cells %d, e0<=%s, e1<=%s)'%(T['neg']['alpha'],out(a['lo'],a['hi']),a['cells'],upper(float(a['e0'])),upper(float(a['e1']))))
    b=run(T['pos']); say(3,0.0001<=b['lo'] and b['hi']<=0.00016,'alpha=%s: Re K in [0.0001,0.00016]  (enclosure %s)'%(T['pos']['alpha'],out(b['lo'],b['hi'])))
    print('  Claims 2, 3 and the intermediate value argument of proof.md give a silent tank with alpha strictly between.')
    m=morse_smale(T['neg']['alpha'],T['pos']['alpha'],T['neg']['gamma'],.1,12)
    say(4,m[0] and m[1]['rate']<1e-3,'every alpha in [%s,%s]: b^3 has fixed points and all are hyperbolic, multiplier of b^3 or of its inverse < 0.001 (computed bound %s, cells moved %d, contracting %d, expanding %d, undecided %d)'%(T['neg']['alpha'],T['pos']['alpha'],upper(m[1]['rate']),m[1]['moved'],m[1]['contract'],m[1]['expand'],m[1]['fail']))
    d=run(T['strong']); say(5,-0.0146<=d['lo'] and d['hi']<=-0.01448 and 0.79187<=d['ylo'] and d['yhi']<=0.79199,'alpha=%s: Re K in [-0.0146,-0.01448], Im K in [0.79187,0.79199]  (Re enclosure %s)'%(T['strong']['alpha'],out(d['lo'],d['hi'])))
    ms_,F=direct(T['zero']); worst=max(abs(v) for v in F)
    say(6,worst<1e-6 and abs(ms_-1)<1e-8,'numerical, not part of the proof: original logarithm at alpha=%s, lambda=3/5, five interior points: max |S v*| = %.1e < 1e-6, total mass %.9f'%(T['zero']['alpha'],worst,ms_.real))
    # negative controls
    ctl=[]
    q=T['strong']; e=run(q,[p[:4]+[-p[4]] for p in q['poles']]); ctl.append(('conjugated trial does not certify a negative sign',not e['hi']<0))
    circ=dict(alpha='0',beta='1',gamma='1e-10',k=.1,m=12,poles=[[0,0.,1.,0.,0.]],c=[1.5707963267948966,0.]); e=run(circ); ctl.append(('circle (alpha=0, beta=1): K encloses pi/2, width %.0e, not negative'%(e['hi']-e['lo']),e['lo']<=np.pi/2<=e['hi'] and e['hi']-e['lo']<1e-5 and not e['hi']<0))
    ctl.append(('circle fails the hyperbolicity test',not morse_smale('0','0','1e-10',.1,12,beta='1')[0]))
    q=T['strong']; g=dict(q,alpha='1e-10',beta='1e-11'); e=run(g); ctl.append(('trial of one tank used on another tank does not certify a negative sign',not e['hi']<0))
    _,F2=direct(T['zero'],shift=1.1); v=min(abs(z) for z in F2); ctl.append(('same source, tank enlarged by 1.1: |S v*| >= %.3f, not silent (expected 2 log 1.1 = 0.191)'%v,v>.19))
    for n,p in ctl: print('CONTROL: %s  %s'%('PASS' if p else 'FAIL',n))
    good=all(ok) and all(p for _,p in ctl); print('ALL PASS' if good else 'SOME CHECK FAILED'); print('time %.0f s'%(time.time()-t0),file=sys.stderr); return 0 if good else 1
if __name__=='__main__': sys.exit(main())
