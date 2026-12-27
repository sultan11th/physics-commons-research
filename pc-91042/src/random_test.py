"""Independent float test of the final statement. Shares no code with verify.py.
For random t it searches area-one lattices without using symmetry and compares the best value with the best mirror lattice.
usage: random_test.py SEED COUNT"""
import sys, numpy as np
from scipy.optimize import minimize, minimize_scalar
def energy(t,x,y):
    """mean of log lambda over the torus from midpoint grids of 24, 48, 96 points (Romberg in 1/N^2). basis (1,0)/sqrt y, (x,y)/sqrt y"""
    if t*y<.3 or t/y<.3:                # wide springs: use the dual (Poisson) form of the symbol, summed over the dual lattice
        def lam(U,V):
            s=0.; z=0.
            for a in range(-8,9):
                for b in range(-8,9):
                    p,q=U+a,V+b; k2=lambda p,q:(p*p*(x*x+y*y)-2*x*p*q+q*q)/y
                    s=s+np.exp(-np.pi*k2(p,q)/t)/t; z+=np.exp(-np.pi*k2(a,b)/t)/t
            return z-s
    else:
        def lam(U,V):
            s=0.
            for m in range(-9,10):
                for n in range(-9,10):
                    w=np.exp(-np.pi*t*((m+n*x)**2/y+n*n*y))
                    if w>1e-18 and (m or n): s=s+2*w*np.sin(np.pi*(m*U+n*V))**2
            return s
    r=[]
    for N in (24,48,96):
        g=(np.arange(N)+.5)/N-.5; U,V=np.meshgrid(g,g[:N//2]); r.append(np.log(lam(U,V)).mean())
    a,b=(4*r[1]-r[0])/3,(4*r[2]-r[1])/3; return (16*b-a)/15
def reduce_(x,y):
    z=complex(x,abs(y)+1e-9)
    for _ in range(60):
        z=complex(abs(z.real-round(z.real)),z.imag)
        if abs(z)>=1-1e-12: break
        z=-1/z
    return abs(z.real),z.imag
rng=np.random.default_rng(int(sys.argv[1])); bad=0; worst=9
for i in range(int(sys.argv[2])):
    t=[rng.uniform(.12,.5),rng.uniform(.5,.62),rng.uniform(.62,1.6)][i%3]; f=lambda p:energy(t,*reduce_(*p))
    best=min((energy(t,x,np.sqrt(1-x*x)) for x in np.linspace(0,.5,7))); arc=lambda v:energy(t,v,np.sqrt(1-v*v))
    mir=[best]+[minimize_scalar(lambda y:energy(t,x0,y),bounds=(l,r),method='bounded',options=dict(xatol=1e-5)).fun for x0,b in ((0.,1.),(.5,3**.5/2)) for l,r in ((b,2.),(2.,3.),(3.,4.5),(4.5,8.))]+[minimize_scalar(arc,bounds=(0,.5),method='bounded',options=dict(xatol=1e-5)).fun,energy(t,0.,1.),energy(t,.5,3**.5/2)]
    P=[(rng.uniform(0,.5),rng.uniform(.87,2.2)) for _ in range(14)]; P=[p for p in P if np.hypot(*p)>1]; v=[f(p) for p in P]; j=np.argsort(v)[:2]
    R=[minimize(f,P[k],method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-11,maxfev=90)) for k in j]; r=min(R,key=lambda r:r.fun); x,y=reduce_(*r.x)
    d=min(r.fun,min(v))-min(mir); worst=min(worst,d); bad+=d<-1e-7; dist=min(x,.5-x,abs(np.hypot(x,y)-1))
    print('t %.4f  free search %.8f at (%.4f,%.4f), distance to mirror shapes %.1e, minus best mirror value %.1e'%(t,r.fun,x,y,dist,d),flush=True)
print('violations',bad,'smallest difference %.1e'%worst)
