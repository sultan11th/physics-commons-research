"""Sign of all weights of F_N for the main explicit family at several N.
a=Lambda^N and b=sqrt(1+s+s^2)*Lambda^N have power series with short linear recurrences:
  2 s q a' = N (q a + (s-1) b),   2 s q b' = s(1+2s) b + N q b + N (s-1) q a,   q=1+s+s^2.
The weights for 0<=x<=N+d are half the coefficients of A_j(s) a + B_j(s) b. Two working precisions are compared.
This is a high precision computation, not an enclosure. usage: big_n.py verify.py N1 N2 ..."""
import sys,runpy
from fractions import Fraction as Fr
from mpmath import mp,mpf
g=runpy.run_path(sys.argv[1],run_name='x'); fam=g['CERT']['family']; d,st=Fr(fam['d']),Fr(fam['step'])
cls=g['classes']([Fr(v) for v in fam['p']],[Fr(v) for v in fam['q']],d,st); m=int(2/st)
def series(N,n1):
    a,b=[mpf(1)],[mpf(1)]                   # scaled: Lambda(0)^N taken out
    G=lambda c,k:c[k] if 0<=k<len(c) else mpf(0)
    for n in range(1,n1+1):
        # coefficient of s^n:  sum_k 2(n-k) q_k a_{n-k} = N( a_n+a_{n-1}+a_{n-2} + b_{n-1}-b_n )
        ra=N*(G(a,n-1)+G(a,n-2)+G(b,n-1))-2*(n-1)*G(a,n-1)-2*(n-2)*G(a,n-2)
        # (s-1)q=s^3-1
        rb=G(b,n-1)+2*G(b,n-2)+N*(G(b,n-1)+G(b,n-2))+N*G(a,n-3)-2*(n-1)*G(b,n-1)-2*(n-2)*G(b,n-2)
        # (2n-N) a_n + N b_n = ra ,  N a_n + (2n-N) b_n = rb ,  determinant 4n(n-N)
        D=mpf(4*n*(n-N)); a.append(((2*n-N)*ra-N*rb)/D); b.append(((2*n-N)*rb-N*ra)/D)
    return a,b
def count(N,dps):
    mp.dps=dps; n1=int((N+d)/2)+1; a,b=series(N,n1); neg=tot=0; worst=mpf(0); big=mpf(0)
    for j,(A,B) in enumerate(cls):
        A_=[mpf(x.numerator)/x.denominator for x in A]; B_=[mpf(x.numerator)/x.denominator for x in B]
        for n in range(n1+1):
            if N+d-j*st-2*n<0: break
            c=sum(A_[k]*a[n-k]+B_[k]*b[n-k] for k in range(min(n,len(A_)-1)+1)); tot+=1; big=max(big,abs(c))
            if c<0: neg+=1; worst=min(worst,c)
    return neg,tot,mp.nstr(worst/big,3)
for N in map(int,sys.argv[2:]):
    r=[count(N,k) for k in (60,120)]; print('N=%d negative weights %d of %d, most negative/largest %s, both precisions agree: %s'%(N,*r[1],r[0]==r[1]),flush=True)
