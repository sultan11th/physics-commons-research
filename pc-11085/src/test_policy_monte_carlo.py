# importance-sampled start (density of a tilted weight), antithetic noise, batches
import sys,json,math; sys.path.insert(0,'..'); import numpy as np, verify as v
from scipy.special import ndtr
C=json.load(open('../certificate.json')); rng=np.random.default_rng(int(sys.argv[1])); k,ph=sys.argv[2],float(sys.argv[3])
c=dict(C['policies'][k]); c['eta']=math.log(ph/c['pg']); D=list(c['D'])+[0.]; L=len(c['b']); g=c['gamma']
H=np.linspace(-13,12,20001); hp=H+c['eta']-D[0]/2; r=c['pg']/2*np.exp(hp)*np.maximum(v.qgam(hp,2*c['Dr']-D[0],g),0)      # exact start density
# pilot for P(X_end<0|h) and E N^2
def run(h,Z):
    X=h.copy(); N=np.zeros_like(h)
    for l in range(L): be=c['b'][l]*v.w_(X,c['s'][l]); N-=be; X=X+be+math.sqrt(D[l]-D[l+1])*Z[l]
    N+=np.minimum(X,0); return N*N,(X<0)*1.0
q=np.sqrt(ndtr(-H/math.sqrt(D[0])))
pd=r*q+1e-12; cdf=np.r_[0,np.cumsum((pd[1:]+pd[:-1])/2)]*(H[1]-H[0]); Zt=cdf[-1]; out=[]
for b in range(100):
    n=100000; u=(np.arange(n)+rng.random(n))/n*Zt; i=np.clip(np.searchsorted(cdf,u)-1,0,20000-1); h=H[i]+(u-cdf[i])/(cdf[i+1]-cdf[i])*(H[1]-H[0]); dens=(cdf[i+1]-cdf[i])/(H[1]-H[0])/Zt
    w=np.interp(h,H,r)/dens/n; Z=rng.standard_normal((L,n)); e1,s1=run(h,Z); e2,s2=run(h,-Z); out.append(((w*(e1+e2)/2).sum(),(w*(s1+s2)/2).sum()))
o=np.array(out); m=o.mean(0); se=o.std(0,ddof=1)/100**.5; V,Sg,tot,_=v.policy(c,24.,16.,.25,44.)
print('%s E_tot code %.5f MC %.5f +- %.5f (%.1f s)  last slope code %.5f MC %.5f +- %.5f (%.1f s)'%(k,tot,m[0],se[0],(m[0]-tot)/se[0],Sg[-1],m[1],se[1],(m[1]-Sg[-1])/se[1]))
