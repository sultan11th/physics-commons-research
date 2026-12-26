# usage: python3 -I mkrid.py LIST.out.xz ROWS.npz OUTDIR : decodes rows_1_2.npz. Writes for k = 1, 2
#   OUTDIR/row_k.rid    one line per ridge orbit: orbit of the neighbour, orbit size, the neighbour as 30 integers (input of sets.cpp, output format of rec12.cpp)
#   OUTDIR/start_k.known the same neighbours alone (start set for rec12.cpp)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from mkrows import act
C, R = read_list(sys.argv[1]); SL = prim(R[:, None] - C @ table().T); F = functionals(SL).astype(I64); z = np.load(sys.argv[2])
key = {tuple(v): i for i, v in enumerate(VT.tolist())}
for k in (1, 2):
    j, e = z[f'j{k}'].astype(I64), z[f'e{k}'].astype(I64); N = act(e, F[j]); I = np.nonzero(SL[k] == 0)[0]; G = np.arange(384 * 3840); st = []
    for a in range(0, len(G), 50000): g = G[a:a + 50000]; st.append(g[(act(g, np.broadcast_to(F[k], (len(g), 30))) == F[k]).all(1)])
    st = np.concatenate(st); pos = {v: i for i, v in enumerate(I.tolist())}; P = np.array([[pos[key[tuple(v)]] for v in act(np.full(len(I), g), VT[I]).tolist()] for g in st]); w = np.random.default_rng(5).integers(0, 2**44, len(I)).astype(float); W = w[P].T; n = np.empty(len(j), I64)
    for a in range(0, len(j), 5000): B = ((N[a:a + 5000] @ VT[I].T) == 0).astype(float); n[a:a + 5000] = len(P) // ((B @ W) == (B @ w)[:, None]).sum(1)
    np.savetxt(f'{sys.argv[3]}/row_{k}.rid', np.concatenate([j[:, None], n[:, None], N], 1), '%d'); np.savetxt(f'{sys.argv[3]}/start_{k}.known', N, '%d'); print(k, len(j), n.sum(), flush=True)
