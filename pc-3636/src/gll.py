# GLL null space mod p. usage: gll.py
import json,itertools,random,sys
p=2**61-1
R=json.load(open('runs/entries.json'))
def ev(s,u,z):
    # expression evaluated mod p: numerator/denominator split at top-level '/('
    n,d=(s.rsplit('/(',1)[0],'('+s.rsplit('/(',1)[1]) if '/(' in s else (s.rsplit('/',1)[0],s.rsplit('/',1)[1])
    return eval(n,{'u':u,'z':z})%p*pow(eval(d,{'u':u,'z':z})%p,-1,p)%p
def D(u,z): return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)*pow(z**4*(z*z-1)**3,-1,p)%p
def sq(a):
    r=pow(a,(p+1)//4,p); return r if r*r%p==a%p else None
def Lc(u,z,s):
    a=2*z*z*pow(1-z*z,-1,p)
    d={k:(ev(A,u,z)+ev(B,u,z)*s)%p for k,(A,B) in R.items()}
    d.update({'PPPP<PPPP':(1+u*(z*z-1+a))%p,'PPPP<PPNP':z*u%p,'PPNP<PPNP':1,'PPNP<PNPP':u})
    for q in ('NPPP','NPNP','NPPN'): d[q+'<'+q]=1
    return {k:v for k,v in d.items() if v}
def strs(n): return [''.join(s) for s in itertools.product('PN',repeat=n) if 'NN' not in ''.join(s)]
S5=strs(5);S6=strs(6)
G=[(o,i) for i in S5 for o in S5 if o[0]==i[0] and o[4]==i[4]]; gi={g:n for n,g in enumerate(G)}
def by_in(d):
    r={}
    for k,v in d.items():
        o,i=k.split('<'); r.setdefault(i,[]).append((o,v))
    return r
def LL(A,B): # L_1234 from A times L_3456 from B, on 6-strings, matrix as dict in->{out:val}
    A,B=by_in(A),by_in(B); r={}
    for i in S6:
        w={}
        for o,v in B.get(i[2:],[]):
            m=i[:2]+o
            if 'NN' in m: raise Exception('leak')
            for o2,v2 in A.get(m[:4],[]):
                q=o2+m[4:]; w[q]=(w.get(q,0)+v*v2)%p
        r[i]=w
    return r
def system(Lu,Lv):
    X=LL(Lu,Lv);Y=LL(Lv,Lu); eq={}
    for i in S6:
        for m,v in X[i].items():       # G_{23456} X
            for o in S5:
                if (o,m[1:]) in gi and 'NN' not in m[0]+o:
                    e=eq.setdefault((m[0]+o,i),{}); k=gi[o,m[1:]]; e[k]=(e.get(k,0)+v)%p
        for o in S5:                   # Y G_{12345}
            if (o,i[:5]) in gi and 'NN' not in o+i[5]:
                for m,v in Y[o+i[5]].items():
                    e=eq.setdefault((m,i),{}); k=gi[o,i[:5]]; e[k]=(e.get(k,0)-v)%p
            # leakage terms (constraint at 1-2 or 5-6 broken) are dropped, need G to conserve controls
    return [e for e in eq.values() if any(e.values())]
def rref(rows,n):
    piv={}
    for e in rows:
        e={k:v for k,v in e.items() if v}
        while e:
            k=min(e)
            if k in piv:
                f=e[k]
                for j,w in piv[k].items():
                    x=(e.get(j,0)-f*w)%p
                    if x: e[j]=x
                    else: e.pop(j,None)
            else:
                iv=pow(e[k],-1,p); piv[k]={j:w*iv%p for j,w in e.items()}; break
    for k in sorted(piv,reverse=True):
        r=piv[k]
        for j in list(r):
            if j!=k and j in piv:
                f=r[j]
                for a,w in piv[j].items():
                    x=(r.get(a,0)-f*w)%p
                    if x: r[a]=x
                    else: r.pop(a,None)
    return piv
def solve(u,v,z,su,sv):
    pv=rref(system(Lc(u,z,su),Lc(v,z,sv)),len(G)); free=[k for k in range(len(G)) if k not in pv]
    return pv,free
if __name__=='__main__':
    for t in range(3):
        while 1:
            z,u,v=(random.randrange(2,p) for _ in range(3)); su,sv=sq(D(u,z)),sq(D(v,z))
            if su and sv: break
        pv,free=solve(u,v,z,su,sv)
        print('unknowns',len(G),'nullity',len(free),[ '<'.join(G[f]) for f in free])
    for f in free: print('<'.join(G[f]),'->',['<'.join(G[k]) for k in pv if pv[k].get(f)])
    print('zero:',['<'.join(G[k]) for k in pv if len(pv[k])==1])
