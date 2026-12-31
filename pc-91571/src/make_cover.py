#!/usr/bin/env python3
"""Generator of the box list cover.json (floating point search, not part of the proof).
Newton iteration for the cuts of the best two-interval mask at the centre of a box, then the box is made as wide as the routines of verify.py accept.
Usage: python3 -I src/make_cover.py OUTPUT.json (from out/, up to 12 processes)"""
import sys,os,time,json,math,warnings; warnings.simplefilter('ignore')
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, verify as V
from multiprocessing import Pool
from scipy.optimize import fsolve
k=2*math.pi
def fmodes(N): a,p=V.modes(N); return a.c,p
class FG:
    def __init__(s,N): s.nu,s.p=fmodes(N); s.B2=s.nu/(s.nu**2-k*k)
def ecs(t,l):
    d=1+math.exp(-1/l); e=1-math.exp(-1/l); x=np.exp(-t/l); y=np.exp(-(1-t)/l)
    return (x+y)/d,(x-y)/e
def mkref(G,l,cuts,ntau=1):
    """float optimum at l by Newton on cuts (a,b[,c]) ; returns reference"""
    from scipy.optimize import least_squares
    nu,p=G.nu,G.p; lam=nu[0]; sg=G.B2*(1+l*l*lam**2)/(1+l*l*nu**2); q=np.where(p<0,2/nu,0)
    def phi(t):
        s=1. ; P=np.ones(len(nu))
        if t>.5: t=1-t; P=p
        ec,es=ecs(np.array(t),l); return P*sg*(np.cos(nu*t)-q*np.sin(nu*t)-np.where(p>0,ec,es)), ec-math.cos(k*t)
    def prim(t):
        E=math.exp(-1/l); x=math.exp(-t/l); y=math.exp(-(1-t)/l)
        c=l*(1-E-x+y)/(1+E); s=l*(1+E-x-y)/(1-E)
        return sg*((np.sin(nu*t)+q*(np.cos(nu*t)-1))/nu-np.where(p>0,c,s)), c-math.sin(k*t)/k
    def V(a,b,c):
        A,fa=prim(a);B,fb=prim(1-b);C,fc=prim(1-c); return A+p*(B-C), fa+fb-fc
    v0,_=V(*cuts); sc0=math.sqrt(v0@v0); f0=abs(phi(cuts[0])[1])+.1*0
    def solve(three):
        def eq(x):
            a,b=x[0],x[1]; c=x[3] if three else 1.
            v,F=V(a,b,c); tau=x[2]; r=[]
            for t in ((a,b,c) if three else (a,b)):
                ph,f=phi(t); r.append((ph@v)/sc0**2*cuts[0]-tau*f/f0)
            r.append(F/f0/cuts[0]); return r
        ph,f=phi(cuts[0]); x0=[cuts[0],cuts[1],(ph@v0)/sc0**2*cuts[0]/f*f0]+([cuts[2]] if three else [])
        r=least_squares(eq,x0,x_scale=[cuts[0],1-cuts[1],1]+([.1] if three else []),xtol=1e-15,ftol=1e-15,gtol=1e-15); return r.x
    three=cuts[2]<1
    x=solve(three)
    if three and x[3]>=1: x=solve(False); three=False
    elif not three:
        pass
    a,b=x[0],x[1]; c=x[3] if three else 1.
    v,F=V(a,b,c); n=math.sqrt(v@v); w=v/n
    ph,f=phi(a); tau=(ph@w)/f
    # z
    ts=[a,b]+([c] if three else []); num=0;den=0
    for t in ts:
        ph,f=phi(t); h=1e-6*min(1,a); g=lambda t:(phi(t)[0]@w-tau*phi(t)[1]); s=abs(g(t+h)-g(t-h))/(2*h) if t+h<1 else abs(g(t)-g(t-h))/h
        pp=ph-w*(ph@w); num=num+pp*f/s; den+=f*f/s
    return dict(a=a,b=b,c=c,w=w,tau=tau,z=num/den,v=n)
