# local maximum and local minimum of eta*(.,gamma) at fixed k
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from fr import *
def start(pg,k,Dr,g,e=.33):
  p=pack(np.array([.45*min(2*Dr,1.5)]),np.array([12.]),Dr)
  for j in range(1,k+1):
    if j>1: p=split(p,Dr,j-2)
    e,p,r,n=krsb(pg,Dr,g,p,e)
  return e,p,r
def scan(pg,k,g,Drs,e,p):
  out=[]
  for Dr in Drs:
    e,p,r,n=krsb(pg,Dr,g,p,e,it=30); out.append((Dr,e,-r[3][1]/r[3][0]*Dr,n[1],p.copy()))
  return out
def root(pg,g,a,b):
  """a,b: scan entries with slopes of opposite sign"""
  for _ in range(40):
    la,lb=np.log(a[0]),np.log(b[0]); t=a[2]/(a[2]-b[2]); t=min(.9,max(.1,t)); D=np.exp(la+t*(lb-la)); e,p,r,n=krsb(pg,D,g,a[4],a[1],it=30); c=(D,e,-r[3][1]/r[3][0]*D,n[1],p)
    if abs(c[2])<1e-8: break
    if c[2]*a[2]>0: a=c
    else: b=c
  return c
if __name__=='__main__':
  pg=float(sys.argv[1]);k=int(sys.argv[2]);gs=[float(x) for x in sys.argv[3].split(',')]; lo,hi,n=float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
  Drs=np.exp(np.linspace(np.log(lo),np.log(hi),n)); e,p,r=start(pg,k,Drs[0],gs[0])
  for g in gs:
    S=scan(pg,k,g,Drs,e,p); e,p=S[0][1],S[0][4]; s=[x[2] for x in S]
    txt=''
    for i in range(n-1):
      if s[i]*s[i+1]<0:
        c=root(pg,g,S[i],S[i+1]); txt+=' %s Dr %.4f phi %.6f'%('MAX' if s[i]>0 else 'MIN',c[0],pg*np.exp(c[1]))
    print('LINE pg',pg,'k',k,'gamma',g,txt,'| minslope %.6f at %.3f phi %.4f'%(min(s),Drs[np.argmin(s)],pg*np.exp(S[int(np.argmin(s))][1])),'worst %.0e'%max(x[3] for x in S),flush=True)
