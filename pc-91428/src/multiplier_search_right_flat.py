import numpy as np, sys; sys.path.insert(0,sys.argv[1])
from multiplier_search import F,pts
P=pts('B01',31); grid=[(t,s,0,w) for t in (1.5,2,2.5,3,3.5,4) for s in range(2,15,2) for w in range(0,25,2)]
V=np.array([F('B01',*P,p) for p in grid]); i=V.min(1).argmax(); print('single',grid[i],V.min(1).max(),'all',V.max(0).min())
cur=V[i]
for k in range(3):
    j=np.minimum(np.maximum(cur,V),6).min(1); q=j.argmax(); print(grid[q],j.max()); cur=np.maximum(cur,V[q])
print('greedy mean'); cur=np.full(V.shape[1],-20.)
for k in range(8):
    q=np.clip(np.maximum(cur,V),-20,3).mean(1).argmax(); cur=np.maximum(cur,V[q]); print(grid[q],cur.min())
