# independent check of the covariance routine of verify.py: direct 50-digit integrals of the spectrum, and large-argument branch
import mpmath as mp, numpy as np, re, sys
src=open(sys.argv[1]).read(); a=src.index("def M1("); b=src.index("def cov0("); ns={}
exec("import numpy as np\nfrom scipy.special import hyp1f1, gamma\n"+src[a:b],ns)
mp.mp.dps=50; w=0
for d in(2,3):
  for xi in(.3,.5,1.,1.5,1.7):
    for r in(1e-3,.0199,.0201,.5,3.,15.4,15.6,40.,1e3,1e6):
      X=mp.mpf(xi);z=mp.mpf(r)**2/4;K=mp.gamma(mp.mpf(d)/2+1)/mp.gamma(mp.mpf(d)/2+1+X/2)/mp.mpf(4)**(X/2)/d
      LL=mp.mpf(d-1)/d*(mp.hyp1f1(-X/2,mp.mpf(d)/2+1,-z)-1)/K; g=(mp.hyp1f1(-X/2,mp.mpf(d)/2,-z)-1)/K
      l,t=ns['cov'](np.array([r]),xi,d); w=max(w,abs(l[0]/LL-1),abs(t[0]/(g-LL/(d-1))-1))
print('max rel error',mp.nstr(w,5))
# spectrum integral d=3, direct: trace/(d-1) ~ int (1-sin(kr)/(kr)) k^(-1-xi) e^{-k^2} dk
mp.mp.dps=20
def f(r,X):return mp.quad(lambda k:(1-mp.sinc(k*r))*k**(-1-X)*mp.exp(-k*k),[0,.5,1,2,4,8])
h=lambda r,X:mp.hyp1f1(-X/2,1.5,-mp.mpf(r)**2/4)-1
print('spectrum ratio',[mp.nstr(f(2.,X)/f(.7,X)/(h(2.,X)/h(.7,X)),12) for X in(mp.mpf('.5'),mp.mpf('1.5'))])
# directions of Lemma 3: constant in (8), N=4 d=2, random shapes
rng=np.random.default_rng(1);N=4;M0=7;om=rng.normal(size=(M0,N,2));om/=np.abs(om).max()*3
worst=9;tau=np.logspace(-4,4,200)
for _ in range(3000):
  x=rng.normal(size=(N,2))*10**rng.uniform(-2,2,size=(N,1));best=0
  for m in range(M0):
    c=min((np.linalg.norm((x[i]-x[j])[None]+tau[:,None]*(om[m,i]-om[m,j])[None],axis=1)/(np.linalg.norm(x[i]-x[j])+tau)).min() for i in range(N) for j in range(i))
    best=max(best,c)
  worst=min(worst,best)
print('constant c1 in (8), sampled min over shapes of best direction:',worst)
