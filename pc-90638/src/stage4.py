# k=0: -G0 <= -G0+P_al, P_al = azimuthal mean of 1/(s^2+t^2+C+lam sp.tp+lam al(z+z')-lam al^2): sign of kernel = (z-al)(z'-al)
import sys, json, numpy as np
d=sys.argv[1]; src=sys.argv[2]; als=[float(q) for q in sys.argv[3].split(',')]; it=int(sys.argv[4]); outp=sys.argv[5]; IJ=[int(q) for q in sys.argv[6].split(',')]; mm=sys.argv[7]; WW=sys.argv[8].split(',')
o=json.load(open(src)); cc=np.array(o['c'])
sys.argv=[sys.argv[0],mm,WW[0],WW[1],WW[2],str(IJ[0]),str(IJ[1]),'x']
sys.path.insert(0,d)
from stage1 import *
c0=np.zeros(IJ); c0[:cc.shape[0],:cc.shape[1]]=cc; c0=c0.ravel()
z=s*U; B2=(lam*s[:,None]*s[None])**2*((1-U*U)[:,None]*(1-U*U)[None]); D=(s*s)[:,None]+(s*s)[None]+C
allb=[9]
for al in als:
    Q=D+lam*al*(z[:,None]+z[None])-lam*al*al
    KP=K0+2*np.pi/np.sqrt(Q*Q-B2)*E; sg=np.sign(z-al)
    assert (KP*sg[:,None]*sg[None]).min()>-1e-9
    st={};best=[9]
    def obj(c):
        E_,dE=eta(c); E_=np.maximum(E_,1e-12); l=[];g=[]
        for k,M in ((0,KP),(1,K1)):
            q,v=top(M,1/np.sqrt(E_),st.get(k)); st[k]=v; l.append(q); g.append(-q*(F@(v*v*dE/E_)))
        l=np.array(l);mx=l.max();w=np.exp(800*(l-mx))
        if mx<best[0]: best[:]=[mx,c.copy(),l]
        return mx+np.log(w.sum())/800,(w[0]*g[0]+w[1]*g[1])/w.sum()
    obj(c0); i0=best[2]
    if it: minimize(obj,c0,jac=True,method='BFGS',options=dict(maxiter=it))
    print(al,"initial",i0,"optimised",best[0],best[2],"min eta",eta(best[1])[0].min(),flush=True)
    if best[0]<allb[0]: allb=[best[0],best[1],al,best[2]]
json.dump(dict(m=float(mm),al=allb[2],c=allb[1].reshape(IJ).tolist(),l=allb[3].tolist()),open(outp,'w'))
print(np.round(allb[1].reshape(IJ),3).tolist())
