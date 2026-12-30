import numpy as np
from scipy.integrate import solve_ivp,cumulative_trapezoid
def disc(kp,l,n=401):
    de=1/3-kp;be=1-2*kp
    f=lambda x,r:r*np.sqrt(be-2*de/r)
    xp=solve_ivp(f,[0,l],[1.],dense_output=True,rtol=1e-10).sol;xm=solve_ivp(f,[0,-l],[1.],dense_output=True,rtol=1e-10).sol
    X=np.linspace(-l,l,n);r=np.where(X>=0,xp(np.maximum(X,0))[0],xm(np.minimum(X,0))[0]);return X,r,be-2*de/r
def test(kp,l,k,e,al):
    X,r,B=disc(kp,l)
    s=np.concatenate([np.exp(np.linspace(-60,-3,400)),np.linspace(np.exp(-3),l*.99999,3000)])
    z=1-(s/l)**2
    E=np.exp(k*s-al*(s/l)**2/z);Ep=E*(k-al*2*s/l**2/z**2)
    F=-cumulative_trapezoid((E)[::-1],np.log(s)[::-1],initial=0)[::-1]
    out=[]
    # sup consts in disc radius s
    Bs=np.array([[B[abs(X)<=q+l/200].min(),B[abs(X)<=q+l/200].max()] for q in s])
    bl,bh=Bs.T
    vx=np.maximum((1+bl)/(2*np.sqrt(bl)),(1+bh)/(2*np.sqrt(bh)))
    v=np.sqrt(vx**2+np.tan(s)**2);g=np.tan(s)/s
    a_hi=kp*(1+3*bl)/(2*bl);a_lo=kp*(1+3*bh)/(2*bh);w=(1-bl)/(4*bl)
    h=e*F
    b=np.minimum(a_lo*(1-h*h),a_hi*(1-h*h))/4+e/(2*s)*(Ep-v*E)-e*h*g*E-h**3*g*g*s*s/4
    sg=4*b/a_hi; a=1-h*g*g*s*s/a_lo
    tau=np.sqrt(np.maximum(sg,0)*np.maximum(a,0))
    m3=kp*((1+tau)-(3-tau)*w)-e*g*E
    i=sg.argmin();j=m3.argmin()
    return sg.min(),s[i],m3.min(),s[j],r[0],r[-1],(F+np.log(s))[0],F[400],w.max(),a.min(),(s*Ep/E).max()
if __name__=='__main__':
    for kp in(.3,):
     for l in(.8,1.,1.1):
      for k in(1.5,2,2.5,3):
       for al in (1,):
        for e in(.01,.02,.03): print(kp,l,k,al,e,' '.join('%.3g'%q for q in test(kp,l,k,e,al)))
