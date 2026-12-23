# trajectory integral T/L for k^2=exp(-2(r^2+d*b(r))/3), b a normalised bump on 1/2<r<2, d=0 is the Gaussian, units L/(144 pi^3); local constant a=3 not included. Orbits are bounded rosettes.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def bmp(r):   # b and its first two r-derivatives, max b = 1
    y=(r-1.25)/.75; m=abs(y)<.999; q=np.where(m,1-y*y,1.); b=np.where(m,np.exp(1-1/q),0.)
    f1=-2*y/q**2; f2=-2/q**2-8*y*y/q**3
    return b,b*f1/.75,b*(f1*f1+f2)/.75**2
def run(nr,nc,ns,eta=.06,R=6.,x0=.02,d=0.):
    if d==0: x,w=leggauss(nr); r=R*(x+1)/2; w=w*R/2
    else:
        x,w=leggauss(nr//3); E=(0,.5,2,R); r=np.concatenate([(p+q+(q-p)*x)/2 for p,q in zip(E,E[1:])]); w=np.concatenate([(q-p)/2*w for p,q in zip(E,E[1:])])
    c,wc=leggauss(nc)
    r=np.repeat(r,nc); c=np.tile(c,nr); ww=np.repeat(w,nc)*np.tile(wc,nr); s=np.sqrt(1-c*c)
    b,b1,b2=bmp(r) if d else (0*r,0*r,0*r); k=np.exp(-(r*r+d*b)/3)
    P=2*r+d*b1; g=-P/3*k*k/r; gr=k*k*(2*P*P/9-(2+d*b2)/3)   # accel = g*x, gr = d(accel)/dr
    pa=k*c*g*r; a2=(g*r)**2; paa=k*k*(c*c*gr+(1-c*c)*g)
    A=pa/k**2; B=(a2/4+paa/3)/k**2; c2=(3*A*A/8-B/2)/k
    t0=x0/(k*(1+r)); px,py=k*c,k*s; ax=g*r; jx=gr*px; jy=g*py
    Y=np.array([px*t0+ax*t0**2/2+jx*t0**3/6,py*t0+jy*t0**3/6,px+ax*t0+jx*t0**2/2,py+jy*t0**2/2,0*r,0*r,t0])
    def f(Y):
        X=r+Y[0]; q=X*X+Y[1]**2; rr=np.sqrt(q); bb=bmp(rr) if d else (0.,0.); kk=np.exp(-(q+d*bb[0])/3); D=np.sqrt(Y[0]**2+Y[1]**2); t=Y[6]
        T=(t<1e5)/(1/t+kk*(1+np.sqrt(q))+kk/D); G=-(2+(d*bb[1]/rr if d else 0.))/3*kk*kk*T
        return np.array([T*Y[2],T*Y[3],G*X,G*Y[1],T*(1/(t*t*D)-1/(k*t**3)),T/D,T])
    for i in range(ns):
        k1=f(Y);k2=f(Y+eta/2*k1);k3=f(Y+eta/2*k2);k4=f(Y+eta*k3);Y=Y+eta/6*(k1+2*k2+2*k3+k4)
    I=Y[4]+Y[5]/Y[6]**2-1/(2*k*Y[6]**2)+A/(2*k*t0)+c2*np.log(t0*k*k)   # tail: mean of 1/D times 1/t_end
    q=(r+Y[0])**2+Y[1]**2; en=abs((Y[2]**2+Y[3]**2)/np.exp(-2*(q+(d*bmp(np.sqrt(q))[0] if d else 0))/3)-1)
    Q=(ww*4*np.pi*r*r*k*2*np.pi*I).sum(); L=(ww/2*4*np.pi*r**2*(P/3)**2*k*k).sum()
    return -9/np.pi*Q/L, np.median(en), -9/np.pi*(ww*4*np.pi*r*r*k*2*np.pi*Y[5]/Y[6]**2).sum()/L
if __name__=="__main__":
    a=[int(q) for q in sys.argv[1:4]]; print(a,sys.argv[4:],run(*a,*[float(q) for q in sys.argv[4:]]),flush=True)
