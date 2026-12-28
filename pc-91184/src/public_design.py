"""True tolerance of the public design at density cap 1000, by bisection with the exact test certify_design of verify.py.

Run as  python3 -I public_design.py ../verify.py robust_geometry_1000.json robust_1000.json. The two data files are in the repository
Tessera868/monostable-tetrahedron-density-contrast, commit 275537a317, folder x_Tessera_Monostable_Tetrahedron_Robust_Designs.
Used only for the comparison with earlier work, not in the proof.
"""
import sys,json,importlib.util,itertools
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
def fr(x):
    if isinstance(x,(list,tuple)): return F(int(x[0]),int(x[1]))
    return F(x)
g=json.load(open(sys.argv[2]));r=json.load(open(sys.argv[3]))
V=[[fr(c) for c in p] for p in g['cartesian_vertices']];P=g['density_plane_cartesian'];L=[fr(x) for x in P['linear']]
pl=[v.dot(L,p)+fr(P['constant']) for p in V];u=[fr(x) for x in r['plane_u']]
print('plane values proportional to plane_u:',len({a/b for a,b in zip(pl,u)})==1, 'sign',(pl[0]/u[0])>0)
found=0
for sg in (1,-1):
    for pm in itertools.permutations(range(4)):
        W=[V[i] for i in pm];q=[sg*u[i] for i in pm]
        if not v.certify_design(W,q,F(6167,12500000)): continue
        a,b=F(6167,12500000),F(1,1000);found+=1
        while b-a>F(1,10**18):
            m=(a+b)/2
            if v.certify_design(W,q,m): a=m
            else: b=m
        print('labelling',pm,'side',sg,'tolerance in [%.18f, %.18f]'%(a,b));rs=0.000493360699966073658;print('relative distance below r*: %.4e'%((rs-float(a))/rs))
print('labellings that pass',found)
