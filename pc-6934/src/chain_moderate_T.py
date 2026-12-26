"""Theorem 3 at moderate T: QFI computed directly for the operator with two chains of length k and its constant H.
Usage: python3 -I chain_moderate_T.py k g T [T ...]   with eps^(2k) T = 1/g   (g=512 is the choice of the proof). Uses the tools of verify.py."""
import os, sys
a = sys.argv; sys.argv = ['x', '0']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verify.py')).read().split("if __name__")[0])
k, g = int(a[1]), float(a[2])
for T in map(float, a[3:]):
    e = Fr((1/(g*T))**(1/(2*k))).limit_denominator(2000)
    ok, H, J, G, v, u = chain_exact(k, e); S = np.real(sqrtm(tonp(G))); Si = np.linalg.inv(S); L = S@tonp(J)@Si; H = S@tonp(H)@Si; H = (H + dag(H))/2
    x, y = (S@tonp(v))[:, 0], (S@tonp(u))[:, 0]; x, y = x/np.linalg.norm(x), y/np.linalg.norm(y); psi = (x + y)/2**.5; r = np.outer(psi, psi.conj())
    F, n = qfi_long(H, L, r, T); s = f"k={k} g={g:g} T={T:g} eps={float(e):.4f} QFI/T={F/T:.2f} 8n/T={8*n/T:.2f} bound/T={4/np.pi**2*(512*T)**(-1/k)*T:.3f}"
    if k == 2: Fp, np_, pr = qfi([(H, T)], L, r, r); s += f" | projected on (v+u)/sqrt2: QFI/T={Fp/T:.2f} 8n/T={8*np_/T:.2f} pair success={pr**2:.4f}"
    print(ok, s, flush=True)
