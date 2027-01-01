# f1: (a) code vs closed form at 50 digits, (b) closed form vs direct integral with safe break points
import sys,random; sys.path.insert(0,'..'); import verify as v
from mpmath import mp,mpf,quad,ncdf,npdf,exp,log,sqrt
mp.dps=50; random.seed(5); R=random.uniform; A=[];B=[]
def closed(x,D,X): g=1+X*D; return ncdf(x/sqrt(D))+exp(-X*x*x/2/g)/sqrt(g)*ncdf(-x/sqrt(D*g))
def direct(x,D,X):
    # integrand on u<0 is a Gaussian with mean x/g and variance D/g
    g=1+X*D; s=sqrt(D/g); m=x/g; pts=sorted({p for p in [m+k*s for k in (-16,-8,-4,-2,0,2,4,8,16)] if p<0}|{mpf(0)}); 
    if len(pts)==1: pts=[-16*s,-4*s,-s,mpf(0)]
    return ncdf(x/sqrt(D))+quad(lambda u:npdf(u,x,sqrt(D))*exp(-X*u*u/2),pts)
for i in range(400):
    x,D,X=mpf(R(-14,14)),mpf(10**R(-2,.6)),mpf(10**R(-2,1.5)); c=closed(x,D,X); t=log(c)/X
    A.append((abs(float(t-mpf(float(v.f1(float(x),float(D),float(X)))))),float(x),float(D),float(X),float(t)))
    if i<80: B.append((abs(float(log(c)-log(direct(x,D,X)))),float(x),float(D),float(X),float(log(c))))
for n,L in (('(a) code vs closed form, abs',A),('(b) log closed vs log direct, abs',B)):
    L.sort(reverse=True); print(n); [print('   err %.2e  x %.3f D %.4f X %.4f  value %.4g'%q) for q in L[:4]]
print('(a) max relative error where |f1|>1e-12: %.2e'%max(a[0]/abs(a[4]) for a in A if abs(a[4])>1e-12))
