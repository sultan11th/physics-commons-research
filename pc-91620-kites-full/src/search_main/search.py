import sys,time,json;sys.path.insert(0,sys.argv[1]);from mcheck import *
def detneg(x0,x1,t0,t1,NB=8):
    """True if det R<0 rigorously on the box"""
    from Rq import Rq
    e=np.linspace(0,1,NB+1);sh=(NB,NB);X=x0+(x1-x0)*e;T=t0+(t1-t0)*e;X[-1]=x1;T[-1]=t1;xl,xh=[np.broadcast_to(a[:,None],sh) for a in (X[:-1],X[1:])];tl,th=[np.broadcast_to(a[None,:],sh) for a in (T[:-1],T[1:])]
    o1,z0=IV(np.ones(sh)),IV(np.zeros(sh));xc,tc=(xl+xh)/2,(tl+th)/2;rx=up(np.maximum(xh-xc,xc-xl));rt=up(np.maximum(th-tc,tc-tl))
    def f(x,t):
        o=Rq(x,t,isqrt,K3);return [o[s][0][0]*o[s][1][1]-o[s][0][1]*o[s][1][0] for s in (0,1)]
    a,b=f(IV(xc),IV(tc)),f(DV(IV(xl,xh),[o1,z0]),DV(IV(tl,th),[z0,o1]));v=[p+q.g[0]*IV(-rx,rx)+q.g[1]*IV(-rt,rt) for p,q in zip(a,b)]
    return bool(((v[0].hi<0)&(v[1].lo>0)|(v[0].lo>0)&(v[1].hi<0)).all())
P1=[8,.15,.005,.003,.05,3,.1,0,.1];P0=[8,.15,.005,.003,.05,3,0,0,0]
PI1=[8,.3,.005,.003,.05,3,.1,0,0];PI0=[8,.3,.02,.01,.05,3,.1,0,0]
if __name__=="__main__":
    ua,ub,mid=[float(v) for v in sys.argv[2].split(',')];dp=[float(v) for v in sys.argv[3].split(',')];part,parts=[int(v) for v in sys.argv[4].split('/')];out=sys.argv[5];t1=float(sys.argv[6]);tlo=float(sys.argv[7]);MAXI=1800
    r=Ring(ua,ub,*dp,mid=mid,ds=2,dz=4,res=((6,12),(12,48),(16,160)),tol=(1e-4,2e-4));assert r.ok
    pars=[PI1,PI0] if ua==0 else [P1,P0];f=open(out,'w');NX,NT=6,int(sys.argv[8]);st=[]
    for i in range(NX):
        for j in range(NT):st.append((.25+.75*i/NX,.25+.75*(i+1)/NX,tlo+(t1-tlo)*j/NT,tlo+(t1-tlo)*(j+1)/NT,2,0))
    KP=PP=0;last=(2,0);st=st[part::parts];tot=0;T0=time.time();hist={}
    while st:
        x0,x1,ta,tb,_,_=st.pop();kp,pp=last;box=(x0,x1,ta,tb)
        if x1-x0<4e-4 or time.time()-T0>float(sys.argv[9]):f.write(json.dumps({"fail":box})+"\n");f.flush();continue
        if detneg(*box):f.write(json.dumps({"neg":box})+"\n");f.flush();continue
        done=False;Rp=Rpoly(*box,deg=3);res=[];spl=np.zeros((r.n,4),int)
        for k in ([kp]+[q for q in (2,4,1,3) if q!=kp]):
            for ip in ([pp,1-pp]):
                try:Q,QP,lam,gap=build(r,box,k,pars[ip])
                except np.linalg.LinAlgError:continue
                if not(np.isfinite(Q).all() and np.isfinite(QP).all() and indefinite(Q)) or gap<.3:break
                s2=np.zeros((r.n,4),int);o=check_adapt(r,Rp,Q,QP,lam,maxitems=MAXI,stat=(np.zeros(r.n,int),s2));spl+=s2
                if o[0]:done=True;last=(k,ip);break
            if done:break
        if done:tot+=o[1];f.write(json.dumps({"box":box,"k":k,"p":ip,"items":o[1]})+"\n");f.flush();continue
        s=spl.sum(0);ax=(s[2]*1.1>=s[3]) if s[2]+s[3]>0 else (x1-x0)>=(tb-ta)
        if ax:m=(x0+x1)/2;st+=[(x0,m,ta,tb,0,0),(m,x1,ta,tb,KP,PP)]
        else:m=(ta+tb)/2;st+=[(x0,x1,ta,m,KP,PP),(x0,x1,m,tb,KP,PP)]
    f.write(json.dumps({"end":tot,"time":time.time()-T0})+"\n");f.close()
