"""Writes pair.json: an explicit finite pair as exact dyadic rationals. Usage: gen_pair.py N c x1 n1 n2 mu y8"""
import sys, os, json, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('construct', os.path.join(here, 'construct.py')); con = importlib.util.module_from_spec(sp); sp.loader.exec_module(con)
mpf = con.mpf
N = int(sys.argv[1]); c, x1, n1, n2, mu, y8 = [mpf(v) for v in sys.argv[2:8]]
at, info = con.build(N, c, x1, n1, n2, mu, y8=y8)
sg, amp, y1, k1, k2 = con.finish(at); sup, where, Y = con.measure(sg, 20)
bits = 100; q = 1 << bits; nint = lambda v: int(con.mp.nint(v))
atoms = [[str(nint(x*q)), str(nint(a*q*q)), str(nint(b*q*q))] for x, a, b in sg]
json.dump(dict(N=max(k1, k2), bits=bits, eps_num=int(sup*mpf(10)**30*mpf('1.0005'))+1, dY_num=int(abs(Y)*mpf(10)**30*mpf('0.99999')), atoms=atoms),
          open(os.path.join(here, '..', 'pair.json'), 'w'))
print('N', max(k1, k2), 'yield', con.mp.nstr(y1, 6), 'sup', con.mp.nstr(sup, 8), 'dY', con.mp.nstr(Y, 8), 'cells', info['cells'])
