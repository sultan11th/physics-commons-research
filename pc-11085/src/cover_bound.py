# certified-style upper bound: cover Dr in (0,3] with intervals, one-step trial. prints max over intervals of H bound
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));  from wall_one_step import *
from scipy.special import log_ndtr
def H1b(pg,DrR,DrL,g,eta,D0,x1,h=.02,A=30.,B=12.):
  # first term at right end, second with v at left end
  x=np.arange(-A,B,h); gg=1+x1*D0; z=x/math.sqrt(D0)
  f=np.logaddexp(log_ndtr(z),-x1*x*x/(2*gg)-.5*math.log(gg)+log_ndtr(-z/math.sqrt(gg)))/x1
  hp=x+eta-D0/2; T=.5*(math.log(gg)/x1+(2*DrR-D0)/gg); return 1+1/T*pg/2*h*np.sum(np.exp(hp)*qgam(hp,2*DrL-D0,g,nz=61)*f)
def cl(p): return min(max(p[0],-4),4),min(max(p[1],-1),4)
def opt(pg,R,L,g,eta):
  b=None
  r=minimize(lambda p:H1b(pg,R,L,g,eta,2*L/(1+math.exp(cl(p)[0])),math.exp(cl(p)[1])),[-.5,1.7],method='Nelder-Mead',options=dict(xatol=1e-2,fatol=1e-6,maxiter=60)); r.x=np.array(cl(r.x)); return r.fun,2*L/(1+math.exp(r.x[0])),math.exp(r.x[1])
if __name__=='__main__':
  pg,phi,g,a,b,q=[float(v) for v in sys.argv[1:7]]; eta=math.log(phi/pg); R=b; w=-9;c=[]
  while R>a:
    L=R/q; f,D0,x1=opt(pg,R,L,g,eta); c.append((R,L,D0,x1,f)); w=max(w,f); R=L
  i=max(c,key=lambda t:t[4]); print('UP',phi,g,'intervals',len(c),'max H %.5f at Dr %.3f'%(w,i[0]),'small end',c[-1][0],c[-1][4])
