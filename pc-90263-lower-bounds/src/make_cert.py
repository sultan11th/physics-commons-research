"""Build certificate.json (per-case counts from the scans) and words.json (best words per target)."""
import sys, json
L8, L10 = int(sys.argv[1]), int(sys.argv[2])
scans = [l for fn in sys.argv[3].split(',') for l in open(fn)]
cases = {}
for l in scans:
    r = json.loads(l)
    if (r['eps'] == 1e-8 and r['L'] == L8) or (r['eps'] == 1e-10 and r['L'] == L10):
        cases["%s|%g|%d|%d" % (r['target'], r['eps'], r['L'], r['k'])] = dict(nA=r['nA'], nC=r['nC'], n_genuine=len(r['genuine']))
cert = dict(levels={"1e-08": L8, "1e-10": L10}, cases=cases,
            note="Counts of lattice points in each a-list and c-list and number of exact pairs found by the join. "
                 "Produced by src/scan.py. verify.py recomputes every entry.")
json.dump(cert, open('certificate.json', 'w'), indent=1)
pub = {"H": 144, "T": 90, "X": 110, "Rz_pi_3": 93, "R_phi": 139, "Ry_pi_4": 140, "H_T": 127, "U_euler": 129}
best = {}
for fn in sys.argv[4].split(','):
    for l in open(fn):
        r = json.loads(l)
        if r['ok'] and r['err'] is not None and float(r['err']) <= 0.99e-8:
            if r['target'] not in best or r['len'] < best[r['target']]['length']:
                best[r['target']] = dict(word=r['word'], length=r['len'], public_best=pub[r['target']], eps=1e-8,
                                         error_float=r['err'], found_at_L=r['L'], phase_class=r['k'])
json.dump(best, open('words.json', 'w'))
print(len(cases), "cases;", {k: v['length'] for k, v in best.items()})
