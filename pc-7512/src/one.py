import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from setup2 import setup
from ek import Kof
def data(d):
    a,c,w,g,om,h,hp=setup(d); s=a>1e-290
    a,c,w,g,h,hp=[v[s] for v in(a,c,w,g,h,hp)]
    t=1-2*a; b_=1/(d-1); SS=a**(1+b_)+c**(1+b_)
    gp=-(b_/2)*(c**(b_-1)+a**(b_-1))/SS+2*(1+b_)*g*g
    return dict(d=d,a=a,c=c,w=w,g=g,om=om,h=h,G=2*d*g*h-hp,t=t,gp=gp,e=t+4*a*c*g,u=1+2*a*g,v=1-2*c*g,al=(d-1)/om)
def I(D,K,kj):
    d,a,c,g,G,e,al,h=[D[k] for k in('d','a','c','g','G','e','al','h')]
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    j=4*kj*g*g; Dd=np.abs(8*kj*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP=-4*CT/d**2+j*e-(2/d)*Dd*a*c
    best=np.full(a.shape,-9e9)
    for f in np.geomspace(.003,.9,40):
        for fJ in (.03,.2):
            cx=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            r=CP-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*np.maximum(cx,1e-300))
            r=np.where((cx>0)&(LH>0),r,-9e9); best=np.maximum(best,r)
    return best*d, LH
def II(D,K2,kj2):
    d,a,c,g,G,e=[D[k] for k in('d','a','c','g','G','e')]
    j=4*kj2*K2*g*g; Dd=np.abs(8*kj2*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    f=.02; res=[]
    c0=(1-f)*K2*(kH2+kJ2)-K2*d*(d-1)*g*g; c1=.98*c0; c2=.02*c0
    eta=G*G*a*c/(4*c1)
    CP=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c+G*G/(4*c1)-j*j*c*c*a/(f*K2)-j*j*a*a*c/(f*K2)-(Dd*a*c)**2/(16*c2)
    return c0.min(), eta.max(), (CP*d)
if __name__=="__main__":
    for d in map(int,sys.argv[2:]):
        D=data(d); s0=np.max(D['g']**2*D['a']*D['c']); M0=(1+4*s0)**(-d/2); x0=d*np.log(M0); Khi=Kof(d,x0)
        o=[f"{d} x0={x0:.3f}"]
        for x1 in (.48,.55,.6):
            Klo=Kof(d,x1); r1=[]
            for kj in (d/2-1.5,d/2-1.2,d/2-1,d/2-.5):
                r1.append("%.3f/%.3f"%(I(D,Khi,kj)[0].min(),I(D,Klo,kj)[0].min()))
            o.append(f"x1={x1}: "+' '.join(r1)+" LHmin %.3f"%I(D,Klo,1)[1].min())
        for k2 in (.45,.5,.55):
            for kk in (1.,1.2):
                c0,eta,CP=II(D,k2*d,kk); 
                F=lambda M: D['om']*(1-1/M)-eta-k2*d*(d-1)/d*(1-M**(-2/d))
                xs=np.linspace(.3,1.5,1201); ok=xs[[F(np.exp(x/d))>0 for x in xs]]
                o.append(f"  K2={k2}d kj2={kk}: eta*d={eta*d:.4f} CPmin={CP.min():.3f} x-start={ok[0] if len(ok) else None} F(om)={F(D['om']):.3f}")
        print('\n'.join(o),flush=True)
