# merger of the local maximum and the local minimum of eta*(Dr,gamma): zero of slope and of its derivative, k-step solution
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def slopes(pg,lDr,g,p,e,**kw):
  h=.06; out=[]
  for d in (-h,0,h):
    Dr=np.exp(lDr+d); ee,pp,r,n=krsb(pg,Dr,g,p,e,tol=1e-10,it=25,**kw); out.append((-r[3][1]/r[3][0]*Dr,ee,pp,n,r))
  s=[o[0] for o in out]; return out[1],s[1],(s[2]-s[0])/2/h,(s[2]-2*s[1]+s[0])/h/h
def crit(pg,k,p,e,l,g,**kw):
  for it in range(12):
    o,s,s1,s2=slopes(pg,l,g,p,e,**kw); p,e=o[2],o[1]
    o2,t,t1,t2=slopes(pg,l,g+.01,p,e,**kw); sg=(t-s)/.01; s1g=(t1-s1)/.01
    J=np.array([[s1,sg],[s2,s1g]]); d=-np.linalg.solve(J,[s,s1]); d=np.clip(d,-.15,.15); l+=d[0]; g+=d[1]
    if np.abs(d).max()<1e-6: break
  o,s,s1,s2=slopes(pg,l,g,o[2],o[1],**kw); return l,g,o[1],o[2],s,s1,s2
if __name__=='__main__':
  pg=float(sys.argv[1]); kmax=int(sys.argv[2]); l=np.log(float(sys.argv[3])); g=float(sys.argv[4]); e=float(sys.argv[5])
  Dr=np.exp(l); p=pack(np.array([.9*Dr]),np.array([6.5]),Dr)
  for k in range(1,kmax+1):
    t=time.time()
    if k>1: p=split(p,np.exp(l),k-2)
    l,g,e,p,s,s1,s2=crit(pg,k,p,e,l,g)
    print('CRIT pg',pg,'k',k,'gamma_c %.6f Dr_c %.5f phi_c %.6f'%(g,np.exp(l),pg*np.exp(e)),'res %.1e %.1e s2 %.3e t%.0f'%(s,s1,s2,time.time()-t),flush=True)
