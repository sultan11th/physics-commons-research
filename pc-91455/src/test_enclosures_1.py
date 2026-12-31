"""independent tests: F', level measure, T_z. usage from inside out/: python3 -I src/test_enclosures_1.py SEED BOXES"""
import sys, importlib.util
sys.path.insert(0, 'src'); import reference as ind
sp = importlib.util.spec_from_file_location('v', 'verify.py'); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v); globals().update({k: x for k, x in vars(v).items() if not k.startswith('__')})
rng=np.random.default_rng(int(sys.argv[1]));bad=0;n=0;out=[]
for rep in range(int(sys.argv[2])):
    e1=float(np.exp(rng.uniform(log(.05),log(60))));dz=float(rng.choice([.01,.03,.05]));N=1440 if e1<.12 else 720
    B=Prover(e1,e1*exp(dz),N=N,NTH=60 if e1<10 else 120);e=float(e1*exp(dz*rng.uniform()));b=float(rng.choice([0,1.,rng.uniform(0,30)])*max(e,.2))
    f1,F,I,(th,w,s,T)=ind.ref_F(e,b,NT=70 if e<10 else 140);r=2880//N
    for k in B.ks:
        lo,hi=B.f(b)[k];c=float(np.exp(-b/k)*zq(b/k)**2) if b>0 else 1.;m=np.array([f1[i*r:(i+1)*r+1].min() if i<N-1 else f1[i*r:].min() for i in range(N)])/c;M=np.array([f1[i*r:(i+1)*r+1].max() if i<N-1 else f1[i*r:].max() for i in range(N)])/c
        tol=1e-9*np.abs(M).max();b1=((lo>m+tol)|(hi<M-tol)).sum();bad+=b1;n+=N;out.append((round(e1,3),dz,round(b,2),k,int(b1),float(np.median((m-lo)/(np.abs(M)+1e-300)))))
    ts,Ml,Mh=B.lv
    for _ in range(400):
        l=rng.integers(1,len(ts)-1);i=rng.integers(0,2880);t=rng.uniform(ts[l],ts[l+1]);h=2*pi/2880;v=(np.arange(-720,720)+.5)*h
        W=(T>t)@(w*s*s);W=.5*(W+np.roll(W,-1));val=(W[(i+np.arange(-720,720))%2880]*np.sin(v)).sum()*h
        tol=.02;c=i//r;n+=1
        if val<Ml[l,c]-tol or val>Mh[l,c]+tol: bad+=1;out.append(('M',e,t,i,val,Ml[l,c],Mh[l,c]))
    # T_z at nodes
    nn=B.ns[0];j=rng.integers(3,len(nn.th),4);d=1e-4;q=nn.s[j]**.25;Tz=(ind.ref_T(e1/nn.s[j]**.75*exp(-d),N)-ind.ref_T(e1/nn.s[j]**.75*exp(d),N))/(2*d)*q
    a=np.abs(Tz.T).reshape(4,B.g.NK,4).max(2);n+=a.size;z=(a>nn.tz[j]*(1+1e-6)).sum();bad+=z
    if z: out.append(('Tz',e1,int(z)))
print('seed',sys.argv[1],'checked',n,'violations',int(bad));print(*[o for o in out if o[0] in('M','Tz') or o[4]][:6],sep='\n');print(out[:3])
