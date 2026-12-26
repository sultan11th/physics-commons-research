"""Optimised periodic two-segment drives for d=3. Usage: python3 -I drive_search.py FAMILY(II, I or C) SEED T0. Uses the tools of verify.py."""
import sys, time
import os
sys.argv, a = ['x','0'], sys.argv
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','verify.py')).read().split('if __name__')[0]; exec(src)
from scipy.optimize import minimize
fam={"II":np.array([[1,0,.7],[0,-.5,.9],[0,0,.4+.3j]],complex),"I":np.array([[1,.8,0],[0,-.6+.2j,0],[0,0,0]],complex),"C":np.diag([1,1j,0.])}
one=np.eye(9).reshape(-1)
def rate(z,L,T,per=2.):
    H=[]
    for q in (z[:9],z[9:18]): A=q.reshape(3,3); H.append(np.triu(A)+np.triu(A,1).T+1j*(np.tril(A,-1)-np.tril(A,-1).T))
    x=z[18:21]+1j*z[21:24]; r=pair_vec(x/np.linalg.norm(x)); t1=per/(1+np.exp(-z[24])); phi=1e-2/T
    C=expm(pair_gen(-1j*H[1],L,phi)*(per-t1))@expm(pair_gen(-1j*H[0],L,phi)*t1)
    return 8*(1-(one@np.linalg.matrix_power(C,int(T/per))@r).real)/phi**2/T
L=fam[a[1]]; rng=np.random.default_rng(int(a[2])); T0=float(a[3]); best=None
for s in range(4):
    x=max((rng.normal(size=25) for _ in range(60)),key=lambda z:rate(z,L,40.))
    o=minimize(lambda z:-rate(z,L,40.),x,method="L-BFGS-B",options=dict(maxfun=1000))
    o=minimize(lambda z:-rate(z,L,T0),o.x,method="L-BFGS-B",options=dict(maxfun=1500))
    if best is None or o.fun<best.fun: best=o
print(a[1:],'opt at T0; QFI/T at 40,160,640,2560,10240,40960:',[round(float(rate(best.x,L,T)),2) for T in (40.,160.,640.,2560.,10240.,40960.)],flush=True)
