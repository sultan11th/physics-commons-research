"""Symbolic derivation of the gradient and Hessian formulas of Phi used in verify.py. Prints the two functions grad_nd and hess_nd.
Each numerator is checked to have positive coefficients only, and Phi is checked against its divided difference form. Needs sympy."""
import sympy as sp,re
A,E,B,c=sp.symbols('A E B c',positive=True)
N=A**2*E**2*(A+E)+A*E*(A*A+A*E+E*E)*(B+c)+(A+E)*(A*A+E*E)*B*c
Q=(A+B)*(A+c)*(E+B)*(E+c);F=N/Q
# check F against divided differences
dd=A**4/((A-E)*(A+B)*(A+c))+E**4/((E-A)*(E+B)*(E+c));assert sp.simplify(F-dd)==0
v=[(A,1),(E,1),(B,-1),(c,-1)]
def code(p):
    s=str(sp.horner(p,wrt=[A,E,B,c]));s=re.sub(r'(\w)\*\*2',r'\1*\1',s);s=re.sub(r'(\w)\*\*3',r'\1*\1*\1',s);s=re.sub(r'(\w)\*\*4',r'\1*\1*\1*\1',s);assert '**' not in s and '-' not in s;return s
def emit(name,ds):
    print('def %s(A,E,B,c):\n    d=(A+B,A+c,B+E,E+c);o=[]'%name)
    for D in ds:
        n,de=sp.fraction(sp.factor(D));p=sp.Poly(sp.expand(n),A,E,B,c);assert min(p.coeffs())>0
        e=dict((str(a),b) for a,b in sp.factor_list(de)[1]);pw=[e.get(k,0) for k in('A + B','A + c','B + E','E + c')]
        assert sp.expand(de-(A+B)**pw[0]*(A+c)**pw[1]*(B+E)**pw[2]*(E+c)**pw[3])==0
        print('    o.append((%s,%s))'%(code(p.as_expr()),'*'.join('*'.join(['d[%d]'%k]*x) for k,x in enumerate(pw) if x)))
    print('    return o')
g=[sp.diff(F,a)*s for a,s in v]
emit('grad_nd',g)
emit('hess_nd',[sp.diff(g[i],v[j][0])*v[j][1] for i in range(4) for j in range(i,4)])
