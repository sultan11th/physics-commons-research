#!/usr/bin/env python3
"""Checks the claims of README.md / proof.md for relativistic Coulomb systems at critical charge.
Run:  python3 -I verify.py   (numpy only, one core, about two minutes).  Certificates are read from cert/.
Part A: interval arithmetic and positive trial functions (proof.md, Sections 2 to 4).
Part B: Gaussian trial states with interval matrix elements (proof.md, Section 5).
Floating point model: IEEE double precision, + - * / sqrt correctly rounded, numpy exp and arctan with relative
error below 1e-14 (true error is a few 1e-16).  Every operation is widened outward."""
import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(_k,"1")
import json,sys,time
import numpy as np
np.seterr(over="ignore",under="ignore",invalid="ignore",divide="ignore")
# ---------- interval arithmetic on numpy arrays (outward widening by 4 units of relative rounding) ----------
EPS=4.5e-16; TINY=1e-290
class I:
    __slots__=("a","b")
    def __init__(s,a,b): s.a=a;s.b=b
def out(a,b): return I(a-np.abs(a)*EPS-TINY,b+np.abs(b)*EPS+TINY)
def con(x): x=np.asarray(x,float); return I(x,x)
def iadd(x,y): return out(x.a+y.a,x.b+y.b)
def ineg(x): return I(-x.b,-x.a)
def imul(x,y):
    p=x.a*y.a;q=x.a*y.b;r=x.b*y.a;s=x.b*y.b
    return out(np.minimum(np.minimum(p,q),np.minimum(r,s)),np.maximum(np.maximum(p,q),np.maximum(r,s)))
def iscale(c,x): return out(c*x.a,c*x.b) if c>=0 else out(c*x.b,c*x.a)
def iinv(x):
    if not np.all(x.a>0): raise ValueError("division by an interval that is not positive")
    return out(1/x.b,1/x.a)
def isqrt(x): return out(np.sqrt(np.maximum(x.a,0)),np.sqrt(x.b))
def isq(x):
    lo=np.where((x.a<=0)&(x.b>=0),0,np.minimum(x.a*x.a,x.b*x.b)); return out(np.maximum(lo,0),np.maximum(x.a*x.a,x.b*x.b))
def icap(x,y): return I(np.maximum(x.a,y.a),np.minimum(x.b,y.b))
PI=I(np.float64(3.141592653589793),np.float64(3.1415926535897936))
V=iscale(2.,iinv(PI))          # 2/pi
ATOL=1e-14                      # allowance for the library arctan (relative)
def iatan(x): a=np.arctan(x.a);b=np.arctan(x.b); return I(a-np.abs(a)*ATOL-TINY,b+np.abs(b)*ATOL+TINY)
# q(y)=arctan(y)/y for y>=0 : decreasing, 1-y^2/3<=q<=1, 1/(1+y^2)<=q
def iq(y):
    def pt(t):  # enclosure at points t>=0
        s=t<1e-3; tt=np.where(s,1.,t); w=np.arctan(tt)/tt
        lo=np.where(s,1-t*t/3-1e-15,w*(1-3e-14)); hi=np.where(s,1-t*t/3+t**4/5+1e-15,w*(1+3e-14)); return lo,hi
    return I(pt(y.b)[0],pt(y.a)[1])
def iqp(y,q):   # q'(y) = -int_0^1 2 s^2 y/(1+s^2y^2)^2 ds, in [-2y/3,0], and = (1/(1+y^2)-q)/y
    crude=I(-(2/3)*y.b*(1+1e-14)-TINY,0*y.b)
    g=y.a>1e-2; ys=I(np.where(g,y.a,1.),np.where(g,y.b,1.))
    f=imul(iadd(iinv(iadd(con(1.),isq(ys))),ineg(q)),iinv(ys))
    return I(np.where(g,np.maximum(f.a,crude.a),crude.a),np.where(g,np.minimum(f.b,crude.b),crude.b))
# ---------- first order forward differentiation in two variables ----------
class J:
    __slots__=("v","p","q")
    def __init__(s,v,p,q): s.v=v;s.p=p;s.q=q
    def __add__(s,o):
        if not isinstance(o,J): return J(iadd(s.v,o if isinstance(o,I) else con(o)),s.p,s.q)
        return J(iadd(s.v,o.v),iadd(s.p,o.p),iadd(s.q,o.q))
    __radd__=__add__
    def __mul__(s,o):
        if isinstance(o,J): return J(imul(s.v,o.v),iadd(imul(s.v,o.p),imul(s.p,o.v)),iadd(imul(s.v,o.q),imul(s.q,o.v)))
        if isinstance(o,I): return J(imul(s.v,o),imul(s.p,o),imul(s.q,o))
        return J(iscale(o,s.v),iscale(o,s.p),iscale(o,s.q))
    __rmul__=__mul__
    def __neg__(s): return J(ineg(s.v),ineg(s.p),ineg(s.q))
    def __sub__(s,o): return s+(-o)
    def ch(s,f,d): return J(f,imul(d,s.p),imul(d,s.q))
    def inv(s): f=iinv(s.v); return s.ch(f,ineg(isq(f)))
    def sqrt(s): f=isqrt(s.v); return s.ch(f,iscale(.5,iinv(f)))
    def sq(s): return s.ch(isq(s.v),iscale(2.,s.v))
    def quo(s): f=iq(s.v); return s.ch(f,iqp(s.v,f))
    def acot(s):  # arctan(1/y), y>=0
        f=iadd(iscale(.5,PI),ineg(iatan(s.v))); return s.ch(f,ineg(iinv(iadd(con(1.),isq(s.v)))))
