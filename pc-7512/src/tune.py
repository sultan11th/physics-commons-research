import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from one import data
from ek import Kof
from concurrent.futures import ProcessPoolExecutor
FJ=(.0003,.001,.003,.01,.03,.1,.3)
def I(D,K,kj):
    d,a,c,g,G,e,al,h=[D[k] for k in('d','a','c','g','G','e','al','h')]
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    j=4*kj*g*g; Dd=np.abs(8*kj*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP=-4*CT/d**2+j*e-(2/d)*Dd*a*c; best=np.full(a.shape,-9.)
    for f in np.geomspace(3e-4,.9,50):
        for fJ in FJ:
            cx=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            r=CP-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*np.maximum(cx,1e-300))
            best=np.maximum(best,np.where((cx>0)&(LH>0),r,-9.))
    return best.min()*d
def IIx(D,k2,f,c2f):
    d,a,c,g,G,e=[D[k] for k in('d','a','c','g','G','e')]; K2=k2*d
    j=4*K2*g*g; Dd=np.abs(8*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    c0=(1-f)*K2*(kH2+kJ2)-K2*d*(d-1)*g*g; c1=(1-c2f)*c0; c2=c2f*c0
    if c0.min()<=0: return None
    eta=(G*G*a*c/(4*c1)).max()
    CP=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c+G*G/(4*c1)-j*j*c*c*a/(f*K2)-j*j*a*a*c/(f*K2)-(Dd*a*c)**2/(16*c2)
    if CP.min()<=0: return None
    F=lambda M: D['om']*(1-1/M)-eta-K2*(d-1)/d*(1-M**(-2/d))
    xs=np.linspace(.3,.7,801); ok=[x for x in xs if F(np.exp(x/d))>0]
    return ok[0] if ok and F(D['om'])>0 else None
def job(d):
    D=data(d); s0=np.max(D['g']**2*D['a']*D['c']); x0=-d*d/2*np.log(1+4*s0)
    best=min((v,k2,f,q) for k2 in (.3,.35,.4,.45,.5) for f in (.003,.005,.01,.02,.04) for q in (.005,.02) if (v:=IIx(D,k2,f,q)) is not None)
    r=[(k,round(I(D,Kof(d,best[0]+.003),d/2-k),3),round(I(D,Kof(d,x0),d/2-k),3)) for k in (.5,.8,1,1.3)]
    return d,best,r
if __name__=="__main__":
  with ProcessPoolExecutor(11) as ex:
    for x in ex.map(job,[60,62,63,64,65,66,67,68,69,70,71,72,74]): print(x,flush=True)
