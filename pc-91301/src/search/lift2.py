import sys; sys.path.insert(0,sys.argv[1])
from lib2 import *
import time,json,math
t0=time.time(); P=(1<<4423)-1; ng=len(GENS)
al=Fraction(614244189,954408917); be=Fraction(-69316,729113); a=Fraction(-90340640,10583); b=Fraction(70790720,31749)
rows=None
def modf(x): return x.numerator*pow(x.denominator,-1,P)%P
def heights(seed):
    lift.p=P; R=random.Random(seed); o=list(range(ng)); R.shuffle(o)
    w=lambda k:SEL[GENS[k][1]][0]+SEL[GENS[k][2]][0]
    m=seed%6
    if m==1:o.sort(key=w)
    if m==2:o.sort(key=lambda k:-w(k))
    if m==3:o.sort(key=lambda k:(GENS[k][0],w(k)))
    if m==4:o.sort(key=lambda k:(-GENS[k][0],w(k)))
    if m==5:o.sort(key=lambda k:(-GENS[k][0],-w(k)))
    # affine family in l: two right-hand sides  N4 - a h11 - b hs ;  al h11+be hs - h22
    M=[[r[k] for k in o]+[(r[ng+3]-modf(a)*r[ng]-modf(b)*r[ng+1])%P,(modf(al)*r[ng]+modf(be)*r[ng+1]-r[ng+2])%P] for r in rows]
    Rr,pv=rref(M,ng); 
    s0={o[c]:rat(r[-2]) for r,c in zip(Rr,pv)}; s1={o[c]:rat(r[-1]) for r,c in zip(Rr,pv)}
    den=math.lcm(*[v.denominator for v in list(s0.values())+list(s1.values())])
    mx=max(max(abs(v.numerator),v.denominator) for v in list(s0.values())+list(s1.values()))
    return len(str(den)),len(str(mx)),seed,s0,s1
if __name__=='__main__':
    rows=allrows(P,92); print('rows',time.time()-t0,flush=True)
    with Pool(12) as pool: res=pool.map(heights,range(24),chunksize=1)
    res.sort(key=lambda r:r[:3]); print([r[:3] for r in res],time.time()-t0)
    _,_,seed,s0,s1=res[0]
    json.dump({'sel':SEL,'terms':[[*GENS[k],str(s0[k]),str(s1[k])] for k in sorted(s0)]},open(sys.argv[1]+'/cert.json','w'),indent=0)
