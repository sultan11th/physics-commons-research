import numpy as np, mpmath as mp
from scipy.special import jv
m=lambda z:(z-np.sqrt(z*z-4))/2
def chi(k):
    c=2*np.cos(k); s=0*k
    n=np.arange(1,20001)[:,None]*2*np.pi
    return (2/(n-c+np.sqrt((n-c)**2-4))-2/(n+c+np.sqrt((n+c)**2-4))).sum(0)
def A(k): 
    s=np.sin(k); return 2*s/((.5+s)**2+(chi(k)-np.cos(k))**2)
# check g against series
k=np.array([.3,1.,2.]); q=0.999
n=np.arange(1,40000)
for kk in k:
    # g = sum z^n J1(2n)/n, z=sqrt(q) e^{-i 2cos k}
    z=np.sqrt(q)*np.exp(-2j*np.cos(kk)); g=1+np.sum(z**n*jv(1,2*n)/n)
    print(kk,g,.5+np.sin(kk)+1j*(chi(np.array([kk]))[0]-np.cos(kk)))
# H formula vs integral
for kk in (.2,1.,1.5):
    v=2*mp.sin(kk); I=-(v/mp.pi)*mp.quad(lambda t:mp.log(1-1/mp.sqrt(1+4*t*t))/(1+v*v*t*t),[0,.01,.1,1,10,100,mp.inf])
    print(kk,mp.exp(I),mp.sqrt(1+mp.sin(kk))*mp.exp(mp.quad(lambda t:mp.log(mp.cot(t/2)),[0,kk/100,kk])/mp.pi))
# Nystrom, graded Gauss: k=(pi/2) t^3
for M in (40,80,160):
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; w=w/2; kk=np.pi/2*t**3; W=w*3*t**2   # mean over (0,pi/2)
    L=np.array([float(mp.quad(lambda u:mp.log(mp.cot(u/2)),[0,a/1000,a/30,a])) for a in kk])
    H2=(1+np.sin(kk))*np.exp(2/np.pi*L); v=2*np.sin(kk)
    for nm,R in (("true",1-A(kk)),("G=1.5",None)):
        if R is None: G=1.5; l=G+1/G; R=1-2*v/(l+v)
        om=W*v*H2*R; K=.5/(v[:,None]+v[None]); phi=np.linalg.solve(np.eye(M)-K*om,np.ones(M))
        print(M,nm,"ell=%.10f"%(1+2/np.pi+.5*om@phi), "expected for control %.10f"%(1.5+1/1.5) if nm!="true" else "")
print("half-mean H=1?",0.5*W@np.sqrt(H2),"half-mean vH=sqrt2?",.5*W@(v*np.sqrt(H2)))
