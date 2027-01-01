# threshold preparation density at gamma=0: merger of max and min of eta*(.,0) as function of phi_g
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from critical import *
pg=4.85;l=np.log(1.2);e=.41;p=pack(np.array([.9*1.2]),np.array([6.5]),1.2)
for k in range(1,9):
  if k>1: p=split(p,np.exp(l),k-2)
  for it in range(12):
    o,s,s1,s2=slopes(pg,l,0.,p,e); p,e=o[2],o[1]; o2,t,t1,t2=slopes(pg+.01,l,0.,p,e)
    J=np.array([[s1,(t-s)/.01],[s2,(t1-s1)/.01]]); d=np.clip(-np.linalg.solve(J,[s,s1]),-.15,.15); l+=d[0]; pg+=d[1]
    if np.abs(d).max()<1e-6: break
  print('THRESHOLD k',k,'phi_g* %.6f'%pg,'Dr %.4f'%np.exp(l),'phi_J %.5f'%(pg*np.exp(e)),'res',s,s1,flush=True)
