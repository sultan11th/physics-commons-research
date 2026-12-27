import sys; sys.path.insert(0,sys.argv[1])
import numpy as np; from core import *
cb=float(sys.argv[2])
for eta,cd in [(.15,.15),(.25,.15),(.25,.25),(.4,.25),(.5,.5)]:
  # chord ratio of D
  T,_,_=arclen(D_d(eta,cd),1024); D=np.cumsum(T,0)/1024
  cD=min(np.linalg.norm(np.roll(D,-k,0)-D,axis=1).min()/(k/1024) for k in range(8,513,4))
  for delta in (.2,.3,.4,.5,.6):
    L=Loop(cb,eta,cd,delta,NU=48,NT=256)
    x=np.linspace(-L.chim,L.chim,400); lm=np.stack([np.sin(x),0*x,np.cos(x)],-1)
    lam,w=L.tilt(np.zeros((L.NU,3)))
    if L.res.max()>1e-8: print(cb,eta,cd,delta,'infeasible',(L.res>1e-8).sum()); break
    gap=np.sqrt(np.maximum(0,2-2*(L.c.reshape(-1,3)@lm.T).max()))
    print(cb,eta,cd,'cD %.3f'%cD,delta,'den %.3f curv %.3f |lam| %.1f wmin %.1e gap %.4f'%(L.mindenom,L.curv,np.linalg.norm(lam,axis=1).max(),(w*L.NT).min(),gap))
