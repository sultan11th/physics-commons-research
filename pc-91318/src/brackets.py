"""Brackets for W(0) from certificates with growing X, each checked by the ball arithmetic of verify.py.
usage: brackets.py verify.py certificate.json ... (certificates come from solve.py)"""
import sys, importlib.util, json
from fractions import Fraction as Fr
sp = importlib.util.spec_from_file_location('verify', sys.argv[1]); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
def dec(q, n, up):                      # decimal string with n digits, rounded outward
    k = q * 10**n; k = v.up(k.numerator, k.denominator) if up else k.numerator // k.denominator
    return '0.' + str(k).zfill(n)
for f in sys.argv[2:]:
    C = json.load(open(f)); b = v.check_certificate(C, True)
    if b is None: print('X', C['X'], 'rejected'); continue
    R = [r / 8 for r in v.exp_bounds(8*b[0] - 1, 8*b[1] - 1)]
    print('X = %d: W(0) in [%s, %s], R in [%s, %s]' % (C['X'], dec(b[0], 15, 0), dec(b[1], 15, 1), dec(R[0], 15, 0), dec(R[1], 15, 1)))
