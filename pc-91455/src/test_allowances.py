"""robustness: the claims with every allowance 1e-11 and 1e-12 of verify.py multiplied by 100. usage from inside out/: python3 -I src/test_allowances.py PART
PART 0: claims 1, 2, 5 and the comparison table. PART 1..11: every eleventh box of claims 3 and 4. All parts together test all boxes."""
import sys, json, types
s = open('verify.py').read(); n = s.count('1e-11') + s.count('1e-12'); s = s.replace('1e-11', '1e-9').replace('1e-12', '1e-10')
v = types.ModuleType('v'); exec(compile(s, 'inflated', 'exec'), v.__dict__); C = json.load(open('certificate.json')); i = int(sys.argv[1])
if i == 0:
    A, Ah, Bl, D = v.lower_bar(); S = C['small']; L = C['large']
    r = [0 <= A and D <= 90 and Ah < 90 and Bl - Ah >= 23.0 - 1e-9, all(v.small(x, y) for x, y in zip(S, S[1:])) and v.am_small() and v.floor_table()[0], v.large(L['E2'], L['k'], L['s1'], L['parts'])[0]]
    print('allowances inflated:', n, 'claims 1, 2, 5:', [bool(x) for x in r]); ok = all(r)
else:
    ft = v.floor_table(); B = C['boxes'][i - 1::11]; R = [v.run_box(q, ft) for q in B]; bad = sum(not r[0] or r[1] is False for r in R)
    print('part', i, 'boxes', len(B), 'failed', bad); ok = bad == 0
sys.exit(not ok)
