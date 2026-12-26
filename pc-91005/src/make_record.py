# make_record.py POOL OUT.json [N] : turn the best (or best with N) pool line into a record for verify.py
# masses: Newton at 110 digits.  gaps: linear program of filt.py, rounded to multiples of 1e-6.  order: event simulation.
import sys,json,os,importlib.util
import mpmath as mp
mp.mp.dps=110
sp=importlib.util.spec_from_file_location('filt',os.path.join(os.path.dirname(os.path.abspath(__file__)),'filt.py'))
filt=importlib.util.module_from_spec(sp);sp.loader.exec_module(filt)
def mass(n,z):return [mp.mpf(1) if i in(0,n) else z[min(i,n-i)-1] for i in range(n+1)]
def resid(n,z,u):
    d=n//2;M=mass(n,z);v=[mp.mpf(0)]*(n+1);v[0]=mp.mpf(1)
    for i in u:
        a,b=M[i],M[i+1];V=(a*v[i]+b*v[i+1])/(a+b);v[i],v[i+1]=2*V-v[i],2*V-v[i+1]
    return mp.matrix([v[i]-v[n-i] for i in range(d)])
def polish(n,z,u):
    d=n//2;z=mp.matrix(z);h=mp.mpf(10)**-55;J=None
    for it in range(20):
        f=resid(n,z,u);e=max(abs(x) for x in f)
        if e<mp.mpf(10)**-95:return list(z)
        if it<4:
            J=mp.matrix(d,d)
            for k in range(d):
                y=z.copy();y[k]+=h;g=resid(n,y,u)
                for i in range(d):J[i,k]=(g[i]-f[i])/h
            J=J**-1
        z=z-J*f
    raise SystemExit('no convergence %s'%mp.nstr(e,3))
def simulate(n,M,g):
    x=[mp.mpf(0)]
    for a in g:x.append(x[-1]+mp.mpf(a)/10**6)
    v=[mp.mpf(0)]*(n+1);v[0]=mp.mpf(1);w=[];sep=mp.inf
    while True:
        T=sorted(((x[i+1]-x[i])/(v[i]-v[i+1]),i) for i in range(n) if v[i]-v[i+1]>mp.mpf(10)**-40)
        if not T:return w,v,sep
        t,i=T[0];sep=min(sep,t);x=[a+t*b for a,b in zip(x,v)];x[i+1]=x[i]
        V=(M[i]*v[i]+M[i+1]*v[i+1])/(M[i]+M[i+1]);v[i],v[i+1]=2*V-v[i],2*V-v[i+1];w.append(i)
if __name__=='__main__':
    L=[l.split() for l in open(sys.argv[1])];L.sort(key=lambda t:-float(t[1]))
    if len(sys.argv)>3:L=[t for t in L if int(t[0])==int(sys.argv[3])]
    t=L[0];n=int(t[0]);d=n//2;P=int(t[2]);u=[int(a) for a in t[4+P:]]
    z=polish(n,[mp.mpf(x) for x in t[3:3+d]],u)
    s,g=filt.half_lp(n,[float(a) for a in mass(n,z)],u);assert s>1e-5,'no positive gaps'
    g=[int(round(a*1e6)) for a in g];w,v,sep=simulate(n,mass(n,z),g)
    err=max(abs(a-(i==n)) for i,a in enumerate(v))
    json.dump(dict(n=n,half_masses=[mp.nstr(a,85,strip_zeros=False) for a in z],gaps_times_1e6=g,prefix=u,order=w),open(sys.argv[2],'w'),indent=0)
    print('n',n,'contacts',len(w),'expected',2*len(u)+n%2,'min',mp.nstr(min(z),14),'max',mp.nstr(max(z),8),'velocity error',mp.nstr(err,3),'least wait',mp.nstr(sep,4),'lp margin',s)
