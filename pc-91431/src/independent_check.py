# Floating point test of Theorem 2, sharing no code with verify.py. Random points, so a consistency test and not a proof.
import json, sys, numpy as np
from fractions import Fraction
from scipy.integrate import quad
C=json.load(open(sys.argv[1])); y=np.array([float(Fraction(s)) for s in C["y"]]); a=np.array(C["a"]+[0])/C["den"]; b=np.array(C["b"]+[0])/C["den"]; T=C["T"]/C["den"]; Y=y[-1]
def AB(v):
    i=np.minimum(np.digitize(v,y)-1,len(a)-1); t=v>=Y
    return np.where(t,T*Y/v,a[i]), np.where(t,0,b[i])
n=np.arange(1,20001,2.); rng=np.random.default_rng(11); top=0; topg=0
xs=np.r_[1.,1+1e-9,rng.uniform(1,1.1,1500),rng.uniform(1,3,2500),rng.uniform(3,60,1000),(y[:,None]/n[:12]).ravel()+1e-9,(3*y[:,None]/n[:24]).ravel()+1e-9]
xs=xs[xs>=1]
for x in xs:
    A,B=AB(n*x); q=n*x/3; Bq=np.where(q>=1,AB(np.maximum(q,1))[1],0)
    for th in np.r_[np.pi/2,np.pi/3,rng.uniform(0,np.pi,3)]:
        # worst phases: add coefficients per label first, then take moduli
        lab={}; s=np.sin(n*th)
        co=(A+B)/n*s
        m3=(n%3==0); j=(n[m3]/3).astype(int); np.add.at(co,(j-1)//2,Bq[m3]/2/n[m3]*s[m3])
        tot=np.abs(co).sum()+np.abs(Bq[~m3]/2/n[~m3]*s[~m3]).sum(); top=max(top,tot)
al=np.arcsin(1/y); L=2/np.pi*((al[:-1]-al[1:])@np.log(a[:-1]+b[:-1])+quad(lambda t:np.log(T*Y*np.sin(t)),0,al[-1])[0])
print("points",len(xs),"largest sampled sum",top,"log mean",L,"bound from samples",4/np.pi*top*np.exp(-L),"bound with constraint 1",4/np.pi*np.exp(-L))