def cuts(s,x0=(.0197,.0383)):
    nu,p=fmodes(400); k=2*np.pi; sg=nu/(nu**2-k*k)*(s+nu[0]**2)/(s+nu**2)
    def half(x):
        t=s*x; Ec,Eo=[float(y.c) for y in V.end_terms(V.B(t),V.B(s))]; A=lambda v:v*v*x/2*np.sinc(v*t/2/np.pi)**2
        return sg*(-A(nu)+np.where(p<0,2*(1-np.sinc(nu*t/np.pi))/s+Eo,Ec)),float(A(k))-Ec
    gx,gw=np.polynomial.legendre.leggauss(24)
    def I(x1):
        a=[half(.5*x1*(1+g)) for g in gx]; W=[.5*x1*w*(.5*x1*(1+g)) for g,w in zip(gx,gw)]
        return sum(w*q[0] for w,q in zip(W,a)),sum(w*q[1] for w,q in zip(W,a))
    def eq(x):
        a,fa=I(x[0]);b,fb=I(x[1]); v=a+p*b; v=v/np.sqrt(v@v); A,f=half(x[0]);C,g=half(x[1])
        return [(fa+fb)*1e3,(A@v)/f-((p*C)@v)/g]
    r=fsolve(eq,x0,xtol=1e-13); return r
T=[(.003,(.151,.502,.851)),(.06,(.158,.53,.89)),(.1,(.153,.563,.938)),(.13,(.147,.592,.998)),(.16,(.1425,.6315,1)),(.2,(.133,.68,1)),(.3,(.104,.774,1)),(.5,(.0595,.88,1)),(1,(.02,.962,1))]
def start(l):
    if l>1: return (.02/l**2,1-.038/l**2,1)
    L=[a[0] for a in T]; return [float(np.interp(l,L,[a[1][i] for a in T])) for i in range(3)]
GR=[(.002,.004,700,3000),(.004,.008,400,2500),(.008,.016,220,2000),(.016,.04,130,1500),(.04,.4,60,1200),(.4,1.,120,2000)]
snap=lambda x: round(x*2**40)/2**40
def mid_job(a):
    gi,l0,l1=a; g=GR[gi]; e=V.grid_edges(g[0],g[3]); G=V.Grid(g[2],e); g2=FG(g[2]); out=[]; l=l0; rel=.01; last=None
    while l<l1*(1-1e-12):
        while True:
            u=min(l*(1+rel),l1); u=float(u); m=.5*(l+u); r=mkref(g2,m,start(m)); c=(snap(r['a']),1-snap(1-r['b']),1-snap(1-r['c'])); i={}
            try: ok=V.box_mid(G,l,u,c,i)[0]
            except Exception as ex: ok=False; print('ex',l,u,ex,flush=True)
            if ok: out.append([l,u,*c]); rel=min(rel*1.25,.03); l=u; break
            rel*=.7
            if rel<1e-5: print('STUCK',l,flush=True); return gi,out
    return gi,out
def large_job(a):
    s0,s1=a; out=[]; s=s0; d=.004 if s0>0 else .001; x0=(.0221,.0423)
    while s<s1-1e-12:
        while True:
            u=float(min(s+d,s1)); c=cuts(.5*(s+u),x0); i={}; xa,xb=snap(c[0]),snap(c[1])
            try: ok=V.box_large(s,u,xa,xb,info=i)[0]
            except Exception as ex: ok=False; print('ex',s,u,ex,flush=True)
            if ok: out.append([s,u,xa,xb]); d*=1.25; s=u; x0=c; break
            d*=.7
            if d<1e-6: print('STUCK s',s,flush=True); return 'L',out
    return 'L',out
def run(j): return (mid_job if len(j)==3 else large_job)(j)
if __name__=="__main__":
    J=[]
    for gi,g in enumerate(GR):
        parts=1 if gi<4 else 4
        e=np.geomspace(g[0],g[1],parts+1); e[0]=g[0]; e[-1]=g[1]; J+=[(gi,float(x),float(y)) for x,y in zip(e[:-1],e[1:])]
    e=np.linspace(0,1,13); J+=[(float(x),float(y)) for x,y in zip(e[:-1],e[1:])]
    t=time.time()
    with Pool(12) as p: res=p.map(run,J,chunksize=1)
    M=[]; L=[]
    for g,o in res:
        if g=='L': L+=o
        else: M+=[[g]+x for x in o]
    json.dump(dict(groups=[list(g) for g in GR],mid=M,large=L,small=[.002,.1500007]),open(sys.argv[1],'w'))
    print('mid',len(M),[sum(1 for x in M if x[0]==g) for g in range(len(GR))],'large',len(L),'t',time.time()-t)
