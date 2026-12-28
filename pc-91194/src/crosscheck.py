"""Independent floating-point tests. Shares no code with verify.py. usage: python3 -I crosscheck.py MODE
MODE scan: random kappa, time variable s, SciPy DOP853. MODE spin: exact vector equations at finite spin."""
import sys,numpy as np
from scipy.integrate import solve_ivp
KS=5.45663667719
rng=np.random.default_rng(7)
def red(k):
    r=(k+np.sqrt(k*k-4))/2; e=1e-7
    P=lambda y:(y[1]+(y[1]**2+y[2]**2)/(5*y[0]))/(1+y[2])
    f=lambda s,y:[.4*y[2],P(y)*(y[0]-y[1])-y[2],P(y)]
    z=lambda s,y:P(y); z.terminal=True; z.direction=-1
    g=lambda s,y:min(y[2]-1,y[1]-y[0]/2,y[0]-64,y[0]-2.5*(1+y[2])); g.terminal=True
    s0=np.log(e*r*(2*r-k)/(5*k))/r
    S=solve_ivp(f,(s0,400),[k+.4*e/r,r*e,e],method="DOP853",rtol=1e-12,atol=1e-14,events=[z,g])
    return ("Z" if len(S.t_events[0]) else "G" if len(S.t_events[1]) else "?"),S.t[-1]
def full(k,Om):
    l=.2; z=np.array([0,0,1.]); r=(k+np.sqrt(k*k-4))/2
    def rhs(t,y):
        u,v,w=y[:3],np.array([y[3],y[4],0.]),y[5:8]
        b=l*u-z; vA=v+np.cross(w,b); vA[2]=0; G=6.25*np.cross(b,z-vA)
        D=1+l*np.cross(G,u)[2]; N=(1-l*np.cross(w,np.cross(w,u))[2])/D
        return np.concatenate([np.cross(w,u),-N*vA[:2],N*G]),N,-l*np.cross(w,u)[2]
    sc=1/Om; f=lambda T,y:rhs(0,y)[0]*sc
    ev=lambda T,y:rhs(0,y)[1]; ev.terminal=True; ev.direction=-1
    gr=lambda T,y:rhs(0,y)[2]*5-15; gr.terminal=True      # q reaches 15
    y0=np.array([np.sqrt(5*k/Om),0,np.sqrt(1-5*k/Om),0,0,0,0,Om])
    S=solve_ivp(f,(0,np.log(Om)/r+60),y0,method="DOP853",rtol=1e-11,atol=1e-13,events=[ev,gr])
    return ("Z" if len(S.t_events[0]) else "G" if len(S.t_events[1]) else "?"),S.t[-1]-np.log(Om)/r
if sys.argv[1]=="scan":
    ks=np.concatenate([2+10**rng.uniform(-3,1.8,250),KS+rng.choice([-1,1],150)*10**rng.uniform(-7,0,150)]); bad=0
    for k in ks:
        s,_=red(k); bad+=s!=("Z" if k<KS else "G")
    print("scan: %d random parameters, %d disagree with the threshold %.11f"%(len(ks),bad,KS))
else:
    for Om in (1e6,1e8):
        for k in (3.,5.,5.4,5.52,7.):
            a=full(k,Om); b=red(k); print("spin %.0e kappa %.2f vector %s at s=%.4f   reduced %s at s=%.4f%s"%(Om,k,a[0],a[1],b[0],b[1],"" if a[0]=="Z" else "  (G events differ: q=15 against region entry)"),flush=True)
