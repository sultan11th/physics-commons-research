import mpmath as mp, itertools
mp.mp.dps=30; pi=mp.pi; lam=pi/5
S4=[s for s in itertools.product('PN',repeat=4) if 'NN' not in ''.join(s)]; S4=[''.join(s) for s in S4]; ix={s:i for i,s in enumerate(S4)}
class ABF:
    def __init__(t,q): t.q=mp.mpc(q); t.h1=t.h(lam); t.h2=t.h(2*lam); t.r=mp.sqrt(t.h1*t.h2)
    def h(t,x): return mp.jtheta(1,x,t.q)
    def el(t,l,b,r,d,x):
        if l=='P'==r:
            if b!=d: return t.h(x)/t.r
            return t.h(2*lam+(x if b=='P' else -x))/t.h2
        if b!='P' or d!='P': return 0
        return t.h(lam+(x if l==r else -x))/t.h1
    def X(t,i,x,n=4): # acts on site i (1-based)
        S=S4 if n==4 else [w for w in map(''.join,itertools.product('PN',repeat=n)) if 'NN' not in w]
        J={s:k for k,s in enumerate(S)}
        M=mp.zeros(len(S))
        for s in S:
            for d in 'PN':
                o=s[:i-1]+d+s[i:]
                if o in J: M[J[o],J[s]]=t.el(s[i-2],s[i-1],s[i],d,x)
        return M
def show(M,tol=1e-12):
    for i,o in enumerate(S4):
        for j,k in enumerate(S4):
            if abs(M[i,j])>tol: print(o,'<',k,mp.nstr(M[i,j],10))
if __name__=='__main__':
    for q in (0.1,mp.mpc(0,0.2)):
        A=ABF(q); tau=mp.log(A.q)/(1j*pi)
        a,b=mp.mpf('.3'),mp.mpf('.45')
        print('ybe',mp.nstr(mp.norm(A.X(2,a)*A.X(3,a+b)*A.X(2,b)-A.X(3,b)*A.X(2,a+b)*A.X(3,a)),5))
        for s in (pi/2,pi*tau/2,pi*(1+tau)/2):
            f=lambda x:A.X(2,s)*A.X(3,x)*A.X(2,x-s)
            L0=f(0); H=(f(mp.mpf(10)**-10)-f(-mp.mpf(10)**-10))/(2*mp.mpf(10)**-10)/L0[0,0]
            hop=H[ix['PNPP'],ix['PPNP']]
            # flip amplitude on a site with contexts: collect Hsum elements
            def amp(l,r): # total amplitude flipping centre of window  ?? l P [.] P r ??  P->N, outer sites P
                w='PP'+l+'P'+'P'+'P'+r+'PP'; v='PP'+l+'P'+'N'+'P'+r+'PP'; t=0
                for k in range(len(w)-3):
                    i,o=w[k:k+4],v[k:k+4]
                    if i[:k and 0]==''and w[:k]==v[:k] and w[k+4:]==v[k+4:]: t+=H[ix[o],ix[i]]
                return t
            fr=[amp(*c)/hop for c in ('NN','NP','PN','PP')]
            z=-1/fr[1]; print('q',q,'hop',mp.nstr(hop,8),'z',mp.nstr(z,10),'check b',mp.nstr(fr[0],10),mp.nstr(-(1+z*z)/z,10),'NP,PN',mp.nstr(fr[1:3],8),'PP',mp.nstr(fr[3],10),mp.nstr((z*z-1)/z,10))