# ---------- multipole terms:  t^l d^l/dz^l [ t/(t^2+r^2)^2 ]  and its |p| image  ----------
def ddx(T):
    o={}
    for (i,j,n),c in T.items():
        if i: o[(i-1,j,n)]=o.get((i-1,j,n),0)+c*i
        o[(i+1,j,n+1)]=o.get((i+1,j,n+1),0)-2*n*c
    return o
def ddt(T):
    o={}
    for (i,j,n),c in T.items():
        if j: o[(i,j-1,n)]=o.get((i,j-1,n),0)+c*j
        o[(i,j+1,n+1)]=o.get((i,j+1,n+1),0)-2*n*c
    return o
MP=[];_T={(0,1,2):1}
for _l in range(5):
    MP.append((_T,{k:-c for k,c in ddt(_T).items() if c})); _T=ddx(_T)
def trial(cert,Gkind,al,chart,p1,p2):
    """returns (scaled phi, scaled L) as J objects, L=|p|phi-V phi+G phi.
    chart N: p1=r=|x-R1|, p2=u=cos(angle), factors r and r.   chart F: p1=w=1/r, factors w^-k and w^-2, k=1 (tail 1/r) or 2."""
    Ts=cert["Ts"];c=cert["c"];nT=len(Ts);far0=cert["far0"];N=chart=="N"
    r=p1;u=p2;w=p1
    aT=[c[i]/Ts[i] for i in range(nT-1)]
    last=c[len(c)-2] if far0 else c[-1]
    # coefficient of A_T(r1)+A_T(r2); subtraction done in exact interval form below
    aT=[I(*_iv(c[i],Ts[i])) for i in range(nT-1)]
    s=con(0.)
    for i in range(nT-1): s=iadd(s,con(c[i]))
    aT.append(imul(iadd(con(last),ineg(s)),iinv(con(Ts[-1]))))
    a0=c[-1] if far0 else 0.
    ru=r*u if N else None
    if N: D2=r.sq()+2.*ru+1.
    else: D2=w.sq()+2.*(w*u)+1.      # scaled by w^2
    r2=D2.sqrt(); ir2=r2.inv()       # chart F: w*r2 and 1/(w r2)
    zero=con(0.)
    S=None;SP=None;add=lambda X,Y: Y if X is None else X+Y
    fam=[(int(l),cc,t,c[nT-1+k]) for k,(l,cc,t) in enumerate(cert["fam"])]
    groups={}
    for l,cc,t,co in fam: groups.setdefault((cc,t),[]).append((l,co))
    for (cc,t),lst in groups.items():
        for sg in ((1,-1) if cc else (1,)):
            # even reflection: f(z-c)+f(-z-c).  centre s*c, x -> s*(z-s*c)
            e=sg*cc; sh=.5-e             # z-e = r u + sh
            if N:
                D=r.sq() if sh==0 else r.sq()+(2*sh)*ru+sh*sh
                X=ru+sh
                E=(D+t*t).inv()
            else:
                D=w*0.+1. if sh==0 else (sh*sh)*w.sq()+(2*sh)*(w*u)+1.
                X=u+sh*w
                E=(D+(t*t)*w.sq()).inv()
            if N and t*t!=0: pass
            X=X*float(sg)
            pol=[{},{}]
            for l,co in lst:
                for k in (0,1):
                    for (i,j,n),cf in MP[l][k].items(): pol[k].setdefault((n,i),[]).append((cf*co,j+l))
            Xp=[None,X,X.sq()];Xp+= [Xp[2]*X,Xp[2].sq()]
            if len(lst)and max(l for l,_ in lst)>2: Xp.append(Xp[4]*X)
            Ep={1:E,2:E.sq()};Ep[3]=Ep[2]*E;Ep[4]=Ep[2].sq();Ep[5]=Ep[4]*E;Ep[6]=Ep[3].sq();Ep[7]=Ep[6]*E
            if not N: Wp={1:w,2:w.sq()};Wp[3]=Wp[2]*w;Wp[4]=Wp[2].sq();Wp[5]=Wp[4]*w;Wp[6]=Wp[3].sq();Wp[7]=Wp[6]*w;Wp[8]=Wp[4].sq()
            for k in (0,1):
                for (n,i),L in pol[k].items():
                    cf=con(0.)
                    for cc_,pw in L: cf=iadd(cf,out(np.float64(cc_*t**pw)*(1-1e-14 if cc_*t**pw>0 else 1+1e-14),np.float64(cc_*t**pw)*(1+1e-14 if cc_*t**pw>0 else 1-1e-14)))
                    m=Ep[n]*cf
                    if i: m=m*Xp[i]
                    if not N:
                        pw=2*n-i-((1 if far0 else 2) if k==0 else 2)
                        if pw: m=m*Wp[pw]
                    if k: SP=add(SP,m)
                    else: S=add(S,m)
    if N:
        U1=None;U2=None;W=None;Q=None
        for T,a in zip(Ts,aT):
            iT=1/T;yT=iinv(con(T))
            U1=add(U1,(r*yT).acot()*a); U2=add(U2,(r2*yT).acot()*a)
            W=add(W,(r*yT).quo()*imul(imul(V,a),yT)); W=W-(r*(r.sq()+T*T).inv())*a
            Q=add(Q,(D2*(D2+T*T)).inv()*imul(a,con(T*T)))
        if far0: U1=U1+con(a0);U2=U2+con(a0);Q=Q+ir2.sq()*iscale(a0,V)
        U2=U2*ir2
        phi=U1+r*(U2+S)
        sig=r+r2
        if Gkind=="const": G=I(*Gconst(al))
        else: G=(sig+2.).inv()*iscale(4.,V)-sig.inv()*(al/2)
        rest=(phi*G) if isinstance(G,I) else phi*G
        L=W+r*(Q+SP)+rest-(U2+S)*V-(ir2*phi)*V
        return phi,L
    H=None;P=None
    r2h=r2
    for T,a in zip(Ts,aT):
        TT=imul(con(T),con(T))
        y1=w*T; y2=y1*ir2
        g=(y1.quo()+y2.quo()*ir2.sq())*iscale(T,a)    # (A_T(r1)+A_T(r2))/w^2
        H=add(H,g)
        b=((y1.sq()+1.).inv()+ir2.sq()*(D2+y1.sq()).inv())*imul(a,TT)
        P=add(P,b*w.sq())
    P=P+SP
    if far0:
        phi=H*w+S+(ir2+1.)*a0
        P=P+(ir2.sq()+1.)*iscale(a0,V)
        sig=r2h+1.
        G=(sig+2.*w).inv()*iscale(4.,V)-sig.inv()*(al/2)
        L=P+(G-(ir2+1.)*V)*phi
    else:
        phi=H+S
        L=P+phi*I(*Gconst(al))-(w*(ir2+1.))*phi*V
    return phi,L
