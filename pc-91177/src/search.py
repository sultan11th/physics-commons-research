"""Search for the subdivision tree. usage: python3 -I search.py SIGMA0 SIGMA1 MODE OUTFILE
Writes the tree of one sigma piece, breadth first (one byte per box), see verify.py."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np, verify as V
GOAL = V.C0 * (1 + 1e-9)
def evalb(B, mode, ch=1000):
    dead = np.zeros(len(B), bool); lb = np.full(len(B), -1e9)
    for i in range(0, len(B), ch):
        c, d = V.source(B[i:i+ch]); dead[i:i+ch] = d; k = np.nonzero(~d)[0]
        if len(k):
            c, _ = V.source(B[i+k]); l = V.bound_B(c) if mode == 2 else np.where(c['b'].lo > 0, V.bound_A(c, mode == 0), -1e9)
            lb[i+k] = np.nan_to_num(l, nan=-1e9, neginf=-1e9)
    return dead, lb
def split(B, j):
    m = .5*(B[:,2*j]+B[:,2*j+1]); a = B.copy(); b = B.copy(); a[:,2*j+1] = m; b[:,2*j] = m; return a, b
def main(s0, s1, mode, out):
    t = time.time(); root = np.array([s0, s1, 0, 1, 0, 1, 0, 1.]); B = root[None]; syms = []; dep = 0
    while len(B):
        dead, lb = evalb(B, mode); ok = (lb >= GOAL) & ~dead; q = ~ok & ~dead; R = B[q]; L = lb[q]
        s = np.where(dead, 7, 4 + mode).astype(np.uint8)
        if len(R):
            sc = []
            for j in range(4):
                v = 0
                for h in split(R, j):
                    d, l = evalb(h, mode); v = v + np.where(d, GOAL+.02, np.clip(l, -50, GOAL+.01))
                sc.append(v)
            sc = np.array(sc); w = np.array([(R[:,2*j+1]-R[:,2*j])/(root[2*j+1]-root[2*j]) for j in range(4)])
            ax = (sc+1e-3*w).argmax(0); flat = sc.max(0)-2*np.clip(L, -50, None) < 1e-3; ax = np.where(flat, w.argmax(0), ax)
            s[q] = ax; i = np.arange(len(R)); mid = .5*(R[i,2*ax]+R[i,2*ax+1])
            N = np.repeat(R, 2, axis=0); N[2*i, 2*ax+1] = mid; N[2*i+1, 2*ax] = mid
        else: N = B[:0]
        syms.append(s); B = N; dep += 1
        if dep > 60 or len(B) > 2000000: print('FAILED', s0, s1, mode, R[:2]); return 1
    s = np.concatenate(syms); s.tofile(out); print('%g %g mode %d boxes %d leaves %d depth %d time %.0f' % (s0, s1, mode, len(s), (s > 3).sum(), dep, time.time()-t), flush=True)
if __name__ == '__main__': sys.exit(main(float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
