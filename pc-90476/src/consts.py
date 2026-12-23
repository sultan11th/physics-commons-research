import numpy as np
a=np.pi/2
x,w=np.polynomial.legendre.leggauss(60); t=(x+1)/2; w=w/2
h=np.sin(a*t)+np.cos(a*t)-1; rho=1-2/np.pi
# lambda quadrature by lam=exp(s)
ls=np.linspace(-9,9,1500); dl=(ls[1]-ls[0])
def green(l,x,T): # cosh(l(T/2-x))/(2l sinh(lT/2)), minus 1/(l^2 T)
    return (np.exp(-l*x)+np.exp(-l*(T-x)))/(2*l*(1-np.exp(-l*T)))
print("T  M gamma beta J K S K+S 4Mrho 2M-gam")
for T in (1.0001,1.05,1.1,1.25,1.5,2,3,5,10,25,1000):
    B=T-1; acc=np.zeros(5)
    for s in ls:
        l=np.exp(s); c=(w*h*green(l,t,T)).sum(); C=l*l*c
        # potential by splitting integration
        def V(p):
            y1=p*t; y2=p+(1-p)*t; H=lambda z:np.sin(a*z)+np.cos(a*z)-1
            return p*(w*H(y1)*green(l,p-y1,T)).sum()+(1-p)*(w*H(y2)*green(l,y2-p,T)).sum()-c
        v=np.array([V(p) for p in t]); M=V(.5)
        p_=l*B/2
        beta=(C/l*np.tanh(p_))**2
        S=2*C*C/l**3*(np.tanh(p_)-p_/np.cosh(min(p_,300))**2)
        J=(w*(h-C)*v).sum(); g=2*(w*a*np.cos(a*t)*v).sum()
        acc+=np.array([M,g,beta,J,S])*l*dl
    M,g,be,J,S=acc;K=be+g-J
    print("%8.3f"%T,*["%.4f"%z for z in (M,g,be,J,K,S,K+S,4*M*rho,2*M-g)])
