"""Many seeds of the likelihood simulation of verify.py against its table with the time proxy. 12 processes.
usage: likelihood_many.py verify.py certificate.json"""
import sys, importlib.util, json, numpy as np
from multiprocessing import Pool
sp=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
C=json.load(open(sys.argv[2])); N=600000
def f(a): return a, v.likelihood_run(C,a[0],12.0,N,a[1])
jobs=[(e,s) for e in (.05,.03,.01) for s in range(101,109)]
with Pool(12) as p: r=p.map(f,jobs,chunksize=1)
for e in (.05,.03,.01):
    x=np.array([q for a,q in r if a[0]==e]); m=x.mean(0); k=len(x)**.5
    J,b=v.policy_values(C,e,12.0); base=.25*np.log(np.exp(4)-1)-.5*np.log(e)
    print('eps %g: J sim %.6f +- %.6f table %.6f, diff/(eps^2) %.3f +- %.3f | b sim %.6f +- %.6f table %.6f | R sim %.5f | calib %.5f +- %.5f'%(e,m[4],m[5]/k,J,(m[4]-J)/e**2,m[5]/k/e**2,m[0]-base,m[1]/k,b,m[4]*np.exp(8*(m[0]-base)),m[2],m[3]/k))
