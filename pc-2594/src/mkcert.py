# usage: python3 -I mkcert.py LIST.out.xz RID_DIR OUT.npz : collects the files RID_DIR/h_IDX.rid of the C++ programs into the table of heavy ridges
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
C, R = read_list(sys.argv[1]); inc = (R[:, None] - C @ table().T == 0).sum(1); rng = np.random.default_rng(7); H, J, N, RH, RW = [], [], [], [], []
for f in sorted(glob.glob(sys.argv[2] + '/h_*.rid'), key=lambda s: int(s.split('_')[-1][:-4])):
    h = int(f.split('_')[-1][:-4]); X = np.loadtxt(f, dtype=np.int64, ndmin=2); assert X[:, 0].min() >= 0; u = np.unique(X[:, 0])
    H.append(np.full(len(u), h)); J.append(u); N.append(np.bincount(X[:, 0], X[:, 1])[u].astype(np.int64))
    c = np.nonzero(inc[X[:, 0]] <= 45)[0]; c = rng.choice(c, min(4, len(c)), replace=False); RH.append(np.full(len(c), h)); RW.append(X[c, 2:])
H, J, N, RH, RW = map(np.concatenate, (H, J, N, RH, RW)); assert abs(RW).max() < 32000
np.savez_compressed(sys.argv[3], h=H.astype(np.int32), j=J.astype(np.int32), c=N, rh=RH.astype(np.int32), rows=RW.astype(np.int16)); print(len(np.unique(H)), len(H), N.sum(), len(RH))
