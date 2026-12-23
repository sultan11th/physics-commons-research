import sys; sys.path.insert(0,sys.argv[1]); from multi import *
from scipy.special import dawsn,erfc
np.seterr(all='ignore')
r=np.exp(np.linspace(-40,4,40001));dr=r*(np.log(r[1]/r[0]));a=1.
u=erfc(r)/r;hu=v*(erf(r)/r**2-2*dawsn(r)/r)
print("exact a=1:",(u*hu*r*r*dr).sum()/(u*u*r*r*dr).sum())
o=np.zeros((1,3))
for q in(3.,2.,1.5):
  for top in(1e20,1e60,1e150,1e280):
    s=q**np.arange(.5,np.log(top)/np.log(q));L=np.log(top);w=(1-np.log(s)/L)*s**-.25
    S,T,V,_,_=oneel(np.repeat(o,len(s),0),s,o); print(q,top,(w@T@w-v*(w@V@w))/(w@S@w), "T",w@T@w,"V",w@V@w,"S",w@S@w)
