"""Symmetric flows for the certificate file. Usage: symflows.py SRC_DIR OUT EPS N AL1,AL2,.."""
import sys, json; sys.path.insert(0,sys.argv[1])
from flows import Basis, solve, start
import numpy as np
eps=float(sys.argv[3]); N=int(sys.argv[4]); B=Basis(N); v=solve(B,start(B,.1),eps,al=.35)[0]; out=[]
for al in [float(q) for q in sys.argv[5].split(',')]:
    v,res,mx=solve(B,v,eps,al=al); print(eps,al,'res %.1e max %.1e'%(res,mx),flush=True); out.append({'eps':eps,'N':N,'al':al,'v':v.tolist()})
json.dump(out,open(sys.argv[2],'w'))
