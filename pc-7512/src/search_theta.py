import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from one import data
from ek import Kof
from tune import I
from concurrent.futures import ProcessPoolExecutor
def form(D,th,K2):
    """w-scale form: K2 E0 + theta*(d/2)(G X^2-2h(cTH-aTJ)) + (1-theta) G X.B + (2/d) G P - div(jPB); returns eta needed or None"""
    d,a,c,g,G,e,h=[D[k] for k in('d','a','c','g','G','e','h')]
    LH=K2-d*th*c*h; LJ=K2+d*th*a*h; CT=K2*d*(d-1)*g*g-th*(d/2)*G
    if LH.min()<=0: return None
    j=4*K2*g*g; Dd=np.abs(8*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP0=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c
    best=np.full(a.shape,np.inf)
    for f in (.0005,.002,.008,.03,.1,.3):
        for fJ in (.0005,.005,.05):
            c0=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            for q in (.003,.03):
                c1=np.maximum((1-q)*c0,1e-300); c2=np.maximum(q*c0,1e-300)
                cp=CP0-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*c2)+((1-th)*G)**2/(4*c1)
                best=np.minimum(best,np.where((c0>0)&(cp>0),((1-th)*G)**2*a*c/(4*c1),np.inf))
    return best.max()
def start(D,th,k):
    d=D['d']; K2=k*d; eta=form(D,th,K2)
    if eta is None or not np.isfinite(eta): return None
    F=lambda x: D['om']*(1-np.exp(-x/d))-eta-K2*(d-1)/d*(1-np.exp(-2*x/d/d))
    xs=np.linspace(0.002,.8,800); ok=F(xs)>0
    return (xs[ok][0],xs[ok][-1]) if ok.any() else None
def job(d):
    D=data(d); xs=np.arange(-.02,.6,.02); ok=[x for x in xs if I(D,Kof(d,x+1e-9),d/2-1)>0]
    out=[]
    for th in (.3,.5,.6,.7,.75,.8,.85,.9):
        b=[(s[0],s[1],k) for k in (np.array([.96,.98,1.,1.02,1.05])*(1+th)/2) if (s:=start(D,th,k))]
        if b: m=min(b); out.append((th,round(m[0],3),round(m[1],2),round(m[2],3)))
    return d,(ok[-1] if ok else None),out
if __name__=="__main__":
    with ProcessPoolExecutor(10) as ex:
        for r in ex.map(job,[64,66,68,70,72,73,74,75,76,78]): print(*r,flush=True)
