"""Independent numerical check of the period-3 orbits (closed-form boundary, 40 digits, not a proof).
Usage: python3 -I src/billiard_orbits.py ALPHA PROCESSES"""
import sys, mpmath as mp
from multiprocessing import Pool
mp.mp.dps=40; al=mp.mpf(sys.argv[1]); be=al/10; ga=mp.mpf('1e-10')
t=mp.mpc(-al,be); z1=(1+1j*t)/(1-1j*t); z2=-1j*mp.conj(z1); rho=(1-ga)/(1+ga); z3=rho*mp.expjpi(mp.mpf(3)/4); K=[(z1,1),(z2,1),(z3,abs(z1+z2)/rho)]
def cur(ph): z=mp.expj(ph); return sum(w*(-mp.log(1-mp.conj(c)*z)/mp.conj(c)+c*mp.log(1-c/z)) for c,w in K)
xr,xl,yt,yb=cur(mp.mpf(0)).real,cur(mp.pi).real,cur(mp.pi/2).imag,cur(-mp.pi/2).imag; P2=2*mp.pi
def other(ph,first):
    """second boundary point on the same characteristic line. X is extremal at 0, pi and Y at +-pi/2."""
    e=mp.mpf(0) if first else mp.pi/2; ph=e+mp.fmod(mp.fmod(ph-e,P2)+P2,P2); f=lambda q:(cur(q).real if first else cur(q).imag); v=f(ph)
    a,b=(e+mp.pi,e+P2) if ph<e+mp.pi else (e,e+mp.pi); up_=f(b)>f(a)
    for _ in range(115):
        c=(a+b)/2
        if (f(c)<v)==up_: a=c
        else: b=c
    return (a+b)/2
def dtds(ph):
    g=cur(ph); return abs(mp.cos(ph))/mp.sqrt((yt-g.imag)*(g.imag-yb))*mp.sqrt((xr-g.real)*(g.real-xl))/abs(mp.sin(ph))
def cube(ph):
    m=mp.mpf(1)
    for _ in range(3): q=other(ph,True); ph=other(q,False); m*=dtds(q)/dtds(ph)
    return ph,m
def disp(ph): q,_=cube(ph); return mp.sign(mp.fmod(mp.fmod(q-ph+mp.pi,P2)+P2,P2)-mp.pi)
if __name__=='__main__':
    ph=mp.mpf(1)
    for _ in range(4): ph,m=cube(ph)
    A=(xr-xl)/2; print('alpha',al,'attracting orbit, multiplier of b^3 =',mp.nstr(m,5))
    for _ in range(3): g=cur(ph); print('  normal angle',mp.nstr(ph,12),' 1-|X/A| = %s  1-|Y/B| = %s'%(mp.nstr(min(xr-g.real,g.real-xl)/A,5),mp.nstr(min(yt-g.imag,g.imag-yb)/A,5))); ph=other(other(ph,True),False)
    pts=[]
    for c in (2*mp.arg(1+1j*t),-mp.pi/2-2*mp.arg(1+1j*t),3*mp.pi/4):
        q=mp.mpf('1e-15')
        while q<mp.pi/2: pts+=[c+q,c-q]; q*=mp.mpf('2.7')
    pts=sorted(set(mp.fmod(p+P2,P2) for p in pts)); 
    with Pool(int(sys.argv[2])) as p: s=p.map(disp,pts,chunksize=2)
    print('sign changes of b^3-id over %d graded points: %d (six fixed points give six, a wrap of the displacement by pi can add pairs)'%(len(pts),sum(a!=b for a,b in zip(s,s[1:]+s[:1]))))