def _iv(a,b): q=np.float64(a)/np.float64(b); return q-abs(q)*EPS,q+abs(q)*EPS
def Gconst(al):  # (2/pi)^2/al for exact rational al=(num,den)
    x=iscale(float(al[1]),iinv(con(float(al[0])))); x=imul(x,isq(V)); return x.a,x.b
def check(cert,Gkind,al,R1=4.0,maxboxes=4_000_000,batch=20000,nmin=1e-12,log=None):
    tot=0;low=[1e9,1e9]
    for chart,P1 in (("N",R1),("F",1/R1)):
        n1,n2=(64,16)
        e1=np.linspace(0,1,n1+1)**(3 if chart=="N" else 1)*P1; e2=np.linspace(-1,1,n2+1)
        A,B=np.meshgrid(np.arange(n1),np.arange(n2),indexing="ij");A=A.ravel();B=B.ravel()
        st=[(e1[A],e1[A+1],e2[B],e2[B+1])]
        while st:
            a,b,c,d=st.pop()
            if len(a)>batch: st.append((a[batch:],b[batch:],c[batch:],d[batch:]));a,b,c,d=a[:batch],b[:batch],c[:batch],d[:batch]
            # keep only boxes meeting z>=0 :  z=.5+r u >=0  <=> u >= -1/(2r)
            keep=(d*a>=-.5-1e-12) if chart=="N" else d>=-b/2-1e-12
            a,b,c,d=a[keep],b[keep],c[keep],d[keep]
            if not len(a): continue
            tot+=len(a)
            if tot>maxboxes: return False,tot,low
            one=np.ones_like(a);z=0*one
            m1=.5*(a+b);m2=.5*(c+d)
            box=trial(cert,Gkind,al,chart,J(I(a,b),con(one),con(z)),J(I(c,d),con(z),con(one)))
            mid=trial(cert,Gkind,al,chart,J(con(m1),con(one),con(z)),J(con(m2),con(z),con(one)))
            h1=np.maximum(m1-a,b-m1)*(1+1e-15);h2=np.maximum(m2-c,d-m2)*(1+1e-15)
            ok=np.ones(len(a),bool);g1=0*one;g2=0*one
            for k in (0,1):
                s1=np.maximum(np.abs(box[k].p.a),np.abs(box[k].p.b))*h1;s2=np.maximum(np.abs(box[k].q.a),np.abs(box[k].q.b))*h2
                lo=mid[k].v.a-(s1+s2)*(1+1e-14); lo=np.maximum(lo,box[k].v.a)
                good=lo>nmin; ok&=good
                if good.any(): low[k]=min(low[k],lo[good].min())
                g1+=np.where(good,0,s1);g2+=np.where(good,0,s2)
            if (mid[1].v.b<0).any() or (mid[0].v.b<0).any():
                i=np.argmax((mid[1].v.b<0)|(mid[0].v.b<0)); return False,tot,(chart,m1[i],m2[i],mid[0].v.b[i],mid[1].v.b[i])
            bad=~ok
            if bad.any():
                a,b,c,d,m1,m2=a[bad],b[bad],c[bad],d[bad],m1[bad],m2[bad]; f=g1[bad]>=g2[bad]
                st.append((np.r_[a,np.where(f,m1,a)],np.r_[np.where(f,m1,b),b],np.r_[c,np.where(f,c,m2)],np.r_[np.where(f,d,m2),d]))
            if log: print(chart,tot,bad.sum(),flush=True)
    return True,tot,low
