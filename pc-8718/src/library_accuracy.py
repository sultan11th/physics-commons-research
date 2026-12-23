"""Sampled test of the accuracy assumed for numpy exp, log, sin, cos (proof.md, Section 9), against mpmath with 40 digits."""
import numpy as np, mpmath as mp
mp.mp.dps=40; rng=np.random.default_rng(1); n=20000
def worst(f,g,x,scale): y=f(x); return max(float(abs(mp.mpf(float(b))-g(mp.mpf(float(a))))/scale(mp.mpf(float(b)))) for a,b in zip(x,y))
one=lambda y:mp.mpf(1)
x=np.concatenate([rng.uniform(-1,1,n),rng.uniform(-600,600,n)]); print('exp  relative error  %.2e (assumed 2e-15)'%worst(np.exp,mp.exp,x,abs))
x=np.concatenate([rng.uniform(.3,2.5,n),np.exp(rng.uniform(-600,600,n)),1-np.exp(rng.uniform(-35,-1,n))]); print('log  error/(1+|log|) %.2e (assumed 2e-15)'%worst(np.log,mp.log,x,lambda y:1+abs(y)))
x=rng.uniform(-.8,.8,n); print('sin  absolute error  %.2e (assumed 1e-15)'%worst(np.sin,mp.sin,x,one)); print('cos  absolute error  %.2e (assumed 1e-15)'%worst(np.cos,mp.cos,x,one))
