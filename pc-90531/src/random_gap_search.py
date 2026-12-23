import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from fns import *
rng=np.random.default_rng(int(sys.argv[2])); d=int(sys.argv[3])
for t in range(int(sys.argv[4])):
    R=np.diag(rng.dirichlet(np.ones(d)*3)) if t%2 else np.eye(d)/d
    T=[]
    for k in range(2):
        M=rng.integers(-3,4,size=(d,d)).astype(float); M=M+M.T; M-=np.trace(M)/d*np.eye(d); T.append(M/10)
    a,_,_=f_nh(*T,R); lo,ub,Y=f_mi(*T,R)
    print(t,'nh %.6f mi [%.6f,%.6f] rel gap %.2e'%(a,lo,ub,1-ub/a),flush=True)
