"""Continue a stored off-centre flow to higher resolution and store it. Usage: refine.py SRC_DIR IN.json KEY S N1,N2,.. OUT_PREFIX"""
import sys, json; sys.path.insert(0,sys.argv[1])
import numpy as np
from flows import Basis, solve, pad
D=json.load(open(sys.argv[2])); eps=D['eps']; s=float(sys.argv[4]); v=np.array(D[sys.argv[3]]); B0=Basis(D['N'])
for N in [int(q) for q in sys.argv[5].split(',')]:
    B=Basis(N); v,res,mx=solve(B,pad(B0,v,B),eps,s=s,it=8); B0=B
    print('eps %g s %g N %d al %.8f res %.1e max %.1e'%(eps,s,N,v[-1],res,mx),flush=True)
    json.dump({'eps':eps,'N':N,'s':s,'off':v.tolist()},open(sys.argv[6]+'_%d.json'%N,'w'))
