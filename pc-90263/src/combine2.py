"""Two-rotation form for the 1e-10 tier: U = Rz(a) C1 Rz(b) C2 with |C1_00| = |(U C2^-1)_00| (1-D match).

Usage: python3 -I combine2.py m1d.txt out.json NAMES_COMMA per_target eps_total [direct_names_comma]
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, kbs, peep
import mpmath as mp
from multiprocessing import Pool

mp.mp.dps = 60
ETOT_OK = mp.mpf(os.environ.get("ETOT_OK", "0.9995e-10"))


def W(s):
    return [int(c) for c in s] if s != "-" else []


def analyse(name, w1, w2):
    U = fib.mat(fib.targets()[name])
    M1, e1 = fib.eval_word(w1)
    M2, e2 = fib.eval_word(w2)
    C1 = fib.mat(fib.to_su2(M1, e1))
    C2 = fib.mat(fib.to_su2(M2, e2))
    Wm = U * C2.H
    f0 = mp.arg(Wm[0, 0]) - mp.arg(C1[0, 0])
    f1 = mp.arg(Wm[0, 1]) - mp.arg(C1[0, 1])
    a, b = -f0 - f1, -f0 + f1
    R = fib.mat(fib.rz(a)) * C1 * fib.mat(fib.rz(b))
    epsC = fib.proj_err(fib.unmat(R), fib.unmat(Wm))
    return a, b, epsC


def job(args):
    name, w1, w2, a, b, epsR, limit = args
    mp.mp.dps = 60
    t0 = time.time()
    if w1 is None:   # direct single rotation (T, Rz_pi_3, X)
        res = kbs.synth_rz(mp.mpf(a), mp.mpf(epsR), beam=8, limit=limit, anti=(name == "X"))
        best = None
        for ln, wR, k in res[:int(os.environ.get("TOPK", "12"))]:
            w = peep.optimize(wR)
            M, e = fib.eval_word(w)
            with mp.workdps(250):
                err = fib.proj_err(fib.to_su2(M, e), fib.targets()[name])
            if err <= ETOT_OK and (best is None or len(w) < len(best[0])):
                best = (w, float(err))
        return name, best, time.time() - t0
    ra = kbs.synth_rz(mp.mpf(a), mp.mpf(epsR), beam=8, limit=limit)[:4]
    rb = kbs.synth_rz(mp.mpf(b), mp.mpf(epsR), beam=8, limit=limit)[:4]
    best = None
    for _, wa, _ in ra:
        for _, wb, _ in rb:
            w = peep.optimize(fib.free_reduce(wa + w1 + wb + w2))
            M, e = fib.eval_word(w)
            with mp.workdps(250):
                err = fib.proj_err(fib.to_su2(M, e), fib.targets()[name])
            if err <= ETOT_OK and (best is None or len(w) < len(best[0])):
                best = (w, float(err))
    return name, best, time.time() - t0


if __name__ == "__main__":
    mfile, ofile, names = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
    per = int(sys.argv[4])
    etot = mp.mpf(sys.argv[5])
    direct = sys.argv[6].split(",") if len(sys.argv) > 6 and sys.argv[6] else []
    rows = {}
    for line in open(mfile):
        t, d, w1, w2 = line.split()
        rows.setdefault(names[int(t)], []).append((float(d), W(w1), W(w2)))
    jobs = []
    for n, lst in rows.items():
        lst.sort(key=lambda r: (len(r[1]) + len(r[2]), r[0]))
        cand = []
        seen = set()
        for d, w1, w2 in lst[:3000]:
            if (tuple(w1), tuple(w2)) in seen:
                continue
            seen.add((tuple(w1), tuple(w2)))
            a, b, epsC = analyse(n, w1, w2)
            key = round(float(epsC), 20)
            if key in seen:
                continue
            seen.add(key)
            epsR = (etot - epsC) / 2
            if epsR < mp.mpf("1e-11"):
                continue
            est = len(w1) + len(w2) + 30 * float(mp.log10(1 / epsR))
            cand.append((est, w1, w2, a, b, epsR, epsC))
        cand.sort(key=lambda c: c[0])
        print(n, "matches", len(lst), "usable", len(cand), [(round(c[0], 1), len(c[1]) + len(c[2]), float(c[6])) for c in cand[:per]], flush=True)
        for est, w1, w2, a, b, epsR, epsC in cand[:per]:
            jobs.append((n, w1, w2, str(a), str(b), str(epsR), 30))
    for n in direct:
        U = fib.targets()[n]
        a = 0 if n == "X" else -2 * mp.arg(U[0])
        jobs.append((n, None, None, str(a), None, str(etot), int(os.environ.get("DLIMIT", "150"))))
    out = {}
    with Pool(min(int(os.environ.get("NPROC", "12")), max(1, len(jobs)))) as pool:
        for name, best, dt in pool.imap_unordered(job, jobs):
            print(name, None if best is None else (len(best[0]), best[1]), round(dt, 1), flush=True)
            if best and (name not in out or len(best[0]) < len(out[name]["word"])):
                out[name] = {"word": best[0], "eps_mp": best[1]}
    json.dump(out, open(ofile, "w"))
    print({k: len(v["word"]) for k, v in out.items()})
