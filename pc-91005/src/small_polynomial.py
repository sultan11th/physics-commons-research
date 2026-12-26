# small_polynomial.py RECORD.json DEGREE H : numerical test (PSLQ), not part of the proof.
# Looks for an integer polynomial of degree <= DEGREE with coefficients up to 10^H that has the mass m_1 as a root.
# "none" means that PSLQ passed its norm bound 10^H without a relation.  Control: DEGREE 2 on the word "control" finds sqrt(5)-2.
import sys,json,os,importlib.util
import mpmath as mp
sys.dont_write_bytecode=True
def root(f,digits):
    here=os.path.dirname(os.path.abspath(__file__))
    sp=importlib.util.spec_from_file_location('mr',os.path.join(here,'make_record.py'));mr=importlib.util.module_from_spec(sp);sp.loader.exec_module(mr)
    mp.mp.dps=digits+30
    D=json.load(open(f));n=D['n'];d=n//2;p=D['prefix']
    z=mp.matrix([mp.mpf(s) for s in D['half_masses']]);J=mp.matrix(d,d);h=mp.mpf(10)**-(digits//2);f0=mr.resid(n,z,p)
    for k in range(d):
        y=z.copy();y[k]+=h;g=mr.resid(n,y,p)
        for i in range(d):J[i,k]=(g[i]-f0[i])/h
    J=J**-1
    for _ in range(8):
        r=mr.resid(n,z,p);z=z-J*r
        if max(abs(x) for x in r)<mp.mpf(10)**-(digits+10):break
    assert max(abs(x) for x in mr.resid(n,z,p))<mp.mpf(10)**-(digits+5)
    return z[0]
f,deg,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);digits=(deg+1)*(H+3)+60
if f=='control':mp.mp.dps=digits+30;x=mp.sqrt(5)-2
else:x=root(f,digits)
mp.mp.dps=digits
r=mp.pslq([x**k for k in range(deg+1)],tol=mp.mpf(10)**-(digits-20),maxcoeff=10**H,maxsteps=10**7)
print(os.path.basename(f),'digits',digits,'degree <=',deg,'coefficients <= 10^%d:'%H,'none' if r is None else r,flush=True)
