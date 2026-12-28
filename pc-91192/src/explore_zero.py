# floating point exploration: zeros of the limiting function H for several exponents p
import sys, cmath, math
from fractions import Fraction as Fr
def coeffs(p, L):
    al=2/(float(p)-1); P=float(p)**(al*float(p)); g1=p*p-p; g2=p**3-p
    # exponent set
    S={Fr(0)}; gens=set(); 
    # closure under mu=p*lam, p*lam+g1, p^2 lam+g2, sums
    todo=[Fr(0)]
    S=set([Fr(0)])
    while todo:
        x=todo.pop()
        new=[p*x,p*x+g1,p*p*x+g2]+[x+y for y in list(S)]
        for n in new:
            if n<=L and n not in S: S.add(n); todo.append(n)
    ex=sorted(S); a={Fr(0):1.0}; b={Fr(0):1.0}; q=1/float(p)
    A=[(Fr(0),1.0)]
    for mu in ex[1:]:
        v=0.0
        t=mu/p
        if t in a: v+=a[t]*(1+float(t))**2
        t=(mu-g1)/p
        if t>=0 and t in b: v+=2*P*b[t]
        t=(mu-g2)/(p*p)
        if t>=0 and t in b: v-=P*P*b[t]
        b[mu]=v
        # h=H^q : mu*a_mu = sum_{nu>0} (q*nu-(mu-nu)) b_nu a_{mu-nu}
        s=0.0
        for nu in ex[1:]:
            if nu>mu: break
            d=mu-nu
            if d in a: s+=(q*float(nu)-float(d))*b[nu]*a[d]
        a[mu]=s/float(mu)
    return ex,a,b,P,g1,g2
def mk(p,L):
    ex,a,b,P,g1,g2=coeffs(p,L)
    E=[(float(m),b[m]) for m in ex]
    def H(w):
        s=0;d=0
        for m,c in E:
            t=c*cmath.exp(-m*w); s+=t; d-=m*t
        return s,d
    return H,ex,a,b,P
if __name__=="__main__":
    for arg in sys.argv[2:]:
        p=Fr(arg); L=Fr(sys.argv[1])*(p*p-p)
        H,ex,a,b,P=mk(p,L)
        g1=float(p*p-p); s1=math.log(2*P)/g1
        found=set()
        for i in range(12):
            for j in range(16):
                w=complex(s1*(0.75+0.05*i),(j+0.5)/16*2*math.pi/g1)
                for _ in range(40):
                    v,d=H(w)
                    if d==0: break
                    st=v/d
                    if abs(st)>1: st/=abs(st)
                    w-=st
                    if abs(st)<1e-13: break
                    if w.real<s1*0.5 or w.real>3*s1: break
                else: continue
                if abs(st)<1e-11 and w.real>s1*0.5: found.add((round(w.real,8),round(w.imag,8)))
        z=sorted(found,reverse=True)[:5]
        print("p",arg,"P",round(P,4),"n exps",len(ex),"s1",round(s1,4))
        for r in z:
            w=complex(*r); print("   zero",r,"H'",H(w)[1])
