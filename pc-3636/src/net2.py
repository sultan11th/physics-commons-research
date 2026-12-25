import sys; sys.path.insert(0,'scripts')
from net import *
S4=[s for s in map(''.join,itertools.product('PN',repeat=4)) if 'NN' not in s]
def faces(h,W):
    H=lambda k:G(h[k],k,k*k)
    c=lambda k:G(W[k],0,k*k)
    r2=c(2)*c(4)
    Xx=dict(nm=-H(2)/c(2),np=H(-2)/c(2),M=[[H(-4)/c(4),H(0)/r2],[H(0),-H(4)/c(4)]])
    Xs=dict(nm=-H(-3)/c(2),np=H(3)/c(2),M=[[H(1)/c(4),H(5)/r2],[H(5),H(-1)/c(4)]])
    # X(x-s): p=-hbar(2l+x)/h2 ; H_1=h(x-pi/10)=h(x+2l-s)
    # n-(x-s)=h(l+s-x)/h1=-h(x-7pi/10)/h1=h(x+3pi/10)/h1
    Xs['nm']=H(-3)/c(2)
    X0=dict(nm=-c(3)/c(2),np=c(3)/c(2),M=[[c(1)/c(4),c(5)/r2],[c(5),-c(1)/c(4)]])
    return Xx,Xs,X0
def app(face,i,vec): # vec: dict string->G ; act on site i
    o={}
    for s,v in vec.items():
        l,b,r=s[i-2],s[i-1],s[i]
        if l=='P'==r:
            for k,d in enumerate('PN'):
                t=s[:i-1]+d+s[i:]; w=face['M'][k]['PN'.index(b)]
                if isinstance(w,int) and w==0: continue
                o[t]=o[t]+w*v if t in o else w*v
        else:
            w=face['pn'] if (l=='P' and 'pn' in face) else face['nm']
            if l==r: w=face['np']
            o[s]=w*v
    return o
def minv(M):
    dt=M[0][0]*M[1][1]-M[0][1]*M[1][0]; return [[M[1][1]/dt,-M[0][1]/dt],[-M[1][0]/dt,M[0][0]/dt]]
def lax(h,W):
    Xx,Xs,X0=faces(h,W); one=G(1); Z=G(0)
    Mi=minv(Xx['M'])
    C=[[Mi[a][b]/((X0['nm'],X0['np'])[a]*(Xs['nm'],Xs['np'])[b]) for b in range(2)] for a in range(2)]
    e=one/(X0['nm']*Xx['nm']*Xs['nm'])
    def full(Bm,bpn,bnn,g):
        B={'M':Bm,'nm':one,'pn':bpn,'np':bnn}; Bi={'M':minv(Bm),'nm':one,'pn':one/bpn,'np':one/bnn}
        return {s:{k:v/g for k,v in app(B,3,app(Xs,2,app(Xx,3,app(X0,2,app(Bi,2,{s:one}))))).items()} for s in S4}
    T=full(C,e,one,one)
    al=T['PPNP']['PPNP']*e; be=T['PPNP']['PPPP']*e; ga=T['PNPP']['PPNP']; de=T['PPPP']['PPPP']
    return al,be,ga,de,e,C,full
def rest(al,be,ga,de,e,C,full,r2):
    nu=be/(ga*e); t=nu*nu*r2; a=2*t/(1-t)
    y=(e/al)*(de-ga*(t-1+a)); g=y*al/e; u=ga/g
    Bm=[[g*C[0][0],g*C[0][1]],[g*y*C[1][0],g*y*C[1][1]]]
    return nu,t,y,g,u,full(Bm,g*e,y,g)
def rpt(b,c):
    a1,a3=1-c,-b
    while 1:
        X=random.randrange(p); r=sq(((a1*X+a3)**2+4*(X**3-b*X*X))%p)
        if r: return (X,(-(a1*X+a3)+r)*iv(2)%p)
if __name__=='__main__':
    d=random.randrange(p); b,c=bc(d)
    for tr in range(2):
        Q=rpt(b,c); h,W,A,B=net(d,Q); G.ctx=(A,B); r2=G(W[2],0,4)*G(W[4],0,16)
        q=lax(h,W); 
        nu,t,y,g,u,L=rest(*q,r2); print('nu',nu,'t',t,'u',u,'y',y.i,y.j,'g',g.i,g.j)
    # compare to paper: L[in][out]; N<P amplitudes: paper*z = L*nu ... need z=sqrt t
    z=sq(t.v)
    if z:
        for sg in (1,-1):
            s=sq(D(u.v,z)); 
            if s is None: print('D nonsquare'); break
            P=Lc(u.v,z,sg*s%p); bad=[]
            for i in S4:
                for o in S4:
                    if o[0]!=i[0] or o[3]!=i[3]: continue
                    v=L[i].get(o,G(0)); dn=o.count('N')-i.count('N')
                    assert v.v==0 or (v.i,v.j)==(0,0)
                    lhs=v.v*pow(nu.v,dn,p)%p; rhs=P.get(o+'<'+i,0)*pow(z,dn,p)%p
                    if lhs!=rhs: bad.append(o+'<'+i)
            print('sign',sg,'bad',bad)
    else: print('t nonsquare, rerun')
