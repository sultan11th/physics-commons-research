# one-step solution at finite pressure inside the density window: signs of dS/dDr over the interval of Dr (behind the wall) where S is finite
# arguments: phi_g phi gamma direction(+1/-1). Starts at Dr=0.35 and continues the plateau parameters until S is lost
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from yieldline import *; t0=time.time(); np.seterr(all='ignore')
pg,phi,g,d=[float(v) for v in sys.argv[1:5]]; eta=np.log(phi/pg); T=[]; l=np.log(.35 if g<.15 else .5); p=best(pg,np.exp(l),g,eta,1)[1]; st=.08; why='time'
while time.time()-t0<50:
  Dr=np.exp(l)
  if Dr>3 or Dr<.05: why='range'; break
  try:
    s,q,pr,n=krsbf(pg,Dr,g,eta,p,it=60,tol=1e-8); ok=np.isfinite(s) and -14<s and (not T or abs(s-T[-1][1])<1.5)
  except Exception: ok=False
  if not ok:
    if st<.004: why='S lost'; break
    l-=d*st; st/=2; l+=d*st; continue
  p=q; T.append((Dr,s,pr[3][1]*Dr)); l+=d*st
print('phi %.3f gamma %.2f dir %+d Dr %.3f -> %.3f (%s)'%(phi,g,d,T[0][0],T[-1][0],why),'signs',''.join('+' if v[2]>0 else '-' for v in T),'S %.3f -> %.3f, max %.4f'%(T[0][1],T[-1][1],max(v[1] for v in T)))
