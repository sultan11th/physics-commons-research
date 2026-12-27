# Exact pole-residue evaluation of the two kernels, high precision.
import mpmath as mp, sys
from fractions import Fraction as F
mp.mp.dps=60
def build(M,b=mp.mpf('0.2'),lam0=4):
    lam=[lam0+4*mp.log(mp.mpf(M)/j) for j in range(1,M+1)]
    sig=[]
    for j in range(1,M+1):
        p=F(1)
        for i in range(1,M+1):
            if i!=j: p*=F(i**4,i**4-j**4)
        sig.append(p)
    L=lam[0]; s=b/(19*L*L)
    at=[]
    for sg,l in zip(sig,lam):
        x=mp.mpf(sg.numerator)/sg.denominator
        at+=[(s*x,l),(-2*s*x,l+L),(s*x,l+2*L)]
    return L,s,sig,[(w,l) for w,l in at if w>0],[(-w,l) for w,l in at if w<0]
def kernel(rho):
    r0=sum(w for w,l in rho); r1=sum(w*l for w,l in rho); r2=sum(w*l*l for w,l in rho)
    al=1+r0; be=al-r1
    f=lambda z:(al*z+be)/(z*z+z+1)-sum(w/(z+l) for w,l in rho)
    df=lambda z: al/(z*z+z+1)-(al*z+be)*(2*z+1)/(z*z+z+1)**2+sum(w/(z+l)**2 for w,l in rho)
    ls=sorted(l for w,l in rho); 
    iv=[(-ls[0],mp.mpf(0))]+[(-ls[k+1],-ls[k]) for k in range(len(ls)-1)]+[(-ls[-1]-100,-ls[-1])]
    ker=[]
    for lo,hi in iv:
        a,c=lo,hi
        for _ in range(190):
            m=(a+c)/2
            if f(m)<0: a=m
            else: c=m
        z=(a+c)/2; ker.append((1/df(z),-z))
    return ker,1+r0-r1+r2,1/f(mp.mpf(0)),r2
if __name__=="__main__":
    for M in [1,2,3,5,8,12,20]:
        L,s,sig,r1,r0=build(M); k1,k01,G1,q1=kernel(r1); k0,k00,G0,q0=kernel(r0)
        d=k1+[(-w,l) for w,l in k0]
        gap=mp.sqrt(sum(a*c/(l+m) for a,l in d for c,m in d))
        env=max((1+t)**2*sum(w*mp.exp(-l*t) for w,l in k) for k in (k0,k1) for t in [mp.mpf(i)/20 for i in range(100)])
        print(M,'Lam',mp.nstr(L,5),'TV',float(sum(abs(x) for x in sig)),'minw',mp.nstr(min(w for w,l in k0+k1),3),'K(0)',mp.nstr(k01,6),mp.nstr(sum(w for w,l in k1)-k01,3),
          'Gam',mp.nstr(G1,5),mp.nstr(G0,5),'r2',mp.nstr(q1,4),mp.nstr(q0,4),'env',mp.nstr(env,5),'gap*sqrtLam',mp.nstr(gap*mp.sqrt(L),5),flush=True)
