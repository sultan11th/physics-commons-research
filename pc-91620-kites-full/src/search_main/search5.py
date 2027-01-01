import sys,time,json,zlib,base64;sys.path.insert(0,sys.argv[1])
from check2 import *;import gen
import os;MX=float(os.environ.get('MX','3e-4'));MT=float(os.environ.get('MT','1.2e-4'))
from search import P1,P0,PI1,PI0,detneg
def ledge(x0,x1):
    if x0>=.70:return .075
    if x1<=.45:return .07
    if x1<=.50 or x0>=.63:return .055
    return .04
enc=lambda r:base64.b64encode(zlib.compress(np.concatenate(r).tobytes(),9)).decode()
if __name__=="__main__":
    ua,ub,mid=[float(v) for v in sys.argv[2].split(',')];dp=[float(v) for v in sys.argv[3].split(',')];out=sys.argv[4];LST=sys.argv[5].startswith('@');xa,xb,nx,ta,tb,nt,TL,CAP=[0,1,1,0,1,1,float(sys.argv[6]),float(sys.argv[7])] if LST else [float(v) for v in sys.argv[5:13]];nx,nt=int(nx),int(nt)
    ring=Ring(ua,ub,*dp,mid=mid,ds=2,dz=4,res=((6,12),(12,48),(16,160)),tol=(1e-4,2e-4));assert ring.ok
    OPT=[tuple(q) for q in json.loads(os.environ['OPT'])]
    pars=json.loads(os.environ['PARS']);X=np.linspace(xa,xb,nx+1);T=np.linspace(ta,tb,nt+1);todo=[(X[i],X[i+1],T[j],T[j+1],OPT[0]) for i in range(nx) for j in range(nt)];todo=[(*b,OPT[0]) for b in json.load(open(sys.argv[5][1:]))] if LST else todo;t0=time.time();f=open(out,'w');tot=0
    last={}
    w=lambda d:(f.write(json.dumps(d)+"\n"),f.flush())
    while todo and time.time()-t0<TL:
        cur=[]
        for b in todo[-12:]:
            bx=b[:4]
            if 1-b[2]<=ledge(b[0],b[1])+1e-12:w({"edge":bx});continue
            if detneg(*bx):w({"neg":bx});continue
            if b[1]-b[0]<MX or b[3]-b[2]<MT:w({"fail":bx});continue
            cur.append(b)
        del todo[-12:]
        ax=[np.zeros(5) for _ in cur];pend=list(range(len(cur)));tried=[[] for _ in cur];Rp=[Rpoly(*b[:4],deg=3) for b in cur];best=[(9e9,None)]*len(cur)
        for rnd in range(len(OPT)+1):
            if not pend:break
            gr={}
            for i in pend:
                o=[q for q in [cur[i][4]]+OPT if q not in tried[i]];gr.setdefault(o[0],[]).append(i)
            for (k,ip),ids in gr.items():
                for i in ids:tried[i].append((k,ip))
                try:Q,QP,lam,gap=gen.buildB(ring,[cur[i][:4] for i in ids],k,pars[ip])
                except np.linalg.LinAlgError:continue
                g_=[a for a in range(len(ids)) if gap[a]>.3 and np.isfinite(Q[a]).all() and np.isfinite(QP[a]).all() and indefinite(Q[a])]
                for a in range(len(ids)):
                    if gap[a]<=.3:tried[ids[a]]+=[(k,0),(k,1)]
                if not g_:continue
                good,cnt,rec=Pack(ring,Q[g_],QP[g_],lam[g_],[Rp[ids[a]] for a in g_]).adapt(CAP)
                for a,g,c,r in zip(g_,good,cnt,rec):
                    i=ids[a]
                    if g:w({"box":cur[i][:4],"k":k,"p":ip,"items":int(c),"tree":enc(r)});tot+=c;pend.remove(i)
                    else:
                        ax[i]+=np.bincount(np.concatenate(r),minlength=5);d=len(r)
                        if len(r[-1])/2.**len(r)<best[i][0]:best[i]=(len(r[-1])/2.**len(r),(k,ip))
            fl=[i for i in pend if len(set(tried[i]))>=len(OPT)];pend=[i for i in pend if i not in fl]
            for i in fl:
                b=cur[i];a=ax[i];g=best[i][1] or b[4]
                sx=a[2]*1.1>=a[3] if a[2]+a[3]>0 else (b[1]-b[0])>=2*(b[3]-b[2])
                if sx:m=(b[0]+b[1])/2;todo+=[(b[0],m,b[2],b[3],g),(m,b[1],b[2],b[3],g)]
                else:m=(b[2]+b[3])/2;todo+=[(b[0],b[1],b[2],m,g),(b[0],b[1],m,b[3],g)]
    w({"end":int(tot),"left":[b[:4] for b in todo],"time":time.time()-t0})
