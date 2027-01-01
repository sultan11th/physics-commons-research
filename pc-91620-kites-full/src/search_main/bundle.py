import re
def src(f,a=None,b=None,drop=()):
    s=open('code/'+f+'.py').read()
    s=s.split('if __name__')[0]
    if a:s=s[s.index(a):]
    if b:s=s[:s.index(b)]
    out=[]
    for l in s.split('\n'):
        if re.match(r'\s*(import|from) .*',l) and 'comb' not in l:
            continue
        if any(l.startswith(d) for d in drop):continue
        out.append(l)
    return '\n'.join(out).strip('\n')+'\n'
def fn(f,name):
    s=open('code/'+f+'.py').read();i=s.index('\ndef '+name+'(')+1;m=re.search(r'\n(?=[^\s#])',s[i:]);return s[i:i+m.start()] +'\n' if m else s[i:]
P=[]
P.append('''"""Checker for: linear instability of homographic motions of strictly concave axisymmetric four-body kites, 7/8<e<1.
Run: python3 -I verify.py   (inside this folder, needs numpy, scipy, mpmath and certificate.json)
Optional: python3 -I verify.py 2 3   checks only the named claims.
Claims 1 to 4 are finite checks used by the proof in proof.md. Claims 5 and 6 are tests of the program.
Interval arithmetic: class IV rounds every operation outward. Taylor models: class TM keeps a remainder radius.
The matrix check (function items2) uses floating point with the explicit allowance derived in proof.md, section 4."""
import os
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ.setdefault(v_,'1')
import sys,time,json,zlib,base64
from math import comb
from fractions import Fraction
import numpy as np,mpmath
from scipy.integrate import solve_ivp
''')
H=lambda t:P.append('# '+'='*117+'\n# '+t+'\n# '+'='*117+'\n')
H('PART 1. The stiffness matrix R=diag(A,B) of the kite with parameters (x,t)');P.append(src('Rq'))
H('PART 2. Floating point generator of the quadratic forms (candidates only, nothing here is trusted)')
P.append(src('gen'));P.append('def dRq(x,t,h=1e-5):return (Rmat(x+h,t)-Rmat(x-h,t))/(2*h),(Rmat(x,t+h)-Rmat(x,t-h))/(2*h)\n')
H('PART 3. Interval arithmetic, orbit tables, polynomial enclosure of R');P.append(src('vlib',drop=('CEN=','S2=')))
H('PART 4. Check of the cone inequality on one leaf, and the bisection trees')
m=src('mcheck');i=m.index('def build(');j=m.index('MON3=');k=m.index('def items(');P.append(m[:i]+m[j:k]);P.append(src('check2'))
H('PART 5. The edge t->1: Taylor models, series, propagation')
P.append(src('edget'));e=src('edgeprove');P.append(e[:e.index('def Y0(')].replace('def prove(','def edge_prove('))
P.append(src('edgecover','def negdet'));d=src('domin');P.append(d.replace('def away(','def DOM_away(').replace('def near(','def DOM_near('))
P.append('NN=lambda y:int((17 if y>.96 else 14)/(1-y))+60\nEDGE_N={y:NN(y) for y in (.922,.937,.952,.968,.971)};EDGE_N[.974]=900      # number of series terms\n')
P.append('MAIN=((.25,1.,0.,.86),(.5,.65625,.86,.92))       # the two main rectangles\nAREA,FRAC,XLO,XHI=.0162,.0094,.414,.768;MLO,MHI,NLO,NHI=1.633,7.382,.849,1.065                # printed bounds tested by claim 4\n')
P.append(open('code/vmain.py').read())
t='\n'.join(P);t=t.replace("os.environ.get('DG','4')","'4'").replace("import os;",'')
open('out/verify.py','w').write(t)
