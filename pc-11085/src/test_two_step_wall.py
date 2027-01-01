import sys,json,math; sys.path.insert(0,'..'); import numpy as np, verify as v
from scipy.special import ndtr,log_ndtr
C=json.load(open('../certificate.json')); z=np.linspace(-9,9,361); wz=(z[1]-z[0])*np.exp(-z*z/2)/math.sqrt(2*math.pi)
def H2(w,phi):   # two-step trial, nested smooth trapezoid sums, no monotone sums
    D0,D1,x1,x2,Dr,g,pg=[w[k] for k in ('D0','D1','x1','x2','Dr','gamma','pg')]; eta=math.log(phi/pg); h=np.linspace(-14,18,6401); f=np.zeros_like(h)
    for t,q in zip(z,wz): f+=q*np.exp(x1*v.f1(h+math.sqrt(D0-D1)*t,D1,x2))
    f=np.minimum(np.log(f)/x1,0); hp=h+eta-D0/2; q=np.zeros_like(h)
    for t,p in zip(z,wz): a=2*Dr-D0+g*g*t*t; q+=p*ndtr((hp+a/2)/math.sqrt(a))
    G1=1+x2*D1; G0=G1+x1*(D0-D1); T=.5*(math.log(G1)/x2+math.log(G0/G1)/x1+(2*Dr-D0)/G0); return 1+pg/2*(h[1]-h[0])*float((np.exp(hp)*q*f).sum())/T
for k,ph in (('g0',7.454),('g30',7.416),('pg5',7.339)):
    w=C['walls'][k]; e=math.log(ph/w['pg']); a=(w['pg'],w['Dr'],w['gamma'],e,w['D0'],w['D1'],w['x1'],w['x2']); print('wall',k,'true %.3e  upper h=3e-4 %.3e  upper h=1e-3 %.3e'%(H2(w,ph),v.trial2_upper(*a,.0003),v.trial2_upper(*a,.001)))
