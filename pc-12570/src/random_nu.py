import sys
exec(open(sys.argv[1]).read().split("if __name__ ==")[0])
rng=np.random.default_rng(int(sys.argv[2]))
for nu in rng.uniform(-6,6,5): print('nu %.3f winding %.6f'%((nu,)+Evans(nu).winding()[:1]),flush=True)
if sys.argv[2]=='1':
    p=Profile(2.);x,f,g=p.grid(12,1200);h=x[1]-x[0];n=len(x);D=(np.eye(n,n,1)-np.eye(n,n,-1))/2/h;D2=(np.eye(n,n,1)+np.eye(n,n,-1)-2*np.eye(n))/h/h
    A=np.diag(3*f*f-1)-D2+4*g[:,None]*D; print('sym part lowest',np.linalg.eigvalsh((A+A.T)/2)[0])
