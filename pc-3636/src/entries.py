import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fitz import *
from multiprocessing import Pool
from sympy import factor,together,symbols,srepr,fraction
Z,u=symbols('z u'); S=os.environ['SUP'].split(','); ZS=range(2,82)
def sD(z):
    m=(z*z-1)%p; i=lambda a:pow(a,-1,p)
    a=[(1-z*z)%p,2*z*z%p]; b=[(z**4-z*z)%p,(z**6-3*z**4-z*z+1)%p]; c=[(z*z-z**4)%p,(-z**6+5*z**4-3*z*z-1)%p,(2*z**6-8*z**4-2*z*z)%p]
    d=[v*i(z**4*m**3)%p for v in pm(pm(a,b),c)]+[0]*K
    assert d[0]==1
    s=[1]+[0]*K; h=i(2)
    for n in range(1,K+1): s[n]=(d[n]-sum(s[k]*s[n-k] for k in range(1,n)))*h%p
    return s
def fit(y,s,g,a,b):
    sh=lambda q,n:[[0]*i+q[:K+1-i] for i in range(n+1)]
    one=[1]+[0]*K
    return null([list(r) for r in zip(*(sh(y,g)+sh(one,a)+sh(s,b)))])
def job(e):
    ser={z:[int(v) for v in np.load(f'runs/z{z}.npy')[:,lab.index(e)]] for z in ZS}
    s3=sD(3); best=None
    for tot in range(0,16):
        for g in range(0,5):
            for a in range(0,tot-g+1):
                b=tot-g-a
                if g+a+b+3<K-8 and len(fit(ser[3],s3,g,a,b))==1: best=(g,a,b); break
            if best: break
        if best: break
    if not best: return e,None,None
    g,a,b=best; V=[]
    for z in ZS:
        v=fit(ser[z],sD(z),g,a,b)[0]; k=max(i for i in range(g+1) if v[i]); iv=pow(-v[k]%p,-1,p); V.append([x*iv%p for x in v])
    co=[ratfun(list(ZS),[v[i] for v in V],Z) for i in range(g+a+b+3)]
    if any(c is None for c in co): return e,best,'zfit fail'
    G=-sum(c*u**i for i,c in enumerate(co[:g+1])); A=sum(c*u**i for i,c in enumerate(co[g+1:g+a+2])); B=sum(c*u**i for i,c in enumerate(co[g+a+2:]))
    return e,best,[str(factor(together(A/G))),str(factor(together(B/G)))]
if __name__=='__main__':
    R={}
    with Pool(9) as P:
        for e,b,r in P.imap(job,S): print(e,b); print('   A =',r[0] if r else None); print('   B =',r[1] if r else None,flush=True); R[e]=r
    json.dump(R,open('runs/entries.json','w'),indent=1)
