"""One sample with three very close detunings: the width is far above A_{N,k} (float).
Usage: python3 -I triple_example.py"""
import itertools, numpy as np
def ratio(w, k):
    w = np.sort(np.array(w)); N = len(w); S = np.array(list(itertools.combinations(range(N), k)))
    M = np.zeros((len(S), N)); M[np.arange(len(S))[:, None], S] = 1
    ev = np.linalg.eigvals(np.diag(M@w - 1j*k/N) + ((M@M.T) == k-1)*(-1j/N))
    return -ev.imag.max()/(N/8*(np.sort(np.diff(w))[:k]**2).sum())
rest = [.1, .27, .58, .74, .93]
print("two separate close pairs, N=9, k=2: Gamma/A = %.4f" % ratio(rest + [.4, .4001, .65, .6501], 2))
print("one close triple,         N=8, k=2: Gamma/A = %.3e" % ratio(rest + [.4, .4001, .4002], 2))
