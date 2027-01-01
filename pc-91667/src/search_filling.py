import numpy as np, sys
from fractions import Fraction as Q
def setup(c,cp,a=Q(1,4),b=Q(3,5),pk=Q(13,10),p=Q(1,5)):
    k=p-cp/3                                     # [b,1]: r^2 psi'=-k-cp r^3/3
    kb=k+cp*b**3/3                               # -r^2psi' at b
    k2=kb-c*b**5/5                               # [a,b]: r^2psi'=-k2-c r^5/5
    mu=k2+c*a**5/5
    psb=1+k*(1/b-1)+cp*(1-b*b)/6
    A2=psb-k2/b+c*b**4/20                        # psi=A2+k2/r-c r^4/20
    psa=A2+k2/a-c*a**4/20; al=psa-mu/a
    return k,k2,A2,mu,al
def NF2(r,u,left,P,c,cp,a,b,pk):
    k,k2,A2,mu,al=P
    if left: de=pk/(b-a);e=(r-a)*de;s=c*r*r;ps=A2+k2/r-c*r**4/20;dp=-k2/r**2-c*r**3/5
    else: de=(1-pk)/(1-b);e=1+(r-1)*de;s=cp;ps=1+k*(1/r-1)+cp*(1-r*r)/6;dp=-k/r**2-cp*r/3
    F=2-r*r*e*u; q=2*r*e+r*r*de
    return 8*s*F*F-4*q*u*dp*F+2*ps*(-F*(2*e+r*de*u)-(q*q*u*u+4*r*r*e*e*u*(1-u))/4)
if __name__=='__main__':
    best=None
    u=np.linspace(0,1,101)[None,:]
    for b in (.5,.55,.6,.65):
      for pk in (1.1,1.2,1.3,1.4):
        a=.25; rl=np.linspace(a,b,141)[:,None]; rr=np.linspace(b,1,161)[:,None]
        for cp in np.arange(.28,.46,.01):
          for c in np.arange(1.2,3.6,.05):
            P=setup(c,cp,a,b,pk,.2); M=2*2**.5*P[3]*P[4]
            if M<.2 or (best and M<=best[0]): continue
            m=min(NF2(rl,u,True,P,c,cp,a,b,pk).min(),NF2(rr,u,False,P,c,cp,a,b,pk).min())
            if m>.02: best=(M,b,pk,round(cp,3),round(c,3),m,P[3],P[4])
    print(best)
