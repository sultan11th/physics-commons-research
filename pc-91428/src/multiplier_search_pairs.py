import numpy as np, sys; sys.path.insert(0,sys.argv[1])
from multiplier_search import F,pts
import itertools
for kind,grid in [('B01',[(t,s,0,0) for t in np.arange(1,4.1,.2) for s in np.arange(3,16.1,1)]),('B00',[(t,s,q,0) for t in np.arange(1.6,4.1,.4) for s in np.arange(5,16,1) for q in (.5,.75,1,1.5)]),
  ('B10',[(t,0,0,0) for t in np.arange(.5,4.1,.25)]),('B11',[(t,0,0,0) for t in np.arange(0,4.1,.25)]),('A0',[(t,1,0) for t in np.arange(1,6,.2)]),('A1',[(t,1,0) for t in np.arange(1,6,.2)])]:
    P=pts(kind,31); V=np.array([F(kind,*P,p) for p in grid]); print(kind,'best single',grid[V.min(1).argmax()],V.min(1).max(),'all',V.max(0).min())
    if len(grid)<400:
        b=(-1e9,)
        for i,j in itertools.combinations(range(len(grid)),2):
            m=np.maximum(V[i],V[j]).min()
            if m>b[0]: b=(m,grid[i],grid[j])
        print('   pair',b)
