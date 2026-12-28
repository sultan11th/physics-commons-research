"""Turn a solver result (npz) into an integer certificate. usage: make_cert.py d in.npz out.json.gz bits rank_tol
Output blocks: exponents of orbit representatives, group elements, signs, integer factor L (rows = squares). Gram = L^T L / 4^bits."""
import sys, os, json, gzip, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sos2 import setup
d=int(sys.argv[1]); z=np.load(sys.argv[2]); bits=int(sys.argv[4]); rt=float(sys.argv[5])
blocks,b,zero,U,E=setup(d,'full'); out=[]
for i,B in enumerate(blocks):
    X=z['X%d'%i]; X=(X+X.T)/2; w,Q=np.linalg.eigh(X); keep=w>rt
    # v_i normalised = orbit sum / sqrt(|H| |St|)  -> absorb the norm in L
    L=(Q[:,keep]*np.sqrt(w[keep])).T/np.sqrt(len(B['H'])*B['st'])[None,:]
    Li=np.rint(L*2.0**bits).astype(np.int64)
    out.append(dict(charge=int(B['q']),group=B['H'],signs=list(B['chi']),reps=B['R'].tolist(),L=Li.tolist()))
    print(i,B['q'],B['chi'],X.shape,'rank',int(keep.sum()),'max',int(abs(Li).max()) if Li.size else 0)
s=json.dumps(dict(d=d,bits=bits,blocks=out),separators=(',',':'))
with open(sys.argv[3],'wb') as f:
    with gzip.GzipFile(fileobj=f,mode='wb',mtime=0,compresslevel=9) as g: g.write(s.encode())
print('bytes',os.path.getsize(sys.argv[3]))
