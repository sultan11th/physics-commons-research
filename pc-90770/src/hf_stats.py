# usage: python3 -I hf_stats.py seedfile1 seedfile2 ...   (files written by hf_batch.sh, one independent seed each)
# S(i omega) = 1 - 2i Delta G(i omega) at the three lowest Matsubara frequencies is extrapolated quadratically to omega = 0,
# method A: log S, method B: 1/G. Then a linear fit in dt^2 for each seed and temperature. Mean and standard error over seeds.
# Method A was fixed before these runs. It failed, because log S is singular near a zero of S, which lies at small omega for a
# resonance near the Fermi level. At U=0, where the rule is exact, A is wrong by up to 30 percent and B is exact (control below).
# The rule predicts phase/2pi - n = 0 and |S(0)| = 1 at temperature 0. The errors shown are statistical only.
import sys, numpy as np
from collections import defaultdict
q = lambda f: (15 * f[0] - 10 * f[1] + 3 * f[2]) / 8
def extrapolate(S, D):
    return np.exp(q(np.log(S))), 1 - 2j * D / q(2j * D / (1 - S))
data = defaultdict(lambda: defaultdict(list))
for k, f in enumerate(sys.argv[1:]):
    for line in open(f):
        t = line.split()
        if t[0] == 'done':
            continue
        e, U, D, b = map(float, t[:4]); L = int(t[4]); S = np.array([complex(float(t[i]), float(t[i + 1])) for i in (9, 12, 15)])
        row = [(b / L) ** 2, float(t[7])]
        for z in extrapolate(S, D):
            ph = (np.angle(z) / (2 * np.pi)) % 1; row += [ph - row[1], abs(z)]
        data[(e, U, D)][(k, b)].append(row)
def show(tag, a):
    a = np.array(a); m = a.mean(0); s = a.std(0, ddof=1) / np.sqrt(len(a))
    print(tag, "  ".join(f"{nm}={m[i]:.4f}+-{s[i]:.4f}" for i, nm in enumerate(("n", "A: phase/2pi-n", "|S(0)|", "B: phase/2pi-n", "|S(0)|"))), f"({len(a)} seeds)")
for p, d in data.items():
    e, U, D = p; y = .5
    for _ in range(300):
        y = .5 * y + .5 * (.5 - np.arctan((e + U * y) / D) / np.pi)
    print(f"eps={e} U={U} Delta={D}   Hartree n={y:.4f}")
    fit = defaultdict(list)
    for (k, b), v in d.items():
        v = np.array(sorted(v)); fit[b].append([np.polyfit(v[:, 0], v[:, i], 1)[1] for i in range(1, 6)])
    for b in sorted(fit):
        show(f"  beta={b:.0f}, dt->0:", fit[b])
print("control U=0, Delta=0.8, exact G, exact answer 0 and 1:")
for e in (.25, .05):
    for b in (20, 40, 80):
        G = 1 / (1j * (2 * np.arange(3) + 1) * np.pi / b - e + .8j); r = []
        for z in extrapolate(1 - 1.6j * G, .8):
            r += [(np.angle(z) / (2 * np.pi)) % 1 - .5 + np.arctan(e / .8) / np.pi, abs(z)]
        print(f"  e={e} beta={b}: A: phase/2pi-n={r[0]:.4f} |S(0)|={r[1]:.4f}  B: phase/2pi-n={r[2]:.4f} |S(0)|={r[3]:.4f}")
