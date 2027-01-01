"""refine the stored bisection trees until every leaf passes with SMIN times the rounding allowance. usage: python3 -I code/refine.py PART PARTS OUT (from the work folder)"""
import sys,json,zlib,base64
import numpy as np
exec(compile(open('out/verify.py').read().split('if __name__==')[0],'v','exec'))
part,parts=int(sys.argv[1]),int(sys.argv[2]);C=json.load(open('out/certificate.json'));out={};todo=[(q,i) for q,r in enumerate(C['rings']) for i in range(len(r['boxes']))][part::parts];add=0
for q,i in todo:
    r=C['rings'][q];ring=make_ring(r);b=r['boxes'][i];bx=wide(b[:4]);Q,QP,lam,_=buildB(ring,[bx],b[4],C['pars'][b[5]]);pk=Pack(ring,Q,QP,lam,[Rpoly(*bx,deg=3)]);R=tree(r['trees'][i])
    n=ring.n;J_=np.arange(n);cen=np.zeros((n,4));wid=np.ones((n,4));old=np.ones(n,bool);pos=0;new=[];ch=False
    for dep in range(22):
        if not len(J_):break
        ax=np.full(len(J_),4);k=old.sum();ax[old]=R[pos:pos+k];pos+=k;I=np.where(ax==4)[0];wasleaf=old.copy()
        for a in range(0,len(I),96):
            s=I[a:a+96];ok,con,eR=pk.ev(np.zeros(len(s),int),J_[s],cen[s],wid[s]);con[:,2]+=1.5*eR;con[:,3]+=1.5*eR;ax[s]=np.where(ok,4,con.argmax(1))
        inner=np.zeros(len(J_),bool);inner[:]=old;inner[I]=False       # children of inner nodes of the old tree are old nodes
        add+=int((ax[I]<4).sum());ch|=bool((ax[I]<4).any());new.append(ax.astype(np.uint8));f=ax<4;J_,cen,wid,old,ax=J_[f],cen[f],wid[f],inner[f],ax[f];rr=np.arange(len(J_))
        wid[rr,ax]/=2;c1,c2=cen.copy(),cen.copy();c1[rr,ax]-=wid[rr,ax];c2[rr,ax]+=wid[rr,ax];J_=np.repeat(J_,2);old=np.repeat(old,2);cen=np.stack([c1,c2],1).reshape(-1,4);wid=np.repeat(wid,2,0)
    assert not len(J_) and pos==len(R),(q,i,len(J_))
    if ch:out['%d,%d'%(q,i)]=base64.b64encode(zlib.compress(np.concatenate(new).tobytes(),9)).decode()
json.dump(out,open(sys.argv[3],'w'));print('boxes',len(todo),'changed',len(out),'splits',add)
