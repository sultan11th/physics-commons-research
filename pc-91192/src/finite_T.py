# Zeros of F at finite height for a constant coefficient, exact backward recursion (floating point, 160 digits).
# Usage: finite_T.py RE IM N. The zeros minus iT approach w0 like 1/T.
# exact tail solution with CONSTANT L=1 (c=1): F(z)=u''(z+1)+2F(z+1)-F(z+2), u=F^{1/p}, p=3/2, w=p^z.
# start: u ~ C w^4 e^{-w}(1+O(1/w)) far right with |w| huge; asymptotic error decays by p per backward step.
import mpmath as mp, sys
mp.mp.dps=160
p=mp.mpf(3)/2; lp=mp.log(p); al=2/(p-1)
C=(lp**2*p**(al*p))**(1/(p-1))
def pw(a,s,b0):
    n=len(a); b=[b0]
    for k in range(1,n):
        b.append(sum((s*j-(k-j))*a[j]*b[k-j] for j in range(1,k+1))/(k*a[0]))
    return b
def pexp(a):
    n=len(a); b=[mp.exp(a[0])]
    for k in range(1,n): b.append(sum(j*a[j]*b[k-j] for j in range(1,k+1))/k)
    return b
def logu_jet(z,m):   # jet in z of log C + al*z*lp - p^z
    j=[mp.log(C)+al*z*lp-p**z, al*lp]+[mp.mpf(0)]*(m-2)
    for k in range(1,m): j[k]-= p**z*lp**k/mp.factorial(k)
    return j
def F(w,n):
    z=mp.log(w)/lp; m=2*n+3
    A=logu_jet(z+n+1,m+2); B=logu_jet(z+n,m)
    f=pexp(B); g1=pexp([p*a for a in B]); g2=pexp([p*a for a in A])[:m]
    # scale handled by mp floats
    lead=None
    for k in range(n-1,-1,-1):
        L=len(f)-2
        g=[(j+2)*(j+1)*f[j+2]+2*g1[j]-g2[j] for j in range(L)]
        if k==0: return g
        # branch: choose u=F^{1/p} closest to the asymptotic form
        guess=mp.exp(logu_jet(z+k,2)[0]); r=g[0]**(1/p); 
        c=[r*mp.exp(2j*mp.pi*q/p) for q in range(3)]
        b0=min(c,key=lambda v:abs(v/guess-1))
        f=pw(g,1/p,b0); g2,g1=g1,g
w1=mp.mpc(*sys.argv[1:3])
for N in [int(sys.argv[3])]:
    T=2*mp.pi*2**N
    row=[]
    for n in (10,14):
        w=w1+1j*T
        try:
            for it in range(12):
                g=F(w,n); dw=-g[0]/(g[1]/(w*lp)); 
                if abs(dw)>0.2: dw*=0.2/abs(dw)
                w+=dw
                if abs(dw)<1e-20: break
            row.append((mp.nstr(w-1j*T,10),it,mp.nstr(abs(g[1]/w)/abs(w)**6,4)))
        except Exception as e: row.append(repr(e)[:60])
    print(N,mp.nstr(T,8),row,flush=True)
