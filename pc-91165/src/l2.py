# L2 surrogate of Omega: Omega2^-2 = g^T (K K^T + eps^2)^-1 g with Gauss-Legendre nodes. args: x0 x1 b0 b1 N digits e...
import gmpy2 as G, sys
from gmpy2 import mpfr
x0,x1,b0,b1=map(str,sys.argv[1:5]); N=int(sys.argv[5]); es=[int(v) for v in sys.argv[6:]]
def frac(s):
    p=s.split('/'); return mpfr(p[0])/mpfr(p[1]) if len(p)>1 else mpfr(p[0])
E0=max(es); G.get_context().precision=int((3*E0+60)*3.33); pi=G.const_pi()
def gl():
    Z=[]
    for i in range(1,N+1):
        z=G.cos(pi*(i-mpfr(1)/4)/(N+mpfr(1)/2))
        for _ in range(40):
            p0,p1=mpfr(1),z
            for j in range(2,N+1): p0,p1=p1,((2*j-1)*z*p1-(j-1)*p0)/j
            dp=N*(z*p1-p0)/(z*z-1); dz=p1/dp; z-=dz
            if dz==0 or abs(dz)<mpfr(10)**(-(1.6*E0+30)): break
        Z.append((z,2/((1-z*z)*dp*dp)))
    return Z
Z=gl()
def m(a,b): return [((a+b)/2+(b-a)/2*z,(b-a)/2*w) for z,w in Z]
X=m(frac(x0),frac(x1)); B=m(frac(b0),frac(b1))
K=[[G.sqrt(wx*wb)*b*x/G.expm1(b*x) for b,wb in B] for x,wx in X]
g=[G.sqrt(wx)*G.exp(x)/G.expm1(x)**2 for x,wx in X]
M0=[[sum(map(G.mul,K[i],K[j])) for j in range(i+1)] for i in range(N)]
out=[]
for e in es:
    M=[r[:] for r in M0]; y=[]
    for i in range(N):
        M[i][i]+=mpfr(10)**(-2*e); Li=M[i]
        for j in range(i):
            Lj=M[j]; Li[j]=(Li[j]-sum(map(G.mul,Li[:j],Lj[:j])))/Lj[j]
        Li[i]=G.sqrt(Li[i]-sum(v*v for v in Li[:i])); y.append((g[i]-sum(map(G.mul,Li[:i],y)))/Li[i])
    out.append((e,float(-G.log10(sum(v*v for v in y))/2)))
print('bands',x0,x1,b0,b1,'N',N)
import math
for k,(e,v) in enumerate(out):
    s=''
    if k:
        e0,v0=out[k-1]; s='slope %.5f slope+dlogl/dl %.5f'%((v-v0)/(e0-e),(v-v0)/(e0-e)+math.log(e/e0)/((e-e0)*math.log(10)))
    print(e,'%.4f'%v,s)
