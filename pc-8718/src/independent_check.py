"""Independent spot check with mpmath (40 digits), written from the formulas only: at random points inside random cells the
bilinear majorant must be at least the exact test value, and the maximum over 4-cycles is recomputed by brute force."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import mpmath as mp; from verify import *
mp.mp.dps=40; Z=dict(np.load(os.path.join(HERE,'certificate.npz'))); rng=np.random.default_rng(int(sys.argv[1])); worst=9; cnt=0; two=9
def nm(r,s,m): return (((1+m)*(1+s)**r+(1-m)*(1-s)**r)/2)**(1/r)
for i in rng.permutation(len(Z['edge'])):
    kind='edge' if Z['edge'][i] else 'bulk'; C=Cells(kind); T=Z['w%d'%i].astype(np.int64); cu=Z['c%d'%i]; v=float(cu[1+rng.integers(len(cu)-1)])
    c=C.corners(v,*T); sg,p,q,s,t=decode(v,np.minimum(T[0],1),*T[1:])
    for k in rng.integers(0,len(C.I),150):
        a,b=rng.random(2); I0,J0=C.I[k],C.J[k]; la=lambda I_,x:mp.mpf(float(C.lo[I_]))*(1-x)+mp.mpf(float(C.lo[I_+1]))*x
        # exact P(-1) from the accurate side
        def m_(I_,x):
            if C.pos[I_]: return 1-2*la(I_,mp.mpf(x))
            return -1+2*(mp.mpf(float(C.hi[I_]))*(1-mp.mpf(x))+mp.mpf(float(C.hi[I_+1]))*mp.mpf(x))
        m,n=m_(I0,a),m_(J0,b)
        bil=(1-a)*(1-b)*c[0,k]+(1-a)*b*c[1,k]+a*(1-b)*c[2,k]+a*b*c[3,k]
        if T[0,k]==2: val=1-m+n
        elif T[0,k]==3: val=1+m-n
        else:
            P,Q,s_,t_=[mp.mpf(float(z[k])) for z in(p,q,s,t)]
            assert (P-1)*(Q-1)>=mp.mpf(v)**2 and (P>1)==(Q>1) and ((s_*t_>0)==(P>1)) and P>0 and Q>0
            val=(nm(P,s_,m)*nm(Q,t_,n)-1-m*s_-n*t_)/(s_*t_)
        worst=min(worst,float(bil-val)); cnt+=1
    # brute force over random node quadruples outside the excluded set
    U=C.assemble(c); L,tab=allowed_table(classes(C.N,C.n,kind,C.m),kind); nc=[L.index(x) for x in classes(C.N,C.n,kind,C.m)]
    w=rng.integers(0,C.N,(200000,4)); cl=np.array(nc)[w]; TB=np.zeros((len(L),)*4,bool)
    for z,b_ in tab.items(): TB[z]=b_
    w=w[TB[tuple(cl.T)]]; S=U[w[:,0],w[:,2]]+U[w[:,0],w[:,3]]+U[w[:,1],w[:,2]]+U[w[:,1],C.N-1-w[:,3]]
    two=min(two,Cycle(C,kind).run(U)-S.max())
print('points',cnt,'min(majorant - exact) %.3e'%worst,' cycle maximum minus sampled maximum, smallest %.3e'%two)
