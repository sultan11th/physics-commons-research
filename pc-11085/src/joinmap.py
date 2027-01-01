# join point (strain and density) as a function of the preparation density, k-step solution, continuation in phi_g; unknowns log Dr and gamma^2
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from critical import *
def crit2(pg,p,e,l,q,**kw):
  sq=lambda q:np.sqrt(max(q,0.))
  for it in range(15):
    o,s,s1,s2=slopes(pg,l,sq(q),p,e,**kw); p,e=o[2],o[1]; dq=.003
    o2,t,t1,t2=slopes(pg,l,sq(q+dq),p,e,**kw); J=np.array([[s1,(t-s)/dq],[s2,(t1-s1)/dq]]); d=-np.linalg.solve(J,[s,s1]); d=np.clip(d,[-.15,-.04],[.15,.04]); l+=d[0]; q=max(q+d[1],0.)
    if np.abs(d).max()<1e-6: break
  o,s,s1,s2=slopes(pg,l,sq(q),o[2],o[1],**kw); return l,q,o[1],o[2],s,s1,it
if __name__=='__main__':
  k=int(sys.argv[1]); pgs=[float(v) for v in sys.argv[2].split(',')]; t=time.time(); l,g,e=np.log(1.69),.421,.2918; Dr=np.exp(l); p=pack(np.array([.9*Dr]),np.array([6.5]),Dr)
  for j in range(1,k+1):
    if j>1: p=split(p,np.exp(l),j-2)
    l,g,e,p,s,s1,s2=crit(5.5,j,p,e,l,g)
  q=g*g; H=[]
  for pg in pgs:
    if len(H)>1: w=(pg-H[-1][0])/(H[-1][0]-H[-2][0]); l,q,e,p=[H[-1][i]+w*(H[-1][i]-H[-2][i]) for i in (1,2,3,4)]
    l,q,e,p,s,s1,it=crit2(pg,p,e,l,max(q,0.)); H.append((pg,l,q,e,p)); print('JOIN k',k,'phi_g %.4f gamma_c %.5f phi_c %.5f Dr_c %.4f'%(pg,np.sqrt(q),pg*np.exp(e),np.exp(l)),'res %.1e %.1e it%d t%.0f'%(s,s1,it,time.time()-t),flush=True)
