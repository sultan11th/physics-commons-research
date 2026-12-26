"""Sampling test of Lemma 9 and (G4), (G5) (50 digits, not part of the proof). Shares no code with verify.py.
usage: python3 -I independent_disjointness_test.py pieces.csv seed samples
For random complex a in the disc B, random (k,u) with 1<=k<=K and z in V_a, the point x with x^2 = a - s^(k+1)(sigma_u(z)) is iterated
forward. Its first entry into V_a must happen at time k+2+2|u|, at the point z. The words include long runs of minus signs at the corner.
Also the size of the points s^i(sigma_v(z)), i>=1, is compared with |y|."""
import sys, csv, random
import mpmath as mp
mp.mp.dps=50; rnd=random.Random(int(sys.argv[2])); rows=list(csv.DictReader(open(sys.argv[1]))); N=int(sys.argv[3]); bad=0; pts=0; low=mp.inf; cl=0
def inV(z,y,c):
    q=z/y
    if abs(q-1)<mp.mpf(10)**-40 or abs(q+1)<mp.mpf(10)**-40: return False
    L=mp.log((1+q)/(1-q)); return any(abs(((L+2j*mp.pi*m)/(2*c)).imag)<mp.pi/4 for m in range(-2,3))
for _ in range(N):
    row=rnd.choice(rows); p,q=float(row['a_left']),float(row['a_right']); K=int(row['K']); a0=(p+q)/2; half=(q-p)/2
    a=mp.mpc(a0)+half*1.06*mp.sqrt(rnd.random())*mp.expj(rnd.uniform(0,6.2832))
    con=lambda a:((1-mp.sqrt(1+4*a))/2,); al=con(a)[0]; y=mp.sqrt(a-mp.sqrt(a-al)); als=con(mp.mpf(a0))[0]; c=mp.log(4*al*al)/mp.log(4*als*als)
    r=rnd.choice([.5,.9,.99,.9999]); z=y*mp.tanh(c*mp.atanh(r*mp.expj(rnd.uniform(0,6.2832))))
    k=rnd.randint(1,K); t=rnd.random()
    if t<.35: u=[rnd.choice([1,-1]) for _ in range(rnd.randint(0,6))]
    elif t<.7: u=[1,1]+[-1]*rnd.randint(0,9)+[rnd.choice([1,-1]) for _ in range(rnd.randint(0,2))]
    else: u=[-1]*rnd.randint(0,9)+[rnd.choice([1,-1]) for _ in range(rnd.randint(0,3))]
    w=z
    for e in reversed(u): w=e*mp.sqrt(a-mp.sqrt(a+w))
    for i in range(k+1): w=mp.sqrt(a+w); low=min(low,w.real/abs(y))
    x=mp.sqrt(a-w); T=k+2+2*len(u); v=x; pts+=1
    for j in range(1,T+1):
        v=v*v-a; h=inV(v,y,c)
        if h!=(j==T): bad+=1; break
    cl+=abs(v-z)>mp.mpf(10)**-20
print("%d points: %d with a wrong first entry into V_a, %d with a wrong end point, min Re s^i / |y| = %s"%(pts,bad,cl,mp.nstr(low,6)))