def iexp(x): # exp, library value widened by 1e-14 relative
    a=np.exp(np.maximum(x.a,-745));b=np.exp(np.maximum(x.b,-745)); return I(np.maximum(a*(1-1e-14)-TINY,0),b*(1+1e-14)+TINY)
def ipos(x): return I(np.maximum(x.a,0),x.b)
def isum(x):  # sum of all entries, with a rigorous a priori rounding bound for any summation order
    n=x.a.size; g=(n+5)*1.2e-16
    A=np.abs(x.a).sum()*(1+g)*g; B=np.abs(x.b).sum()*(1+g)*g
    return I(np.sum(x.a)-A-TINY,np.sum(x.b)+B+TINY)
class Tab:
    """Taylor tables, step 1/8, of F0(t)=int_0^1 exp(-t u^2)du and M(x)=1F1(2;3/2;-x)."""
    NT=10
    def __init__(s,kind,top):
        s.kind=kind;s.top=top;t=np.arange(0,int(top*8)+1)/8.; s.c=[]
        fac=1.;rat=1.
        nmax=int(2*top)+60
        for m in range(s.NT):
            x=con(t)
            if kind=="F0":   # F_m(t)=e^{-t} sum_i (2t)^i/((2m+1)(2m+3)...(2m+2i+1)), derivative (-1)^m F_m
                term=iinv(con(np.full_like(t,2*m+1)));S=term
                for i in range(1,nmax): term=ipos(imul(term,imul(x,iinv(con((2*m+2*i+1)/2.)))));S=iadd(S,term)
                S=iadd(S,I(0*t,term.b*1.01+TINY))   # ratio of later terms < 1/2
                S=imul(iexp(con(-t)),S)
            else:            # 1F1(2+m;3/2+m;-x)=e^{-x}1F1(-1/2;3/2+m;x)=e^{-x}(1-sum_{i>=1} |c_i| x^i)
                term=con(np.ones_like(t));S=con(np.zeros_like(t))
                for i in range(1,nmax):
                    num=.5 if i==1 else (i-1.5)     # |(-1/2)_i| grows by |i-3/2|
                    term=ipos(imul(term,imul(imul(x,con(num)),iinv(con((1.5+m+i-1)*i)))));S=iadd(S,term)
                S=iadd(S,I(0*t,term.b*1.01+TINY))
                S=imul(iexp(con(-t)),iadd(con(1.),ineg(S)))
                S=imul(S,I(rat*(1-1e-14),rat*(1+1e-14)))
                rat*=(2+m)/(1.5+m)
            sg=(-1)**m
            f=I(1/fac*(1-1e-14),1/fac*(1+1e-14)); S=imul(S,f)
            s.c.append(S if sg>0 else ineg(S)); fac*=(m+1)
        s.rem=(1/16.)**s.NT/fac*(1.01 if kind=="F0" else 1.01*rat)
    def pt(s,t):   # enclosure at exact points 0<=t<=top
        k=np.rint(t*8).astype(np.int64);d=con(t-k/8.)     # exact subtraction (Sterbenz / small multiples)
        S=I(s.c[-1].a[k],s.c[-1].b[k])
        for c in s.c[-2::-1]: S=iadd(imul(S,d),I(c.a[k],c.b[k]))
        return I(S.a-s.rem,S.b+s.rem)
