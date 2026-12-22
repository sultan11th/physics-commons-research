"""Best base-centred monoclinic lattice (floating point) against the FCC, BCT, SH families. usage: mono.py n m V..."""
import sys, numpy as np
sys.path.insert(0,sys.argv[1]); from explore import fam,I
from scipy.optimize import minimize
n,m=float(sys.argv[2]),float(sys.argv[3])
def G(p,V):
    a,b,x=p; # a=|a|^2,b=|b|^2, x=a.c ; c^2 from det
    M=lambda c:np.array([[a,a/2,x],[a/2,b,x/2],[x,x/2,c]])
    d0=np.linalg.det(M(0.)); k=a*b-a*a/4
    return M((V*V-d0)/k)
def E(p,V):
    g=G(p,V)
    if p[0]<.3 or p[1]<.3 or np.linalg.eigvalsh(g)[0]<.1: return 1e3
    q=np.einsum('ij,jk,ik->i',I,g,I); return float(np.sum(m*q**(-n/2)-n*q**(-m/2))/(n-m))
for V in map(float,sys.argv[4:]):
    best=(9e9,None)
    for x in (-.1,-.2,-.3,-.4,-.45):
        r=minimize(E,[1.02,1.02,x],args=(V,),method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=4000))
        if r.fun<best[0]: best=(r.fun,r.x)
    f=fam(n,m,V); g=G(best[1],V)/V**(2/3)
    print("%.4f mono %.6f fcc-bct %.6f sh %.6f gap %.5f  shape a2=%.5f b2=%.5f c2=%.5f ac=%.5f"%(V,best[0],min(f[0],f[1]),f[3],min(f[0],f[1],f[3])-best[0],g[0,0],g[1,1],g[2,2],g[0,2]))
