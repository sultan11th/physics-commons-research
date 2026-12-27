# usage: make_certificate.py n "3,3" X q N c outfile : records rational width and sign-change points for both blocks (search side only)
import sys, json, math, importlib.util, os
from fractions import Fraction as Fr
n=int(sys.argv[1]); head=[int(t) for t in sys.argv[2].split(",")]; X,q,N=map(int,sys.argv[3:6]); c=float(sys.argv[6])
sys.argv=[sys.argv[0],str(n),"","1"]+sys.argv[7:]
D=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location("family",os.path.join(D,"family.py")); F=importlib.util.module_from_spec(sp); sp.loader.exec_module(F); d=F.d
U=F.A2(head,X,q,N); a=Fr(math.floor(math.pi/(math.log(n)+c)*10**5),10**5); kap=math.pi/(2*float(a)); B=set(U)|{n-1-t for t in U}; pts=[]
import numpy as np
for S in (sorted(set(range(n))-B),sorted(B)):
    b=d.Block(S,n); ker=-kap*b.u-np.log1p(np.exp(-2*kap*b.u)); m=b.m; P=[S[0]]; assert b.val(S[0],ker)>0
    for k in range(1,m//2+1):
        g=S[k]-S[k-1]; ys=[(S[k-1]+S[k])/2,S[k]]+[S[k-1]+round(f*g/d.H)*d.H for f in (.65,.8,.9)]
        P.append(next(y for y in ys if (-1)**k*b.val(y,ker)>0))
    pts.append([int(16*y) for y in P])
json.dump({"n":n,"width":[a.numerator,a.denominator],"block2_upper_half_depths":U,"points_times_16":pts},open(sys.argv[4],"w"))
print("a=",a,"c=",math.pi/float(a)-math.log(n))
