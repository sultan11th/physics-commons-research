"""Float computation, not part of the proof: lowest energies of the all-A and the all-B sector on the open cylinder at zero
temperature. Usage: python3 -I cylinder_ground_state.py"""
import numpy as np
t = 1.275583194328851
sz = np.array([[1, 0], [0, -1]], complex); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]])
T1, T2 = -(sz + 1j * sx) / 2, -(sz + 1j * sy) / 2
for L in (3, 4, 5, 6, 7, 8, 9, 10, 20, 40, 100):
    up = np.eye(L, k=1); EA = 0.0
    for k in 2 * np.pi * np.arange(L) / L:
        w = np.linalg.eigvalsh(np.kron(np.eye(L), sz + T1 * np.exp(1j * k) + T1.conj().T * np.exp(-1j * k)) + np.kron(up, T2) + np.kron(up.T, T2.conj().T))
        EA += w[w < 0].sum()
    path = np.diag(np.tile([-t, t], L)[:2 * L - 1], 1); w = np.linalg.eigvalsh(path + path.T); EB = L * w[w < 0].sum()
    print("L = %3d   E(all B) - E(all A) = %9.4f   per L = %8.4f" % (L, EB - EA, (EB - EA) / L))
