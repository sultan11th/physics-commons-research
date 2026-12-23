import numpy as np
from barta import *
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
