"""Assembles certificate.json from runs/zy.json (Zhang-Yeung step) and the hand bounds of proof.md, section 3."""
import json, sys
zy=json.load(open(sys.argv[1]))
L=list("ABpstu"); P=list("oabcCqr"); E1=["o'","a'","b'","c'"]
sh={}; eq={}
def key(*s): return tuple(tuple(sorted(x)) for x in s)
def mi(a,b,c,k):
    a,b,c=[x.split() if isinstance(x,str) else list(x) for x in(a,b,c)]
    a=[x for x in a if x not in c]; b=[x for x in b if x not in c]
    if a and b: sh[key(a,b,c)]=sh.get(key(a,b,c),0)+k
def iso1(s,k):            # k*(h(primed)-h(original))
    s=s.split(); t=[x.replace("'","") for x in s]
    q=('iso1',)+key(s,t); eq[q]=eq.get(q,0)+k
def minus_ind1(a,b,k):    # -k*I(a;b|L), a in E1, b in P
    a=a.split(); b=b.split()
    q=('ind1',)+key(E1,P,L); eq[q]=eq.get(q,0)-k
    mi(a,[x for x in P if x not in b],b+L,k); mi([x for x in E1 if x not in a],P,a+L,k)
Ls=' '.join(L)
def low2(x,y,k):          # h(x' y) >= h(x)+h(yL)-h(L)
    mi(y,Ls,x,k); minus_ind1(x,y,k); iso1(x,k)
def fresh(x,S,k):         # h(x'|S) >= h(xL)-h(L), S subset of N
    S=S.split(); mi([x],L,S,k); minus_ind1(x,' '.join(v for v in S if v not in L),k)
    iso1(x+' '+Ls,k)
# lower bounds with their Zhang-Yeung coefficients
low2("c'","c",2); low2("o'","C",2); low2("a'","q",1)
mi("p","q r","a' b'",1); mi("b'","b'","a' p q r",1); fresh("a'","p q r",1); iso1("a' b'",1); iso1("a' b' p",-1)
mi("o' a'","o' a'","c c' C q",4); fresh("c'","c C q",4)
mi("o' b'","o' b'","c c' C r",1); fresh("c'","c C r",1)
def up(a,b,s,k):          # h(ab) <= h(as)+h(bs)-h(s), b primed
    mi(a,b,s,k); mi(s,s,a+' '+b,k); iso1(b+' '+s,-k)
up("c C","c' o'","s",3); up("c q","c' a'","t",3); up("C q","o' a'","A",3); up("c r","c' b'","u",1); up("C r","o' b'","B",1)
for k,a,b,c in zy['zy_shannon']: mi(a,b,c,int(k))
for v in zy['zy_equal']:
    q=(v[1]+'2',)+key(*v[2:]); eq[q]=eq.get(q,0)+int(v[0])
json.dump({'comment':'sum of shannon (coeff, A, B, C meaning I(A;B|C)) plus equalities equals RHS-LHS of the inequality',
 'shannon':[[k]+[list(x) for x in q] for q,k in sorted(sh.items()) if k],
 'equalities':[[k,q[0]]+[list(x) for x in q[1:]] for q,k in sorted(eq.items()) if k]},open(sys.argv[2],'w'),indent=0,ensure_ascii=True)
print(len(sh),len(eq))
