"""Experiment, independent of the proof: deficit of regular N-gons by ray shooting in one symmetry sector.
Usage: python3 -I polygon_rays.py N [N ...]. Prints N, tolerance, radius L, deficit Delta, Delta*sqrt(N/log N)."""
import sys
import numpy as np
def deficit(N, L, nb=300, na=4, nr=30000, nphi=240, tol=0.0):
    # image radius range and source radius range
    phi0 = 2 * np.pi / N
    # the doubly covered strip is L - 1/L < |y| < L, only this neighborhood is resolved
    R0, R = max(L - 6 / L, 0.0), L + 6 / L
    ymin, ymax = max(L - 2.5 / L, 0.0), L + 1.5 / L
    H = np.zeros((nb, na))
    # refine rays near the ring, where images of the whole range are formed
    d = L * phi0
    u = (np.arange(nr) + .5) / nr
    edges = []
    A = np.sort(np.concatenate([np.linspace(R0, R, nr + 1), L + np.linspace(-6 * d, 6 * d, nr + 1)]))
    A = np.unique(A[(A >= R0) & (A <= R)])
    rm = (A[1:] + A[:-1]) / 2; da = (A[1:] ** 2 - A[:-1] ** 2) / 2 * phi0 / nphi
    for k in range(nphi):
        ph = (k + .5) / nphi * phi0
        z = rm * np.exp(1j * ph)
        x = np.log(rm / L) * N
        zn = np.exp(np.clip(x, -700, 700) + 1j * N * ph)       # (z/L)^N
        G = np.where(x < 0, zn / (zn - 1), 1 / (1 - 1 / zn)) / z
        y = z - np.conj(G)
        r = np.abs(y); t = np.mod(np.angle(y), phi0) / phi0
        i = np.floor((r - ymin) / (ymax - ymin) * nb).astype(int); j = np.minimum((t * na).astype(int), na - 1)
        ok = (i >= 0) & (i < nb)
        np.add.at(H, (i[ok], j[ok]), da[ok])
    e = np.linspace(ymin, ymax, nb + 1)
    cell = ((e[1:] ** 2 - e[:-1] ** 2) / 2 * phi0 / na)[:, None]
    mu = H / cell
    return 2 * np.pi - N * (cell * (mu >= 2 - tol)).sum()
for N in map(int, sys.argv[1:]):
    s = np.sqrt(N / np.log(N)); L0 = s ** .5
    # inside the doubly covered strip mu exceeds 2 only slightly, so ray noise needs a tolerance
    for tol in (0.03, 0.06):
        best = min((deficit(N, c * L0, tol=tol), c * L0) for c in (.6, .8, 1., 1.25, 1.6))
        print(N, f"tol={tol} L={best[1]:.3f} Delta={best[0]:.4f} ratio={best[0]*s:.3f}", flush=True)
