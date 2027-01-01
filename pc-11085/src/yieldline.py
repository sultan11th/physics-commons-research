# yielding at finite pressure, k-step solution: for each Dr solve dS/dDr=0 for gamma, yielding is the maximum of gamma(Dr)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,time; from fr import *
def best(pg,Dr,g,eta,k):
  b=None
  for m in (.01,.03,.08,.2):
    D,x=([1.0*Dr],[m]) if k==1 else ([1.1*Dr,.03*Dr],[m,min(.9,4*m)]); D=np.r_[D,.004*Dr]
    s,p,r,n=krsbf(pg,Dr,g,eta,packf(D,np.r_[x,1.],Dr),it=120,tol=1e-8)
    if b is None or s<b[0]: b=(s,p,n)
  return b
def groot(pg,Dr,g,eta,p,it=12):
  f=lambda g,p:(lambda o:(o[2][3][1]*Dr,o[1],-o[2][3][0],o[3][1]))(krsbf(pg,Dr,g,eta,p,it=60,tol=1e-9))
  a,p,pr,n=f(g,p); h=.004
  for i in range(it):
    a2,_,_,_=f(g+h,p); d=-a*h/(a2-a); g+=np.clip(d,-.04,.04); a,p,pr,n=f(g,p)
    if abs(d)<1e-8 or abs(a)<1e-9: break
  return g,p,pr,a,n
if __name__=='__main__':
  pg=float(sys.argv[1]); k=int(sys.argv[2]); ph=float(sys.argv[3]); g=float(sys.argv[4]); Dr=float(sys.argv[5]); eta=np.log(ph/pg); t=time.time()
  b=best(pg,Dr,g,eta,k); p=b[1]; l=np.log(Dr); h=.12; sg=1; pts=[]
  g,p,pr,a,n=groot(pg,Dr,g,eta,p); pts.append((l,g,pr,p))
  g1,p1,pr1,a1,n1=groot(pg,np.exp(l+h),g,eta,p); g0,p0,pr0,a0,n0=groot(pg,np.exp(l-h),g,eta,p); q=[(l-h,g0,pr0,p0),(l,g,pr,p),(l+h,g1,pr1,p1)]
  while time.time()-t<400 and not q[0][1]<q[1][1]>q[2][1]:          # bracket the maximum
    if q[2][1]>q[1][1]: u=groot(pg,np.exp(q[2][0]+h),q[2][1],eta,q[2][3]); q=q[1:]+[(q[2][0]+h,u[0],u[2],u[1])]
    else: u=groot(pg,np.exp(q[0][0]-h),q[0][1],eta,q[0][3]); q=[(q[0][0]-h,u[0],u[2],u[1])]+q[:2]
  for r in range(4):                                     # successive parabolas
    if len(q)<3: break
    X=np.array([v[0] for v in q]); Y=np.array([v[1] for v in q]); c=np.polyfit(X-X[1],Y,2); lm=X[1]-c[1]/2/c[0]; i=np.argmin(abs(X-lm)); w=.03/(r+1)
    o=groot(pg,np.exp(lm),q[i][1],eta,q[i][3]); u=groot(pg,np.exp(lm-w),o[0],eta,o[1]); v=groot(pg,np.exp(lm+w),o[0],eta,o[1]); q=[(lm-w,*u[:1],u[2],u[1]),(lm,o[0],o[2],o[1]),(lm+w,v[0],v[2],v[1])]
  m=q[1]; D,x=unpf(m[3],np.exp(m[0]))
  print('YIELD pg',pg,'k',k,'phi %.4f gamma_y %.5f Dr %.4f p %.3f'%(ph,m[1],np.exp(m[0]),m[2]),'D',np.round(D,5),'x',np.round(x,5),'curv ok',q[0][1]<m[1]>q[2][1],'t%.0f'%(time.time()-t),flush=True)
