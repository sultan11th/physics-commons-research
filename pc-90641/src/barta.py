import numpy as np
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
