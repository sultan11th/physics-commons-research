# explores the region a_*(c) < a < A(c) = sup_h A(c,h) (illustration, not a proof)
import numpy as np
from scipy.optimize import minimize_scalar, brentq
def A(c,h): return c/h*np.log((1-h)/(1-2*h))/np.log((1-h)/(1-h-c))
def Asup(c):
    f=lambda u: -A(c,1-c-np.exp(u))
    g=np.linspace(-60,np.log(1-c-1e-3),4000); v=[f(u) for u in g]; i=int(np.argmin(v))
    r=minimize_scalar(f,bounds=(g[max(i-1,0)],g[min(i+1,len(g)-1)]),method='bounded',options=dict(xatol=1e-12))
    return -r.fun,np.exp(r.x)
def ast(c): return (1+np.sqrt(1-c))/2
def qian(c):  # a needed by the public escape condition
    f=lambda a: -np.log(1-c)-(np.log(a/c)-1+2*c/a)
    if f(ast(c))>0: return ast(c)
    if f(1.0)<=0: return float('nan')
    return brentq(f,ast(c),1)
if __name__=="__main__":
    for c in (.50001,.5001,.5002,.5003,.50031,.505,.509): 
        s,d=Asup(c); print(f"c={c}  a_*={ast(c):.6f}  A(c)={s:.6f} at delta=1-c-h={d:.3e}  escape condition of 10033 from a={qian(c):.6f}")
    print("largest c with A(c)>a_*(c):",brentq(lambda c:Asup(c)[0]-ast(c),.5001,.501))
