# Numerical experiment (not a proof): evenly spaced thin sector pairs against the regular design with the same number of cuts
import numpy as np
from scipy.optimize import minimize_scalar,minimize
T=lambda r:-np.log(1-np.exp(-r))/r
th=np.linspace(0,np.pi,4001)
for rho in (.1,.3,.6,1,1.5,2,3,4,6):
    P=2/rho; X=np.exp(1j*th-1/P); k=-np.log(1-X); k1=1j/P*X/(1-X)
    f=lambda p:np.abs(2/rho*(k+1j*p*k1)).max()
    r=min((minimize_scalar(f,bounds=(a,a+1),method='bounded') for a in np.arange(0,4,.5)),key=lambda r:r.fun)
    v=np.abs(k+1j*r.x*k1); j=v.argmax(); G=(k+1j*r.x*k1)
    # free complex b' would be covered; also mean shift e=0. single displaced depth 1+q comparison
    print("rho %.1f  T %.4f  dbl/T %.4f  p/b %.3f  argmax x %.3f (cell half %.3f) phase %.3f, ratio at0 %.3f  one node/T %.4f"%(rho,T(rho),r.fun/T(rho),r.x,th[j]*P,np.pi*P,np.angle(G[j]),v[0]/v[j],2/rho*k[0].real/T(rho)))
