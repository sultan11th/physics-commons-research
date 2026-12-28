import numpy as np
from scipy.special import betainc, beta
def setup(d,n=4000):
    # nodes in x: a = via logit grid to resolve tails
    b=1/(d-1)
    from numpy.polynomial.legendre import leggauss
    # logistic variable z=log(c/a) , a=1/(1+e^z)
    zz=np.linspace(0,60+0*d,200001)
    a=1/(1+np.exp(zz)); c=1-a
    N=a**(1+b)+c**(1+b)
    w=N**(1-d); gam=(c**b-a**b)/(2*N)
    # weight (ac)^{d/2-1} da, da=-ac dz
    W=(a*c)**(d/2)/( .25**(d/2))
    om=np.trapezoid(W*w,zz)/np.trapezoid(W,zz)
    # h = d/(2 (ac)^{d/2}) int_0^a (ac)^{d/2-1}(om-w) ds = d/2 int_z^inf W(om-w)/W(z)
    f=(om-w)
    # stable backward recursion
    dz=zz[1]-zz[0]
    h=np.zeros_like(zz); h[-1]=om-1
    lac=np.log(a*c)
    r=np.exp(d/2*(lac[1:]-lac[:-1]))
    H=2/d*h[-1]
    out=np.zeros_like(zz); out[-1]=H
    for i in range(len(zz)-2,-1,-1):
        H=H*r[i]+dz*.5*(f[i]+r[i]*f[i+1]); out[i]=H
    h=out*d/2
    hp=(om-w-(1-2*a)*h)*d/(2*a*c)
    return a,c,w,gam,om,h,hp
if __name__=="__main__":
    print("d om kmin(1+k) d/2 | M1 reg1 max logM*d | S | reg2 min logM*d, logom*d, max(ch)-(om-1)")
    for d in [3,4,5,6,7,8,9,10,12,15,20,30,50,100,300,1000,3000]:
        a,c,w,g,om,h,hp=setup(d)
        k1=(d-1)/om*np.max(c*h)
        den=1-4*d*(d-2)*a*c*g**2
        G=np.abs(hp-2*d*g*h)
        S=(d-1)/d*np.max(G**2*(a*c)**2/den)
        dl=np.linspace(0,np.log(om),200001)[1:]
        r1=k1*(-np.expm1(-2*dl/d))<= -np.expm1(-dl)
        r2=om*(-np.expm1(-dl))>=2*np.sqrt(S*(d-1)/d*(-np.expm1(-2*dl/d)))
        m1=dl[np.argmin(r1)] if not r1.all() else dl[-1]
        m2=dl[np.argmax(r2)] if r2.any() else 9e9
        print(d,round(om,5),round(k1,4),d/2,'|',round(m1*d,4),'|',round(S,5),round(min(den),3),'|',round(m2*d,4),r2[-1],round(np.log(om)*d,3),np.max(c*h)-om+1, np.max(hp-0*h), np.min(G))
