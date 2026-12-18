"""Turn MITM matches into full words W = word(Rz(alpha)) + word(C), and compile diagonal targets directly.

Usage: python3 -I combine.py matches.txt out.json tags.txt [per_target] [eps_total] [direct_names_comma]
tags.txt: one line per query index: target name and left factor g (digits, or -).
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, kbs, peep
import mpmath as mp
from multiprocessing import Pool

mp.mp.dps = 60
ETOT_OK = mp.mpf(os.environ.get("ETOT_OK", "0.9995e-8"))


def analyse(name, wa, wb, g):
    U = fib.targets()[name]
    w = fib.free_reduce(([int(c) for c in wa] if wa != "-" else []) + ([int(c) for c in wb] if wb != "-" else []))
    M, e = fib.eval_word(w)
    C = fib.to_su2(M, e)
    Mg, eg = fib.eval_word(g)
    V = fib.mat(fib.to_su2(Mg, eg)).H * fib.mat(U) * fib.mat(C).H
    alpha = -2 * mp.arg(V[0, 0])
    epsC = mp.sqrt(max(mp.mpf(0), 1 - abs(V[0, 0])))
    return w, alpha, epsC


def job(args):
    name, g, wC, alpha, epsR, beam, limit = args
    mp.mp.dps = 60
    t0 = time.time()
    res = kbs.synth_rz(mp.mpf(alpha), mp.mpf(epsR), beam=beam, limit=limit, anti=(name == "X" and not wC))
    U = fib.targets()[name]
    best = None
    for ln, wR, k in res[:int(os.environ.get("TOPK", "12"))]:
        w = peep.optimize(fib.free_reduce(g + wR + wC))
        M, e = fib.eval_word(w)
        with mp.workdps(200):
            err = fib.proj_err(fib.to_su2(M, e), fib.targets()[name])
        if err <= ETOT_OK and (best is None or len(w) < len(best[0])):
            best = (w, float(err), len(wR), len(wC))
    return name, best, time.time() - t0


if __name__ == "__main__":
    mfile, ofile, names = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
    per = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    etot = mp.mpf(sys.argv[5]) if len(sys.argv) > 5 else mp.mpf("0.999e-8")
    direct = sys.argv[6].split(",") if len(sys.argv) > 6 and sys.argv[6] else []
    rows = {}
    tags = [l.split() for l in open(sys.argv[3])]
    names = sorted(set(t[0] for t in tags))
    for line in open(mfile):
        t, d, wa, wb = line.split()
        n, g = tags[int(t)]
        g = [int(c) for c in g] if g != "-" else []
        rows.setdefault(n, []).append((float(d), wa, wb, g))
    jobs = []
    for n, lst in rows.items():
        cand = []
        seen = set()
        lst.sort(key=lambda r: len(r[1].strip('-')) + len(r[2].strip('-')) + len(r[3]))
        for d, wa, wb, g in lst:
            if d > 2.65e-8:
                continue
            w, alpha, epsC = analyse(n, wa, wb, g)
            key = (tuple(g), round(float(epsC), 17))
            if key in seen:
                continue
            seen.add(key)
            epsR = etot - epsC
            if epsR < mp.mpf("5e-10"):
                continue
            est = len(g) + len(w) + 15 * float(mp.log10(1 / epsR))
            cand.append((est, w, alpha, epsR, epsC, g))
        cand.sort(key=lambda c: c[0])
        print(n, "matches", len(lst), "usable", len(cand), [(round(c[0], 1), len(c[1]), float(c[4])) for c in cand[:per]], flush=True)
        for est, w, alpha, epsR, epsC, g in cand[:per]:
            jobs.append((n, g, w, str(alpha), str(epsR), 8, int(os.environ.get("LIMIT", "40"))))
    for n in direct:
        U = fib.targets()[n]
        alpha = 0 if n == "X" else -2 * mp.arg(U[0])
        jobs.append((n, [], [], str(alpha), str(etot), 8, 150))
    out = {}
    with Pool(min(int(os.environ.get('NPROC', '12')), max(1, len(jobs)))) as pool:
        for name, best, dt in pool.imap_unordered(job, jobs):
            print(name, None if best is None else (len(best[0]), best[1], best[2], best[3]), round(dt, 1), flush=True)
            if best and (name not in out or len(best[0]) < len(out[name]["word"])):
                out[name] = {"word": best[0], "eps_mp": best[1], "len_rz": best[2], "len_c": best[3]}
    json.dump(out, open(ofile, "w"))
    print({k: len(v["word"]) for k, v in out.items()})