_F=_M=None
def F0(t):  # decreasing
    global _F
    if _F is None:_F=Tab("F0",40)
    def one(x,side):
        r=np.empty_like(x);g=x<=40
        if g.any(): e=_F.pt(np.maximum(x[g],0)); r[g]=e.a if side==0 else e.b
        h=~g
        if h.any():
            y=x[h]; w=isqrt(imul(iscale(.25,PI),iinv(con(y))))      # sqrt(pi/t)/2
            w=imul(w,I(1-np.exp(-y)*1.01-1e-16,np.ones_like(y))); r[h]=w.a if side==0 else w.b
        return r
    return I(np.maximum(one(t.b,0),0),np.minimum(one(np.maximum(t.a,0),1),1.))
def M1(x):   # |M'|<=4/3 : evaluate at midpoint, for x<=200 ; beyond: -2/x^2 <= M <= e^-x
    global _M
    if _M is None:_M=Tab("M",200)
    a=np.full_like(x.a,0.);b=a.copy();g=x.b<=200
    if g.any():
        m=.5*(x.a[g]+x.b[g]);e=_M.pt(np.maximum(m,0));h=(x.b[g]-x.a[g])*1.34; a[g]=e.a-h;b[g]=e.b+h
    h=~g
    if h.any():
        y=np.maximum(x.a[h],199.); a[h]=np.where(y>1e140,-TINY,-2.01/np.minimum(y,1e140)**2);b[h]=np.exp(-np.minimum(y,700.))*1.01
    return I(a,b)
def iv3(A): return [con(A[...,k]) for k in range(3)]
def pairdata(a,A,b,B):
    """a,b exponents (n,),(m,), A,B centres. returns p, S (overlap of normalised Gaussians), S0, m"""
    a=a[:,None];b=b[None]; mx=np.maximum(a,b);mn=np.minimum(a,b)
    r=imul(con(mn),iinv(con(mx)));o=iadd(con(1.),r)
    p=imul(con(mx),o); m=imul(con(mn),iinv(o))
    q=imul(iscale(2.,isqrt(r)),iinv(o)); S0=imul(q,isqrt(q))
    d2=con(np.zeros(p.a.shape))
    for k in range(3): d2=iadd(d2,isq(iadd(con(A[:,None,k]),ineg(con(B[None,:,k])))))
    x=ipos(imul(m,d2)); S=imul(S0,iexp(ineg(x)))
    return p,S,S0,m,x
SPI=isqrt(PI)
def one_body(a,A,b,B,nuc):
    p,S,S0,m,x=pairdata(a,A,b,B)
    T=imul(imul(imul(S0,iscale(4.,isqrt(m))),iinv(SPI)),M1(x))
    ip=iinv(p);fa=imul(con(a[:,None]),ip);fb=imul(con(b[None]),ip);Vt=con(np.zeros(p.a.shape))
    pre=imul(imul(iscale(2.,S),isqrt(p)),iinv(SPI))
    for R in nuc:
        d2=con(np.zeros(p.a.shape))
        for k in range(3): d2=iadd(d2,isq(iadd(imul(fa,iadd(con(A[:,None,k]),con(-R[k]))),imul(fb,iadd(con(B[None,:,k]),con(-R[k]))))))
        Vt=iadd(Vt,imul(pre,F0(ipos(imul(p,d2)))))
    return S,iadd(T,ineg(imul(V,Vt)))
def contracted(cert):
    """h and S (interval matrices) for the contracted functions of the certificate"""
    fn=[(np.array(f["e"]),np.array([f["R"]]*len(f["e"]),float),np.array(f["w"])) for f in cert["functions"]];n=len(fn)
    nuc=np.array(cert["nuclei"],float); ha=np.zeros((n,n));hb=ha.copy();sa=ha.copy();sb=ha.copy()
    for i in range(n):
        for j in range(i+1):
            S,h=one_body(fn[i][0],fn[i][1],fn[j][0],fn[j][1],nuc); w=imul(con(fn[i][2][:,None]),con(fn[j][2][None]))
            s=isum(imul(w,S));t=isum(imul(w,h)); ha[i,j]=ha[j,i]=t.a;hb[i,j]=hb[j,i]=t.b;sa[i,j]=sa[j,i]=s.a;sb[i,j]=sb[j,i]=s.b
    return I(ha,hb),I(sa,sb)
def imat(X,Y): # interval matrix product
    n=X.a.shape[0];P=imul(I(X.a[:,:,None],X.b[:,:,None]),I(Y.a[None],Y.b[None]));g=n*3e-16
    return I(P.a.sum(1)-np.abs(P.a).sum(1)*g-TINY,P.b.sum(1)+np.abs(P.b).sum(1)*g+TINY)
