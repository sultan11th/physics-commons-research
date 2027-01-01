# k=1 wall root
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cert import *; from scipy.optimize import minimize
def H1(pg,Dr,g,eta,D0,x1,h=.01,A=40.,B=20.):
  x=np.arange(-A,B,h); gg=1+x1*D0; z=x/math.sqrt(D0)
  from scipy.special import log_ndtr
  f=np.logaddexp(log_ndtr(z),-x1*x*x/(2*gg)-.5*math.log(gg)+log_ndtr(-z/math.sqrt(gg)))/x1
  hp=x+eta-D0/2; return .5*(math.log(gg)/x1+(2*Dr-D0)/gg)+pg/2*h*np.sum(np.exp(hp)*qgam(hp,2*Dr-D0,g,nz=61)*f)
def root(pg,Dr,g,D0,x1):
  lo,hi=0.,.6
  for _ in range(45):
    m=(lo+hi)/2
    if H1(pg,Dr,g,m,D0,x1)>0: lo=m
    else: hi=m
  return hi
if __name__=='__main__':
  pg,Dr,g=[float(v) for v in sys.argv[1:4]]
  r=minimize(lambda p:root(pg,Dr,g,2*Dr/(1+math.exp(p[0])),math.exp(p[1])),[-.8,1.6],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-9))
  print('WALL1',pg,Dr,g,'eta %.6f phi %.5f'%(r.fun,pg*math.exp(r.fun)),'D0',2*Dr/(1+math.exp(r.x[0])),'x1',math.exp(r.x[1]))
