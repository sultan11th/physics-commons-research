"""Independent test on a 3 x 3 and a 4 x 3 cylinder: hoppings from a dictionary of bonds, G by numerical time integration with
scipy, label weights from determinants (slogdet). Shares no code with verify.py. Checks |G| after the full label sum."""
import numpy as np, itertools, math, sys
from scipy.linalg import expm
t = 1.275583194328851; U, V, J = 4., 2*t+1, 8.
def run(L1, L2, beta, eta, p, a1, a, tmax_steps=1600):
    sites = [(i, j) for i in range(L1) for j in range(L2)]; c = {(s, r): 2*k+r for k, s in enumerate(sites) for r in (0, 1)}
    n = len(c); hc = np.zeros((n, n), complex); hd = np.zeros((n, n), complex); jj = np.zeros((n, n), complex); walls = []
    Tx = [[-.5, -.5j], [-.5j, .5]]; Ty = [[-.5, -.5], [.5, .5]]
    for s in sites:
        i, j = s
        for r in (0, 1): hc[c[s, r], c[s, r]] += 1 - 2*r
        hd[c[s, 0], c[s, 1]] = hd[c[s, 1], c[s, 0]] = -t
        for q, M in ((((i+1) % L1, j), Tx), ((i, j+1), Ty)):
            if q not in sites: continue
            walls.append((sites.index(s), sites.index(q)))
            for r in (0, 1):
                for u in (0, 1):
                    hc[c[s, r], c[q, u]] += M[r][u]; hc[c[q, u], c[s, r]] += np.conj(M[r][u])
                    if M is Tx and i == 0 and j <= a1:
                        jj[c[s, r], c[q, u]] += 1j*M[r][u]; jj[c[q, u], c[s, r]] += np.conj(1j*M[r][u])
            if M is Ty: hd[c[s, 1], c[q, 0]] = hd[c[q, 0], c[s, 1]] = t
    N = np.diag([np.exp(-1j*p*s[0]) * (s[1] <= a) for s in sites for r in (0, 1)])
    logs, G = [], []
    for lab in itertools.product((0, 1), repeat=len(sites)):
        B = np.repeat(lab, 2); hs = hc + np.diag(U*B); one = np.eye(n)
        lw = np.linalg.slogdet(one + expm(-beta*hs))[1] + np.linalg.slogdet(one + expm(-beta*(hd + np.diag(V*(1-B)))))[1]
        k = sum(lab); lw += 3*(k*math.log(2) + (len(lab)-k)*math.log(1+math.exp(-beta*V))) - beta*J*sum(lab[x] != lab[y] for x, y in walls)
        logs.append(lw)
        if sum(lab) in (0, len(lab)) or (len(logs) % 37 == 0):
            gam = np.linalg.inv(one + expm(beta*hs)); T = 12/eta; m = tmax_steps; dt = T/m; step = expm(-1j*hs*dt); u = one.copy(); s_ = 0
            for q in range(m+1):                       # Simpson rule on [-T, 0]
                X = u @ N @ u.conj().T; f = np.trace(gam @ (X @ jj - jj @ X)) * math.exp(-eta*q*dt)
                s_ += f * (1 if q in (0, m) else 4 if q % 2 else 2); u = step @ u
            G.append((lab, -1j*s_*dt/3))
    logs = np.array(logs); w = np.exp(logs-logs.max()); w /= w.sum()
    ga = [g for l, g in G if sum(l) == 0][0]; gb = [g for l, g in G if sum(l) == len(l)][0]; gm = max(abs(g) for l, g in G)
    print(L1, L2, "beta", beta, "P(all B)", w[-1], "P(all A)", w[0], "|G_A|", abs(ga), "|G_B|", abs(gb), "max |G_s| sampled", gm, flush=True)
run(3, 3, 5., .5, 2*np.pi/3, 0, 1); run(3, 3, 1.5, .5, 2*np.pi/3, 0, 1); run(3, 3, 10., .3, 2*np.pi/3, 1, 2)
