import sys;sys.path.insert(0,sys.argv[1])
from edgeprove import *
def negdet(xl,xh,ll,lh):
    hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));P=params(var((xl+xh)/2,hw(xl,xh),0),var((ll+lh)/2,hw(ll,lh),1));return ((P['dA']*P['dB']).upper()<0)[...,0,0]
if __name__=="__main__":
    copy=int(sys.argv[2]);pa,pb,npp=float(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8]);out=sys.argv[3];lm=float(sys.argv[4]);X0=1/np.sqrt(3);xs=np.linspace(.32,X0+1e-15,14) if copy else np.linspace(X0-1e-15,.88,16);T0=time.time()
    xs=np.linspace(float(sys.argv[9]),float(sys.argv[10]),int(sys.argv[11])+1);l0=float(sys.argv[12]);ls=np.linspace(l0,lm,int(sys.argv[13])+1);c=np.array([[xs[i],xs[i+1],ls[j],ls[j+1]] for i in range(len(xs)-1) for j in range(len(ls)-1)]);neg=[];use=[]
    for lev in range(5):
        ng=negdet(*c.T);neg+=c[ng].tolist();c=c[~ng]
        if lev<2:           # refine only cells near the boundary: split all not negative cells that have a negative neighbour candidate
            pass
        break
    B=[]
    for a,b in zip(np.linspace(pa,pb,npp+1)[:-1],np.linspace(pa,pb,npp+1)[1:]):
        for q in c:B.append((*q,a,b))
    B=np.array(B);good=[];bad=[];nb=0;f=open(out,'w');f.write(json.dumps({"neg":neg})+"\n")
    while len(B):
        ys=np.array([Y0(v[4],abs((v[0]+v[1])/2-X0)<.06) for v in B]);y=ys[-1];ix=np.where(ys==y)[0][-64:];b=B[ix];B=np.delete(B,ix,0);nb+=len(b)
        ng=negdet(*b.T[:4]);
        if ng.any():neg+=b[ng,:4].tolist();f.write(json.dumps({"negb":b[ng].tolist()})+"\n");b=b[~ng]
        if not len(b):continue
        ok,i=prove(*b.T,y,NN(y),copy);f.write(json.dumps({"ok":b[ok].tolist(),"y":y})+"\n");good+=b[ok].tolist();r=b[~ok];new=[]
        for v in r:
            w=np.array([(v[1]-v[0])/.02,(v[3]-v[2])/.012,(v[5]-v[4])/.03]);k=int(w.argmax())
            if w.max()<.08:bad.append(v.tolist());f.write(json.dumps({"bad":v.tolist()})+"\n");continue
            m=(v[2*k]+v[2*k+1])/2;a,d=v.copy(),v.copy();a[2*k+1]=m;d[2*k]=m;new+=[a,d]
        if new:B=np.concatenate([B,np.array(new)])
        f.flush()
        if time.time()-T0>float(sys.argv[5]):break
    f.write(json.dumps({"end":nb,"good":len(good),"bad":len(bad),"left":len(B),"time":time.time()-T0})+"\n")