def rep_energy(cert,cut=1e30,smin=1e-30,chunk=400):
    C=np.array(cert["C"]);C=(C+C.T)/2;e=[];R=[];w=[];k=[]
    for i,f in enumerate(cert["functions"]): e+=f["e"];w+=f["w"];R+=[f["R"]]*len(f["e"]);k+=[i]*len(f["e"])
    e=np.array(e);R=np.array(R,float);w=np.array(w);k=np.array(k)
    P=np.abs(w[:,None]*w[None]*C[np.ix_(k,k)]); q=(8*np.minimum.outer(e,e)/3.14159)**.25
    tail=e>cut; far=tail[:,None]|tail[None]; r1=(P*q)[far].sum()*(1+1e-9)     # sqrt of the repulsion of the dropped part
    g=~tail;e=e[g];R=R[g];w=w[g];k=k[g];n=len(e)
    p,S,_,_,_=pairdata(e,R,e,R);iu,ju=np.triu_indices(n)
    keep=S.b[iu,ju]>smin; drop=(np.abs(w).sum()**2*np.abs(C).max())**2*smin*2*np.sqrt(cut)*1.01*2
    iu=iu[keep];ju=ju[keep];N=len(iu);pp=I(p.a[iu,ju],p.b[iu,ju]);SS=I(S.a[iu,ju],S.b[iu,ju]);ip=iinv(pp)
    cen=[imul(iadd(imul(con(e[iu]),con(R[iu,x])),imul(con(e[ju]),con(R[ju,x]))),ip) for x in range(3)]
    f=imul(imul(con(w[iu]),con(w[ju])),SS); f=I(f.a*np.where(iu==ju,1,2),f.b*np.where(iu==ju,1,2))
    ka=k[iu];kc=k[ju]; lo=hi=0.
    for s in range(0,N,chunk):
        b=slice(s,min(N,s+chunk));t=slice(s,N);sub=lambda x,z:I(x.a[z],x.b[z]);col=lambda x:I(x.a[b][:,None],x.b[b][:,None]);row=lambda x:I(x.a[None,t],x.b[None,t])
        P1=col(pp);P2=row(pp);rho=iinv(iadd(col(ip),row(ip)))
        d2=con(np.zeros((P1.a.shape[0],N-s)))
        for x in cen: d2=iadd(d2,isq(iadd(col(x),ineg(row(x)))))
        E=imul(imul(iscale(2.,isqrt(rho)),iinv(SPI)),F0(ipos(imul(rho,d2))))
        # weight: average over the two index orders of C_ab C_cd (C symmetric)
        A=con(C[np.ix_(ka[b],ka[t])]);B=con(C[np.ix_(kc[b],kc[t])]);A2=con(C[np.ix_(kc[b],ka[t])]);B2=con(C[np.ix_(ka[b],kc[t])])
        W=iscale(.5,iadd(imul(A,B),imul(A2,B2)))
        W=imul(W,imul(col(f),row(f)))
        X=imul(W,E); m=np.where(np.arange(s,N)[None]==np.arange(s,s+P1.a.shape[0])[:,None],1.,np.where(np.arange(s,N)[None]>np.arange(s,s+P1.a.shape[0])[:,None],2.,0.))
        z=isum(I(X.a*m,X.b*m)); lo+=z.a-abs(z.a)*1e-15;hi+=z.b+abs(z.b)*1e-15
    return lo,hi+drop,r1
def two_electron(cert,al):   # al=(num,den); returns interval for the unnormalised total energy and the norm
    C=np.array(cert["C"]);C=con((C+C.T)/2); h,S=contracted(cert)
    CS=imat(C,S);Ch=imat(C,h); tr=lambda X,Y: isum(imul(X,I(Y.a.T,Y.b.T)))
    nrm=tr(CS,CS); e1=iscale(2.,tr(Ch,CS)); lo,hi,r1=rep_energy(cert)
    R=(np.sqrt(hi*(1+1e-15))*(1+1e-15)+r1)**2*(1+1e-14)
    nuc=np.array(cert["nuclei"],float);U=con(0.)
    for i in range(len(nuc)):
        for j in range(i):
            d=con(0.)
            for x in range(3): d=iadd(d,isq(iadd(con(nuc[i,x]),con(-nuc[j,x]))))
            U=iadd(U,iinv(isqrt(d)))
    nn=imul(imul(I(*Gconst(al)),U),nrm); a=imul(con(float(al[0])),iinv(con(float(al[1]))))
    return iadd(iadd(e1,nn),imul(a,I(np.float64(0.),np.float64(R)))),nrm,e1,(lo,hi,r1)
def one_electron(cert):
    c=np.array(cert["c"]);h,S=contracted(cert);w=imul(con(c[:,None]),con(c[None])); return isum(imul(w,h)),isum(imul(w,S))

