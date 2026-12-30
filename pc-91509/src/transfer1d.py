# 1D model of the transfer lemma: symbol xi^n (moments of degree < n vanish), K=[-1,1].
import mpmath as mp, sys
mp.mp.dps=40
def run(n,k,tau0,w,kT,r,dl,extra=60):
    # base measure: V(s)=exp(i n tau0 s - (n s/w)^2/2) on [-1,1], corrected to kill degree<n with Legendre projection
    N=2*n+80
    xs,ws=GL(N)
    V=[mp.expj(n*tau0*x)*mp.exp(-(n*x/w)**2/2) for x in xs]
    # Legendre values
    P0=[mp.mpf(1)]*N; P1=list(xs); cor=[mp.mpc(0)]*N
    for j in range(n):
        if j==0: P=P0
        elif j==1: P=P1
        else:
            P=[((2*j-1)*x*b-(j-1)*a)/j for x,a,b in zip(xs,P0,P1)]; P0,P1=P1,P
        c=sum(wi*v*p for wi,v,p in zip(ws,V,P))*(2*j+1)/2
        cor=[q+c*p for q,p in zip(cor,P)]
    S=[v-q for v,q in zip(V,cor)]
    tv=sum(wi*abs(s) for wi,s in zip(ws,S)); S=[s/tv for s in S]
    corr=sum(wi*abs(q) for wi,q in zip(ws,cor))/tv
    F=lambda z: sum(wi*s*mp.expj(-z*x) for wi,s,x in zip(ws,S,xs))
    M=k*n
    # c(s)=M/2pi int_{|z-tau0|<2r} e^{iMzs} Vhat(Mz)/F(nz)^k dz
    qz,qw=GL(int(1.5*float(4*r*k*n)/2*1.0)+extra)
    zs=[tau0+2*r*q for q in qz]
    H=[mp.sqrt(mp.pi/(kT*M))*mp.exp(-M*(z-tau0)**2/(4*kT))/F(n*z)**k for z in zs]
    c=lambda s: M/(2*mp.pi)*2*r*sum(q*h*mp.expj(M*z*s) for q,h,z in zip(qw,H,zs))
    out=max(abs(c(dl+(2-dl)*mp.mpf(i)/60)) for i in range(61))
    fmin=min(abs(F(n*z)) for z in zs)
    return corr,fmin,out,abs(c(0))
_c={}
def GL(N):
    if N not in _c:
        import numpy as np
        x,_=np.polynomial.legendre.leggauss(N); X=[];W=[]
        for a in x:
            a=mp.mpf(float(a))
            for _i in range(4):
                p0,p1=mp.mpf(1),a
                for j in range(2,N+1): p0,p1=p1,((2*j-1)*a*p1-(j-1)*p0)/j
                d=N*(a*p1-p0)/(a*a-1); a-=p1/d
            X.append(a); W.append(2/((1-a*a)*d*d))
        _c[N]=(X,W)
    return _c[N]
if __name__=='__main__':
    n,k,ex=map(int,sys.argv[1:4])
    a=run(n,k,mp.mpf('2.2'),mp.mpf(4),mp.mpf('0.5'),mp.mpf('0.35'),mp.mpf('0.25'),ex)
    print(n,k,ex,'corr,minF,sup|c| off centre,|c(0)|:',[mp.nstr(x,5) for x in a],'rate',mp.nstr(mp.log(a[2])/(n*k),5),flush=True)
