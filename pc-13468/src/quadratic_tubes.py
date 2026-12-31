# random tests of the tube estimates for d=2
import numpy as np
rng=np.random.default_rng(3); n=1000000; l0=1e-3
# points of tube T_zeta: zeta real with |zeta^2-1/2|<=.0103
ze=np.sqrt(.5+rng.uniform(-.0103,.0103,n))*rng.choice([-1,1],n)
w=2.5*np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n)); w[:n//3]*=10**rng.uniform(-4,0,n//3)
lam=l0*np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
# choose X' in tube of p(zeta), and X = preimage: param by w: z = zeta + dz ; need z' - p(zeta) <= |w'|^2/20
wp0=None
s=1+ze/1000
# iterate: choose dz' then solve z
z=ze+0j
u=np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
for _ in range(30):
    wp=(1+z/1000)*w+w*w; zp=(70*ze**2-35)+u*abs(wp)**2/20
    z=np.sign(ze)*np.sqrt(.5+(zp-lam*w*w)/70)
wp=(1+z/1000)*w+w*w
ok=abs(wp)<2.5
print("tube max |z-zeta|/|w|^2 (need<=.05)",(abs(z-ze)/abs(w)**2)[ok].max(), "min|z|",abs(z[ok]).min())
out=ok&(abs(w)**2+.8*w.real>=0)
# norm contraction with random tangent vectors
vz=rng.normal(size=n)+1j*rng.normal(size=n); vw=rng.normal(size=n)+1j*rng.normal(size=n)
vz*=abs(w)**2*10**rng.uniform(-6,3,n); vw*=abs(w)
vzp=140*z*vz+2*lam*w*vw; vwp=w/1000*vz+(1+z/1000+2*w)*vw
N=np.maximum(abs(vw)/abs(w),abs(vz)/abs(w)**2); Np=np.maximum(abs(vwp)/abs(wp),abs(vzp)/abs(wp)**2)
q=((Np/N-1)/abs(w)**2)[out]; print("min (N'/N-1)/|w|^2 (need>=.013)",q.min())
# cone
vz=abs(w)*abs(vw)/100*np.exp(2j*np.pi*rng.uniform(0,1,n))*(1+rng.exponential(1,n)*rng.choice([0,1,10],n))
vzp=140*z*vz+2*lam*w*vw; vwp=w/1000*vz+(1+z/1000+2*w)*vw
print("cone min |v'z|*100/(|w'||v'w|) (need>1)",(abs(vzp)*100/(abs(wp)*abs(vwp)))[ok].min())
