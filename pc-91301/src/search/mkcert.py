import sys; sys.path.insert(0,sys.argv[1])
import json,pickle
from fractions import Fraction as Fr
from lib2 import SEL
c=json.load(open(sys.argv[1]+'/cert.json')); l=-5000
al=Fr(614244189,954408917); be=Fr(-69316,729113); a=Fr(-90340640,10583); b=Fr(70790720,31749)
A=dict(quadratic_form=[str(a-l*al),str(b-l*be),str(l)],terms=[[L,i,j,str(Fr(s0)+l*Fr(s1))] for L,i,j,s0,s1 in c['terms']])
D=pickle.load(open(sys.argv[1]+'/dualx.pkl','rb')); g,ua,ub=pickle.load(open(sys.argv[1]+'/mult.pkl','rb'))
B=dict(lambda_=[str(x) for x in D['lam']],blocks=[dict(J=k[0],sign=k[1],pairs=[list(p) for p in cv],V=[[[str(x) for x in e] for e in v] for v in D['V'][bi]],Z=[[p[1],p[2],str(x),str(y)] for p,x,y in D['Z'] if p[0]==bi]) for bi,(k,cv) in enumerate(zip(D['keys'],D['cov']))],terms=[[*t,str(x),str(y)] for t,x,y in zip(g,ua,ub)])
C=json.load(open(sys.argv[1]+'/allcert.json'))
json.dump(dict(cubics=[k for _,k in SEL],A=A,B=B,C=C),open(sys.argv[2],'w'),indent=0)
