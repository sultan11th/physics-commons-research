import numpy as np, mpmath as mp, cmath, math, sys
K=25/6
def Td(d,z):
    a,b=1,z
    for _ in range(d-1): a,b=b,2*z*b-a
    return b
def P(d,w): c=(d-1)/2; return c/d*((1+w/c)**d-1)
def dP(d,w): c=(d-1)/2; return (1+w/c)**(d-1)
rng=np.random.default_rng(1)
# trap general d : compute K_d numerically, constants, crit orbits with random A sequences
for d in range(3,9):
    c=(d-1)/2
    # K_d = sum_{j>=3} coeffs + rho
    co=[c/d*math.comb(d,j)/c**j for j in range(3,d+1)]
    Kd=sum(co)+1e-3; r=min(1/20,1/(8*Kd)); dl=0.9*3*r/16; rho=2e-4
    e0=.4
    n=200000
    y=rng.uniform(0,r,n); et=rng.uniform(-e0,e0,n); A=1+rng.uniform(-dl,dl,n)
    y[:n//4]=r; et[n//4:n//2]=e0
    lam=1e-3*np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
    w=-y*np.exp(1j*et); q=(A-1)*w+P(d,w)+lam*w**3
    ok=(abs(q)<r)&(abs(np.angle(-q))<e0)
    # crit orbits
    bad=0;mx=0
    for t in range(200):
        l=rho*cmath.exp(2j*math.pi*rng.uniform()); A0=1+rng.uniform(-dl,dl)
        # crit pts of (A0-1)w+P+l w^3
        x=np.poly1d([1/c,1]); poly=(c/d)*(x**d-1)+np.poly1d([l,0,A0-1,0])
        for cr in poly.deriv().r:
            v=poly(cr);k=0
            while not (abs(v)<r and abs(cmath.phase(-v))<e0) and k<2000:
                A1=1+rng.uniform(-dl,dl); v=(A1-1)*v+P(d,v)+l*v**3;k+=1
            bad+=k>=2000; mx=max(mx,k)
    # fixed pts of T: count, second
    print(d,"K",round(Kd,3),"r",round(r,4),"trap ok",ok.all(),"crit bad",bad,"max steps",mx)
    # dmu/dlam at b=1.001
    b=1+dl/2
    x=np.poly1d([1/c,1])
    def mus(l):
        poly=(c/d)*(x**d-1)+np.poly1d([l,0,b-1,0]); f=(poly-np.poly1d([1,0])).r; 
        f=f[np.argsort(abs(f))][2:]; f=f[np.lexsort((f.imag.round(6),f.real.round(6)))]
        return f,np.polyval(poly.deriv(),f)
    h=1e-6; f,m0=mus(0);_,mp1=mus(h);_,mm1=mus(-h)
    dm=(mp1-mm1)/2/h; X=1+f/c; Y=X-1; pred=f**2*(d-1)*Y*((d-3)*Y-2)/(X**2*(1-X**(d-1)))
    print("   mult",m0.round(3),"dmu",dm.round(3),"pred(b=1)",pred.round(3))
