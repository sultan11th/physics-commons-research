"""Heuristic comparison only (not part of the proof). usage: python3 -I theta.py RUNS_DIR
Local slopes of -log P(T_n>b) at b=theta n, divided by the slope sqrt(2 theta) of the theorem's law."""
import sys,math
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
def G(l,s):
    f=lambda m: math.log(m)-m+l+math.exp(-l)
    lo=brentq(f,1e-9,1);hi=brentq(f,1,50)
    I=quad(lambda m:f(m)*.5*s*m**-1.5,lo,hi,epsabs=1e-13)[0]
    k=s/math.sqrt(lo); y=s*s/k; q=1-k
    return I-(y-q-q*math.log(y/q)) if q>0 else -1-s
g=lambda l:-minimize_scalar(lambda s:-G(l,s),bounds=(.4,.52),method='bounded',options=dict(xatol=1e-12)).fun
gp=lambda l:(g(l+1e-3)-g(l-1e-3))/2e-3
D={n:{int(x.split()[0]):float(x.split()[1]) for x in open(f'{sys.argv[1]}/tail_{n}.txt')} for n in(500,1000,2000)}
for th in (.001,.01,.04,.08,.12,.16,.18):
    l=brentq(lambda l:gp(l)-th,5e-3,.9); r=math.sqrt(2*th); o='theta %.3f corrected %.4f'%(th,l/r)
    if th>=.04:
        s={n:-(D[n][round(th*n)+2]-D[n][round(th*n)-2])/4/r for n in D}
        o+='  extrapolated 1000/2000: %.4f, 500/1000: %.4f'%(2*s[2000]-s[1000],2*s[1000]-s[500])
    print(o)
