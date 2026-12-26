# cert_mpmath.py RECORD.json : earlier, separately written interval check of the same records (mpmath interval arithmetic).
# A pair whose relative velocity encloses 0 with size below 1e-20 is skipped. Such a pair needs more than 1e14 time units to meet
# (gaps are at least 1e-6), far longer than the motion. verify.py does not need this rule.
import sys,json
import mpmath as mp
from mpmath import iv
mp.mp.dps=130;iv.dps=130
def check(f):
    D=json.load(open(f));n=D['n'];d=n//2;u=D['prefix'];c=[mp.mpf(s) for s in D['half_masses']];assert len(c)==d and all(0<=i<n for i in u)
    idx=lambda i:-1 if i in(0,n) else min(i,n-i)-1
    def F(z,jac):
        O=iv.mpf(0);v=[O]*(n+1);v[0]=iv.mpf(1);G=[[O]*d for _ in v] if jac else None
        M=[iv.mpf(1) if idx(i)<0 else z[idx(i)] for i in range(n+1)]
        for i in u:
            a,b=M[i],M[i+1];S=a+b;V=(a*v[i]+b*v[i+1])/S
            if jac:
                r=[(a*p+b*q)/S for p,q in zip(G[i],G[i+1])]
                if idx(i)>=0:r[idx(i)]+=(v[i]-V)/S
                if idx(i+1)>=0:r[idx(i+1)]+=(v[i+1]-V)/S
                G[i]=[2*x-p for x,p in zip(r,G[i])];G[i+1]=[2*x-p for x,p in zip(r,G[i+1])]
            v[i],v[i+1]=2*V-v[i],2*V-v[i+1]
        f=[v[i]-v[n-i] for i in range(d)]
        return f,([[G[i][k]-G[n-i][k] for k in range(d)] for i in range(d)] if jac else None)
    r=mp.mpf(10)**-70;X=[iv.mpf([a-r,a+r]) for a in c]
    f0,J0=F([iv.mpf(a) for a in c],True);_,J=F(X,True)
    Y=mp.inverse(mp.matrix([[mp.mpf(J0[i][k].mid) for k in range(d)] for i in range(d)]))
    K=[]
    for i in range(d):
        s=iv.mpf(c[i])-sum((iv.mpf(Y[i,j])*f0[j] for j in range(d)),iv.mpf(0))
        for k in range(d):
            e=iv.mpf(1 if i==k else 0)-sum((iv.mpf(Y[i,j])*J[j][k] for j in range(d)),iv.mpf(0));s+=e*(X[k]-iv.mpf(c[k]))
        K.append(s)
    kr=all(k.a>x.a and k.b<x.b for k,x in zip(K,X));print('Krawczyk inclusion (exact root in box radius 1e-70):',kr)
    third=iv.mpf(1)/3;print('all intermediate masses in (1/3,1):',all(x.a>third.b and x.b<1 for x in X),' min ~',mp.nstr(min(c),15),'max ~',mp.nstr(max(c),15))
    g=D['gaps_times_1e6'];print('gaps positive:',len(g)==n and all(isinstance(a,int) and a>0 for a in g))
    M=[iv.mpf(1) if idx(i)<0 else X[idx(i)] for i in range(n+1)];x=[iv.mpf(0)]
    for a in g:x.append(x[-1]+iv.mpf(a)/10**6)
    v=[iv.mpf(0)]*(n+1);v[0]=iv.mpf(1);w=[];ok=True;sep=mp.inf;last=None
    # contact list must equal prefix + centre + mirrored reversed prefix up to commuting distant contacts
    full=u+([d] if n%2 else [])+[n-1-i for i in reversed(u)]
    while len(w)<len(full):
        T=[]
        for i in range(n):
            if i==last:continue            # pair just collided, now separating
            dv=v[i]-v[i+1]
            if dv.a>0:T.append(((x[i+1]-x[i])/dv,i))
            elif not dv.b<0:
                if max(abs(dv.a),abs(dv.b))>mp.mpf(10)**-20:ok=False   # else: both at rest or exact tie, see note
        T.sort(key=lambda p:p[0].a);t,i=T[0]
        if not t.a>0 or (len(T)>1 and not T[1][0].a>t.b):ok=False;print('order not certified',len(w));break
        if len(T)>1:sep=min(sep,mp.mpf(T[1][0].a)-mp.mpf(t.b))
        sep=min(sep,mp.mpf(t.a));x=[a+t*b for a,b in zip(x,v)];x[i+1]=x[i]
        a,b=M[i],M[i+1];V=(a*v[i]+b*v[i+1])/(a+b);v[i],v[i+1]=2*V-v[i],2*V-v[i+1];w.append(i);last=i
    def nf(w):
        out=[[j for j in w if j in(i,i+1)] for i in range(n-1)];return out
    print('simulated contacts',len(w),'order certified:',ok,'same trace as symmetric word:',nf(w)==nf(full) and len(w)==len(full),'min time separation >=',mp.nstr(sep,5))
    print('final velocities enclose (0,...,0,1):',all((mp.mpf(1 if i==n else 0)-mp.mpf(q.a))>=0 and (mp.mpf(q.b)-(1 if i==n else 0))>=0 for i,q in enumerate(v)),'max width',mp.nstr(max(mp.mpf(q.b)-mp.mpf(q.a) for q in v),3))
    print('contacts per edge',[w.count(i) for i in range(n)])
check(sys.argv[1])
