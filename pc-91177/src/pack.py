"""Joins the piece trees into cover.bin. usage: python3 -I pack.py TREEDIR OUTFILE"""
import json,zlib,struct,sys
import numpy as np
E=json.load(open(sys.argv[1]+'/ends.json')); T=[np.fromfile(sys.argv[1]+f'/{i:03d}.bin',np.uint8) for i in range(len(E)-1)]
# merge breadth first: split each tree in levels
lv=[]
for t in T:
    p=0;n=1;L=[]
    while n: s=t[p:p+n]; assert len(s)==n; L.append(s); p+=n; n=2*int((s<4).sum())
    assert p==len(t); lv.append(L)
D=max(map(len,lv)); sym=np.concatenate([L[d] for d in range(D) for L in lv if d<len(L)])
raw=struct.pack('<I',len(E)-1)+np.array(E,'<f8').tobytes()+sym.tobytes()
open(sys.argv[2],'wb').write(zlib.compress(raw,9)); print(len(sym),(sym>3).sum(),np.bincount(sym),len(zlib.compress(raw,9)))