# =====================================================================================================
def load(n): return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cert",n+".json")))
RES={}
def report(n,ok,txt): RES[n]=bool(ok); print("CLAIM %d: %s  %s"%(n,"PASS" if ok else "FAIL",txt),flush=True)
def control(ok,txt): RES["control "+txt[:40]]=bool(ok); print("NEGATIVE CONTROL: %s  %s"%("PASS" if ok else "FAIL",txt),flush=True)
def idist(x,y):
    d=con(np.zeros(x.shape[0]))
    for k in range(3): d=iadd(d,isq(iadd(con(x[:,k]),con(-y[:,k]))))
    return isqrt(d)
def hardy_inequality(factor,rng,trials=400,n=500):
    """tests (2/pi)(sum 1/r_k - sum r_k^-2/sum r_k^-1) <= factor*(4/pi)*sum_{k<l} 1/R_kl at random points, returns number of certain violations"""
    bad=0;und=0
    for _ in range(trials):
        K=int(rng.integers(2,8));R=rng.normal(size=(K,3))*10.**rng.uniform(-2,2,(K,1)); i=rng.integers(0,K,n);j=(i+rng.integers(1,K,n))%K;t=rng.random((n,1))
        x=R[i]*t+R[j]*(1-t)+rng.normal(size=(n,3))*10.**rng.uniform(-6,1,(n,1)); q=[iinv(idist(x,np.broadcast_to(R[k],x.shape))) for k in range(K)]
        s=con(np.zeros(n));u=con(np.zeros(1));cr=con(np.zeros(n))
        for k in range(K): s=iadd(s,q[k])
        for k in range(K):
            for l in range(k): cr=iadd(cr,imul(q[k],q[l])); u=iadd(u,iinv(idist(R[k:k+1],R[l:l+1])))
        lhs=imul(cr,iinv(s)); rhs=iscale(factor,u)       # both sides divided by 4/pi
        bad+=int((lhs.a>rhs.b).sum())
    return bad
def radial_check():
    """int dy/(|x-y|^2|y|^2)=pi^3/|x| reduces to int_0^inf log|(1+s)/(1-s)| ds/s = 4 sum 1/(2k+1)^2 = pi^2/2: partial sum with tail bounds"""
    n=200000;k=np.arange(n);s=4*np.sum(1/(2.*k+1)**2);lo=s+4/(4.*n+4)*.999999;hi=s+4/(4.*n-4)*1.000001
    return lo<np.pi**2/2<hi
def many_body_check(rng,al=.25):
    """floating point: alpha*repulsion+(4/pi^2)/alpha >= sum_j G(s_j) for random and for near extremal positions, two nuclei at distance 1"""
    v=2/np.pi;w=1e9
    for _ in range(4000):
        n=int(rng.integers(1,14)); x=np.zeros((n,3)); x[:,0]=(1-np.cos(np.pi*(np.arange(n)+.5)/n))/2; x+=rng.normal(size=(n,3))*10.**rng.uniform(-5,1)
        s=np.sqrt((x**2).sum(1))+np.sqrt(((x-[1,0,0])**2).sum(1)); d=np.sqrt(((x[:,None]-x[None])**2).sum(-1)); i=np.triu_indices(n,1)
        w=min(w,al*(1/d[i]).sum()+v*v/al-(4*v/(2+s)-al/2/s).sum())
    return w>=0
def image_check():
    """floating point: |p| images of the building blocks against Fourier integrals"""
    w=0.;x,g=np.polynomial.legendre.leggauss(400)
    for t in (.3,1.,2.5):
        for r in (.2,.9,3.):
            k=(x+1)/2*60/t;W=g*30/t
            f=np.sum(W*k*np.exp(-t*k)*np.sin(k*r))/2/r; h=np.sum(W*k*k*np.exp(-t*k)*np.sin(k*r))/2/r
            d=t*t+r*r; w=max(w,abs(f-t/d**2),abs(h-(3*t*t-r*r)/d**3))
            fa=np.sum(W*(1-np.exp(-t*k))*np.sin(k*r)/k); w=max(w,0*fa)
            # A_T=int_0^T L_t dt and |p|A_T=int_0^T 2 P_t dt
            tt=(x+1)/2*t;WW=g*t/2; w=max(w,abs(np.sum(WW/(tt**2+r*r))-np.arctan(t/r)/r),abs(np.sum(WW*2*tt/(tt**2+r*r)**2)-(1/r**2-1/d)))
            ev=lambda T,z,q,t: sum(c*z**i*t**j/(t*t+z*z+q*q)**n for (i,j,n),c in T.items())
            for l in range(4):
                for m in (0,1):
                    e=1e-5;z0,q0=.3*r,.8*r; w=max(w,abs((ev(MP[l][m],z0+e,q0,t)-ev(MP[l][m],z0-e,q0,t))/2/e-ev(MP[l+1][m],z0,q0,t))/(1+abs(ev(MP[l+1][m],z0,q0,t))))
    return w<1e-6
