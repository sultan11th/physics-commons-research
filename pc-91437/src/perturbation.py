# run from the folder of verify.py: python3 src/perturbation.py state(0..7) rel contact(0|1)
import sys,json; sys.path.insert(0,'.'); import verify as V; from fractions import Fraction as F
k,rel,j=int(sys.argv[1]),F(sys.argv[2]),int(sys.argv[3]); c=json.load(open('certificate.json')); a=[(b,r) for b in c for r in b['states']][k]
s0=V.load(a[1],a[0]); w=[F(t) for t in a[1]['w']]; w[j]*=1+rel
s=V.load(a[1],a[0],w=w); sg=s.certify(); print('state',k,'rel',rel,'sign',sg,'eps',V.mp.nstr(V.mp.mpf(s.eps.b),4),'bound',V.mp.nstr(V.mp.mpf(s.err.b),4),'actual',V.mp.nstr(abs(V.mp.mpf(s.D.mid)-V.mp.mpf(s0.D.mid)),4))
