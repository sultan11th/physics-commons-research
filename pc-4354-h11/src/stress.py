# run inside the main folder: python3 -I src/stress.py LAYERS SEED (seed = layers in our runs). Writes a strong 4x3 state and prints its exact energy.
import sys;n=int(sys.argv[1]);sd=int(sys.argv[2]);sys.argv=['x'];__name__='v';__file__='verify.py';exec(open(__file__).read())
r=np.random.default_rng(sd);N=12;s0=make_state(4,3,5,8.,[.15]*n,.3,0);rows=[]
b=len(s0.bonds);p=np.zeros((n+1,b+3*N));p[0,:b]=1+.1*r.normal(size=b);p[0,b+N:b+2*N]=.3*np.array([(-1)**(i%4+i//4) for i in range(N)])
for l in range(1,n+1): p[l,:b]=.12*(1+.3*r.normal(size=b));p[l,b:b+2*N]=.03*r.normal(size=2*N);p[l,-N:]=r.uniform(.8,1.6,N)
t='4 3 5 8 %d\n'%n+' '.join('%.17g'%x for x in p.ravel());open('runs/stress/st_%d.par'%n,'w').write(t+'\n');s=State(t)
occ,T,D=many_body(4,3,5,8.);O=np.array(occ);cmpd=lambda A:np.linalg.det(A[O[:,None,:,None],O[None,:,None,:]])
nn=np.zeros((len(O),N));[nn.__setitem__((k,list(a)),1) for k,a in enumerate(occ)]
psi=np.outer(*[np.linalg.det(s.P[f][O]) for f in (0,1)])
for l in range(n): psi=psi*np.exp(-np.einsum('i,ai,bi->ab',s.g[l],nn,nn));psi=cmpd(s.W[0][l])@psi@cmpd(s.W[1][l]).T;psi/=np.linalg.norm(psi)
print(n,'exact %.8f'%((psi*(T@psi+psi@T.T+8*D*psi)).sum()/N))
