import numpy as np
E16=2.3e-16
def dn(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)
class IV:
    __slots__=('l','h');__array_priority__=100
    def __init__(s,l,h=None): s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=iv(b);return IV(dn(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return IV(-a.h,-a.l)
    def __sub__(a,b): return a+(-iv(b))
    def __rsub__(a,b): return iv(b)+(-a)
    def __mul__(a,b):
        b=iv(b);p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return IV(dn(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def inv(a):
        assert np.all((a.l>0)|(a.h<0));return IV(dn(1/a.h),up(1/a.l))
    def __truediv__(a,b): return a*iv(b).inv()
    def __rtruediv__(a,b): return iv(b)*a.inv()
    def sqrt(a): assert np.all(a.l>=0);return IV(np.maximum(dn(np.sqrt(a.l)),0),up(np.sqrt(a.h)))
    def sq(a): b=a*a;return IV(np.maximum(b.l,0),b.h)
    def __getitem__(a,k): return IV(a.l[k],a.h[k])
    def sum(a,ax):
        n=a.l.shape[ax];m=np.maximum(np.abs(a.l),np.abs(a.h)).sum(ax)*((n+4)*E16)+1e-300;return IV(dn(a.l.sum(ax)-m),up(a.h.sum(ax)+m))
    def abs(a): return np.maximum(np.abs(a.l),np.abs(a.h))
def iv(x): return x if isinstance(x,IV) else IV(x)
class J:
    """value, first and second derivative in rho, as intervals"""
    __slots__=('v','d','e');__array_priority__=200
    def __init__(s,v,d=0.,e=0.): s.v,s.d,s.e=iv(v),iv(d),iv(e)
    def __add__(a,b): b=jt(b);return J(a.v+b.v,a.d+b.d,a.e+b.e)
    __radd__=__add__
    def __neg__(a): return J(-a.v,-a.d,-a.e)
    def __sub__(a,b): return a+(-jt(b))
    def __rsub__(a,b): return jt(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J): b=iv(b);return J(a.v*b,a.d*b,a.e*b)
        return J(a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+2.*(a.d*b.d)+a.v*b.e)
    __rmul__=__mul__
    def inv(a): i=a.v.inv();i2=i*i;d=-(a.d*i2);return J(i,d,-(a.e*i2)+2.*(a.d.sq()*(i2*i)))
    def __truediv__(a,b): return a*(b.inv() if isinstance(b,J) else iv(b).inv())
    def __rtruediv__(a,b): return jt(b)*a.inv()
    def sqrt(a): s=a.v.sqrt();h=(2.*s).inv();d=a.d*h;return J(s,d,(a.e-2.*d.sq())*h)
    def sq(a): return J(a.v.sq(),2.*(a.v*a.d),2.*(a.d.sq()+a.v*a.e))
    def __getitem__(a,k): return J(a.v[k],a.d[k],a.e[k])
    def sum(a,ax): return J(a.v.sum(ax),a.d.sum(ax),a.e.sum(ax))
def jt(x): return x if isinstance(x,J) else J(x,np.zeros(np.shape(iv(x).l)),np.zeros(np.shape(iv(x).l)))
def full(x,shape):
    g=lambda z:np.broadcast_to(z,shape)
    return J(IV(g(x.v.l),g(x.v.h)),IV(g(x.d.l),g(x.d.h)),IV(g(x.e.l),g(x.e.h)))
class Grid:
    """cos and sin of the nodes theta_0=0<...<theta_{4N}=360 degrees from tau_i=tan(theta_i), i<N"""
    def __init__(q,tau):
        tau=np.asarray(tau,float);N=q.N=len(tau);assert tau[0]==0 and np.all(np.diff(tau)>0);q.tau=tau
        cs=(1.+IV(tau).sq()).sqrt().inv();sn=IV(tau)*cs;cs.l[0]=cs.h[0]=1.;sn.l[0]=sn.h[0]=0.
        f=lambda *z:IV(np.concatenate([w.l for w in z]),np.concatenate([w.h for w in z]))
        q.co=f(cs,-sn,-cs,sn,cs[:1]);q.si=f(sn,cs,-sn,-cs,sn[:1])
        i=np.arange(4*N);q.sd=q.sinab(i+1,i);q.cd=q.cosab(i+1,i);assert np.all(q.sd.l>0) and np.all(q.cd.l>0)
    def cosab(q,a,b): return q.co[a]*q.co[b]+q.si[a]*q.si[b]
    def sinab(q,a,b): return q.si[a]*q.co[b]-q.co[a]*q.si[b]
class Quant:
    """kernel quantities; rho = jet with interval value.  M = number of pieces per cell in the triangle masses"""
    def __init__(q,g,r0,r1,M):
        N=g.N;n2=2*N;n4=4*N;rho=J(IV(r0,r1),1.,0.);c=(1.+rho.sq()).sqrt().inv();s=rho*c;c2,s2,cs=c.sq(),s.sq(),c*s
        P=(c2*g.co.sq()+s2*g.si.sq()).sqrt();idx=(np.arange(n4+1)+N)%n4;Q=P[idx];h=(c2-s2)*(g.co*g.si);gP=-h/P   # h=<Tu,Tw>, T=diag(s,c)
        i=np.arange(n4);Pi,Pj,Qi,Qj=P[i],P[i+1],Q[i],Q[i+1];PP=Pi*Pj;QQ=Qi*Qj;X=Pi*Qj-Qi*Pj
        sa=cs*g.sd/PP;da=c2*(g.co[i]*g.co[i+1])+s2*(g.si[i]*g.si[i+1]);ta=cs*g.sd/(PP+da)          # tan(half alpha gap)
        sb=(PP+QQ)*g.sd+X*g.cd;cb=(PP+QQ)*g.cd-X*g.sd;tb=sb/(1.+cb)
        a=np.arange(n2)[:,None,None,None];d=np.arange(-N,N)[None,:,None,None];e=np.arange(2)[None,None,:,None];f=np.arange(2)[None,None,None]
        A,B=np.broadcast_arrays(a+e,(a+d+f)%n4);Kh=cs/P[A]*(P[B]*g.cosab(A,B)+Q[B]*g.sinab(A,B))
        A0,B0=np.broadcast_arrays(a+0*e,(a+d)%n4+0*f);A0=np.broadcast_to(A0,Kh.v.l.shape);B0=np.broadcast_to(B0,Kh.v.l.shape)
        q.kb=.25*(ta[A0]*tb[B0]*Kh)           # s cell i+d, d=-N..N-1 stored at d+N
        q.g,q.M=g,M;i=np.arange(n2);omca,omcb=(sa*ta)[i],sb*tb;q.pre=.25*(omca*P[i+1]),.25*(omca*P[i])
        q.sg=(P[i+1],Q[i+1],h[i+1]),(P[i],Q[i],-h[i]);q.cs=cs;q.N=N
        # one-sided data for the ratios
        sd,cd=g.sd[i],g.cd[i]
        def rat(p0,q0,h0,qe,pref): return (pref*(p0+h0/q0)).v.h,(pref*(p0+(q0*cd-qe)/sd)).v.l
        q.m=rat(P[i+1],Q[i+1],h[i+1],Q[i],q.pre[0]);q.mf=rat(P[i],Q[i],-h[i],Q[i+1],q.pre[1])
        vh=P*Q+h;bx=P*g.co-Q*g.si;by=P*g.si+Q*g.co;dv=(c2.sq()-s2.sq())*(bx*by)
        Fm=lambda a,b:P[b]*(P[a]*g.cosab(b,a)+gP[a]*g.sinab(b,a))+Q[b]*(gP[a]*g.cosab(b,a)-P[a]*g.sinab(b,a))   # F(a_a,b_b)
        q.n=(.25*(omcb[i]*(Fm(i,i)-dv[i]/vh[i]))).v.h,(.25*(omcb[i]*(Fm(i,i)+(vh[i]*cb[i]-vh[i+1])/sb[i]))).v.l
        j=i+N;F1=-Fm(i+1,j+1);u=(.25*(omcb[j]*(F1+dv[j+1]/vh[j+1]))).v.h;l=(.25*(omcb[j]*(F1+(vh[j+1]*cb[j]-vh[j])/sb[j]))).v.l;q.nf=np.roll(u,N),np.roll(l,N)
        # sign of K on the triangles
        assert np.all(up(sd.h*np.maximum(Q.v.h[i],Q.v.h[i+1]))<dn(cd.l*np.minimum(P.v.l[i],P.v.l[i+1]))),'triangle sign'
    def tri(q,k,jets):
        """triangle masses mu (k=0) or mu' (k=1). jets=False: Abel sums (value only). jets=True: interval quadrature with derivatives"""
        g,M=q.g,q.M;n2=2*q.N;p,qv,h=q.sg[k];pref=q.pre[k];i=np.arange(n2);tn=g.sd[i]/g.cd[i];z=lambda x:x[:,None]
        x=np.linspace(0,1,M+1)[None]*(tn.l*(1-1e-15))[:,None];xh=x.copy();x[:,-1]=tn.l;xh[:,-1]=tn.h
        if jets: X=IV(x[:,:-1],xh[:,1:])
        else: X=IV(x,xh)
        r1=(1.+X.sq()).sqrt().inv();sx=X*r1;p,qv,h,pref=z(p),z(qv),z(h),z(pref);q2=qv.sq()*r1.sq()-2.*(h*(sx*r1))+p.sq()*sx.sq();q1=q2.sqrt();p1=(1.-q2).sqrt()
        G=p+(2.*(h*r1)-p.sq()*sx)/(qv*r1+q1)
        if not jets:
            rho=(pref*G).v;sa=(z_(q.cs)*sx/(p*p1)).v;s2=sa.sq();C=s2/(1.+(1.-s2).sqrt());dC=C[:,1:]-C[:,:-1];dC=IV(np.maximum(dC.l,0),dC.h);tot=C[:,-1]
            return IV(((rho[:,1:]*dC).sum(1)/tot).l,((rho[:,:-1]*dC).sum(1)/tot).h)
        # density of m in t: 1/4 A sin(d) G with A=c^2 s^2/P^3 ; dt = d(tan d)/(1+tan^2 d)
        w=(IV(xh[:,1:])-IV(x[:,:-1]));w=IV(np.maximum(w.l,0),w.h);m=.25*(z_(q.cs).sq()/(p1.sq()*p1)*G*sx*r1.sq())*w
        return m.sum(1)
def z_(x): return x
