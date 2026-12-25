import sys; sys.path.insert(0,'scripts')
from abf1 import *
import json,random
R=json.load(open('runs/entries.json'))
def Dz(u,z): return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z*z-1)**3)
def paper(u,z,s):
    M=mp.zeros(len(S4)); a=2*z*z/(1-z*z)
    d={k:eval(A)+eval(B)*s for k,(A,B) in R.items()}
    d.update({'PPPP<PPPP':1+u*(z*z-1+a),'PPPP<PPNP':z*u,'PPNP<PPNP':1,'PPNP<PNPP':u})
    for q in ('NPPP','NPNP','NPPN'): d[q+'<'+q]=1
    for k,v in d.items(): o,i=k.split('<'); M[ix[o],ix[i]]=v
    return M
def zq(A,s):
    e=mp.mpf(10)**-10; f=lambda x:A.X(2,s)*A.X(3,x)*A.X(2,x-s); H=(f(e)-f(-e))/(2*e)
    hop=H[ix['PNPP'],ix['PPNP']]; np_=H[ix['NPNP'],ix['NPPP']]+H[ix['PNPP'],ix['PPPP']]*0
    return hop,H
def gauge(A,s,x,z):
    n=lambda e,x:A.h(lam+e*x)/A.h1
    M=lambda x:mp.matrix([[A.h(2*lam+x)/A.h2,A.h(x)/A.r],[A.h(x)/A.r,A.h(2*lam-x)/A.h2]])
    dg=lambda a,b:mp.matrix([[a,0],[0,b]])
    C=dg(1/n(-1,s),1/n(1,s))*M(x)**-1*dg(1/n(-1,x-s),1/n(1,x-s)); Ci=C**-1
    e=1/(n(-1,s)*n(-1,x)*n(-1,x-s))
    L0=A.X(2,x-s)*A.X(3,x)*A.X(2,s)
    def B3(Bm,bnp,bpn,bnn,pos):
        N=mp.zeros(8)
        for i in S4:
            l,b,r=i[pos-2],i[pos-1],i[pos]
            if l=='P'==r:
                for k,d in enumerate('PN'):
                    o=i[:pos-1]+d+i[pos:]
                    if o in ix: N[ix[o],ix[i]]=Bm[k,'PN'.index(b)]
            else: N[ix[i],ix[i]]={'NP':bnp,'PN':bpn,'NN':bnn}[l+r]
        return N
    T=B3(C,1,e,1,3)*L0*B3(C,1,e,1,2)**-1   # y=g=1
    al=T[ix['PPNP'],ix['PPNP']]*e; be=T[ix['PPPP'],ix['PPNP']]*e; ga=T[ix['PPNP'],ix['PNPP']]; de=T[ix['PPPP'],ix['PPPP']]
    zz=be/(ga*e); a=2*z*z/(1-z*z)
    y=(e/al)*(de-ga*(z*z-1+a)); g=y*al/e; u=ga/g
    Bm=g*dg(1,y)*C
    L=B3(Bm,1,g*e,y,3)*L0*B3(Bm,1,g*e,y,2)**-1/g
    return zz,y,g,u,L,dict(al=al,be=be,ga=ga,de=de,e=e,Bm=Bm)
if __name__=='__main__':
    z={'0.1':None}
    A=ABF(mp.mpf('0.1')); s=pi/2
    hop,H=zq(A,s); 
    x=mp.mpf('0.07')
    z0=None
    for x in (mp.mpf('0.07'),mp.mpf('0.2'),mp.mpc('.1','.3')):
        zz=gauge(A,s,x,mp.mpf('.79'))[0]; z0=z0 or zz
        zz,y,g,u,L,d=gauge(A,s,x,z0); print('x',x,'z(from ratio)',mp.nstr(zz,20),'u',mp.nstr(u,15),'y',mp.nstr(y,12),'g',mp.nstr(g,12))
        for sg in (1,-1):
            P=paper(u,z0,sg*mp.sqrt(Dz(u,z0))); E=L-P
            print('  diff',sg,mp.nstr(mp.norm(E),5), [(o+'<'+k,mp.nstr(E[i,j],4)) for i,o in enumerate(S4) for j,k in enumerate(S4) if abs(E[i,j])>1e-10][:12])
