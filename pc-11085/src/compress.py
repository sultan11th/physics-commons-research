# compression at zero strain, k-step solution at finite pressure: local maximum of S in Dr (the glass) and the following minimum (the barrier)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yieldline import *
pg=float(sys.argv[1]); k=int(sys.argv[2]); g=float(sys.argv[3]); DR=np.exp(np.linspace(np.log(.15),np.log(4.5),18))
for eta in [float(v) for v in sys.argv[4].split(',')]:
  T=[];S=[];p=None
  for Dr in DR:
    b=best(pg,Dr,g,eta,k); o=krsbf(pg,Dr,g,eta,b[1],it=80,tol=1e-9)
    if p is not None:
      o2=krsbf(pg,Dr,g,eta,p,it=80,tol=1e-9)
      if o2[0]<o[0]: o=o2
    p=o[1]; S.append(o[0]); T.append(o[2][3][1]*Dr)
  l=np.log(DR); out=[]
  for i in range(len(l)-1):
    if T[i]*T[i+1]<0:
      r=T[i]/(T[i]-T[i+1]); h=l[i+1]-l[i]; s=S[i]+h*(T[i]*r/2); out.append(('max' if T[i]>0 else 'min','Dr %.3f S %.4f'%(np.exp(l[i]+r*h),s)))
  print('COMP k',k,'gamma',g,'eta %.3f phi %.4f'%(eta,pg*np.exp(eta)),out,'S(3)~%.4f'%np.interp(np.log(3),l,S),flush=True)
