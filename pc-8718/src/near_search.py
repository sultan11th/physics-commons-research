import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from verify import *
def opt(v,phi,SMAX):
    """grid search of (type,z,sigma) at points"""
    best=np.full(len(v),9.);w=np.zeros((3,len(v)))
    for ty in(0,1):
        for a in np.linspace(-1,1,33):
            for sig in list(np.linspace(.1,3.6,36))+list(-np.linspace(.1,3.6,36)):
                z=np.exp(2.5*a) if ty==0 else np.exp(-np.log(v+1.5e-2)*a*.995)
                z=np.broadcast_to(z,v.shape).copy()
                with np.errstate(all='ignore'):
                    val=-9*np.ones(len(v))
                    sg=1-2*ty; s=sig/np.sqrt(z); t=sg*sig*np.sqrt(z); p=1+sg*z*v;q=1+sg*v/z; mu,nu=np.cos(phi),np.sin(phi)
                    for r in(.02,.07,RN):
                        nm=lambda e,s,m:((1+m)/2*(1+s)**e+(1-m)/2*(1-s)**e)**(1/e)
                        x=((nm(p,r*s,r*mu)*nm(q,r*t,r*nu)-1-r*r*(mu*s+nu*t))/(r*r*s*t)-v)/r**2
                        val=np.maximum(val,x)
                val=np.where(np.isfinite(val)&(RN*abs(s)<=SMAX)&(RN*abs(t)<=SMAX),val,9); k=val<best; best=np.where(k,val,best); w[:,k]=np.array([np.full(k.sum(),ty),z[k],np.full(k.sum(),sig)])
    return best,w

def build(v0,v1,n=158):
    e=np.linspace(-np.pi/4,np.pi/4,n+1); ph=(e[1:]+e[:-1])/2; vm=(v0+v1)/2
    b,w=opt(np.full(n,vm),ph,.25 if vm<.52 else .3)
    g=np.cos(ph)*np.sin(ph)-1/(2*S2); K=(3+vm*vm)/(3*(1-vm*vm)); kap=min(((b-k*g).max(),k) for k in K+np.linspace(-.5,.1,121))[1]
    return (v0,v1,kap,w[0].astype(int),w[1],w[2])
if __name__=='__main__':
    ed=[.5+.001*i for i in range(21)]+[.525+.005*i for i in range(37)]; ed[-1]=VMAX
    def one(i): B=build(ed[i],ed[i+1]); return B,near_block(B)
    with Pool(5) as p: r=p.map(one,range(len(ed)-1))
    print('blocks',len(r),'worst',max(x[1] for x in r)); print([round(x[1],4) for x in r])
    np.savez_compressed(sys.argv[1],nv=np.array([(b[0],b[1],b[2]) for b,_ in r]),nw=np.array([[b[3],b[4],b[5]] for b,_ in r]))
