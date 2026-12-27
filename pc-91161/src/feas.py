import sys; sys.path.insert(0,sys.argv[1])
import numpy as np; from core import *
for cb,eta,cd in [(.125,.5,.5),(.125,.25,.25),(.125,.5,.25),(.25,.5,.5),(.06,.5,.5),(.06,.25,.25),(.06,.5,.25),(.125,.25,.125)]:
  for delta in (.05,.1,.2):
    L=Loop(cb,eta,cd,delta,NU=64); lam,w=L.tilt(np.zeros((64,3)))
    tmp=np.einsum('utk,k->ut',L.c,np.zeros(3))
    lm=np.stack([np.sin(np.linspace(-L.chim,L.chim,400)),0*np.linspace(0,1,400),np.cos(np.linspace(-L.chim,L.chim,400))],-1)
    gap=np.sqrt(np.maximum(0,2-2*(L.c.reshape(-1,3)@lm.T).max()))
    print(cb,eta,cd,delta,'den %.3f serr %.3f %.3f curv %.3f maxR %.2f res %.1e |lam| %.1f wmin*NT %.1e gap %.4f'%(L.mindenom,*L.smooth_err,L.curv,L.h.max(),L.res.max(),np.linalg.norm(lam,axis=1).max(),(w*L.NT).min(),gap))