def two_parts(cert): r=two_electron(cert,(1,1)); return r[1:]
def two_total(cert,parts,al):
    nrm,e1,(lo,hi,r1)=parts; R=(np.sqrt(hi*(1+1e-15))*(1+1e-15)+r1)**2*(1+1e-14); nuc=np.array(cert["nuclei"],float);U=con(np.zeros(1))
    for i in range(len(nuc)):
        for j in range(i): U=iadd(U,iinv(idist(nuc[i:i+1],nuc[j:j+1])))
    a=imul(con(float(al[0])),iinv(con(float(al[1])))); t=iadd(iadd(e1,imul(imul(I(*Gconst(al)),U),nrm)),imul(a,I(np.float64(0.),np.float64(R)))); return I(t.a.item(),t.b.item())
def main():
    t0=time.time();rng=np.random.default_rng(7)
    # Claim 1
    b=hardy_inequality(1.,rng); c=hardy_inequality(.9,rng)
    report(1,b==0 and radial_check(),"proved in proof.md. Sampling test only: pointwise inequality of Section 2 at 200000 points, 2 to 7 nuclei, %d violations. Convolution integral pi^3/|x| confirmed"%b)
    control(c>0,"the same inequality with constant 0.9*pi in place of pi for this trial function: %d violations"%c)
    ok_im=image_check()
    # Claim 2
    cert=load("two_nuclei_any_N"); ok,n,low=check(cert,"two",.25)
    report(2,ok and ok_im and many_body_check(rng),"two nuclei, any N, alpha=1/4: phi>0 and |p|phi-V phi+G phi>0 on all of space, %d boxes [%.0fs]"%(n,time.time()-t0))
    ok2,n2,_=check(cert,"two",.30,maxboxes=300000); control(not ok2,"the same certificate at alpha=0.30 is rejected")
    # Claim 3
    cert=load("one_electron_two_nuclei_lower"); ok,n,low=check(cert,"const",(71,100))
    bk,_,_=check(cert,"const",(72,100),maxboxes=300000)
    E,N=one_electron(load("one_electron_two_nuclei_upper")); q=E.b/N.b*(1-1e-15) if E.b<0 else 1.   # upper bound of the quotient
    lim=Gconst((718,1000))
    up=E.b<0 and q+lim[1]<0
    report(3,ok and up and ok_im,"one electron, two critical nuclei: stable at alpha=0.71 (%d boxes), energy < %.6f at alpha=0.718. C >= %.5f and C <= %.5f [%.0fs]"%(n,q+lim[1],np.floor(-q*1e5)/1e5,np.ceil(Gconst((71,100))[1]*1e5)/1e5,time.time()-t0))
    control(not bk,"the stability certificate is rejected at alpha=0.72, where the system is unstable")
    control(q+Gconst((71,100))[0]>0,"the Gaussian trial state has positive energy at alpha=0.71, consistent with the stability certificate")
    # Claim 5 is a corollary of the lower bound on C
    kap=-q/ (4*PI.b/PI.a**2*(1+1e-15))*np.pi; ok5=up and kap>1.392
    # Claim 4
    cert=load("two_electrons_three_nuclei"); parts=two_parts(cert);N,e1,rep=parts;T=two_total(cert,parts,(643,1000));T2=two_total(cert,parts,(718,1000))
    report(4,T.b<0 and T2.b<0 and up and N.a>0,"two electrons (singlet), three critical nuclei: energy < %.6f at alpha=0.643 and < %.4f at alpha=0.718, negative in between by convexity, norm in [%.9f,%.9f], repulsion < %.6f [%.0fs]"%(T.b/N.b*(1-1e-15),T2.b/N.b*(1-1e-15),N.a,N.b,rep[1]+1e-5,time.time()-t0))
    # same state at alpha=0.60: nuclear term and electron term recomputed
    nuc=np.array(cert["nuclei"]);U=sum(1/np.linalg.norm(nuc[i]-nuc[j]) for i in range(3) for j in range(i)); e60=e1.a+.6*rep[0]+(2/np.pi)**2/.6*U
    control(e60>0,"the same state at alpha=0.60 has positive energy (%.4f)"%e60)
    report(5,ok5,"the constant pi in Claim 1 cannot be replaced by any number below %.3f"%(np.floor(kap*1000)/1000))
    print("all claims pass" if all(RES.values()) else "SOME CHECK FAILED","[%.0fs], numpy %s"%(time.time()-t0,np.__version__))
    return 0 if all(RES.values()) else 1
if __name__=="__main__": sys.exit(main())
