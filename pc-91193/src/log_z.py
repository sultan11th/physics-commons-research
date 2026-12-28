"""log Z_n(0)/n^2 from exact Gram determinants, see (2.1). python3 -I log_z.py TAU2 n1 n2 ...  (even n)"""
import sys,mpmath as mp,numpy as np
def gl(M):
    xs=[];ws=[]
    for i in range(1,M//2+1):
        x=mp.cos(mp.pi*(i-mp.mpf(1)/4)/(M+mp.mpf(1)/2)); last=False
        while True:
            p0,p1=mp.mpf(1),x
            for k in range(2,M+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=M*(x*p1-p0)/(x*x-1)
            if last: break
            dx=p1/dp; x-=dx; last=abs(dx)<mp.mpf(10)**(-mp.mp.dps*0.55)
        w=2/((1-x*x)*dp*dp); xs+=[x,-x]; ws+=[w,w]
    return xs,ws
def gram(sig2,n,dps,M):
    """Gram matrix of G_sigma*(r r^j 1_{|x|<1}), j=0..n, by Gauss-Legendre in the angle"""
    mp.mp.dps=dps; Sc=1<<int(dps*3.33); fx=lambda v:int(mp.nint(v*Sc)); xs,ws=gl(M)
    ph=[mp.pi/4*(1+x) for x in xs]; w=[mp.pi/4*v for v in ws]; Xs=[mp.sin(t) for t in ph]; Rr=[mp.cos(t) for t in ph]
    c=1/(4*mp.mpf(sig2)); pr=2*mp.sqrt(c/mp.pi); g=lambda z:mp.exp(-c*z*z)
    K=np.array([[fx(pr*(g(Xs[i]-Xs[k])+g(Xs[i]+Xs[k]))) for k in range(M)] for i in range(M)],dtype=object)
    F=np.empty((n+1,M),dtype=object); cur=[fx(w[k]*Rr[k]**2) for k in range(M)]; Ri=[fx(r) for r in Rr]
    for j in range(n+1): F[j]=cur; cur=[(u*v)//Sc for u,v in zip(cur,Ri)]
    H=(((F@K)//Sc)@F.T)//Sc
    return [[mp.mpf(int(H[i,j]))/Sc for j in range(n+1)] for i in range(n+1)]
T=mp.mpf(sys.argv[1])
for n in map(int,sys.argv[2:]):
    H=gram(T/n,n-1,int(n*(4.6+2*max(0,float(mp.log(T)))))+60,3*n+60); L=mp.mpf(0)
    for k in range(n):
        dd=H[k][k]; L+=mp.log(dd)
        for i in range(k+1,n):
            f=H[i][k]/dd
            for j in range(k,n): H[i][j]-=f*H[k][j]
    lz=L-n*mp.log(2)+2*mp.log(mp.factorial(n)); print(n,mp.nstr(lz/n**2,10),flush=True)
