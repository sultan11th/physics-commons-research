# policies with more and more time steps, by splitting layers; prints and stores the parameters
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pol import *; import json,time
def split(D,b,s,Dr,j):
  lo=D[j+1] if j<len(D)-1 else D[j]/6; d=np.sqrt(D[j]*lo); r=np.log(D[j]/d)/np.log(D[j]/lo) if j<len(D)-1 else .6
  D2=np.insert(D,j+1,d); b2=np.insert(b,j+1,b[j]*(1-r)); b2[j]=b[j]*r; s2=np.insert(s,j+1,s[j]*.75); return D2,b2,s2
def run(pg,Dr,g,Lmax,tmax=50,verb=1):
  t=time.time(); best=None
  for D0f in (.26,):
    D=np.array([D0f*2*Dr,.1*2*Dr,.024*2*Dr]); b=np.array([.3,.3,.4]); s=np.array([.9,.45,.25])*np.sqrt(Dr/.35)
    e,D,b,s=optimise(pg,Dr,g,D,.28,b,s,it=60)
    while True:
      if verb: print('POL pg',pg,'Dr',Dr,'g',g,'L',len(D),'eta %.6f phi %.5f'%(e,pg*np.exp(e)),'t%.0f'%(time.time()-t),flush=True)
      if len(D)>=Lmax or time.time()-t>tmax: break
      r=D/np.r_[D[1:],D[-1]/8]; c=[]
      for j in np.argsort(-r)[:2]:
        D2,b2,s2=split(D,b,s,Dr,j); c.append(optimise(pg,Dr,g,D2,e,b2,s2,it=40))
      e,D,b,s=max(c,key=lambda q:q[0])
  return e,D,b,s
if __name__=='__main__':
  pg,Dr,g,Lmax=[float(v) for v in sys.argv[1:5]]; e,D,b,s=run(pg,Dr,g,int(Lmax),tmax=float(sys.argv[5]) if len(sys.argv)>5 else 45)
  print(json.dumps(dict(pg=pg,Dr=Dr,gamma=g,eta=e,D=list(D),b=list(b),s=list(s))))
