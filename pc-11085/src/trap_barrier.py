import sys,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from trap_opt import *; from scipy.optimize import minimize
out=[]; p=np.log([.5,2.5,.3])
for eta in (0,.03,.06,.09,.12,.15,.18,.21,.24,.265,.29):
    F=lambda p:up_1(5.5,3.,eta,*np.exp(p),h=.01) if p[1]<math.log(5.5) and math.log(1e-3)<p[0]<p[1]-.05 and p[2]<0 else 9.
    o=min((minimize(F,q,method='Nelder-Mead',options=dict(maxfev=250)) for q in (p,np.log([.1,3.,.1]),np.log([1.5,3.,.5]))),key=lambda o:o.fun); p=o.x; e,D0,x1=np.exp(p); out.append((eta,e,D0,x1,up_1(5.5,3.,eta,e,D0,x1,h=.002))); print('eta %.3f ep %.4f D0 %.3f x1 %.4f up %.4f'%out[-1],flush=True)
json.dump(out,open('../runs/barrier_trials.json','w'))
