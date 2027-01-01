"""Summary of the self-consistent runs: mean and standard error over sweeps 4 to 9 of each log. usage: table.py RUNS_DIR"""
import glob, re, sys, numpy as np
key = lambda s: (float(s.split("phi")[1].split("_")[0]), float(s.split("lam")[1][:-4]))
COL = (("chi1", "chi1out"), ("chi2", "chi2"), ("chi3", "chi3"), ("MC0", "MC0"), ("massabove.25", "tail.25"), ("s2(1+chi1)", r"E: s2\*\(1\+chi1\)"))
for f in sorted(glob.glob(sys.argv[1]+"/scf_phi*_lam*.log"), key=key) + sorted(glob.glob(sys.argv[1]+"/step_*.log")):
    L = [l for l in open(f) if l.startswith("it ")]
    if len(L) < 10: continue
    g = lambda k: np.array([float(re.search(k+r" (-?[\d.]+)", l).group(1)) for l in L[4:]])
    print(f.split("/")[-1][:-4], *(f"{n} {g(k).mean():.4f}({g(k).std(ddof=1)/6**.5:.4f})" for n, k in COL))
