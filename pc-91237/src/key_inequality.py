# Direct grid test (not a proof) of (6.3) summed over k: <chi eta,S^2 eta> - sum_k int chi_f^k |T_k eta|^2 >= -C L,
# for the minimizer and for random radial nu with density <= C D^{1/6} (only the mass bound is used in (6.3)).
# Usage: python3 -I src/key_inequality.py L      (from inside out/)
import sys,pathlib,numpy as np
from scipy.special import j0
here=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(here))
sys.dont_write_bytecode=True
from load_checker import load
V=load(here.parent/"verify.py"); g=V.g
L=float(sys.argv[1]); h=.1; r,G=V.gram(L,h); a=2*np.pi*h*r; a[0]=2*np.pi*h*h/8; a[-1]=np.pi*L*h; lam=L**(-1/6)
ed=np.r_[0,(r[1:]+r[:-1])/2,L]; wm=np.diff(-V.c0*lam*2*np.pi*(3/7)*np.maximum(L*L-ed**2,0)**(7/6))
dq=0.25/L; q=np.arange(0.5,int(10/dq))*dq; J=j0(np.outer(q,r)); s=q**(-11/6)*np.sin(q*q)*np.sqrt(V.one_minus_Phi(q)); u=1+(L*L-r*r)/L
def test(eta):
    eh=J@eta; ch=J@(u**g*eta); lhs=(s*s*eh*ch*q).sum()*dq/(2*np.pi); far=0
    for k in range(-int(np.log2(L))-1,4):
        t=np.log2(q)-k; rho=np.where(np.abs(t)<1,np.cos(np.pi/2*np.clip(t,-1,1)),0)
        far+=(u**g*(1-V.cut(u/2.0**abs(k)))*(J.T@(s*rho*eh*q)*dq/(2*np.pi))**2*a).sum()
    return lhs/L,far/L,(lhs-far)/L
m=test(V.minimize(G,a)*a*lam-wm); print(f"L={L:g} minimizer: lhs/L={m[0]:.3f} diff/L={m[2]:.3f}")
rng=np.random.default_rng(7); res=[]
for i in range(40):
    kind=i%4
    if kind==0: f=1+np.cos(np.sqrt(np.pi*rng.integers(1,6))*r+rng.uniform(0,6.3))   # full wave on a ring
    elif kind==1: f=rng.exponential(1,len(r))                                       # white noise
    elif kind==2: f=2*(np.sin(rng.uniform(.02,.5)*r+rng.uniform(0,6.3))>0)         # wide gaps
    else: f=1+np.cos(np.sqrt(np.pi)*r)*np.cos(rng.uniform(.01,.2)*r)                # modulated wave
    res.append((kind,)+test(wm*f-wm))
for kd in range(4): print("  kind",kd,"min diff/L=%.3f"%min(x[3] for x in res if x[0]==kd),"max lhs/L=%.2f"%max(x[1] for x in res if x[0]==kd))
