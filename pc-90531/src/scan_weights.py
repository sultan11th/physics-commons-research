import sys; sys.path.insert(0,sys.argv[1])
from one import *
for kinv in map(int,sys.argv[2].split(',')):
  A=modelA(kinv)
  for p in (.0005,.001,.002,.004,.01):
    for w in (.0025,.005,.01):
        r,a,C2,ms,_=two_copy(A,p,w); mm=min(float(v[1]) for v in ms.values())
        if mm<.03: continue
        C1,al,_=one_copy(A,p,w); lo,_=mi_lower(al,A,p,w)
        print(kinv,p,w,'margin2 %.2f NH1 %.7f MIlow-NH1 %.2e'%(mm,C1,lo-C1),'al/',(al/al[0,0]).round(3).ravel().tolist(),flush=True)
