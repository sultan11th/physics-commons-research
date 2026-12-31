"""independent tests: strip kernels, small e, large e, comparison angles. usage from inside out/: python3 -I src/test_enclosures_2.py SEED"""
import sys, importlib.util
sys.path.insert(0, 'src'); import reference as ind
sp = importlib.util.spec_from_file_location('v', 'verify.py'); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v); globals().update({k: x for k, x in vars(v).items() if not k.startswith('__')})
sd=int(sys.argv[1]);rng=np.random.default_rng(100+sd);bad=0;n=0;N=720
# strip kernels
for rep in range(2):
    e1=float(rng.uniform(.34,1.9));dz=.02;B=Strip(e1,e1*exp(dz),N=N,NTH=80,NM=100,Nt=100);b=float(rng.uniform(0,1.4));o=B.nodal(b);e=float(e1*exp(dz*rng.uniform()))
    db=1e-2;w=b*b;f=lambda w:ind.ref_F(e,np.sqrt(w),NT=60,N=2880)
    if w<db: w=0;o=B.nodal(0.);f0,F0,I0,_=f(0);f1=f(db)[0];f2=f(2*db)[0];Q=-(-3*f0+4*f1-f2)/(2*db)
    else: f0,F0,I0,_=f(w);Q=-(f(w+db)[0]-f(w-db)[0])/(2*db)
    F2=np.roll(I0,-720)+np.roll(I0,720)-F0;r=4
    for nm,v,L in (('Q',Q[::r],o['Q']),('2',F2[::r],o['2']),('B',f0[::r],o['B'])):
        t=2e-6;z=((v<L[0]-t)|(v>L[1]+t)).sum();bad+=z;n+=len(v)
        if z:print('strip',nm,e1,b,z,(L[0]-v).max(),(v-L[1]).max())
        elif rep==0:print(nm,'slack',(v-L[0]).min(),(L[1]-v).min())
# small eps enclosures
for ea,eb in ((0,.05),(.01,.014),(.02,.03),(.004,.0055)):
    lo,hi=enclose(np.array([ea]),np.array([eb]),1440)
    for q in rng.uniform(max(ea,.15*eb),eb,2):
        t=ind.ref_T(q,2880)[::2,0];z=((t<lo[:1440,0]-1e-9)|(t>hi[:1440,0]+1e-9)).sum();bad+=z;n+=1440
        if z:print('enclose',ea,eb,q,z)
# V box
for m0,m1 in ((1/150,0.),(1/150,1/200),(1/300,1/600)):
    lo,hi,dd,V=Vbox(m0,1440,m1)
    for mu in rng.uniform(max(m1,.05*m0),m0,2):
        t=(ind.ref_T(1/mu,2880)[::2,0]-TAU0)/mu;c=.5*((t-hi).max()+(t-lo).min());z=((t-c<lo-1e-7)|(t-c>hi+1e-7)).sum();bad+=z+(np.abs(t).max()>V);n+=1440
        if z:print('V',m0,mu,z)
# floors: pointwise comparison
_,m,A0,f=floor_table()
for q in range(6):
    i=int(rng.integers(0,len(f)));mu=float(rng.uniform(m[i],m[i+1]));t=ind.ref_T(1/mu,2880)[:,0];a=int(round(f[i]*8))+720;v=np.arange(1,721);z=(t[(a+v)%2880]<t[(a-v)%2880]-1e-12).sum();bad+=z;n+=720
    if z:print('floor',mu,f[i],z)
print('seed',sd,'checked',n,'violations',int(bad))
