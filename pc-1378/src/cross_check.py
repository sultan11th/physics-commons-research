"""Compare every matrix element used by verify.py with the independent C++ program chain.cpp (floating point).
Run: g++ -O3 -march=native -fopenmp chain.cpp -o chain
     python3 -I cross_check.py DIRECTORY_OF_VERIFY PATH_OF_BINARY NUMBER_OF_PROCESSES
Both sides run in parallel. The checker itself does the same work on one core."""
import os, sys, subprocess, importlib.util, io, contextlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
spec = importlib.util.spec_from_file_location("verify", os.path.join(sys.argv[1], "verify.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
binary, procs = sys.argv[2], int(sys.argv[3]); seen = []

def group(job):
    kind, string, words, rest = job
    return list(zip(words, v.elements(v.Chain(len(string), kind == 1), string, [w[2:] for w in words], *rest)))

def evaluate(words, *rest):                        # same result as verify.evaluate, groups of words in parallel
    groups = {}
    for w in set(words) - {None}: groups.setdefault(w[:2], []).append(w)
    jobs = sorted(((k[0], k[1], sorted(g), rest) for k, g in groups.items()), key=lambda j: -len(j[1])); db = {}
    with ProcessPoolExecutor(procs) as ex:
        for part in ex.map(group, jobs): db.update(part)
    seen.append((float(rest[0]), dict(db))); db[None] = (1.0, 0.0); return db

def cpp(T, w, threads):
    out = subprocess.run([binary], input="%r %d %s %r %r\n" % (T, w[0], w[1], w[2], w[3]), capture_output=True, text=True,
                         env=dict(os.environ, OMP_NUM_THREADS=str(threads))).stdout.split()
    return float(out[-1])                          # last column is the value

if __name__ == "__main__":
    v.evaluate = evaluate; text = io.StringIO()
    with contextlib.redirect_stdout(text): code = v.main()
    print("verify.py main() with parallel evaluation returned", code, flush=True); bad = 0
    for T, db in seen:
        big = [w for w in db if len(w[1]) > 26]; small = sorted((w for w in db if len(w[1]) <= 26), key=lambda w: -len(w[1]))
        val = {w: cpp(T, w, procs) for w in big}
        with ThreadPoolExecutor(procs) as ex: val.update(zip(small, ex.map(lambda w: cpp(T, w, 1), small)))
        diff = {w: abs(val[w] - db[w][0]) for w in db}; fails = [w for w in db if diff[w] > db[w][1] + 1e-9]; bad += len(fails)
        print("T=%.6f: %d elements, longest word %d, largest difference %.1e, largest certified error bound %.1e, outside bound + 1e-9: %d"
              % (T, len(db), max(len(w[1]) for w in db), max(diff.values()), max(e for _, e in db.values()), len(fails)), flush=True)
        for w in fails[:5]: print("   ", w, db[w], val[w], flush=True)
    sys.exit(1 if bad or code else 0)
