# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91568. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:15:13 to 2026-12-31T09:46:44.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:15:13

[Instruction text removed. It starts the work on PC-91568 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:15:16

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-91568 | head -40; cat notes_plan.md | head -120

description:
List folder, public issues and show the plan
````

### TOOL CALL Bash  2026-12-31T09:15:17

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md

description:
Show the brief and prior-work notes
````

### TOOL RESULT  2026-12-31T09:15:17

````
Thu Dec 31 09:15:16 UTC 2026
.:
total 168
drwxrwxr-x    6 user user  4096 Dec 31 09:15 .
drwxrwxr-x 1790 user user 69632 Dec 31 09:14 ..
-rw-rw-r--    1 user user  6481 Dec 31 09:02 notes_statement.md
-rw-rw-r--    1 user user  2827 Dec 31 09:11 code_search.md
drwxrwxr-x    3 user user  4096 Dec 31 09:13 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:56 input
drwxrwxr-x    2 user user  4096 Dec 31 09:02 out
-rw-rw-r--    1 user user  5285 Dec 31 09:02 notes_plan.md
-rw-rw-r--    1 user user  6795 Dec 31 09:15 notes_literature.md
-rw-rw-r--    1 user user  3754 Dec 31 08:58 probe1.py
-rw-rw-r--    1 user user  1516 Dec 31 08:59 probe2.py
-rw-rw-r--    1 user user  2639 Dec 31 09:00 probe3.py
-rw-rw-r--    1 user user   883 Dec 31 09:01 probe4.py
drwxrwxr-x    3 user user  4096 Dec 31 09:12 runs

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 31 08:56 .
drwxrwxr-x 6 user user 4096 Dec 31 09:15 ..
-rw-rw-r-- 1 user user    2 Dec 31 08:56 accepted_results.json
-rw-rw-r-- 1 user user 3872 Dec 31 08:56 problem.json
-rw-rw-r-- 1 user user 1195 Dec 31 08:56 proposal_comments.md
-rw-rw-r-- 1 user user 5038 Dec 31 08:56 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 31 08:56 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 08:56 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 09:02 .
drwxrwxr-x 6 user user 4096 Dec 31 09:15 ..
-rw-rw-r-- 1 user user 1021 Dec 31 09:15 log.md
-rw-rw-r-- 1 user user 2021 Dec 31 09:15 sources.md
   63   864  5285 notes_plan.md
   71   918  6481 notes_statement.md
   58  1078  6795 notes_literature.md
  192  2860 18561 total
0 issue(s) name PC-91568
[setup line removed]

## Main target
Theorem (answer: Yes). Let h(z)=(z-p5)(z-p6), D(z)=prod_{i=1..4}(z-z_i), p_i=z_i for i<=4, C5=C6=+1. The map
    alpha_k = -beta * h(z_k)(1+C_k) / ((1-C_k) D'(z_k)),  k=1..4
turns every six-soliton metric of the class (C_k real, not +-1, sum alpha_k != 0) into a four-centre metric with k1=beta (W_infinity=1).
The coordinate change is tau4 = tau + s phi, phi4 = -phi, with the same (rho,z). The base factors agree with
    k2^2 beta^2 = k0 * 2^10 * prod_k(1-C_k)^2 * prod_{i<j<=4}(z_i-z_j)^2 * (p5-p6)^2.
Inverse: t_k = -beta h(z_k)/(alpha_k D'(z_k)), C_k=(1-t_k)/(1+t_k). The phantom positions p5,p6 are pure gauge (2 redundant parameters).
The same formula holds for n centres and 2n-2 solitons with n-2 positive phantoms (numerically for n=2..6), which is the ALF half of Chen's
general conjecture (5.224) for n>=2 (n=1 needs its own representative). Aim for the general n theorem, with n=4 as the stated question.

## What counts as settled
A proof that the map above covers both real families, with domains, redundancy, both G and f, and exceptional loci. No numerical step.

## Routes
A. Axis data (own proof, preferred).
 1. A G with det G=rho^2 that is regular at a rod interval is fixed near it by g=G_tt and the twist derivative on the rod. Routine
    (power series in rho^2), known in Lorentzian form (Hauser-Ernst). A short proof must be written.
 2. Four-centre data on the first rod: E+ = 1+2 beta/w (degree 1), E- = -1-2 beta S/(A^2+wS) (degree 3), S=sum alpha_i/(z_i-z), A=sum alpha_i.
    Routine. Used in the probe, the twist sign is to be written out.
 3. Soliton data on the first rod: E+-=P+-/Q+- with P+(p_k)/P-(p_k) = -t_k, Q+(p_k)/Q-(p_k)= t_k. A phantom C=+1 is t=0, a common factor of P+ and Q+,
    so E+ drops fr
[... 3460 more characters cut ...]
````

### TOOL RESULT  2026-12-31T09:15:17

````
# Brief for PC-91568 (answer expected: Yes, with an explicit map)

## Exact statement
Metric: dy^T G dy + f(drho^2+dz^2), y=(tau,phi), det G=rho^2, rho>0.
Four centres: z_i distinct real, alpha_i real nonzero, r_i=sqrt(rho^2+(z-z_i)^2), w=-beta-sum alpha_i r_i, B=2 beta z+sum alpha_i(z-z_i)r_i,
L=w_rho^2+w_z^2, beta!=0, sum alpha_i!=0, k1,k2 real nonzero, W=(w/k1)(1-w w_rho/(rho L)), a=(B+w^2 w_z/L)/k1.
Killing part W^{-1}(dtau+a dphi)^2+W rho^2 dphi^2, f=k2^2 W L.
Six solitons: p_i distinct real, mu_i=sqrt(rho^2+(z-p_i)^2)-(z-p_i), R_ij=rho^2+mu_i mu_j, P=prod mu_i, two C_i=+1, four free real C_i,
Gamma_ij=(rho^2+C_iC_j mu_i mu_j)/(mu_i mu_j R_ij), v_i=(C_i,rho^2/mu_i)^T,
G=-rho^{-6}P[diag(1,rho^2)-sum (Gamma^{-1})_ij v_i v_j^T/(mu_i mu_j)], f=k0 rho^{-18}P^{-3}det(Gamma)prod_{i<j}R_ij^2, k0 real nonzero.
Question: do the two constructions give the same real family up to coordinate changes and reparametrization? Nondegenerate ALF branch with four
genuine turning points, orientation of Chen's Table 1, regular positive-definite patches. Changes of Killing basis and induced changes of Weyl
coordinates are allowed. No lattice or conical condition. The ALE limit (5.4) is separate.
Success (proposal): transformations covering both families, real domains and redundant parameters given, both G and f verified with the Jacobian.
Full text: input/problem.json, field "statement". Local check: input/proposal_issue.md (reproduced by probe2.py).

## The map found (numerically confirmed, not yet proved)
Label genuine poles p_k=z_k (k=1..4), phantoms p5,p6. h(z)=(z-p5)(z-p6), D(z)=prod(z-z_i). beta/k1>0, normalised k1=beta.
 t_k=(1-C_k)/(1+C_k) = -beta h(z_k)/(alpha_k D'(z_k))
 alpha_k=-beta h(z_k)(1+C_k)/((1-C_k)D'(z_k))
 G_sol(tautau)=G_4c(tautau), tau4=tau+s phi, phi4=-phi, s constant (not yet in closed form, get it from the first-rod directions)
 k2^2 beta^2 = k0 2^10 prod(1-C_k)^2 prod_{i<j<=4}(z_i-z_j)^2 (p5-p6)^2   (fit at beta=1, the beta power comes from the scaling
 alpha,beta,k1 -> c times, k2 -> k2/c)
General k1: rescale tau -> c tau, phi -> phi/c (c>0), k1 -> k1/c^2, k2 -> k2/c. This needs beta/k1>0.
Domain: C_k real, C_k != +-1  <->  alpha_k finite and nonzero. sum alpha != 0 is an extra condition on the soliton side. beta != 0 is automatic.
Given (z,alpha,beta), any real distinct p5,p6 off the z_i work if no t_k=-1 (C_k infinite). So p5,p6 are redundant.
Globally positive range (Chen: beta>0, alpha_k>0, k1>0): h(z_k)D'(z_k)(1+C_k)/(1-C_k)<0 for all k.
Parameter count: 4 centres have 7 parameters with scale (Chen, 2n-1). Solitons have 6+4+1-1(translation)-1=9=7+2, consistent with 2 redundant ones.
General n: n centres, N=2n-2 solitons, n-2 phantoms, h=product over phantoms, prefactor of G is (i rho)^{-N}P instead of -rho^{-6}P,
f=k0 rho^{-N^2/2}P^{3-N}det(Gamma)prod R^2. Checked for n=2,3,4,5,6. The power of 2 and the products in the constant were fitted only for n=4.

## Proof idea A (axis data)
First rod is z<min z_i. There r_i=z_i-z, w=A z-beta-sum alpha_i z_i with A=sum alpha_i, S=sum alpha_i/(z_i-z), L=A^2, W=(w/k1)(1+wS/A^2).
With k1=beta: E+=1+2beta/w, E-=-1-2beta S/(A^2+wS), and (E+ + E-)/2=1/W. Both tend to 1 at infinity. The half difference is the twist potential.
E+ has degree 1. This is the reason for one-sided type D and for the two phantoms. E- has degree 3, since the leading terms of A^2+wS cancel.
Zeros of E+ + E- are exactly the turning points.
Soliton side: E+-=P+-/Q+- monic of degree 3, with P+(p_k)=-t_k P-(p_k) and Q+(p_k)=t_k Q-(p_k) for k=1..6. C=+1 gives t=0, so (z-p5)(z-p6)
divides P+ and Q+. Then E+=(z+u)/(z+v), and P-, Q- follow by Lagrange interpolation at z_1..z_4:
 Q-(z_k)=h(z_k)(z_k+v)/t_k, monic condition sum_k h(z_k)/(t_k D'(z_k)) (z_k+v)=1, and u-v=-2/sum_k h(z_k)/(t_k D'(z_k)).
 The residue of S then gives alpha_k as above, and u-v=2beta/A.
To do: (i) lemma that E+ and E- on a rod fix G nearby, (ii) derive the soliton data on the rod from the determinants, (iii) constant and s,
(iv) continuation
[... 9257 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:15:20

````
command:
cd /WORK; cat input/problem.json | head -c 4000; echo; cat input/proposal_issue.md | head -c 5100; cat input/proposal_comments.md; cat out/log.md out/sources.md; cat probe1.py probe2.py

description:
Show the problem statement and probe programs
````

### TOOL RESULT  2026-12-31T09:15:20

````
{
 "id": "PC-091568",
 "no": 91568,
 "title": "Do the four-centre Ricci-flat metrics coincide with the flat-seed six-soliton family with two positive phantom solitons?",
 "summary": "Compare two families of Riemannian four-metrics with two commuting Killing fields. Use Weyl coordinates $\\rho>0,z$ on the base and $y=(\\tau,\\phi)^{\\mathsf T}$ along the Killing fields. Write the metric as $dy^{\\mathsf",
 "statement": "Compare two families of Riemannian four-metrics with two commuting Killing fields. Use Weyl coordinates $\\rho>0,z$ on the base and $y=(\\tau,\\phi)^{\\mathsf T}$ along the Killing fields. Write the metric as $dy^{\\mathsf T}G\\,dy+f(d\\rho^2+dz^2)$ with $\\det G=\\rho^2$.\n\n**Four centres.** For four ordered distinct real $z_i$ and nonzero real charges $\\alpha_i$, set $r_i=\\sqrt{\\rho^2+(z-z_i)^2}$ and\n$$\nw=-\\beta-\\sum_i\\alpha_i r_i,\\quad B=2\\beta z+\\sum_i\\alpha_i(z-z_i)r_i,\\quad L=w_\\rho^2+w_z^2 .\n$$\nTake $\\beta\\ne0$, $\\sum_i\\alpha_i\\ne0$ and real nonzero $k_1,k_2$. Define\n$$\nW=\\frac{w}{k_1}\\left(1-\\frac{w w_\\rho}{\\rho L}\\right),\\qquad\na=\\frac{B+w^2 w_z/L}{k_1}.\n$$\nThe Killing part is $W^{-1}(d\\tau+a\\,d\\phi)^2+W\\rho^2d\\phi^2$ and $f=k_2^2WL$ [1].\n\n**Six solitons.** Take six distinct real positions $p_i$. With $\\mu_i=\\sqrt{\\rho^2+(z-p_i)^2}-(z-p_i)$, put $R_{ij}=\\rho^2+\\mu_i\\mu_j$ and $P=\\prod_i\\mu_i$. Fix two Belinski–Zakharov parameters $C_i$ to $+1$, making those poles positive phantom solitons. The other four are free real parameters. Use the even-soliton formula of [2] with\n$$\n\\Gamma_{ij}=\\frac{\\rho^2+C_i C_j\\mu_i\\mu_j}{\\mu_i\\mu_j R_{ij}},\\qquad\nv_i=(C_i,\\rho^2/\\mu_i)^{\\mathsf T}.\n$$\nIn this convention\n$$\nG=-\\rho^{-6}P\\left[\\operatorname{diag}(1,\\rho^2)-\n\\sum_{i,j}\\frac{(\\Gamma^{-1})_{ij}}{\\mu_i\\mu_j}v_i v_j^{\\mathsf T}\\right],\n\\quad f=k_0\\rho^{-18}P^{-3}\\det(\\Gamma)\\prod_{i<j}R_{ij}^2\n$$\nwith a real normalization $k_0\\ne0$.\n\n**Do the two constructions give the same real family of metrics up to coordinate changes and reparametrization?** This is the identification in [1, Eq. (5.3)]. On both sides use the nondegenerate asymptotically locally flat branch with four genuine axis turning points and the orientation convention of [1, Table 1]. Work on regular positive-definite patches of this branch. Allow changes of Killing basis and the induced changes of Weyl coordinates. No lattice of periods or global removal of conical singularities is prescribed. The asymptotically locally Euclidean limit in Eq. (5.4) is separate.",
 "best_known": "Chen [1, 2026, §§5–6] identifies the lower-centre cases through three centres. For four centres he reports matching the ordered axis data (which Killing direction degenerates on each axis segment) under parameter changes. The full metric identification and the correspondence of the real parameter ranges are left open. His Eq. (6.3) gives the six-soliton representative of the proposed class.",
 "field": "gravitation",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "E3",
 "checked": "2026-12-31",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2608.14410",
   "title": "One-sided type-D Ricci-flat multi-centre metrics",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1512.00032",
   "title": "Gravitational multi-soliton solutions on flat space",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2107.02540",
   "title": "Existence and uniqueness of asymptotically flat toric gravitational instantons",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xiaotian Li",
   "affiliation": "Peking University"
  }
 ],
 "community_issue": 15714,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/15714"
}
# [New problem] Do the four-centre Ricci-flat metrics coincide with the flat-seed six-soliton family with two positive phantom solito
[... 14398 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:15:21

````
command:
cd /WORK; cat probe3.py probe4.py code_search.md | head -120; P="python3 -I /TOOLS/read_paper.py"; $P 2608.14410 --lines 1670-1725; python3 -V; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"

description:
Show remaining probes and the source conjecture text
````

### TOOL RESULT  2026-12-31T09:15:22

````
# fit constant f_sol(k0=1)/f_4c(k2=1) and b-shift; n=4; also definiteness scan for beta/k1<0 and positive range
import mpmath as mp, random
exec(open('probe1.py').read().split('random.seed')[0]); mp.mp.dps=40
random.seed(11); rows=[];rhs=[]
def mapal(zi,ph,C,be):
    n=len(zi);al=[]
    for k in range(n):
        h=mp.fprod(zi[k]-q for q in ph); D=mp.fprod(zi[k]-zi[j] for j in range(n) if j!=k)
        al.append(-be*h*(1+C[k])/((1-C[k])*D))
    return al
for t in range(12):
    pos=[mp.mpf(x)/100 for x in random.sample(range(-900,900),6)]; zi=sorted(pos[:4]); ph=pos[4:]
    C=[mp.mpf(random.randint(-500,500))/97 for _ in range(4)]; al=mapal(zi,ph,C,mp.mpf(1))
    G4,f4=four(mp.mpf(3),mp.mpf('0.7'),zi,al,1,1,1); Gs,fs=sol(mp.mpf(3),mp.mpf('0.7'),zi+ph,C+[1,1])
    rows.append([mp.mpf(1),sum(mp.log(abs(1-c)) for c in C),sum(mp.log(abs(zi[i]-zi[j])) for i in range(4) for j in range(i)),
      sum(mp.log(abs(a-b)) for a in zi for b in ph),mp.log(abs(ph[0]-ph[1])),mp.log(abs(sum(al)))])
    rhs.append(mp.log(abs(fs/f4))); print('sign',int(mp.sign(fs/f4)),end=' ')
x=mp.lu_solve(mp.matrix(rows),mp.matrix(rhs)); res=mp.matrix(rows)*x-mp.matrix(rhs)
print('\nexps [ln c,(1-C),zz,zp,pp,sumal]',[mp.nstr(v,12) for v in x],'c/ln2',mp.nstr(x[0]/mp.log(2),12),'res',mp.nstr(mp.norm(res),3))
# shift tau4 = tau + s*phi (phi4=eps*phi): candidates vs al
for t in range(3):
    pos=[mp.mpf(q)/100 for q in random.sample(range(-900,900),6)]; zi=sorted(pos[:4]); ph=pos[4:]
    C=[mp.mpf(random.randint(-500,500))/97 for _ in range(4)]; al=mapal(zi,ph,C,mp.mpf(1)); v=[]
    for (r,z) in ((mp.mpf(3),mp.mpf('0.7')),(mp.mpf(2),mp.mpf('-1.3'))):
        G4,_=four(r,z,zi,al,1,1,1); Gs,_=sol(r,z,zi+ph,C+[1,1]); v.append((Gs[0,1]/Gs[0,0],G4[0,1]/G4[0,0]))
    eps=mp.sign((v[0][0]-v[1][0])/(v[0][1]-v[1][1])); s=v[0][0]-eps*v[0][1]
    print('eps',int(eps),'shift',mp.nstr(s,12),'2*sum p5+p6',mp.nstr(2*(ph[0]+ph[1]),12),'2 sum z',mp.nstr(2*sum(zi),12),'2*sum all',mp.nstr(2*sum(pos),12))
# positive range: alpha>0, beta>0 => C from inverse map, soliton positive definite?
bad=0;tot=0
for t in range(20):
    pos=[mp.mpf(q)/100 for q in random.sample(range(-900,900),6)]; zi=sorted(pos[:4]); ph=pos[4:]; al=[mp.mpf(random.randint(5,400))/100 for _ in range(4)]
    C=[]
    for k in range(4):
        h=(zi[k]-ph[0])*(zi[k]-ph[1]); D=mp.fprod(zi[k]-zi[j] for j in range(4) if j!=k); T=-h/(al[k]*D); C.append((1-T)/(1+T))
    for _ in range(5):
        Gs,_f=sol(mp.mpf(random.randint(5,900))/100,mp.mpf(random.randint(-900,900))/100,zi+ph,C+[1,1]); tot+=1; bad+=int(Gs[0,0]<=0)
print('positive-range soliton patches nonpositive:',bad,'of',tot)
# does (10.1) of 2610.41875 at r=1 equal the n-centre metric with omega=alpha, gamma=beta?  G_tt of n-centre =1/W; F1=beta+sum a r, F2=H2(a/r)+beta*H1(a/r)
import mpmath as mp, random
exec(open('probe1.py').read().split('random.seed')[0]); random.seed(5)
for t in range(4):
    zi=sorted(mp.mpf(random.randint(-900,900))/100 for _ in range(4)); al=[mp.mpf(random.choice([-1,1])*random.randint(5,400))/100 for _ in zi]; be=mp.mpf(random.randint(-300,300))/100
    rh=mp.mpf(random.randint(5,900))/100; z=mp.mpf(random.randint(-900,900))/100
    r=[mp.sqrt(rh**2+(z-q)**2) for q in zi]; m=lambda s:sum(a*q**s/x for a,q,x in zip(al,zi,r))
    F1=be+sum(a*x for a,x in zip(al,r)); F2=m(0)*m(2)-m(1)**2+be*m(0)
    G4,f4=four(rh,z,zi,al,be,1,1); vp=sum(a*(q-z-1j*rh)/x for a,q,x in zip(al,zi,r)) # X=H1(varpi*omega)
    print(mp.nstr(f4/(F1*F2),15), mp.nstr(G4[0,0]*F1*F2/abs(vp)**2,15))
# Files in public GitHub repositories that match PC-91568 (2026-12-31 09:05 UTC)

- `"2608.14410" extension:md`: 3 matches, 0 after removing paper lists
- `"1512.00032" extension:md`: no answer from GitHub
- `"2107.02540" extension:md`: 0 matches, 0 after removing paper lists
- `four-centre six-soliton Ricci-flat extension:md`: 0 matches, 0 after removing paper lists
- `four-centre six-soliton extension:md`: 0 matches, 0 after removing paper lists
- `six-soliton Ricci-flat 
[... 13101 more characters cut ...]
````

## ASSISTANT  2026-12-31T09:18:21

The plan's route B looks like it closes algebraically for every n, so I'm checking how the sources define the ALE and odd-soliton cases before I write anything.

### TOOL CALL Bash  2026-12-31T09:18:26

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (working memory)
Route B' (interpolation proof, all n>=2, all real signs), derived by hand 09:3x UTC:
K=(1+CC'yy')/(1+yy'), y=mu/rho. x=K^{-1}C <-> polys U (deg<=N-1), V (deg<=N), U=CV at y_k, V=CU at -1/y_k, V(0)=1.
X=V-U, Y=V+U: X=tY at y_k, X=-tY at -1/y_k. Phantom t=0: X=H*(a+b l+c l^2). Divided differences at 2n nodes give sums S_j -> w_rho,w_z,R.
Result: G11=beta/(k1 W), G12/G11=-(k1 a/beta+sum p_ph-sum z_k), det G=rho^2, k2^2 beta^2=k0 2^(2(n^2-3n+1)) prod(1-C)^2 V(z)^2 V(ph)^2 (k1=beta).
n=1: phantom C=-1 at q, alpha=-beta(1+C)/((1-C)(z1-q)), k2^2 beta^2=k0(1-C)^2(z1-q)^2, s0=-(z1+q).
Global positivity iff all alpha_k/beta>0 (near centre sign W = sign alpha_k/k1, infinity W->beta/k1).
E
P="python3 -I /TOOLS/read_paper.py"; $P 2608.14410 | cut -c1-160 | tail -60; $P 2608.14410 --grep "D-to-D" | cut -c1-500 | head -30

description:
Save notes and look up the ALE limit in Chen's paper
````

### TOOL RESULT  2026-12-31T09:18:26

````
cache file: /PAPERS/2608.14410.txt (2089 lines)
# One-sided type-D Ricci-flat multi-centre metrics

arXiv:2608.14410 (fetched 2026-12-27)

## Abstract

We employ a simplified form of Tod's ansatz---which is built on the LeBrun--Tod ansatz---to construct one-sided type-D Ricci-flat multi-centre metrics. These me

Full text source: arxiv html

section headings:
   23: ## 1 Introduction
   48: ## 2 Toric one-sided type-D Ricci-flat metrics
   52: ### 2.1 The LeBrun–Tod ansatz
  403: ### 2.2 An additional symmetry
  543: ### 2.3 Toric one-sided type-D Ricci-flat metrics
  589: ## 3 Multi-centre solutions
  593: ### 3.1 Harmonic potentials and gravitational solitons
  656: ### 3.2 Multi-centre solutions
  789: ### 3.3 Rod structure
  981: ### 3.4 Asymptotic structure
 1071: ### 3.5 Two ALE limits
 1087: #### 3.5.1 D-to-D ALE limit
 1138: #### 3.5.2 D-to-O ALE limit
 1210: ### 3.6 Further regularity considerations
 1214: ## 4 Examples
 1218: ### 4.1 The 1-centre solution
 1220: #### 4.1.1 1-centre Taub–NUT
 1272: ### 4.2 The 2-centre solution
 1282: #### 4.2.1 Kerr–NUT
 1361: #### 4.2.2 2-centre Gibbons–Hawking
 1417: #### 4.2.3 Eguchi–Hanson
 1457: ### 4.3 The 3-centre solution
 1467: #### 4.3.1 Chen–Teo
 1592: #### 4.3.2 Plebański–Demiański
 1660: ## 5 Solitonic classification of the multi-centre solutions
 1664: ### 5.1 Multi-soliton solutions on flat space
 1679: ### 5.2 Solitonic classification of the multi-centre solutions
 1719: ## 6 Discussion
 1768: ## Acknowledgements
 1772: ## Appendix A Proof of $n\leq 3$ for gravitational instantons
 1845: ## References
 1073: The $n$-centre solution is ALF, with a compact dimension at infinity whose size is determined by the NUT charge ( 3.146 ). In the limit when the NUT charge becomes infinity, the compact dimension opens up, resulting in an ALE space. For the $n$-centre solution, if we insist to keep the positions $z_
 1075: D-to-D ALE limit:
 1085: for reasons that will be explained below. The $n$-centre solution thus interpolates between its D-to-D and D-to-O ALE limits, with $\beta$ as the controlling parameter.
 1087: #### 3.5.1 D-to-D ALE limit
 1089: The D-to-D ALE limit of the $n$-centre solution is obtained by directly setting
 1095: in Eqs. ( 3.90 )–( 3.91 ). In view of ( 2.76 ), the self-dual Weyl tensor has a well-defined non-zero value in this limit, so the resulting solution is still type D on the self-dual side. Recall that the $n$-centre solution has Petrov type D + X - for some $X\in\{\text{I, D, O}\}$. Its D-to-D ALE li
 1097: Here, we confirm the asymptotic structure of the $n$-centre solution in the D-to-D ALE limit. We first define coordinates $(r,\theta)$ by the equations
 1136: Higher-order fall-off behaviour of the metric-tensor components near infinity can be determined, but we will not pursue here. The D-to-D ALE limit of the $n$-centre solution is seen to be ALE.
 1208: We remark that the 1-centre solution has a D-to-O ALE limit with $n_{\text{nut}}\rightarrow-\infty$, but it does not have a D-to-D ALE limit with $n_{\text{nut}}\rightarrow+\infty$. The 2-centre solution has both D-to-D and D-to-O ALE limits, and they result in the same Riemannian space but with dif
 1270: The 1-centre solution, which has been shown to be the 1-centre Taub–NUT solution, has Petrov type D + O - . It does not admit a D-to-D ALE limit: taking the limit $\beta=0$ results in flat space metric, which is no longer of Petrov type D on the self-dual side. On the other hand, the D-to-O ALE limi
 1363: The D-to-D ALE limit of the 2-centre solution is obtained by setting $\beta=0$ in the generating potential $w$ given in Eq. ( 4.175 ). We show that it results in the 2-centre Gibbons–Hawking solution [ 6 ] .
 1415: which can be verified directly to be non-closed. The 2-centre Gibbons–Hawking solution, with the fundamental two-form given by ( 4.194 ), has Petrov type D + O - . So, in the current case for the 2-centre solution, the D-to-D ALE limit described above converts
[... 2052 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:18:27

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1512.00032 | cut -c1-140 | tail -45; $P 1512.00032 --grep "odd" | cut -c1-600 | head -24

description:
Look up the odd-soliton formula in Chen 2016
````

### TOOL RESULT  2026-12-31T09:18:27

````
Full text source: arxiv html

section headings:
   22: ## 1 Introduction
   95: ## 2 Inverse-scattering method
   99: ### 2.1 Integration scheme of the inverse-scattering method
  267: ### 2.2 Generalised seeds
  292: ## 3 The $n$-soliton solution on flat space
  296: ### 3.1 Even-soliton solutions on flat space
  342: ### 3.2 Odd-soliton solutions on flat space
  382: ### 3.3 The $n$-soliton solution on flat space and transition limit
  486: ### 3.4 Lorentzian section of the $n$-soliton solution on flat space
  500: ### 3.5 Static limit and asymptotic structure of the $n$-soliton solution
  590: ## 4 $[n-m]$-soliton solutions on flat space
  594: ### 4.1 The rod-structure formalism
  710: ### 4.2 The rod structure of the $n$-soliton solution
  825: ### 4.3 The rod structure of the Lorentzian section of the $n$-soliton solution
  863: ### 4.4 $[n-m]$-soliton solutions on flat space
  926: ## 5 Examples
  930: ### 5.1 The $1$-soliton solution
 1021: ### 5.2 The $2$-soliton solution
 1098: #### 5.2.1 The $[2-1]$-soliton solution
 1170: ### 5.3 The $3$-soliton solution
 1324: #### 5.3.1 The $[3-1]$-soliton solution
 1394: ### 5.4 The $4$-soliton solution
 1411: #### 5.4.1 The $[4-1]$-soliton solution
 1581: #### 5.4.2 The $[4-2-0]$-soliton solution
 1623: #### 5.4.3 The $[4-1-1]$-soliton solution
 1655: ### 5.5 The $5$-soliton solution
 1678: #### 5.5.1 The $[5-2-0]$-soliton solution
 1718: #### 5.5.2 The $[5-1-1]$-soliton solution
 1751: ### 5.6 The $6$-soliton solution
 1774: #### 5.6.1 The $[6-3-0]$-soliton solution
 1814: #### 5.6.2 The $[6-2-1]$-soliton solution
 1857: ## 6 Classification of multi-soliton solutions on flat space
 1859: ### 6.1 Classification of multi-soliton solutions on flat space
 2104: ### 6.2 Solitonic calculus on flat space
 2207: ### 6.3 Even-soliton solutions on Gibbons–Hawking and Taub-NUT
 2261: ## 7 Discussion
 2300: ## Acknowledgements
 2304: ## Appendix A Prolate spheroidal coordinates and C-metric-like coordinates
 2308: ### A.1 Prolate spheroidal coordinates
 2360: ### A.2 C-metric-like coordinates
 2422: ## References
    7: It is well known that, for even n, the n-soliton solution on the Minkowski seed, constructed using the inverse-scattering method (ISM) of Belinski and Zakharov (BZ), is the multi-Kerr-NUT solution. We show that, for odd n, the natural seed to use is the Euclidean space with two manifest translationa
   20: It is well known that, for even $n$, the $n$-soliton solution on the Minkowski seed, constructed using the inverse-scattering method (ISM) of Belinski and Zakharov (BZ), is the multi-Kerr-NUT solution. We show that, for odd $n$, the natural seed to use is the Euclidean space with two manifest transl
   34: When $n$ is odd, the solution of $n$ solitons placed on the above seed has the Euclidean signature and contains a curvature singularity at $\rho\rightarrow 0$, and no known physical relevance has been known about it. In fact, an odd-soliton solution is known to be a finite perturbation on its seed: 
   38: One major purpose of this paper is to demonstrate that for odd $n$, a more natural flat-space seed is the following metric of the Euclidean space:
   40: $\displaystyle\mathrm{d}{s}_{0}^{2}{}^{\text{(odd)}}=\mathrm{d}t^{2}+\mathrm{d}\phi^{2}+\left(\mathrm{d}\rho^{2}+\mathrm{d}z^{2}\right).$
   44: Three unusual properties of the seed ( 1.2 ) are observed: Firstly, it is Euclidean; secondly, it looks too trivial; thirdly, its $g$-matrix, defined as the $2\times 2$ matrix $g_{ab}$ for $a,b=t,\phi$, does not obey the condition ( 2.7 ). We will show that these properties are not obstacles to appl
   56: In this paper, we are interested in stationary and axisymmetric solutions that are locally regular in the following sense. We demand that the axes or Killing horizons of these solutions possess no curvature singularities. These axes or Killing horizons can be made regular at least locally. So the po
   61: We want to point out that, in the seed ( 1.2 ), or ( 1.3 ) with $d
[... 2915 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:18:32

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1512.00032 --lines 296-384 | cut -c1-900; $P 2608.14410 --lines 1073-1095 | cut -c1-900;  $P 1512.00032 --lines 864-900 | cut -c1-900

description:
Read the even and odd soliton formulas
````

### TOOL RESULT  2026-12-31T09:18:32

````
296: ### 3.1 Even-soliton solutions on flat space
  297: 
  298: The construction of even-soliton solutions on the seed ( 1.1 ) was first carried out in [ 2 ] . Here we use the seed ( 1.4 ). Its $g$-matrix and generating matrix are trivial to write down
  299: 
  300: $\displaystyle{g}_{0}^{\text{(even)}}=\left[\begin{array}[]{cc}1&0\\
  301: 0&\rho^{2}\end{array}\right],\qquad{\psi}_{0}^{\text{(even)}}=\left[\begin{array}[]{cc}1&0\\
  302: 0&\rho^{2}-2\lambda z-\lambda^{2}\end{array}\right].$
  303: 
  304: Choose the BZ vectors $m_{0}^{(k)}$ as follows:
  305: 
  306: $\displaystyle m_{0}^{(k)\text{(even)}}=\left(-\frac{C_{k}}{2z_{k}},1\right),$
  307: 
  308: (3.36)
  309: 
  310: where $z_{k}$ is the location of the soliton $\mu_{k}$, and $C_{k}$ is its BZ parameter by slight abuse of notation. Using the identity $\rho^{2}-2z\mu_{k}-\mu_{k}^{2}=-2z_{k}\mu_{k}$, the $m$-vectors $m^{(k)}$ are calculated to be
  311: 
  312: $\displaystyle m^{(k)\text{(even)}}=\left(C_{k},\mu_{k}^{-1}\right),$
  313: 
  314: (3.37)
  315: 
  316: up to irrelevant constant factors. The $L$-vectors $L^{(k)}$ are then
  317: 
  318: $\displaystyle L^{(k)\text{(even)}}=\left(C_{k},\rho^{2}\mu_{k}^{-1}\right),$
  319: 
  320: (3.38)
  321: 
  322: and the components of the $\Gamma$-matrix are given by
  323: 
  324: $\displaystyle\Gamma_{kl}^{\text{(even)}}=\frac{\rho^{2}+C_{k}C_{l}\mu_{k}\mu_{l}}{\mu_{k}\mu_{l}R_{kl}}\,,\quad R_{kl}\equiv\rho^{2}+\mu_{k}\mu_{l}\,.$
  325: 
  326: (3.39)
  327: 
  328: The unphysical $g$-matrix ( 2.25 ) is then determined unambiguously by the above specifications ( 3.38 ) and ( 3.39 ).
  329: 
  330: The physical value of the $g$-matrix is given by ( 2.28 ), and the corresponding function $f^{\text{(ph)}}$ can be found after some algebra; they can be written as follows:
  331: 
  332: $\displaystyle g^{\text{(ph)}}$
  333: $\displaystyle=h_{1}^{\text{(even)}}g\,,\quad h_{1}^{\text{(even)}}\equiv(i\rho)^{-n}\prod_{k=1}^{n}\mu_{k}\,,$
  334: 
  335: $\displaystyle f^{\text{(ph)}}$
  336: $\displaystyle=h_{2}^{\text{(even)}}\det\Gamma^{\text{(even)}}\,,\quad h_{2}^{\text{(even)}}\equiv k_{0}\rho^{-n^{2}/2}\left(\prod_{k=1}^{n}\mu_{k}\right)^{3-n}\left[\prod_{n\geq k>l\geq 1}R_{kl}^{2}\right],$
  337: 
  338: (3.40)
  339: 
  340: where $k_{0}$ is an arbitrary integration constant. One can check that the metric now satisfies $\det g^{\text{(ph)}}=\rho^{2}$, as required by a physical solution. This completes the construction of even-soliton solutions on flat space. We define the 0-soliton solution on flat space to be the seed ( 1.4 ) itself.
  341: 
  342: ### 3.2 Odd-soliton solutions on flat space
  343: 
  344: The seed ( 1.5 ) is used for odd-soliton solutions. Its $g$-matrix and generating matrix are also trivial to write down
  345: 
  346: $\displaystyle{g}_{0}^{\text{(odd)}}=\left[\begin{array}[]{cc}-1&0\\
  347: 0&1\end{array}\right],\qquad{\psi}_{0}^{\text{(odd)}}=\left[\begin{array}[]{cc}-1&0\\
  348: 0&{1}\end{array}\right].$
  349: 
  350: The BZ vectors $m_{0}^{(k)}$ and the $m$-vectors $m^{(k)}$ are given as follows:
  351: 
  352: $\displaystyle m_{0}^{(k)\text{(odd)}}=\left(C_{k},1\right),\quad m^{(k)\text{(odd)}}=\left(-C_{k},1\right),$
  353: 
  354: (3.45)
  355: 
  356: where the $C_{k}$’s are the BZ parameters. The $L$-vectors $L^{(k)}$ are then
  357: 
  358: $\displaystyle L^{(k)\text{(odd)}}=\left(C_{k},1\right),$
  359: 
  360: (3.46)
  361: 
  362: and the components of the $\Gamma$-matrix are given by
  363: 
  364: $\displaystyle\Gamma_{kl}^{\text{(odd)}}=\frac{1-C_{k}C_{l}}{R_{kl}}\,.$
  365: 
  366: (3.47)
  367: 
  368: The unphysical $g$-matrix is then given by ( 2.25 ) unambiguously. The physical value of the $g$-matrix and its corresponding function $f^{\text{(ph)}}$ are found to be
  369: 
  370: $\displaystyle g^{\text{(ph)}}$
  371: $\displaystyle=h_{1}^{\text{(odd)}}g\,,\quad h_{1}^{\text{(odd)}}\equiv-(i\rho)^{1-n}\left(\prod_{k=1}^{n}\mu_{k}\right),$
  372: 
  373: $\displaystyl
[... 7820 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:18:33

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2608.14410 --lines 656-1000 | grep -v '^[0-9 ]*: *$' | cut -c1-520 | head -190

description:
Read Chen's multi-centre section for ranges, rods and ALF end
````

### TOOL RESULT  2026-12-31T09:18:33

````
656: ### 3.2 Multi-centre solutions
  658: The generating potential $x$
  660: To generate the multi-centre solutions, we propose the following form of the generating potential $x$:
  662: $x=\alpha_{0}\ln\rho+\sum_{i=1}^{n}\alpha_{i}\ln\mu_{i},$
  664: (3.85)
  666: where all $\alpha$’s are constants. We observe that for the Kerr–NUT solution, the generating potential $x$ indeed has this form with $n=2$, 5 5
  667: 5
  669: The generating potential $x$ for the Kerr–NUT solution can be found by identifying $L=\rho^{2}(x_{\rho}^{2}+x_{z}^{2})$ in ( 2.73 ) with $\frac{F}{R_{11}R_{22}}$ in (5.13) in [ 27 ] and solving for $x$. and moreover, it satisfies $\alpha_{0}=-(\alpha_{1}+\alpha_{2})$. We thus further propose that
  671: $\alpha_{0}=-\sum_{i=1}^{n}\alpha_{i}.$
  673: (3.86)
  675: This choice of $\alpha_{0}$ is also necessary to ensure that the second factor of $W$ in ( 2.73 ) does not have zeros on and away from the $z$-axis (for $\rho\geq 0$), failure of which will result in curvature singularities at the zeros. So our choice of the generating potential $x$ for the multi-centre solutions is
  677: $x=\sum_{i=1}^{n}\alpha_{i}\ln\displaystyle{\frac{\mu_{i}}{\rho}}.$
  679: (3.87)
  681: We remark that the same choice of $\alpha_{0}$ was made in earlier works in [ 12 , 24 ] , to ensure that the resulting solutions have either ALF or ALE asymptotic structure.
  683: The generating potential $w$
  685: With the generating potential $x$ given by ( 3.87 ), we calculate $w_{\rho}$ and $w_{z}$ using ( 2.63 ) to get
  687: $\displaystyle w_{\rho}$
  688: $\displaystyle=\rho x_{z}=-\sum_{i=1}^{n}\frac{\alpha_{i}\rho}{\sqrt{\rho^{2}+(z-z_{i})^{2}}}=-\sum_{i=1}^{n}\frac{2\alpha_{i}\rho\mu_{i}}{\rho^{2}+\mu_{i}^{2}},$
  690: (3.88)
  692: $\displaystyle w_{z}$
  693: $\displaystyle=-\rho x_{\rho}=-\sum_{i=1}^{n}\displaystyle{\frac{\alpha_{i}(z-z_{i})}{\sqrt{\rho^{2}+(z-z_{i})^{2}}}}=-\sum_{i=1}^{n}\frac{\alpha_{i}(\rho^{2}-\mu_{i}^{2})}{\rho^{2}+\mu_{i}^{2}}.$
  695: (3.89)
  697: The generating potential $w$ can be integrated as
  699: $w=-\left[\beta+\sum_{i=1}^{n}\alpha_{i}\sqrt{\rho^{2}+(z-z_{i})^{2}}\right]=-\left[\beta+\sum_{i=1}^{n}\frac{\alpha_{i}(\rho^{2}+\mu_{i}^{2})}{2\mu_{i}}\right],$
  701: (3.90)
  703: where $\beta$ is an integration constant, which turns out to be important to determine the asymptotic structure of the solution. The function $B$ in ( 2.74 ) can be integrated as
  705: $B=2\beta z+\sum_{i=1}^{n}\alpha_{i}(z-z_{i})\sqrt{\rho^{2}+(z-z_{i})^{2}}=2\beta z+\sum_{i=1}^{n}\frac{\alpha_{i}}{4}\left(\frac{\rho^{4}}{\mu_{i}^{2}}-\mu_{i}^{2}\right),$
  707: (3.91)
  709: where an integration constant has been omitted. In ( 3.91 ), the function $z$ following the second equal sign can be replaced by the expression $\frac{\rho^{2}-\mu^{2}}{2\mu}$ for a soliton $\mu$ with an arbitrary position.
  711: Multi-centre solutions
  713: It will be shown in Sec. 3.3 that, with the generating potentials $(w,x)$ given by ( 3.90 ) and ( 3.87 ), the function $W$ in the metric ( 2.72 ) has a pole at each $z=z_{i}$, the position of the soliton $\mu_{i}$, along the $z$-axis. So $z=z_{i}$ represents a centre of the solution. Since there are $n$ solitons present in the harmonic potentials ( 3.90 ) and ( 3.87 ), there are $n$ centres in the solution. One-sided type-D Ricci-flat multi-centre solutions are then given by Eqs. ( 2.72 )–( 2.74 ), with va
  715: When $n=1$, we have the 1-centre solution; when $n=2$, we have the 2-centre solution, etc.. The parameter $z_{i}$ is the position of the $i$-th centre, and $\alpha_{i}$ will be called the charge carried by the $i$-th centre. When the charge $\alpha_{i}=0$, the centre $z=z_{i}$ disappears from the solution: $z=z_{i}$ is not a pole of $W$ anymore, and the corresponding soliton $\mu_{i}$ drops out from the solution—we have one centre less. The fundamental two-form ( 2.75 ) specifies the orientation of the $n$
  717: We remark that the multi-centre solutions described above appeared in eq
[... 20627 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:21:22

````
command:
cd /WORK; cat >> notes.md <<'E'
UNIFIED (09:50): sigma_k=(1+C_k)/(1-C_k). C_k=-1 <-> alpha_k=0 allowed, so negative phantoms are just centres of charge 0 (n=1 ALF from n'=2, n=2 ALE from n'=3).
S_j=sum alpha_k eps nu^j/(1+nu^2), nu=y (eps=+), -1/y (eps=-): S0=Z=-w_z, S1=T=-w_rho, S2=-Z, S3=S-1=2R/rho-T, S4=-S-2=Z-4Q/rho^2, Q=sum alpha(z-z_k)r_k.
General k1, kappa=beta/k1>0: tau4=sqrt(kappa)(tau-s0 phi), phi4=-phi/sqrt(kappa), s0=sum ph - sum z_k, k2^2=k0 k1 Cst/beta^3, Cst=2^(2(n^2-3n+1))prod(1-C)^2 V(z)^2V(ph)^2.
detA lemma: 2N x 2N interpolation determinant -> 2x2 (ALF, det=-L) or 3x3 (ALE, (4/rho)*Omega) det of S's. Constant from one monomial (sigma_1^2, resp sigma_1^2 sigma_2) via Cauchy.
k1WL=(beta+R)(beta sum alpha/r + sum_{i<j} alpha_i alpha_j (z_i-z_j)^2/(r_i r_j)).
ALE (beta=0): N=2n-3, m=n-3 phantoms +1, odd formula of 1512.00032 (3.47)-(3.48), alpha_k=sigma_k h_k/D'_k, k1=1:
 G11=((1-a)^2/W+rho^2 W)/2, G12=(rho^2 W-(1-a^2)/W)/2, i.e. d_tau_s=(e1-e2)/sqrt2, d_phi_s=-(e1+e2)/sqrt2. k2^2=k0 2^(2(n-2)^2-3) prod(1-C)^2 V(z)^2V(ph)^2.
E
mkdir -p out/src out/runs; cat > t1.py <<'E'
from fractions import Fraction as F
import random
def inv_det(M):
    n=len(M); A=[list(r)+[F(int(i==j)) for j in range(n)] for i,r in enumerate(M)]; d=F(1)
    for c in range(n):
        p=next((r for r in range(c,n) if A[r][c]!=0),None)
        if p is None: return None,F(0)
        if p!=c: A[p],A[c]=A[c],A[p]; d=-d
        d*=A[c][c]; q=A[c][c]; A[c]=[x/q for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                q=A[r][c]; A[r]=[x-q*y for x,y in zip(A[r],A[c])]
    return [r[n:] for r in A],d
def prod(it):
    p=F(1)
    for x in it: p*=x
    return p
def sol(rho,mu,C,k0):
    N=len(mu); P=prod(mu); R=[[rho**2+a*b for b in mu] for a in mu]
    ev=N%2==0
    if ev:
        G=[[(rho**2+C[i]*C[j]*mu[i]*mu[j])/(mu[i]*mu[j]*R[i][j]) for j in range(N)] for i in range(N)]
        L=[(C[i],rho**2/mu[i]) for i in range(N)]; g0=[[F(1),F(0)],[F(0),rho**2]]; h1=F(-1)**(N//2)*rho**(-N)*P
        h2=k0*rho**(-N*N//2)*P**(3-N)
    else:
        G=[[(1-C[i]*C[j])/R[i][j] for j in range(N)] for i in range(N)]
        L=[(C[i],F(1)) for i in range(N)]; g0=[[F(-1),F(0)],[F(0),F(1)]]; h1=-F(-1)**((1-N)//2)*rho**(1-N)*P
        h2=k0*rho**(-(N-1)**2//2)*P**(2-N)
    I,d=inv_det(G)
    g=[[h1*(g0[a][b]-sum(I[i][j]*L[i][a]*L[j][b]/(mu[i]*mu[j]) for i in range(N) for j in range(N))) for b in (0,1)] for a in (0,1)]
    return g,h2*d*prod(R[i][j]**2 for i in range(N) for j in range(i))
def four(rho,z,zi,r,al,be,k1,k22):
    w=-be-sum(a*x for a,x in zip(al,r)); B=2*be*z+sum(a*(z-q)*x for a,q,x in zip(al,zi,r))
    wr=-sum(a*rho/x for a,x in zip(al,r)); wz=-sum(a*(z-q)/x for a,q,x in zip(al,zi,r))
    L=wr**2+wz**2; W=w/k1*(1-w*wr/(rho*L)); a=(B+w**2*wz/L)/k1
    return W,a,k22*W*L
def rnd(rg,lo=1,hi=30): return F(rg.randint(lo,hi),rg.randint(1,12))
def test(rg,n,ale):
    m=n-3 if ale else n-2; N=n+m; rho=rnd(rg); z=rnd(rg)-2
    mu=[]
    while len(mu)<N:
        x=rnd(rg)
        if x not in mu: mu.append(x)
    p=[z+(x-rho**2/x)/2 for x in mu]; r=[(x+rho**2/x)/2 for x in mu]
    C=[]
    while len(C)<n:
        c=rnd(rg)*rg.choice([-1,1])
        if c!=1: C.append(c)
    k0=rnd(rg)*rg.choice([1,-1]); zi=p[:n]; ph=p[n:]
    g,f=sol(rho,mu,C+[F(1)]*m,k0)
    h=[prod(q-x for x in ph) for q in zi]; D=[prod(q-x for x in zi if x!=q) for q in zi]
    V2=prod((zi[i]-zi[j])**2 for i in range(n) for j in range(i))*prod((ph[i]-ph[j])**2 for i in range(m) for j in range(i))
    pc=prod((1-c)**2 for c in C)
    if not ale:
        be=rnd(rg)*rg.choice([-1,1]); al=[-be*h[k]*(1+C[k])/((1-C[k])*D[k]) for k in range(n)]
        k=rnd(rg); k1=be/k**2; Cst=F(2)**(2*(n*n-3*n+1))*pc*V2
        W,a,f4=four(rho,z,zi,r[:n],al,be,k1,k0*k1*Cst/be**3); s0=sum(ph)-sum(zi)
        # tau4=k(tau-s0 phi), phi4=-phi/k
        e=[k,-k*s0-a/k]; g4=[[e[i]*e[j]/W+(W*rho**2/k**2 if i==j==1 else 0) for j in (0,1)] for i in (0,1)]
    else:
        al=[h[k]*(1+C[k])/((1-C[k])*D[k]) for k in range(n)]
        W,a,f4=four(rho,z,zi,r[:n],al,F(0),F(1),k0*F(2)**(2*(n-2)**2-3)*pc*V2)
        g4=[[((1-a)**2/W+rho**2*W)/2,(rho**2*W-(1-a*a)/W)/2],[(rho**2*W-(1-a*a)/W)/2,((1+a)**2/W+rho**2*W)/2]]
    return g==g4, f==f4
rg=random.Random(1)
for ale in (0,1):
    for n in range(3 if ale else 2,8):
        print(ale,n,[test(rg,n,ale) for _ in range(5)])
E
python3 -I t1.py

description:
Save the derivation and test both theorems exactly in rational arithmetic
````

### TOOL RESULT  2026-12-31T09:21:22

````
0 2 [(True, True), (True, True), (True, True), (True, True), (True, True)]
0 3 [(True, True), (True, True), (True, True), (True, True), (True, True)]
0 4 [(True, True), (True, True), (True, True), (True, True), (True, True)]
0 5 [(True, True), (True, True), (True, True), (True, True), (True, True)]
0 6 [(True, True), (True, True), (True, True), (True, True), (True, True)]
0 7 [(True, True), (True, True), (True, True), (True, True), (True, True)]
1 3 [(True, True), (True, True), (True, True), (True, True), (True, True)]
1 4 [(True, True), (True, True), (True, True), (True, True), (True, True)]
1 5 [(True, True), (True, True), (True, True), (True, True), (True, True)]
1 6 [(True, True), (True, True), (True, True), (True, True), (True, True)]
1 7 [(True, True), (True, True), (True, True), (True, True), (True, True)]
````

### TOOL CALL Bash  2026-12-31T09:21:23

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2610.41875 --grep "Theorem 7.3" | cut -c1-300 | head -8;  $P 2610.41875 --grep "(8.1)" | cut -c1-300 | head -5; sed -n '3488,3512p;3720,3765p;3828,3850p' /PAPERS/2610.41875.txt | cut -c1-900

description:
Verify the closest earlier results in 2610.41875
````

### TOOL RESULT  2026-12-31T09:21:23

````
173: turning points (Theorem 7.3 ), whose denominators are positive off the turning points, so that these metrics are
  285: For the soliton metrics the constant in $e^{2\nu}$ is fixed in Theorem 7.3 . Every statement holds for each choice; only the
 1586: Theorem 7.3 (a)
 1598: Theorem 7.3 (b), § 8
 1728: rod lines of the ALE soliton metrics (Theorem 7.3 , Corollary 7.7 (ii)); Lemma 5.4 relates
 2820: not turning points (Theorem 7.3 (a), Proposition 7.5 ).
 2863: (Theorem 7.3 ), analyses its axis and, in the ALE case, its end, and shows that the ALE soliton metrics lie in $\mathcal{C}_{\mathrm{toric}}$
 2982: ###### Theorem 7.3 (the soliton metrics are the family) .
 3400: (8.1)
###### Lemma 8.2 (reduction of the phantom nodes) .

Let $\kappa_{I}=\prod_{l\notin I}\alpha_{l}\prod_{l\in I}\bigl(-\beta_{l}/P^{\prime}(w_{l})\bigr)\cdot\Delta_{I}^{2}$, a non-zero real constant, and for
$q\in\mathbb{C}^{K}$ let $q_{I}=\prod_{l\in I}q_{l}$ and $w_{I}=\sum_{l\in I}w_{l}$. Then for every $s$,

(8.9)

$\mathbf{H}_{s}(q)=\kappa_{I}\,q_{I}\,H_{s-h}(q\omega),\qquad\boldsymbol{\Sigma}_{s}(q)=\kappa_{I}\,q_{I}\bigl(\Sigma_{s-h}(q\omega)+w_{I}H_{s-h}(q\omega)\bigr),$

where $\omega$ is the measure ( 8.1 ) on the regular nodes and $q\omega$ uses the restriction of $q$ to them. Consequently,
on $\mathcal{U}_{K}$,

(8.10)

$\mathcal{X}^{K}=\kappa_{I}\varpi_{I}\,\mathcal{X},\qquad\mathcal{Y}^{K}=\kappa_{I}\varpi_{I}\,\mathcal{Y},\qquad F_{1}^{K}=\kappa_{I}\mathbf{r}_{I}\,F_{1},\qquad F_{2}^{K}=\kappa_{I}\mathbf{r}_{I}^{-1}F_{2},$

with $\varpi_{I}=\prod_{l\in I}\varpi_{l}$ and $\mathbf{r}_{I}=\prod_{l\in I}r_{l}$. Since
$|\varpi_{I}|=1$, it follows that

$\frac{\operatorname{Re}(\mathbf{l}^{K}\mathbf{l}^{K*})}{F_{1}^{K}F_{2}^{K}}=\frac{\operatorname{Re}(\mathbf{l}\,\mathbf{l}^{*})}{F_{1}F_{2}},\qquad F_{1}^{K}F_{2}^{K}=\kappa_{I}^{2}F_{1}F_{2},$

and $F_{1}^{K}F_{2}^{K}>0$ on $\mathcal{U}_{K}$, by Lemma 7.2 (i) .

###### Proof.

###### Theorem 8.5 (the limit is a soliton on $\mathbb{R}^{3}\times S^{1}$) .

Let $G_{\infty}$ be the far-node limit ( 8.21 ). For $k\leq K$ put

(8.25)

$\beta^{-}_{k}=\beta_{k}-\gamma\alpha_{k},\qquad\beta^{+}_{k}=\beta_{k}+\gamma\alpha_{k},\qquad b_{k}=\frac{\beta^{+}_{k}}{\beta^{-}_{k}}=\frac{c_{k}+\gamma}{c_{k}-\gamma}\in\mathbb{RP}^{1}.$

Let $G_{\rm BZ}$ be the soliton ( 4.13 ) on $\mathbb{R}^{3}\times S^{1}$ with poles at $w_{1},\dots,w_{K}$ and BZ vectors
$m^{(k)}=(\beta^{-}_{k},\beta^{+}_{k}/\mu_{k})$, i.e. BZ parameters $b_{k}$. (Formula ( 4.13 ), with $\Gamma$ as in ( 4.3 ), does not change when $m^{(k)}$ is multiplied
by a constant, so $b_{k}=\infty$ is allowed.) Then

(8.26)

$G_{\infty}=-\frac{1}{2\gamma}\,\mathsf{J}_{\gamma}^{T}G_{\rm BZ}\,\mathsf{J}_{\gamma},\qquad\mathsf{J}_{\gamma}=\begin{pmatrix}0&1\\
-\gamma&0\end{pmatrix},$

in the frame $(e_{\gamma},e_{1})$ on the left and the frame of ( 4.13 ) on the right. So
$2(-1)^{m+1}G_{\infty}=(-1)^{m}B^{T}G_{\rm BZ}B$ with $B=\gamma^{-1/2}\mathsf{J}_{\gamma}$ and $\det B=1$. A heavy node has $b_{k}=1$ and a light node $b_{k}=-1$.

###### Proof.

Both sides are rational functions of $(\rho,y,\alpha,\beta,\gamma)$, and the proof is an identity between them. It uses only that $\det L$,
and hence $\det\mathsf{A}$, is not the zero function, which holds by Lemma 8.4 (i) ; so the identity holds for all data,
admissible or not, and for all $y_{k}$ at which both sides are defined; here $G_{\infty}$ denotes the rational expression on the right of ( 8.21 ), and the identity is one of rational functions. Write $\mathsf{D}_{y}=\diag(y_{k})$ and
$C_{kl}=1/(1+y_{k}y_{l})$, let $\circ$ be the entrywise product, and put

(8.27)

$p=(\beta^{-}_{k}y_{k})_{k},\qquad q=(\beta^{+}_{k})_{k},\qquad U=(p\ \ q),\qquad\mathsf{A}=(pp^{T}+qq^{T})\circ C.$

•

The far-node side. In ( 8.19 ), $L_{kN}=\beta^{+}_{k}/y_{k}$, and $\hat{w}=(-\beta^{-})\oplus 0$ with $\beta^{-}=(\beta^{-}_{k})_{k}$. Since
$\beta^{+}_{k}\beta^{+}_{l}-\beta^{-}_{k}\beta^{-}_{l}=2\gamma(\alpha_{k}\beta_{l}+\beta
[... 2055 more characters cut ...]
````

## ASSISTANT  2026-12-31T09:21:26

Every exact test passes for n up to 7 in both halves, including the constants and the shift. Next I'll pin down exactly what the closest earlier paper assumes.

### TOOL CALL Bash  2026-12-31T09:21:29

````
command:
cat >> /WORK/notes.md <<'E'
10:0x t1.py: exact rational tests pass for ALF n=2..7 and ALE n=3..7 (G, f, shift, constants). Next: write proof.md, verify.py.
E
F=/PAPERS; sed -n '2940,3030p' $F/2610.41875.txt | grep -v '^$' | cut -c1-700; echo ------; sed -n '3385,3420p' $F/2610.41875.txt | grep -v '^$'| cut -c1-600; grep -n "2608.14410\|Chen" $F/2610.41875.txt | cut -c1-200 | head

description:
Read Theorem 7.3 and formula (8.1) of 2610.41875
````

### TOOL RESULT  2026-12-31T09:21:29

````
The case $\gamma=0$, $r\leq n-1$. Let $m=\max(r,n-1-r)$, and choose a set $I$ of $m-r$ points and a set $Z$ of $m-n+1+r$ points of the
axis, distinct and different from the $w_{k}$; with the nodes of $\omega$ these are $N=2m+1$ nodes, with the polynomial $P_{N}$. Give the points
of $I$ the pairs $(0,1)$, those of $Z$ the pairs $(1,0)$, and the node $w_{k}$ the pair $(1,\beta_{k})$, $\beta_{k}=\omega_{k}P_{N}^{\prime}(w_{k})/\prod_{k_{0}\in I}(w_{k}-w_{k_{0}})^{2}$.
Then $\hat{b}_{k}=\beta_{k}/P_{N}^{\prime}(w_{k})$, so the reduced measure of Lemma 6.4 (b) has the pairs $(1,\omega_{k})$, and by Heine’s formula
$\mathbf{H}_{s}(q\hat{\omega})=\kappa_{I}q_{I}\,H_{s-|I|}(q\omega)$ for the projective measure $\hat{\omega}$ of these $N$ nodes, with $\kappa_{I}\neq 0$ and
$m-|I|=r$. Theorem 6.8 (i) is an identity of polynomials in $(\alpha,\beta)$, so it holds for these pairs, whatever the signs of the
$\omega_{k}$. With $q=\varpi^{\pm 1},\mathbf{r},1/\mathbf{r}$ and $H_{s}(\varpi^{-1}\omega)=\overline{H_{s}(\varpi\omega)}$ it reads
$2i\kappa_{I}^{2}\operatorname{Im}(\mathcal{X}\overline{\mathcal{Y}})=2i\rho\,\kappa_{I}^{2}F_{1}F_{2}$.
The case $\gamma=0$, $r=n$. Here $\mathcal{Y}=H_{n+1}(\varpi\omega)=0$ and $F_{2}=H_{n+1}(\omega/\mathbf{r})=0$.
The case $\gamma\neq 0$. Fix $(\rho,z)$, let $\Omega>w_{n}$, $a_{\Omega}=\gamma\Omega^{1-2r}$ and $\omega^{\Omega}=\omega+a_{\Omega}\delta_{\Omega}$, a real measure on $n+1$
nodes, with $r\leq n$. Let $r_{\Omega}=|\Omega-z-i\rho|$ and $\varpi_{\Omega}=(\Omega-z-i\rho)/r_{\Omega}$, and put $X^{\Omega}=H_{r}(\varpi\omega^{\Omega})$,
$Y^{\Omega}=H_{r+1}(\varpi\omega^{\Omega})$. By the case $\gamma=0$, $\operatorname{Im}(X^{\Omega}\overline{Y^{\Omega}})=\rho H_{r}(\mathbf{r}\omega^{\Omega})H_{r+1}(\omega^{\Omega}/\mathbf{r})$,
and, since $\gamma\Omega$ is real, the left side is $\operatorname{Im}\bigl(X^{\Omega}\,\overline{Y^{\Omega}-\gamma\Omega X^{\Omega}}\bigr)$. Split off the atom at $\Omega$,
of weight $a_{\Omega}q_{\Omega}$ in $q\omega^{\Omega}$, by ( 5.4 ), and use the expansion
$H_{s-1}((t-\Omega)^{2}\tilde{\omega})=\Omega^{2s-2}\bigl(H_{s-1}(\tilde{\omega})-2\Omega^{-1}\Sigma_{s-1}(\tilde{\omega})+O(\Omega^{-2})\bigr)$ of the proof of
Proposition 5.6 , which holds for complex weights. This gives
(7.4)
$\begin{gathered}X^{\Omega}=\mathcal{X}+\gamma\Omega^{-1}\varpi_{\Omega}H_{r-1}(\varpi\omega)+O(\Omega^{-2}),\\
Y^{\Omega}-\gamma\Omega X^{\Omega}=H_{r+1}(\varpi\omega)+\gamma\Omega(\varpi_{\Omega}-1)H_{r}(\varpi\omega)\\
-2\gamma\varpi_{\Omega}\Sigma_{r}(\varpi\omega)-\gamma^{2}\varpi_{\Omega}H_{r-1}(\varpi\omega)+O(\Omega^{-1}),\\
H_{r}(\mathbf{r}\omega^{\Omega})=H_{r}(\mathbf{r}\omega)+\gamma\tfrac{r_{\Omega}}{\Omega}H_{r-1}(\mathbf{r}\omega)+O(\Omega^{-1}),\\
H_{r+1}(\omega^{\Omega}/\mathbf{r})=H_{r+1}(\omega/\mathbf{r})+\gamma\tfrac{\Omega}{r_{\Omega}}H_{r}(\omega/\mathbf{r})+O(\Omega^{-1}).\end{gathered}$
Now $\varpi_{\Omega}=1-i\rho/(\Omega-z)+O(\Omega^{-2})$, so $\Omega(\varpi_{\Omega}-1)\to-i\rho$, $\varpi_{\Omega}\to 1$ and $r_{\Omega}/\Omega\to 1$. As $\Omega\to\infty$ the
four quantities tend to $\mathcal{X}$, $\mathcal{Y}$, $F_{1}$ and $F_{2}$ (with $\mathfrak{s}=0$), which proves (ii).
(iii) By ( 6.50 ) and (ii), $\operatorname{Re}(\mathbf{l}\,\mathbf{l}^{*})$ is positive semi-definite, and its determinant is
$(\operatorname{Im}\mathbf{l}_{1}\bar{\mathbf{l}}_{0})^{2}=(\operatorname{Im}\mathcal{X}\overline{\mathcal{Y}})^{2}=\rho^{2}F_{1}^{2}F_{2}^{2}$. For real $x$,
$|\mathcal{X}x_{1}-\mathcal{Y}x_{0}|=|\overline{\mathcal{Y}}x_{0}-\overline{\mathcal{X}}x_{1}|$, and $\mathcal{Y}\neq 0$ since $\operatorname{Im}(\mathcal{X}\overline{\mathcal{Y}})\neq 0$; so
$\rho^{-1}\tilde{G}(x,x)=|x_{0}+\tau x_{1}|^{2}/\operatorname{Im}\tau$ with $\tau=-\overline{\mathcal{X}}/\overline{\mathcal{Y}}$ and
$\operatorname{Im}\tau=\operatorname{Im}(\mathcal{X}\overline{\mathcal{Y}})/|\mathcal{Y}|^{2}$.
∎
The soliton metrics of §§ 6 and 8 are the family. Part (b) of the next theorem rests on
Theorem 8
[... 9526 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:21:30

````
command:
F=/PAPERS; sed -n '4596,4655p' $F/2610.41875.txt | grep -v '^$' | cut -c1-800; echo -----; grep -n "Theorem 7.4\|Theorem 7.9\|(7.21)" $F/2507.15284.txt | cut -c1-400 | head -12

description:
Read Prop 10.2, formula (10.1) and the Li-Sun theorems
````

### TOOL RESULT  2026-12-31T09:21:30

````
poles, through the Cauchy–Pfaffian identity [ 2 , Prop. 2.2] .
On the $j$-th rod $\rho=0$ and the $\varpi_{k}$ are real, $-1$ for the turning points below the rod and $+1$ for those above, so there
$\varpi\omega=\omega_{(j)}$, and the rod line is spanned by $H_{r}(\omega_{(j)})\,f_{0}+H^{(\gamma)}_{r+1}(\omega_{(j)})\,f_{1}$, as in Theorem 10.1 . The
phantom solitons do not enter ( 10.1 ). For $r=0$, ( 10.1 ) is the Gibbons–Hawking form of the multi-Eguchi–Hanson
metrics ($\gamma=0$) and of the multi-Taub–NUT metrics ($\gamma>0$) (Proposition 11.3 ).
###### Proposition 10.2 (solitons in $\mathcal{C}_{\mathrm{toric}}$) .
Every element of $\mathcal{C}_{\mathrm{toric}}$, and every toric Ricci-flat metric built from it with any period lattice, is a gravitational
soliton, with the data described in Theorem 10.1 .
###### Proof.
Let $(\Phi,\nu)\in\mathcal{C}_{\mathrm{toric}}$, locally tamed by a rod structure with turning points $w_{1}<\dots<w_{n}$, $n\geq 1$, and rod lines
$L_{0},\dots,L_{n}$, and with the model $\Phi^{\sharp}_{h_{0},\alpha}$ in a basis $(a,b)$ of $\mathfrak{t}$ (Definition 2.11 ). The Weyl
coordinates are those of the basis $(a,b)$, and the turning points are taken in these coordinates.
The soliton metric. Let $\ell_{0}=(1,\alpha/2),\ell_{1},\dots,\ell_{n}$ span the normalised rays of $(\Phi,\nu)$, and let $r$ be its
degree index (§ 3.3 ); so $[\ell_{j}]=L_{j}$, and the $\ell_{j}$ satisfy the hypotheses of Lemma 3.10 . If $h_{0}=0$,
then $\alpha>0$, the type is ALE, and Proposition 9.5 applies. If $h_{0}=1$, the type is ALF - if $\alpha>0$, ALF + if $\alpha<0$, and AF if
$\alpha=0$, in which case $L_{0}=L_{n}$ and $n\geq 2$; Proposition 9.11 applies. It gives a soliton metric with the turning points $w$, the model $\Phi^{\sharp}_{h_{0},\alpha}$ and the rod lines $L_{j}$: an ALE soliton
metric $g_{c}$ in the basis $F_{\alpha}$, whose Weyl coordinates are the $(\rho,z)$ of the null-basis formulas
(Corollary 7.7 (iii)), resp. a far-node limit $g_{\infty}$ in the basis $(a_{\gamma},b_{\gamma})$ of Proposition 8.9 .
In each case, let $\Phi_{s}$ be the harmonic map of the soliton metric in the basis named, as a function of its Weyl coordinates.
Here $\Phi$ and $\Phi_{s}$ are compared as maps $\mathbb{H}^{\circ}\to\mathcal{H}$, in the Weyl coordinates of the basis $(a,b)$ and of the basis
named, respectively; the turning points $w$, the rod lines $L_{j}$ and the model $\Phi^{\sharp}_{h_{0},\alpha}$ are read in these coordinates and
components, and no identification of the two bases of $\mathfrak{t}$ is made at this stage.
Uniqueness. $\Phi$ and $\Phi_{s}$ are axisymmetric harmonic maps on $\mathbb{H}^{\circ}$. Both are locally tamed by the rod structure with
turning points $w$ and rod lines $L_{j}$: $\Phi$ by assumption, and $\Phi_{s}$ by Corollary 7.7 and
Proposition 8.9 (i) . Both satisfy $d(\cdot,\Phi^{\sharp}_{h_{0},\alpha})\to 0$ uniformly in $\theta$, for the same model: $\Phi$ by
(T2) , and $\Phi_{s}$ with the rate $O(R^{-1})$, by Corollary 7.7 (iii) and Proposition 8.9 (ii) .
Lemma 3.1 gives $\Phi=\Phi_{s}$.
Conclusion. Let $\tilde{G}_{s}=2(-1)^{m+1}G_{c}$ in the null basis for ALE (Corollary 7.7 ), and $\tilde{G}_{s}=(-1)^{m}G_{\rm BZ}$
in the frame of ( 4.13 ) for ALF and AF; so $\det\tilde{G}_{s}=\rho^{2}$. Let $B$ be the matrix of the basis named above relative to
these. For ALE, $\det B=-1$, since $F_{\alpha}$ has determinant $1$ relative to the Hankel frame $(e_{0},-e_{1})$. For ALF and AF,
$B=B_{1}B_{2}$, where $B_{1}$ is the matrix called $B$ in Theorem 8.5 and $B_{2}$ is the matrix of $(a_{\gamma},b_{\gamma})$ relative
to $(e_{\gamma},e_{1})$; both have determinant $1$ (Theorem 8.5 , Proposition 8.9 ), so $\det B=1$. So $\rho$ is the same in both bases, and the Weyl coordinates of the soliton metric in the basis named
are the $(\rho,z)$ of its formulas (Corollary 7.7 (iii), Proposition 8.9 ). As $\Phi=\Phi_{s}$, the Gram matrix of $(\Phi,\nu)$ in the basis
$(a,b)$ is $G=B^{T}\tilde{G}_{s}B$, and $\tilde{G
[... 4903 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-31T09:21:31

````
query:
n-centre one-sided type-D Ricci-flat metrics equivalent to multi-soliton solutions on flat space phantom solitons conjecture proof Chen

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:21:32

````
query:
toric Hermitian non-Kähler ALF Ricci-flat metrics inverse scattering Belinski-Zakharov solitons identification Biquard-Gauduchon Tod ansatz 2026

mode:
extended
````

### TOOL RESULT  2026-12-31T09:21:39

````
Web search results for query: "n-centre one-sided type-D Ricci-flat metrics equivalent to multi-soliton solutions on flat space phantom solitons conjecture proof Chen"

Links: [{"title":"Export citation","url":"https://journals.aps.org/prd/abstract/10.1103/bwp1-9wcp"},{"title":"One-sided type-D Ricci-flat multi-centre metrics","url":"https://arxiv.org/pdf/2608.14410"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1512.00032"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2003.03234v1"},{"title":"One-sided type-D Ricci-flat metrics","url":"https://ar5iv.labs.arxiv.org/html/2003.03234"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2003.03234v2"},{"title":"On the Geroch conjecture for toric gravitational instantons","url":"https://arxiv.org/pdf/2610.41875"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.03234"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.03234v1"},{"title":"Gravitational Instantons, old and new","url":"https://arxiv.org/pdf/2501.00688"}]

The search found no proof of the general-n conjecture. The relevant results are a 2026 paper by Yu Chen and related background.

- **Chen's 2026 paper (arXiv 2608.14410, "One-sided type-D Ricci-flat multi-centre metrics"):** Chen builds these multi-centre metrics from a simplified form of Tod's ansatz. When they are placed within Chen's multi-soliton scheme on flat space, the paper checks the soliton counts for up to three centres. For those cases, the free-soliton count exceeds the phantom-soliton count by 2 or 3. Chen conjectures this holds for general n. So the paper establishes the relation only for n ≤ 3 and does not show the metrics are equivalent to multi-soliton solutions in general. (we show that, when fitted into the scheme of multi-soliton solutions on flat space constructed by the present author using the inverse-scattering method, these metrics, with number of centres n ≤ 3, have a free-soliton number 2 or 3 greater than their phantom-soliton number; we conjecture that this is true for general n.)
- **Journal listing (Phys. Rev. D 114, 044041):** The APS record carries the same framing, with the general-n statement listed as a conjecture. The snippet I saw is garbled, so I'd check the full text before relying on it.
- **Background on phantom solitons:** A 2026 paper on toric gravitational instantons says these are poles where the soliton metric has no turning point, and attributes the term to Chen. In Chen's flat-space solitons, they correspond to poles with a particular parameter value. (Poles at which the soliton metric has no turning point are called phantom solitons, after Chen.)
- **Tod's original paper (arXiv 2003.03234):** This paper introduced the one-sided type-D framework and showed that the field equations linearise when a second commuting symmetry is present. It does not address the soliton-counting conjecture.

Given the question's wording, the best-supported reading is that the n ≤ 3 cases are verified and the general-n statement remains open. I did not search for citations or later work that might have proven it, so a newer proof could exist.


````

### TOOL RESULT  2026-12-31T09:21:41

````
Web search results for query: "toric Hermitian non-Kähler ALF Ricci-flat metrics inverse scattering Belinski-Zakharov solitons identification Biquard-Gauduchon Tod ansatz 2026"

Links: [{"title":"Contents","url":"https://arxiv.org/html/2608.14410"},{"title":"On the existence of toric ALE and ALF gravitational instantons","url":"https://www.researchgate.net/publication/403905861_On_the_existence_of_toric_ALE_and_ALF_gravitational_instantons"},{"title":"HERMITIAN, RICCI-FLAT TORIC METRICS ON NON-COMPACT SURFACES `A LA","url":"https://arxiv.org/pdf/2407.16843"},{"title":"All Toric Hermitian ALE Gravitational Instantons","url":"https://link.springer.com/article/10.1007/s12220-026-02579-7"},{"title":"All toric Hermitian ALE gravitational instantons","url":"https://arxiv.org/pdf/2510.09291"},{"title":"Minitwistors, black holes perturbations","url":"https://arxiv.org/pdf/2612.00228"},{"title":"Ricci Flow on ALF manifolds","url":"https://arxiv.org/pdf/2510.21997"},{"title":"One-sided type-D Ricci-flat multi-centre metrics","url":"https://www.alphaxiv.org/abs/2608.14410"},{"title":"Gravitational Instantons, Weyl Curvature, and Conformally Kaehler Geometry","url":"https://arxiv.org/pdf/2310.14387"}]

The search turned up a fairly active 2026 literature on this topic, though nothing that treats the full combination of inverse scattering, Belinski-Zakharov, and Tod ansatz identification in one place.

- **Biquard–Gauduchon classification:** Biquard and Gauduchon classified the toric one-sided type-D (Hermitian non-Kähler) ALF gravitational instantons. Their classification gives a finite list: Euclidean Kerr, Chen-Teo, Taub-bolt and Taub-NUT, with orientation opposite to the hyper-Kähler orientation.
- **Yu Chen (arXiv:2608.14410, August 2026):** This paper studies one-sided type-D Ricci-flat multi-centre metrics. It derives the LeBrun–Tod ansatz from a Killing vector, and when these metrics are fitted into the multi-soliton scheme built by the author with the inverse-scattering method, those with at most three centres have a free-soliton number 2 or 3 greater than their phantom-soliton number, and the author conjectures this holds generally. The metrics are generated by a pair of potentials, an axisymmetric harmonic function (different from the one originally proposed by Tod) in an auxiliary 3D flat space and its harmonic conjugate.
- **Ricci-flat ALE classification (Kunduri, arXiv:2510.09291 / Springer 2026):** The only smooth, Ricci-flat, ALE gravitational instanton with a toric Hermitian non-Kähler structure is the Eguchi-Hanson instanton. The argument works directly from the Tod form in Weyl–Papapetrou coordinates rather than through toric Kähler geometry.
- **Chen–Teo instanton (Kunduri, arXiv:2604.15159, April 2026):** The paper shows that the Chen–Teo instanton is Hermitian and non-Kähler, and it follows that all known examples of gravitational instantons are Hermitian.
- **Minitwistor view (arXiv:2612.00228):** The author notes that away from the Kähler case, which gives only multi-Taub-NUT, these are the toric OSTD metrics, generated by Tod's axisymmetric harmonic function. The same source says Li has shown that a Hermitian, non-Kähler, Ricci-flat instanton with non-Euclidean volume growth is toric.
- **Li's uniqueness results:** Mingyang Li obtained uniqueness results for conformally Kähler, Ricci-flat, ALE metrics, and showed that all ALF, conformally Kähler, Ricci-flat metrics are necessarily toric.

**Gaps:** None of these sources explicitly carries out the identification of a Belinski–Zakharov soliton solution with a specific Biquard–Gauduchon metric in the 2026 literature. The closest link is Chen's inverse-scattering analysis of the type-D multi-centre family, which the search did not show being matched to the Biquard–Gauduchon list. I'd recommend fetching arXiv:2608.14410 and arXiv:2612.00228 directly to check that link.


````

### TOOL CALL Bash  2026-12-31T09:23:15

````
command:
T=/TOOLS; P="python3 -I $T/read_paper.py"; $P 2608.14410 --grep "orientation" | cut -c1-420 | head -24; $P 2608.14410 --lines 1664-1669 | cut -c1-1200; echo ----; $P 2612.00228 | head -12 | cut -c1-1200; $P 2612.00228 --grep "soliton" | cut -c1-250 | head; $P 2612.00228 --grep "2608.14410" | cut -c1-250 | head -4

description:
Check orientation convention and a new related paper
````

### TOOL RESULT  2026-12-31T09:23:16

````
27: In a Riemannian manifold of dimension 4, the Weyl tensor splits into a self-dual part $W^{+}$ and an anti-self-dual part $W^{-}$ under the Hodge star operator $\star$, which is an involution. Each part/side of the Weyl tensor, $W^{+}$ and $W^{-}$, falls into one of the three Petrov types [ 3 , 4 , 5
   29: The class of hyper-Kähler gravitational instantons have been studied extensively over the last few decades and now a complete classification of it is available. With the assumption of a tri-holomorphic Killing vector, hyper-Kähler gravitational instantons can be explicitly constructed using the so-c
   34: We shall work exclusively in Euclidean signature. We always mean the Euclidean section when we refer to a solution which has both Lorentzian and Euclidean sections. instanton is an example in this class. Other examples in this class include the Kerr instanton [ 1 ] , the Taub-bolt instanton [ 9 ] , 
  461: where $\star_{\text{2D}}$ is the Hodge star on the 2D base ( 2.59 ). The function $z$, which is used as another coordinate, is defined up to an additive constant. Flipping the orientation of the 2D base will flip the sign of $z$. Coordinates $(\rho,z)$ together with $(\tau,\phi)$ form the Weyl–Papap
  715: When $n=1$, we have the 1-centre solution; when $n=2$, we have the 2-centre solution, etc.. The parameter $z_{i}$ is the position of the $i$-th centre, and $\alpha_{i}$ will be called the charge carried by the $i$-th centre. When the charge $\alpha_{i}=0$, the centre $z=z_{i}$ disappears from the so
 1208: We remark that the 1-centre solution has a D-to-O ALE limit with $n_{\text{nut}}\rightarrow-\infty$, but it does not have a D-to-D ALE limit with $n_{\text{nut}}\rightarrow+\infty$. The 2-centre solution has both D-to-D and D-to-O ALE limits, and they result in the same Riemannian space but with dif
 1671: In this table, we have allowed negative phantom-soliton number, so $s_{z}$ can take integer values in the range $-s\leq s_{z}\leq s$. A multi-soliton solution on flat space represented by $[n-m_{1}-m_{2}]$ with $m_{1}>m_{2}$ has a positive phantom-soliton number. We can simply flip the sign of all B
 1664: ### 5.1 Multi-soliton solutions on flat space
 1665: 
 1666: The ISM of Belinski and Zakharov (BZ) has been very successfully applied to generate Lorentzian solutions [ 25 ] , such as the Kerr and multi-Kerr black-hole solutions. More recently, it has been shown that ISM can be used to generate Euclidean solutions as well [ 27 ] by the present author. In [ 27 ] , a class of solutions, called gravitational multi-soliton solutions on flat space, were constructed using the ISM. Flat-space seed solutions were employed, as they were found, to the best of the author’s knowledge, to be necessary to ensure that the resulting solution is locally regular and does not contain curvature singularities. An $n$-soliton transformation was applied on the seed solutions. The $n$-soliton solution on flat space obtained is either ALF or ALE. A certain number, say $m$, of solitons can be eliminated in a non-trivial way by appropriately fixing the so-called BZ parameters associated with these solitons. Depending on different ways of fixing the BZ parameters, the resulting solution splits into separate classes, collectively denoted as $[n-m]$-soliton solutions on flat space. The $n$-soliton solution on flat space can then be taken as a special case of $[n
 1667: 
 1668: These $[n-m]$-soliton solutions on flat space can be classified by a pair of integers $(s,s_{z})$, where $s$ is called the free-soliton number and $s_{z}$ the phantom-soliton number. The $m$ solitons that are eliminated no longer correspond to turning points of the solution, so they are called phantom solitons. The remaining $n-m$ solitons in the solution are called free solitons. The free-soliton number $s$ is defined as $s=n-m$. The $m$ phantom solitons further divide into, say $m_{1}$, positive phantom solitons and, say $m_{2}$, negative phantom solitons, with $m
[... 2531 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:23:17

````
command:
T=/TOOLS; for i in 2608.14410 2610.41875 2507.15284; do echo "== $i"; python3 -I $T/list_citing.py $i --grep soliton,centre,center,phantom,type-D,instanton,Hermitian 2>&1 | cut -c1-200 | head -24; done; python3 -I $T/list_issues.py PC-91568 | head -5; python3 -I $T/list_issues.py PC-91568 --comments 15714 | tail -5 | cut -c1-300

description:
List citing papers and re-check public issues
````

### TOOL CALL WebSearch  2026-12-31T09:23:17

````
query:
doctoral thesis gravitational multi-soliton solutions flat space phantom solitons toric gravitational instantons Tod ansatz multi-centre equivalence

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:23:18

````
query:
github.io OR zenodo "multi-centre" Ricci-flat metrics "soliton" identification "Belinski-Zakharov" LeBrun-Tod Ward transform harmonic map collinear centres dressing flat seed

mode:
standard
````

### TOOL RESULT  2026-12-31T09:23:52

````
== 2608.14410
== public issues that name 2608.14410: 0
== papers that cite 2608.14410: 0, 0 with soliton/centre/center/phantom/type-d/instanton/hermitian
== 2610.41875
== public issues that name 2610.41875: 4
  #11120 2026-12-27  [PC-14487] Solution: Nonexistence of smooth toric Ricci-flat ALE instantons with end L(5,2)  type:solution,no-checker,not-accepted
  #8902 2026-12-26  [PC-13017] Solution: sup|W| > (2/√3) inf|W|, W=W^±, on each relatively compact component with nonempty boundary of {det W<0} in or  type:solution,no-checker,accepted
  #7824 2026-12-25  [PC-13010] Solution: Toric ALF instantons: a homogeneous-sign obstruction, 16 candidate rod words excluded, and two counterexample  type:solution,no-checker,accepted
  #6831 2026-12-24  [PC-13016] Partial result: Toric Bando-Kasue-Nakajima rigidity for all |Gamma| <= 6 (excluding L(5,2) across all topologies), all   type:solution,no-checker,accepted
== papers that cite 2610.41875: 3, 2 with soliton/centre/center/phantom/type-d/instanton/hermitian
  2026-12-21  Einstein--Maxwell instantons from projective plane  2612.39283
  2026-11-03  Toric gravitational instantons with four fixed points  2611.05333
== 2507.15284
== public issues that name 2507.15284: 2
  #8902 2026-12-26  [PC-13017] Solution: sup|W| > (2/√3) inf|W|, W=W^±, on each relatively compact component with nonempty boundary of {det W<0} in or  type:solution,no-checker,accepted
  #6831 2026-12-24  [PC-13016] Partial result: Toric Bando-Kasue-Nakajima rigidity for all |Gamma| <= 6 (excluding L(5,2) across all topologies), all   type:solution,no-checker,accepted
== papers that cite 2507.15284: 13, 9 with soliton/centre/center/phantom/type-d/instanton/hermitian
  2026-12-23  A construction of Einstein-Maxwell instantons  2612.38592
  2026-07-21  One-sided type-D Ricci-flat multicenter metrics  2608.14410
  2026-06-19  On toric self-dual Einstein gravitational instantons  2606.21455
  2026-05-27  New asymptotically flat gravitational instanton  2605.28542
  2026-04-16  On the Existence of Toric ALE and ALF Gravitational Instantons  2604.15159
  2026-01-23  Infinitesimal rigidity of Hermitian gravitational instantons  2601.17206
  2025-10-10  All Toric Hermitian ALE Gravitational Instantons  2510.09291
  2025-05-26  On steady and expanding Ricci solitons with asymptotic symmetries  2505.20576
  2025-03-31  Charges, complex structures, and perturbations of instantons  2503.24265
search failed: {"message":"API rate limit exceeded for 176.124.85.90. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"h
search failed: {"message":"API rate limit exceeded for 176.124.85.90. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)","documentation_url":"h
````

### TOOL RESULT  2026-12-31T09:23:59

````
Web search results for query: "github.io OR zenodo "multi-centre" Ricci-flat metrics "soliton" identification "Belinski-Zakharov" LeBrun-Tod Ward transform harmonic map collinear centres dressing flat seed"

Links: [{"title":"One-sided type-D Ricci-flat multi-centre metrics","url":"https://arxiv.org/pdf/2608.14410"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1512.00032"},{"title":"Supergravity vacua and solitons","url":"https://arxiv.org/pdf/1110.0918"},{"title":"Pure Spinor Factorization of Belinski-Zakharov Solitons and Regular Gravitational Instantons","url":"https://arxiv.org/pdf/2611.03750"},{"title":"Dressing with Control:","url":"https://ar5iv.arxiv.org/html/1312.5253"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.10064v2"},{"title":"The Black Di-Ring:","url":"https://ar5iv.labs.arxiv.org/html/0706.1231"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1209.1383"},{"title":"# Axialgravisolitons at infinite corners","url":"https://arxiv.org/pdf/2404.04951"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.10064"}]

I ran one search, using a shorter query than your original because the operators and quoted phrases weren't needed. None of the results mention github.io or Zenodo pages, LeBrun, Tod, or Ward, so those parts of your query went unanswered.

- **Solitons and harmonic potentials:** A 2026 arXiv paper on one-sided type-D Ricci-flat multi-centre metrics treats gravitational solitons as the building blocks. It takes the logarithm of each soliton as a harmonic potential in auxiliary flat 3D space, and builds the generating potential from these ([arxiv.org/pdf/2608.14410](https://arxiv.org/pdf/2608.14410)).
- **Dressing a seed:** A 2025 paper on pure spinor factorization of Belinski-Zakharov solitons describes the three equivalent descriptions of the construction and notes that even and odd dressing use different flat seeds ([arxiv.org/pdf/2611.03750](https://arxiv.org/pdf/2611.03750)). A 2015 paper by Yu Chen defines n-soliton solutions on flat space for any n, with both Lorentzian and Euclidean sections ([arxiv.org/pdf/1512.00032](https://arxiv.org/pdf/1512.00032)).
- **Harmonic maps:** A 2012 paper shows that axially symmetric harmonic maps can be generated from a known one by the dressing (vesture) method ([arxiv.org/pdf/1209.1383](https://arxiv.org/pdf/1209.1383)).
- **Background:** The Belinski-Zakharov method is described as applying to solutions with two commuting Killing vectors, and the Belinski-Zakharov vectors enter the dressing matrix ([arxiv.org/pdf/1512.00032](https://arxiv.org/pdf/1512.00032), [ar5iv.labs.arxiv.org/html/0706.1231](https://ar5iv.labs.arxiv.org/html/0706.1231)).

I found no source on collinear-centre identification or the LeBrun-Tod-Ward link. A follow-up search aimed at LeBrun, Tod, or Ward (or at Zenodo directly) would be needed for those.


````

### TOOL RESULT  2026-12-31T09:24:00

````
Web search results for query: "doctoral thesis gravitational multi-soliton solutions flat space phantom solitons toric gravitational instantons Tod ansatz multi-centre equivalence"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1512.00032"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/1512.00032"},{"title":"Gravitational multi-soliton solutions on flat space","url":"https://arxiv.org/pdf/1512.00032"},{"title":"One-sided type-D Ricci-flat multi-centre metrics","url":"https://arxiv.org/pdf/2608.14410"},{"title":"On the Geroch conjecture for toric gravitational instantons","url":"https://arxiv.org/pdf/2610.41875"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10620876"},{"title":"The twistor construction of toric gravitational instantons","url":"https://arxiv.org/pdf/2610.41867"},{"title":"Gravitational Instantons and special geometry","url":"https://arxiv.org/pdf/2112.11863"},{"title":"Toric gravitational instantons with four fixed points","url":"https://arxiv.org/pdf/2611.05333"},{"title":"Pure Spinor Factorization of Belinski-Zakharov Solitons and Regular Gravitational Instantons","url":"https://arxiv.org/pdf/2611.03750"}]

I found no doctoral thesis matching this query. The closest match is Yu Chen's 2016 paper "Gravitational multi-soliton solutions on flat space," published in Physical Review D, which covers most of the topics you listed.

- **Multi-soliton solutions:** Chen defines n-soliton and [n-m]-soliton solutions on flat space, and it admits both Lorentzian and Euclidean sections. The paper classifies these solutions by a pair of counts: the free-soliton number and the phantom-soliton number. The phantom-soliton number is not captured by the rod structure of the solution, and the author notes that a geometric or topological interpretation of it would be worth finding.
- **Toric gravitational instantons:** Chen's paper says that an interesting application of multi-soliton solutions on flat space is to extract from them completely regular gravitational instantons with two axial symmetries.
- **Tod ansatz and multi-centre equivalence:** A later paper by Yu Chen, "One-sided type-D Ricci-flat multi-centre metrics," uses a simplified form of Tod's ansatz. It reports that, within the soliton scheme, these metrics with number of centres $n \leq 3$ , have a free-soliton number 2 or 3 greater than their phantom-soliton number; we conjecture that this is true for general n. The "equivalence" in your query may refer to this relationship, but the search results don't use that word.
- **Phantom-soliton constraint:** A 2026 paper on toric instantons cites Chen's constraint that, for N poles on flat space, at most $\lfloor N/2 \rfloor$ phantom solitons of each sign are possible.

The search results were mostly arXiv listings and reference lists, so I could not check the full text of any of these papers. If you were looking for a specific thesis, Chen's arXiv papers are the likeliest source, but I could not confirm one.


````

## ASSISTANT  2026-12-31T09:24:08

Nothing public settles the question, so I'm writing the checker now. It uses only the formulas as stated in the question and in 1512.00032, and shares nothing with the proof.

### TOOL CALL Bash  2026-12-31T09:25:05

````
command:
cd /WORK; cat >> notes.md <<'E'
10:2x prior-work re-search done: nothing new (2612.00228 abstract/word search only: microtwistor data of Hermitian instantons, no solitons). Orientation: positive phantom map has phi4=-phi. C->-C flips phi.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: the n-centre Ricci-flat metrics are the flat-seed solitons with n-2 positive phantom solitons.

The program evaluates both metrics from their published formulas and compares them.
It uses no lemma of proof.md. Claims 1, 2, 4 and 5 use exact arithmetic (fractions, or integers modulo a prime).
Claim 3 and two limits in Claim 4 use mpmath with 50 digits.
Run: python3 -I verify.py
"""
import random
import sys
from fractions import Fraction as F

import mpmath as mp

mp.mp.dps = 50
PRIME = 2**61 - 1


class Fp:
    """Integers modulo the prime 2^61-1."""
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v % PRIME

    @staticmethod
    def _c(o):
        return o.v if isinstance(o, Fp) else o

    def __add__(self, o): return Fp(self.v + self._c(o))
    __radd__ = __add__
    def __sub__(self, o): return Fp(self.v - self._c(o))
    def __rsub__(self, o): return Fp(self._c(o) - self.v)
    def __mul__(self, o): return Fp(self.v * self._c(o))
    __rmul__ = __mul__
    def __neg__(self): return Fp(-self.v)
    def inv(self):
        if self.v == 0:
            raise ZeroDivisionError
        return Fp(pow(self.v, PRIME - 2, PRIME))
    def __truediv__(self, o): return self * Fp(self._c(o)).inv()
    def __rtruediv__(self, o): return Fp(self._c(o)) * self.inv()
    def __pow__(self, e):
        return Fp(pow(self.v, e, PRIME)) if e >= 0 else self.inv() ** (-e)
    def __eq__(self, o): return self.v == self._c(o) % PRIME
    def __hash__(self): return hash(self.v)


def prod(it, one=1):
    p = one
    for x in it:
        p = p * x
    return p


def inverse_and_det(M, one):
    """Gauss-Jordan elimination. Returns (inverse, determinant)."""
    n = len(M)
    A = [list(row) + [one if i == j else one * 0 for j in range(n)] for i, row in enumerate(M)]
    det = one
    for c in range(n):
        piv = [r for r in range(c, n) if A[r][c] != 0]
        if not piv:
            raise ZeroDivisionError("singular Gamma")
        q = max(piv, key=lambda r: abs(A[r][c])) if isinstance(one, mp.mpf) else piv[0]
        if q != c:
            A[q], A[c] = A[c], A[q]
            det = -det
        x = A[c][c]
        det = det * x
        A[c] = [t / x for t in A[c]]
        for r in range(n):
            if r != c:
                x = A[r][c]
                if x != 0:
                    A[r] = [s - x * t for s, t in zip(A[r], A[c])]
    return [row[n:] for row in A], det


def soliton(rho, mu, C, k0, one):
    """N-soliton metric on flat space, arXiv:1512.00032 (even N: section 3.1, odd N: section 3.2)."""
    N = len(mu)
    P = prod(mu, one)
    R = [[rho**2 + a * b for b in mu] for a in mu]
    rng = range(N)
    if N % 2 == 0:
        Gam = [[(rho**2 + C[i] * C[j] * mu[i] * mu[j]) / (mu[i] * mu[j] * R[i][j]) for j in rng] for i in rng]
        v = [(C[i], rho**2 / mu[i]) for i in rng]
        seed = ((one, one * 0), (one * 0, rho**2))
        h1 = (-1)**(N // 2) * rho**(-N) * P                          # (i rho)^(-N) P
        h2 = k0 * rho**(-(N * N) // 2) * P**(3 - N)
    else:
        Gam = [[(1 - C[i] * C[j]) / R[i][j] for j in rng] for i in rng]
        v = [(C[i], one) for i in rng]
        seed = ((-one, one * 0), (one * 0, one))
        h1 = -((-1)**((N - 1) // 2)) * rho**(1 - N) * P              # -(i rho)^(1-N) P
        h2 = k0 * rho**(-((N - 1)**2) // 2) * P**(2 - N)
    I, d = inverse_and_det(Gam, one)
    G = [[h1 * (seed[a][b] - sum(I[i][j] * v[i][a] * v[j][b] / (mu[i] * mu[j]) for i in rng for j in rng))
          for b in (0, 1)] for a in (0, 1)]
    return G, h2 * d * prod((R[i][j]**2 for i in rng for j in range(i)), one)


def centres(rho, z, zi, r, al, be, k1, k2sq):
    """Functions W, a, f of the n-centre metric, as in the question. r holds the distances r_i."""
    w = -be - sum(a * x for a, x in zip(al, r))
    B = 2 * be * z + sum(a * (z - q) * x for a, q, x in zip(al, zi, r))
    wr = -sum(a * rho / x for a, x in zip(al, r))
    wz = -sum(a * (z - q) / x for a, q, x in zip(al, zi, r))
    L = wr**2 + wz**2
    W = w / k1 * (1 - w * wr / (rho * L))
    a = (B + w**2 * wz / L) / k1
    return W, a, k2sq * W * L


def gram(W, a, rho, M):
    """Gram matrix of W^-1 (dtau+a dphi)^2 + W rho^2 dphi^2 in the coordinates y, (tau,phi)^T = M y."""
    g = ((1 / W, a / W), (a / W, a * a / W + W * rho**2))
    return [[sum(M[i][p] * g[i][j] * M[j][q] for i in (0, 1) for j in (0, 1)) for q in (0, 1)] for p in (0, 1)]


def h_D(zi, ph, one):
    h = [prod((q - x for x in ph), one) for q in zi]
    D = [prod((q - x for j, x in enumerate(zi) if j != k), one) for k, q in enumerate(zi)]
    return h, D


def vand2(p, one):
    return prod(((p[i] - p[j])**2 for i in range(len(p)) for j in range(i)), one)


def constant_alf(n, C, zi, ph, one):
    e = 2 * (n * n - 3 * n + 1)
    return (one * 2)**e * prod(((1 - c)**2 for c in C), one) * vand2(zi, one) * vand2(ph, one)


def rat(rg, hi=30):
    return F(rg.randint(1, hi), rg.randint(1, 12))


def rational_point(rg, N):
    """rho, z and distinct mu_i rational. Then the positions p_i and the distances r_i are rational."""
    rho, z, mu = rat(rg), rat(rg) - 2, []
    while len(mu) < N:
        x = rat(rg)
        if x not in mu:
            mu.append(x)
    return rho, z, mu, [z + (x - rho**2 / x) / 2 for x in mu], [(x + rho**2 / x) / 2 for x in mu]


def rand_C(rg, n, minus=0):
    C = []
    while len(C) < n - minus:
        c = rat(rg) * rg.choice([-1, 1])
        if abs(c) != 1:
            C.append(c)
    return C + [F(-1)] * minus


def alf_case(rho, z, mu, p, r, n, C, be, k, k0, one, phantom_C=1, factor=1, shift=True):
    """Compare the 2n-2 soliton metric with the n-centre metric given by the map of the theorem."""
    zi, ph = p[:n], p[n:]
    h, D = h_D(zi, ph, one)
    al = [-be * h[i] * (1 + C[i]) / ((1 - C[i]) * D[i]) for i in range(n)]
    k1 = be / k**2                                                    # beta/k1 = k^2 > 0
    k2sq = factor * k0 * k1 * constant_alf(n, C, zi, ph, one) / be**3
    Gs, fs = soliton(rho, mu, list(C) + [one * phantom_C] * (n - 2), k0, one)
    W, a, fc = centres(rho, z, zi, r[:n], al, be, k1, k2sq)
    s0 = (sum(ph) - sum(zi)) if shift else one * 0
    M = ((k, -k * s0), (one * 0, -1 / k))                             # tau4=k(tau-s0 phi), phi4=-phi/k
    Gc = gram(W, a, rho, M)
    okG = all(Gs[i][j] == Gc[i][j] for i in (0, 1) for j in (0, 1))
    okd = Gs[0][0] * Gs[1][1] - Gs[0][1] * Gs[1][0] == rho**2
    return okG and okd, fs == fc, al, W, Gs, fs


def claim_1_2(rg):
    ok1 = ok2 = True
    cnt = 0
    for n in range(2, 8):
        for t in range(6):
            minus = 1 if t == 5 and n > 2 else 0                       # C=-1 is a centre of charge zero
            rho, z, mu, p, r = rational_point(rg, 2 * n - 2)
            a, b, al, *_ = alf_case(rho, z, mu, p, r, n, rand_C(rg, n, minus), rat(rg) * rg.choice([-1, 1]),
                                    rat(rg), rat(rg) * rg.choice([-1, 1]), F(1))
            ok1 &= a and (al[-1] == 0) == bool(minus)
            ok2 &= b
            cnt += 1
    # n=1: one free soliton and one negative phantom, as two centres with alpha_2=0
    for t in range(5):
        rho, z, mu, p, r = rational_point(rg, 2)
        a, b, al, *_ = alf_case(rho, z, mu, p, r, 2, rand_C(rg, 1) + [F(-1)], rat(rg), rat(rg), rat(rg), F(1))
        ok1 &= a and al[1] == 0
        ok2 &= b
        cnt += 1
    # n=4: the same rational identities at random points modulo a prime
    pts = 0
    while pts < 60:
        x = [Fp(rg.randrange(2, PRIME)) for _ in range(16)]
        rho, z, mu = x[0], x[1], x[2:8]
        p = [z + (m - rho**2 / m) / 2 for m in mu]
        r = [(m + rho**2 / m) / 2 for m in mu]
        a, b, *_ = alf_case(rho, z, mu, p, r, 4, x[8:12], x[12], x[13], x[14], Fp(1))
        ok1 &= a
        ok2 &= b
        pts += 1
    # value quoted in the statement of the problem
    mu = [F(i) for i in range(1, 7)]
    G, _ = soliton(F(1), mu, [F(c) for c in (1, 1, 2, 3, 4, 5)], F(1), F(1))
    ok1 &= G[0][0] == F(64067796, 15363824681) and G[0][0] * G[1][1] - G[0][1]**2 == 1
    # negative controls
    rho, z, mu, p, r = rational_point(rg, 6)
    args = (rho, z, mu, p, r, 4, rand_C(rg, 4), rat(rg), rat(rg), rat(rg), F(1))
    good = alf_case(*args)
    neg = [good[0] and good[1],
           not alf_case(*args, phantom_C=-1)[0],                       # wrong sign of the phantoms
           not alf_case(*args, shift=False)[0],                        # shift of tau left out
           not alf_case(*args, factor=2)[1]]                           # wrong constant in f
    return ok1, ok2, all(neg), cnt, pts


def mp_soliton_from_centres(zi, al, be, ph):
    one = mp.mpf(1)
    h, D = h_D(zi, ph, one)
    sig = [-a * d / (be * x) for a, d, x in zip(al, D, h)]
    return [(s - 1) / (s + 1) for s in sig]


def claim_3(rg):
    """Every four-centre metric with beta/k1>0 is reached, from any admissible pair of phantom positions."""
    one, worst, bad = mp.mpf(1), mp.mpf(0), mp.mpf('inf')
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 10**6, hi * 10**6)) / 10**6
    for case in range(8):
        zi = sorted(q(-9, 9) for _ in range(4))
        al = [q(1, 5) * (1 if case < 2 else rg.choice([-1, 1])) for _ in range(4)]
        be = q(1, 9) * rg.choice([-1, 1])
        k = q(1, 3)
        k1, k2sq = be / k**2, q(1, 3)
        for choice in range(2):
            ph = [q(-9, 9), q(10, 20)]
            C = mp_soliton_from_centres(zi, al, be, ph)
            k0 = k2sq * be**3 / (k1 * constant_alf(4, C, zi, ph, one))
            s0 = sum(ph) - sum(zi)
            for pt in range(3):
                rho, z = q(1, 9), q(-9, 9)
                p = zi + ph
                r = [mp.sqrt(rho**2 + (z - x)**2) for x in p]
                mu = [a - (z - x) for a, x in zip(r, p)]
                Gs, fs = soliton(rho, mu, C + [one, one], k0, one)
                W, a, fc = centres(rho, z, zi, r[:4], al, be, k1, k2sq)
                Gc = gram(W, a, rho, ((k, -k * s0), (0 * one, -1 / k)))
                size = max(abs(x) for row in Gc for x in row)
                worst = max([worst, abs(fs / fc - 1)] + [abs(Gs[i][j] - Gc[i][j]) / size for i in (0, 1) for j in (0, 1)])
                if pt == 0:                                            # negative control: C_1 changed by 1 percent
                    Gx, _ = soliton(rho, mu, [C[0] * mp.mpf('1.01')] + C[1:] + [one, one], k0, one)
                    bad = min(bad, abs(Gx[0][0] / Gc[0][0] - 1))
    return worst < mp.mpf(10)**-30 and bad > mp.mpf(10)**-15, worst, bad


def claim_4(rg):
    ok = True
    # (a) k1 W L = (beta+R)(beta sum alpha/r + sum_{i<j} alpha_i alpha_j (z_i-z_j)^2/(r_i r_j)), exact
    # (b) k0>0 exactly when a patch with G>0 has f>0, exact.  (c) beta/k1<0 gives minus a soliton metric, exact
    seen = set()
    for t in range(60):
        rho, z, mu, p, r = rational_point(rg, 6)
        C, be, k, k0 = rand_C(rg, 4), rat(rg) * rg.choice([-1, 1]), rat(rg), rat(rg) * rg.choice([-1, 1])
        a, b, al, W, Gs, fs = alf_case(rho, z, mu, p, r, 4, C, be, k, k0, F(1))
        zi, k1 = p[:4], be / k**2
        L = (rho * sum(x / y for x, y in zip(al, r)))**2 + sum(x * (z - q) / y for x, q, y in zip(al, zi, r))**2
        rhs = (be + sum(x * y for x, y in zip(al, r))) * (be * sum(x / y for x, y in zip(al, r)) + sum(
            al[i] * al[j] * (zi[i] - zi[j])**2 / (r[i] * r[j]) for i in range(4) for j in range(i)))
        ok &= a and b and k1 * W * L == rhs and (Gs[0][0] > 0) == (W > 0)
        if W > 0:
            ok &= (fs > 0) == (k0 > 0)
        seen.add((W > 0, k0 > 0))
        W2, a2, f2 = centres(rho, z, zi, r[:4], al, be, -k1, F(1))
        W1, a1, f1 = centres(rho, z, zi, r[:4], al, be, k1, F(1))
        I2 = ((F(1), F(0)), (F(0), F(1)))
        ok &= gram(W2, a2, rho, I2) == [[-x for x in row] for row in gram(W1, a1, rho, I2)] and f2 == -f1
    ok &= len(seen) == 4
    # (d) range of C for global positivity, tested on random points. (e) limits of W at a centre and at infinity
    one = mp.mpf(1)
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 10**6, hi * 10**6)) / 10**6
    worst = mp.mpf(0)
    for t in range(12):
        zi, ph = sorted(q(-9, 9) for _ in range(4)), [q(-9, 9), q(-9, 9)]
        h, D = h_D(zi, ph, one)
        inside = [abs(x) for x in (q(0, 1) * mp.mpf('0.99') for _ in range(4))]
        # (1+C)/(1-C) > 0 exactly for |C|<1, so condition (P) is |C_k|<1 if h_k D'_k<0 and |C_k|>1 if h_k D'_k>0
        C = [c if x * d < 0 else 1 / (c + mp.mpf('0.001')) for c, x, d in zip(inside, h, D)]
        for flip in (None, rg.randrange(4)):
            if flip is not None:
                C[flip] = 1 / C[flip]
            al = [-h[i] * (1 + C[i]) / ((1 - C[i]) * D[i]) for i in range(4)]
            def Wat(rho, z):
                r = [mp.sqrt(rho**2 + (z - x)**2) for x in zi]
                return centres(rho, z, zi, r, al, one, one, one)[0]
            if flip is None:
                ok &= all(a > 0 for a in al) and all(Wat(q(1, 9) / 3, q(-9, 9)) > 0 for _ in range(20))
            else:
                ok &= al[flip] < 0 and Wat(mp.mpf(10)**-20, zi[flip]) < 0
                Fk = 1 + sum(al[j] * abs(zi[flip] - zi[j]) for j in range(4))
                # near the centre k1 W L rho -> alpha_k F_k^2
                r = [mp.sqrt(mp.mpf(10)**-40 + (zi[flip] - x)**2) for x in zi]
                WL = centres(mp.mpf(10)**-20, zi[flip], zi, r, al, one, one, one)[2]
                worst = max(worst, abs(WL * mp.mpf(10)**-20 / (al[flip] * Fk**2) - 1))
            far = Wat(mp.mpf(10)**15, mp.mpf(0))
            worst = max(worst, abs(far - 1))
    return ok and worst < mp.mpf(10)**-6, worst


def ale_case(rho, z, mu, p, r, n, C, k0, one, factor=1, extra=0):
    """2n-3 solitons with n-3 positive phantoms against the n-centre metric with beta=0, k1=1."""
    zi, ph = p[:n], p[n:]
    h, D = h_D(zi, ph, one)
    al = [h[i] * (1 + C[i]) / ((1 - C[i]) * D[i]) for i in range(n)]
    al[0] = al[0] + extra
    k2sq = factor * k0 * (one * 2)**(2 * (n - 2)**2 - 3) * prod(((1 - c)**2 for c in C), one) * vand2(zi, one) * vand2(ph, one)
    Gs, fs = soliton(rho, mu, list(C) + [one] * (n - 3), k0, one)
    W, a, fc = centres(rho, z, zi, r[:n], al, one * 0, one, k2sq)
    # sqrt(2) tau4 = tau - phi, sqrt(2) phi4 = -(tau + phi)
    Gc = [[x / 2 for x in row] for row in gram(W, a, rho, ((one, -one), (-one, -one)))]
    okd = Gs[0][0] * Gs[1][1] - Gs[0][1] * Gs[1][0] == rho**2
    return okd and all(Gs[i][j] == Gc[i][j] for i in (0, 1) for j in (0, 1)), fs == fc, al


def claim_5(rg):
    ok, cnt = True, 0
    for n in range(3, 8):
        for t in range(6):
            rho, z, mu, p, r = rational_point(rg, 2 * n - 3)
            minus = 1 if t == 5 or (n == 3 and t > 2) else 0           # n=3 with C_3=-1 is the case of two centres
            a, b, al = ale_case(rho, z, mu, p, r, n, rand_C(rg, n, minus), rat(rg) * rg.choice([-1, 1]), F(1))
            ok &= a and b and (al[-1] == 0) == bool(minus)
            cnt += 1
    rho, z, mu, p, r = rational_point(rg, 5)
    args = (rho, z, mu, p, r, 4, rand_C(rg, 4), rat(rg), F(1))
    neg = ale_case(*args)[0] and not ale_case(*args, extra=F(1, 100))[0] and not ale_case(*args, factor=2)[1]
    return ok and neg, cnt


def main():
    rg = random.Random(91568)
    res = []

    def line(k, ok, text):
        res.append(ok)
        print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

    ok1, ok2, neg, cnt, pts = claim_1_2(rg)
    line(1, ok1, f"G agrees exactly, with the stated map and shift, in {cnt} random rational cases (n=1..7) and at {pts} "
                 "random points modulo 2^61-1 (n=4). The value of G_11 quoted in the problem is reproduced")
    line(2, ok2, "f agrees exactly, with the stated constant, in the same cases")
    ok3, worst, bad = claim_3(rg)
    line(3, ok3, "8 random real four-centre metrics (two sign classes), each from 2 choices of phantom positions: "
                 f"largest relative error {mp.nstr(worst, 3)} (limit 1e-30)")
    ok4, w4 = claim_4(rg)
    line(4, ok4, "sign of k0, minus sign for beta/k1<0 and factorised W L exact in 60 cases. Range of C for W>0 tested on random "
                 f"points, limits of W to {mp.nstr(w4, 3)} (limit 1e-6)")
    ok5, c5 = claim_5(rg)
    line(5, ok5, f"beta=0: G and f agree exactly in {c5} random rational cases (n=3..7, some with a centre of charge zero)")
    print(f"NEGATIVE CONTROLS: {'PASS' if neg else 'FAIL'}  wrong phantom sign, missing shift and wrong constant are all detected")
    res.append(neg)
    print("The proofs for all parameters are in proof.md. This program tests instances.")
    return 0 if all(res) else 1


if __name__ == "__main__":
    sys.exit(main())
E
cd out; time python3 -I verify.py > check_output.txt; echo rc=$?; cat check_output.txt

description:
Write the checker and run it
````

### TOOL RESULT  2026-12-31T09:25:06

````
real	0m0.920s
user	0m0.895s
sys	0m0.024s
rc=1
CLAIM 1: PASS  G agrees exactly, with the stated map and shift, in 41 random rational cases (n=1..7) and at 60 random points modulo 2^61-1 (n=4). The value of G_11 quoted in the problem is reproduced
CLAIM 2: PASS  f agrees exactly, with the stated constant, in the same cases
CLAIM 3: PASS  8 random real four-centre metrics (two sign classes), each from 2 choices of phantom positions: largest relative error 2.42e-35 (limit 1e-30)
CLAIM 4: FAIL  sign of k0, minus sign for beta/k1<0 and factorised W L exact in 60 cases. Range of C for W>0 tested on random points, limits of W to 2.57e-13 (limit 1e-6)
CLAIM 5: PASS  beta=0: G and f agree exactly in 30 random rational cases (n=3..7, some with a centre of charge zero)
NEGATIVE CONTROLS: PASS  wrong phantom sign, missing shift and wrong constant are all detected
The proofs for all parameters are in proof.md. This program tests instances.
````

## ASSISTANT  2026-12-31T09:25:11

Claims 1, 2, 3 and 5 pass in under a second. Claim 4 fails, so I need to find out whether the test or the statement is wrong.

### TOOL CALL Bash  2026-12-31T09:25:13

````
command:
cd /WORK; cat > dbg.py <<'E'
import sys,random
src=open(sys.argv[1]).read().split('def main')[0]
src=src.replace("    ok &= len(seen) == 4\n","    print('part abc',ok,seen)\n    ok &= len(seen) == 4\n")
src=src.replace("            if flip is None:\n","            print(t,flip,[mp.nstr(a,4) for a in al],ok)\n            if flip is None:\n")
exec(compile(src,'v','exec'))
rg=random.Random(91568); claim_1_2(rg); claim_3(rg); print(claim_4(rg))
E
python3 -I dbg.py out/verify.py | cut -c1-150

description:
Locate which part of claim 4 fails
````

### TOOL RESULT  2026-12-31T09:25:14

````
part abc False {(True, False), (False, True), (True, True), (False, False)}
0 None ['0.5658', '0.01453', '0.4557', '1.675'] False
0 3 ['0.5658', '0.01453', '0.4557', '-1.675'] False
1 None ['0.1609', '3.989', '5.672', '21.79'] False
1 2 ['0.1609', '3.989', '-5.672', '21.79'] False
2 None ['0.02872', '0.1344', '0.03261', '0.2314'] False
2 3 ['0.02872', '0.1344', '0.03261', '-0.2314'] False
3 None ['0.08449', '0.508', '0.3796', '0.1015'] False
3 1 ['0.08449', '-0.508', '0.3796', '0.1015'] False
4 None ['0.05707', '0.336', '0.3187', '1.349'] False
4 1 ['0.05707', '-0.336', '0.3187', '1.349'] False
5 None ['3.516', '0.7271', '0.3737', '0.003143'] False
5 3 ['3.516', '0.7271', '0.3737', '-0.003143'] False
6 None ['2.404', '5.949', '0.8267', '0.03279'] False
6 1 ['2.404', '-5.949', '0.8267', '0.03279'] False
7 None ['0.07015', '1.301', '5.515', '7.858'] False
7 2 ['0.07015', '1.301', '-5.515', '7.858'] False
8 None ['0.06083', '0.9034', '0.1644', '0.1563'] False
8 1 ['0.06083', '-0.9034', '0.1644', '0.1563'] False
9 None ['0.6616', '0.4571', '0.00555', '0.07521'] False
9 1 ['0.6616', '-0.4571', '0.00555', '0.07521'] False
10 None ['0.0452', '0.004252', '6.745', '0.7002'] False
10 0 ['-0.0452', '0.004252', '6.745', '0.7002'] False
11 None ['0.02404', '0.01208', '3.803', '0.499'] False
11 1 ['0.02404', '-0.01208', '3.803', '0.499'] False
(False, mpf('0.00000000000025665352235938014995876536987490127780093908068423219'))
````

### TOOL CALL Bash  2026-12-31T09:25:27

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
old="""        I2 = ((F(1), F(0)), (F(0), F(1)))
        ok &= gram(W2, a2, rho, I2) == [[-x for x in row] for row in gram(W1, a1, rho, I2)] and f2 == -f1
"""
new="""        I2, J2 = ((F(1), F(0)), (F(0), F(1))), ((F(1), F(0)), (F(0), F(-1)))
        minus = [[-x for x in row] for row in gram(W1, a1, rho, I2)]
        ok &= gram(W2, a2, rho, J2) == minus and f2 == -f1             # phi -> -phi is needed
        ok &= a1 == 0 or gram(W2, a2, rho, I2) != minus
"""
assert old in s; s=s.replace(old,new)
s=s.replace("(c) beta/k1<0 gives minus a soliton metric, exact","(c) beta/k1<0 gives minus a soliton metric with phi reversed, exact")
s=s.replace("    # (b) k0>0 exactly when a patch with G>0 has f>0, exact.  (c)","    # (b) k0>0 exactly when a patch with G>0 has f>0, exact.\n    # (c)")
open(p,'w').write(s)
E
cd out; python3 -I verify.py > check_output.txt; echo rc=$?; cut -c1-230 check_output.txt
cat >> ../notes.md <<'E'
10:4x verify.py runs in 1 s. First run: claim 4 failed. Cause: k1->-k1 also flips a, so g(-k1)=-g(k1) only after phi->-phi. Test and wording corrected.
E
cd ..; cat > multi.py <<'E'
import sys,random
exec(compile(open(sys.argv[1]).read().split('def main')[0],'v','exec'))
bad=0
for s in range(int(sys.argv[2]),int(sys.argv[2])+15):
    rg=random.Random(s); a=claim_1_2(rg)[:3]; b=claim_3(rg)[0]; c=claim_4(rg)[0]; d=claim_5(rg)[0]
    if not(all(a) and b and c and d): bad+=1; print(s,a,b,c,d)
print('seeds from',sys.argv[2],'bad',bad)
E
for i in 1000 2000 3000 4000 5000 6000; do OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i & done; wait

description:
Fix the reflection in claim 4, rerun, and stress test 90 seeds in parallel
````

### TOOL RESULT  2026-12-31T09:25:41

````
rc=0
CLAIM 1: PASS  G agrees exactly, with the stated map and shift, in 41 random rational cases (n=1..7) and at 60 random points modulo 2^61-1 (n=4). The value of G_11 quoted in the problem is reproduced
CLAIM 2: PASS  f agrees exactly, with the stated constant, in the same cases
CLAIM 3: PASS  8 random real four-centre metrics (two sign classes), each from 2 choices of phantom positions: largest relative error 2.42e-35 (limit 1e-30)
CLAIM 4: PASS  sign of k0, minus sign for beta/k1<0 and factorised W L exact in 60 cases. Range of C for W>0 tested on random points, limits of W to 2.57e-13 (limit 1e-6)
CLAIM 5: PASS  beta=0: G and f agree exactly in 30 random rational cases (n=3..7, some with a centre of charge zero)
NEGATIVE CONTROLS: PASS  wrong phantom sign, missing shift and wrong constant are all detected
The proofs for all parameters are in proof.md. This program tests instances.
3012 (True, True, True) False True True
seeds from 3000 bad 1
seeds from 4000 bad 0
seeds from 5000 bad 0
seeds from 2000 bad 0
seeds from 6000 bad 0
seeds from 1000 bad 0
[1]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[2]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[3]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[4]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[5]-  Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[6]+  Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
````

## ASSISTANT  2026-12-31T09:25:44

There's one outlier in 90 seeds, claim 3 at seed 3012. I'll look into it, and check the proof's intermediate lemmas numerically at the same time.

### TOOL CALL Bash  2026-12-31T09:25:54

````
command:
cd /WORK; cat > dbg2.py <<'E'
import sys,random
src=open(sys.argv[1]).read().split('def main')[0]
exec(compile(src,'v','exec'))
rg=random.Random(3012); claim_1_2(rg); st=rg.getstate(); print([str(x)[:12] for x in claim_3(rg)])
src2=src.replace("                if pt == 0:","                if abs(Gs[0][0]-Gc[0][0])/size>1e-32: print('bad', [mp.nstr(x,5) for x in (W,a,rho,z,*al,be,*C,*zi,*ph)])\n                if pt == 0:")
exec(compile(src2,'v','exec')); rg.setstate(st); claim_3(rg)
E
python3 -I dbg2.py out/verify.py & 
cat > lem.py <<'E'
# lemma level checks, exact: S_j, solution of the linear system, V(0), V_N, U_{N-1}, det A constants, kernel statement
import sys,random
exec(compile(open(sys.argv[1]).read().split('def main')[0],'v','exec'))
rg=random.Random(5); one=F(1)
def cau(X,Y): return inverse_and_det([[1/(1+x*y) for y in Y] for x in X],one)[1] if X else one
bad=0
for n in range(2,8):
  for ale in (0,1):
    if ale and n<3: continue
    m=n-3 if ale else n-2; N=n+m
    for t in range(4):
        rho,z,mu,p,r=rational_point(rg,N); y=[x/rho for x in mu]; zi,ph=p[:n],p[n:]; h,D=h_D(zi,ph,one)
        C=rand_C(rg,n,1 if t==3 else 0); sg=[(1+c)/(1-c) for c in C]; be=rat(rg)*rg.choice([1,-1])
        al=[(1 if ale else -be)*s*a/d for s,a,d in zip(sg,h,D)]
        CC=C+[one]*m; A=[[(1-CC[i]*CC[j])/(1+y[i]*y[j]) for j in range(N)] for i in range(N)]
        S=lambda j: sum(al[k]*(y[k]**j-(-1/y[k])**j*y[k]**2)/(1+y[k]**2) for k in range(n))
        Rr=sum(a*b for a,b in zip(al,r)); T=rho*sum(a/b for a,b in zip(al,r)); Z=sum(a*(z-q)/b for a,q,b in zip(al,zi,r)); Q=sum(a*(z-q)*b for a,q,b in zip(al,zi,r)); L=T*T+Z*Z
        chk=[S(0)==Z,S(1)==T,S(2)==-Z,S(3)==2*Rr/rho-T,S(-1)==2*Rr/rho-T,S(4)==Z-4*Q/rho**2,S(-2)==4*Q/rho**2-Z]
        dA=inverse_and_det(A,one)[1]; pc=prod((1-c)**2 for c in C)
        if not ale:
            J=[y[0]]+y[n:]; K=y[1:n]
            chk.append(dA==pc*(-1)**(n-1)*(D[0]/(2*be*h[0]))**2*cau(J,K)**2*L)
        else:
            Jm=[y[0]]+y[n:]; K=y[2:n]; Om=Rr*(Rr*T/rho-L)
            c=F(1,4)*cau(Jm,K)**2*prod((y[1]-y[i])/(1+y[1]*y[i]) for i in range(N) if i!=1)/(1+y[1]**2)
            chk.append(dA==pc*c*r[1]*D[0]**2*D[1]/(h[0]**2*h[1]*(zi[0]-zi[1])**2)*Om)
        if not all(chk): bad+=1; print(n,ale,t,chk)
print('lemma failures',bad)
E
python3 -I lem.py out/verify.py; wait

description:
Diagnose the outlier seed and check the lemmas exactly
````

### TOOL RESULT  2026-12-31T09:25:55

````
lemma failures 0
['False', '4.0859180978', '0.0000000646']
bad ['16.569', '3.3083', '1.0699', '-8.5721', '3.9527', '2.6952', '4.4823', '4.2542', '8.9144', '-0.12322', '-1.1831', '-0.71696', '1.0564', '1.5698', '6.6363', '7.2591', '8.3003', '8.3162', '17.905']
[1]+  Done                    python3 -I dbg2.py out/verify.py
````

## ASSISTANT  2026-12-31T09:26:00

The lemmas hold exactly, but an error of order 4 at one point is not rounding noise. I need the cause before I go on.

### TOOL CALL Bash  2026-12-31T09:26:07

````
command:
cd /WORK; cat > dbg3.py <<'E'
import sys,random
src=open(sys.argv[1]).read().split('def main')[0]
src=src.replace("                if pt == 0:","                rec.append((zi,al,be,k,k1,k2sq,ph,rho,z,[[mp.nstr(Gs[i][j]/Gc[i][j]-1,3) for i in (0,1)] for j in (0,1)],mp.nstr(fs/fc-1,3)))\n                if pt == 0:")
rec=[]
exec(compile(src,'v','exec'))
rg=random.Random(3012); claim_1_2(rg); claim_3(rg)
for n,x in enumerate(rec):
    if any(abs(mp.mpf(v))>1e-30 for row in x[9] for v in row) or abs(mp.mpf(x[10]))>1e-30: print(n,x[9],x[10]); keep=x
zi,al,be,k,k1,k2sq,ph,rho,z=keep[:9]
print([mp.nstr(v,20) for v in zi+ph+[rho,z]])
for dps in (30,50,80,120):
    mp.mp.dps=dps; one=mp.mpf(1)
    C=mp_soliton_from_centres(zi,al,be,ph)+[one,one]; p=zi+ph; r=[mp.sqrt(rho**2+(z-x)**2) for x in p]; mu=[a-(z-x) for a,x in zip(r,p)]
    Gs,fs=soliton(rho,mu,C,one,one); W,a,fc=centres(rho,z,zi,r[:4],al,be,be,one)
    y=[m/rho for m in mu]
    A=[[(1-C[i]*C[j])/(1+y[i]*y[j]) for j in range(6)] for i in range(6)]; K=[[(1+C[i]*C[j]*y[i]*y[j])/(1+y[i]*y[j]) for j in range(6)] for i in range(6)]
    print(dps,mp.nstr(Gs[0][0]*W,20),mp.nstr(Gs[0][1]/Gs[0][0]+a+sum(ph)-sum(zi),8),'detA',mp.nstr(mp.det(mp.matrix(A)),8),'detK',mp.nstr(mp.det(mp.matrix(K)),8),mp.nstr(mp.det(mp.matrix(K))/mp.det(mp.matrix(A)),8), 'y',[mp.nstr(v,4) for v in y])
E
python3 -I dbg3.py out/verify.py

description:
Reproduce the outlier at several precisions
````

### TOOL RESULT  2026-12-31T09:26:07

````
8 [['-5.65e-28', '-1.06e-29'], ['4.02e-30', '-3.92e-32']] -1.56e-36
34 [['-5.1e-29', '-8.21e-33'], ['7.18e-34', '-2.79e-36']] 3.96e-38
['-6.194279', '6.846093', '6.852477', '8.470878', '6.468788', '15.290352', '1.60062', '-8.968857']
30 1.0000000007133423637 1.9211771e-7 detA -1.6586002e-38 detK -4.3044621e-29 2.5952379e+9 y ['3.735', '19.81', '19.82', '21.84', '19.34', '30.35']
50 1.0 -1.3718307e-26 detA -1.6586002e-38 detK -4.3044621e-29 2.5952379e+9 y ['3.735', '19.81', '19.82', '21.84', '19.34', '30.35']
80 1.0 -3.66801e-57 detA -1.6586002e-38 detK -4.3044621e-29 2.5952379e+9 y ['3.735', '19.81', '19.82', '21.84', '19.34', '30.35']
120 1.0 1.9990207e-96 detA -1.6586002e-38 detK -4.3044621e-29 2.5952379e+9 y ['3.735', '19.81', '19.82', '21.84', '19.34', '30.35']
````

### TOOL CALL Bash  2026-12-31T09:26:15

````
command:
cd /WORK; sed -i 's/^mp.mp.dps = 50/mp.mp.dps = 80/; s/use mpmath with 50 digits/use mpmath with 80 digits/' out/verify.py
for i in 1000 2000 3000 4000 5000 6000 7000 8000 9000 10000; do OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i & done; wait
cp lem.py out/src/lemma_checks.py; sed -i '1s/.*/# Exact checks of the lemmas of proof.md. Run from out\/: python3 -I src\/lemma_checks.py verify.py/' out/src/lemma_checks.py
cd out; python3 -I src/lemma_checks.py verify.py | tee runs/lemma_checks.txt; (time python3 -I verify.py) > check_output.txt 2> ../t.log; echo rc=$?; grep real ../t.log; cut -c1-120 check_output.txt; grep worst -n check_output.txt; grep -o "error [^ ]*\|to [0-9.e-]* (" check_output.txt
echo "10:5x seed 3012 outlier was rounding (close centres). dps 80 now. lemma checks exact pass (out/src/lemma_checks.py)." >> ../notes.md

description:
Raise precision, rerun 150 seeds in parallel, and regenerate output
````

### TOOL RESULT  2026-12-31T09:26:29

````
seeds from 3000 bad 0
seeds from 5000 bad 0
seeds from 10000 bad 0
seeds from 6000 bad 0
seeds from 9000 bad 0
seeds from 1000 bad 0
seeds from 7000 bad 0
seeds from 4000 bad 0
[1]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[3]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[5]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[6]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[9]-  Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[10]+  Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
seeds from 2000 bad 0
[2]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[4]   Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
[7]-  Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
seeds from 8000 bad 0
[8]+  Done                    OMP_NUM_THREADS=1 python3 -I multi.py out/verify.py $i
lemma failures 0
rc=0
real	0m0.938s
CLAIM 1: PASS  G agrees exactly, with the stated map and shift, in 41 random rational cases (n=1..7) and at 60 random po
CLAIM 2: PASS  f agrees exactly, with the stated constant, in the same cases
CLAIM 3: PASS  8 random real four-centre metrics (two sign classes), each from 2 choices of phantom positions: largest r
CLAIM 4: PASS  sign of k0, minus sign for beta/k1<0 and factorised W L exact in 60 cases. Range of C for W>0 tested on r
CLAIM 5: PASS  beta=0: G and f agree exactly in 30 random rational cases (n=3..7, some with a centre of charge zero)
NEGATIVE CONTROLS: PASS  wrong phantom sign, missing shift and wrong constant are all detected
The proofs for all parameters are in proof.md. This program tests instances.
error 4.14e-65
to 2.57e-13 (
````

## ASSISTANT  2026-12-31T09:26:44

The checker is stable across 150 seeds and all the lemma constants are exact. Now the full written proof.

### TOOL CALL Bash  2026-12-31T09:27:02

````
command:
cd /WORK/out; cat > proof.md <<'E'
# The n-centre Ricci-flat metrics are the flat-seed solitons with n-2 positive phantom solitons

The question is the case $n=4$. The proof is the same for all $n\ge 2$, so it is written for general $n$. It is algebraic. Nothing in it is numerical, and no uniqueness theorem or field equation is used.

References: [C26] = Y. Chen, arXiv:2608.14410. [C16] = Y. Chen, arXiv:1512.00032. [ADN] = Andersson, Dahl, Nilsson, arXiv:2610.41875. [LS] = Li, Sun, arXiv:2507.15284.

## 0. Notation and results

Always $\rho>0$. All parameters are real.

**Centres.** $z_1,\dots,z_n$ are distinct, $r_k=\sqrt{\rho^2+(z-z_k)^2}$ and
$$w=-\beta-\sum_k\alpha_kr_k,\quad B=2\beta z+\sum_k\alpha_k(z-z_k)r_k,\quad L=w_\rho^2+w_z^2,$$
$$W=\frac{w}{k_1}\Bigl(1-\frac{ww_\rho}{\rho L}\Bigr),\quad a=\frac{B+w^2w_z/L}{k_1},\quad g=W^{-1}(d\tau+a\,d\phi)^2+W\rho^2d\phi^2+k_2^2WL(d\rho^2+dz^2).$$
We write $g_{\rm c}(z_k,\alpha_k,\beta,k_1,k_2)$ for this metric. We allow $\alpha_k=0$. Such a centre is absent from the metric.

**Solitons, even number.** $p_1,\dots,p_N$ are distinct, $N$ is even, $\mu_i=\sqrt{\rho^2+(z-p_i)^2}-(z-p_i)$, $P=\prod\mu_i$, $R_{ij}=\rho^2+\mu_i\mu_j$, and ([C16], section 3.1)
$$\Gamma_{ij}=\frac{\rho^2+C_iC_j\mu_i\mu_j}{\mu_i\mu_jR_{ij}},\quad v_i=(C_i,\rho^2/\mu_i)^T,\quad G=(i\rho)^{-N}P\Bigl[\mathrm{diag}(1,\rho^2)-\sum_{i,j}\frac{(\Gamma^{-1})_{ij}}{\mu_i\mu_j}v_iv_j^T\Bigr],$$
$$f=k_0\rho^{-N^2/2}P^{3-N}\det\Gamma\prod_{i<j}R_{ij}^2 .$$
For $N=6$ this is the formula of the question.

**Data of the map.** Let $n\ge2$, $m=n-2$, $N=n+m=2n-2$. The poles are $p_k=z_k$ for $k\le n$ and $m$ phantoms $q_1,\dots,q_m$ with $C=+1$. Put
$$h_k=\prod_{j=1}^m(z_k-q_j),\quad D'_k=\prod_{l\ne k}(z_k-z_l),\quad \sigma_k=\frac{1+C_k}{1-C_k},\quad s_0=\sum_jq_j-\sum_kz_k,$$
$$V_z=\prod_{k<l}(z_k-z_l),\quad V_q=\prod_{i<j}(q_i-q_j).$$
Here $C_k\ne1$ is real for $k\le n$. The map is
$$\boxed{\ \alpha_k=-\beta\,\frac{h_k}{D'_k}\,\frac{1+C_k}{1-C_k}\quad(k=1,\dots,n)\ }\tag{1}$$
So $\alpha_k=0$ exactly when $C_k=-1$. For $n=4$ this reads $\alpha_k=-\beta\dfrac{(z_k-p_5)(z_k-p_6)(1+C_k)}{(1-C_k)\prod_{l\ne k}(z_k-z_l)}$.

**Theorem 1 (identity of the metrics).** Let $n\ge2$, let $\beta/k_1=\kappa^2>0$ with $\kappa>0$, and let $\alpha_k$ be given by (1). At a point with $\rho>0$ the matrix $\Gamma$ is invertible if and only if $L\ne0$ and $W\ne0$. At every such point the soliton metric in $(\tau,\phi,\rho,z)$ equals $g_{\rm c}$ in $(\tau_4,\phi_4,\rho,z)$, where
$$\tau_4=\kappa(\tau-s_0\phi),\quad \phi_4=-\phi/\kappa,\tag{2}$$
$$k_2^2=k_0\,\frac{k_1}{\beta^3}\,2^{2(n^2-3n+1)}\prod_k(1-C_k)^2\,V_z^2V_q^2 .\tag{3}$$
The coordinates $(\rho,z)$ are the same on both sides, so the Jacobian on the base is 1. For $n=4$ the power of 2 is $2^{10}$. For $k_1=\beta$ we have $\kappa=1$. If $k_0<0$, then (3) is read as the value of the symbol $k_2^2$ in $f=k_2^2WL$.

**Theorem 2 (domains and redundancy, $n=4$).** Let $\mathcal F$ be the set of four-centre data with $\alpha_k\ne0$, $A=\sum\alpha_k\ne0$, $\beta/k_1>0$, $k_2^2>0$. Let $\mathcal S$ be the set of six-soliton data with $C_5=C_6=1$, $C_k\in\mathbb R\setminus\{1,-1\}$ for $k\le4$, $k_0>0$ and $\sum_k\sigma_kh_k/D'_k\ne0$.

1. For each choice of $\beta,k_1$ with $\beta/k_1>0$ the map (1), (3) sends $\mathcal S$ into $\mathcal F$. Each element of $\mathcal F$ is reached.
2. For given $(z_k,\alpha_k,\beta)$ the solutions are exactly these. The phantom positions $p_5\neq p_6$ are arbitrary real numbers off the $z_k$ with $\beta h_k\ne\alpha_kD'_k$ for $k=1,\dots,4$, and then
$$C_k=\frac{\alpha_kD'_k-\beta h_k}{... }$$
E
python3 -I - <<'E'
# sanity for the inverse formula: sigma=-alpha D/(beta h), C=(sigma-1)/(sigma+1)
import sympy as s
a,D,b,h=s.symbols('a D b h'); sg=-a*D/(b*h); print(s.factor(s.simplify((sg-1)/(sg+1))))
E

description:
Start the proof file and derive the inverse formula symbolically
````

### TOOL RESULT  2026-12-31T09:27:02

````
(D*a + b*h)/(D*a - b*h)
````

## ASSISTANT  2026-12-31T09:27:15

Now the complete proof file.

### TOOL CALL Bash  2026-12-31T09:29:43

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('proof.md').read()
i=s.index("**Theorem 2 (domains")
s=s[:i]
s+=r'''**Theorem 2 (domains and redundancy, $n=4$).** Let $\mathcal F$ be the set of four-centre data with $\alpha_k\ne0$, $A=\sum\alpha_k\ne0$, $\beta/k_1>0$, $k_2^2>0$. Let $\mathcal S$ be the set of six-soliton data with $C_5=C_6=1$, $C_k\in\mathbb R\setminus\{1,-1\}$ for $k\le4$, $k_0>0$ and $\sum_k\sigma_kh_k/D'_k\ne0$.

1. For each $\beta,k_1$ with $\beta/k_1>0$ the map (1), (3) sends $\mathcal S$ into $\mathcal F$. Each element of $\mathcal F$ is reached.
2. For given $(z_k,\alpha_k,\beta)$ the preimages are exactly the following. The phantom positions $p_5\ne p_6$ are any real numbers off the $z_k$ with $\beta h_k\ne\alpha_kD'_k$ for $k=1,\dots,4$, and
$$C_k=\frac{\alpha_kD'_k+\beta h_k}{\alpha_kD'_k-\beta h_k}.\tag{4}$$
So $p_5$ and $p_6$ are two redundant parameters. Moving them changes the soliton metric only by the shear $\tau\to\tau+c\,\phi$ and by the value of $k_0$ in (3).
3. At a point where the metric is defined, $G$ is positive definite if and only if $W>0$. Then $f>0$ if and only if $k_0>0$.
4. Put $F_k=\beta+\sum_j\alpha_j|z_k-z_j|$ and suppose $F_k\ne0$ for all $k$. Then $G$ is positive definite on the whole half-plane $\rho>0$ if and only if $\alpha_k/\beta>0$ for all $k$. In soliton parameters this is $h_kD'_k(1+C_k)/(1-C_k)<0$ for all $k$. Equivalently $|C_k|<1$ where $h_kD'_k<0$ and $|C_k|>1$ where $h_kD'_k>0$.
5. For $\beta/k_1<0$ the metric $g_{\rm c}$ is minus a soliton metric of the class. On its asymptotically locally flat end it is negative definite. It is not equivalent to any element of $\mathcal S$ on any open patch.

**On the branch of the question.** Every $z_k$ is a genuine turning point if and only if $\alpha_kF_k\neq0$ for all $k$. This is (3.139) of [C26], where the determinant of the two adjacent rod directions is $2k_2^2\alpha_kF_k^2/k_1$. The metrics on the two sides are equal, so this condition holds on one side if and only if it holds on the other. The end is asymptotically locally flat with a positive definite metric if and only if $A\ne0$ and $\beta/k_1>0$ (Lemma 8). So $\mathcal F$ and $\mathcal S$, each with $F_k\ne0$, are the two families of the question, and the answer to the question is yes.

**Theorem 3 (the case $\beta=0$).** Let $n\ge3$, $m=n-3$, $N=2n-3$. Take the odd soliton metric of [C16], section 3.2,
$$\Gamma_{ij}=\frac{1-C_iC_j}{R_{ij}},\quad v_i=(C_i,1)^T,\quad G=-(i\rho)^{1-N}P\Bigl[\mathrm{diag}(-1,1)-\sum_{i,j}\frac{(\Gamma^{-1})_{ij}}{\mu_i\mu_j}v_iv_j^T\Bigr],$$
$$f=k_0\rho^{-(N-1)^2/2}P^{2-N}\det\Gamma\prod_{i<j}R_{ij}^2,$$
with poles $z_1,\dots,z_n$, $C_k\neq1$, and $m$ phantoms $q_j$ with $C=+1$. Put $\alpha_k=\sigma_kh_k/D'_k$, $\beta=0$, $k_1=1$. Then $\Gamma$ is invertible if and only if $L\ne0$ and $W\ne0$, and there the soliton metric equals $g_{\rm c}$ with
$$\tau_4=\frac{\tau-\phi}{\sqrt2},\quad\phi_4=-\frac{\tau+\phi}{\sqrt2},\quad k_2^2=k_0\,2^{2(n-2)^2-3}\prod_k(1-C_k)^2\,V_z^2V_q^2 .\tag{5}$$

**Corollary 4 (the conjecture of [C26], section 5.2).** In [C26] the pair $(s,s-s_z)$ stands for $s$ free solitons, $m_1$ positive and $m_2$ negative phantoms, $s_z=m_1-m_2$. For every $n\ge1$ the $n$-centre metrics with $\beta/k_1>0$ are the $(n,2)$ soliton metrics. For every $n\ge2$ the $n$-centre metrics with $\beta=0$ are the $(n,3)$ soliton metrics. All real nonzero $\alpha_k$ are allowed.

## 1. Two lemmas on interpolation

Put $y_i=\mu_i/\rho>0$. From $\mu_i^2+2(z-p_i)\mu_i-\rho^2=0$ we get, with $r_i=\sqrt{\rho^2+(z-p_i)^2}$,
$$z-p_i=\frac{\rho(1-y_i^2)}{2y_i},\quad r_i=\frac{\rho(1+y_i^2)}{2y_i},\quad p_i-p_j=\frac{\rho(y_i-y_j)(1+y_iy_j)}{2y_iy_j}.\tag{6}$$
So distinct $p_i$ give distinct $y_i$. For $\lambda\ne0$ let $p(\lambda)=z+\frac\rho2(\lambda-\lambda^{-1})$. By (6), $p(y_i)=p(-1/y_i)=p_i$, and
$$(\lambda-y_i)(\lambda+1/y_i)=\frac{2\lambda}\rho\,(p(\lambda)-p_i).\tag{7}$$
The **nodes** of a pole $p_k$ are $\nu=y_k$ with sign $\varepsilon=+1$ and $\nu=-1/y_k$ with sign $\varepsilon=-1$. All nodes of all poles are distinct, since $y_i>0$. Put
$$\Delta(\lambda)=\prod_{k\le n}(\lambda-y_k)(\lambda+1/y_k),\quad H(\lambda)=\prod_{j\le m}(\lambda-y_{q_j})(\lambda+1/y_{q_j}).$$
Both are monic, of degree $2n$ and $2m$, with $\Delta(0)=(-1)^n$ and $H(0)=(-1)^m$. By (7), at a node $\nu$ of $z_k$,
$$H(\nu)=\Bigl(\frac{2\nu}\rho\Bigr)^mh_k,\quad\Delta'(\nu)=\Bigl(\frac{2\nu}\rho\Bigr)^nD'_k\,\frac\rho2\Bigl(1+\frac1{\nu^2}\Bigr),\quad\frac{H(\nu)}{\Delta'(\nu)}=\frac{h_k}{D'_k}\Bigl(\frac\rho2\Bigr)^{n-m-1}\frac{\nu^{2-(n-m)}}{1+\nu^2}.\tag{8}$$

**Lemma 1 (sums over nodes).** For real $\alpha_k$ let $S_j=\sum_k\alpha_k\sum_\varepsilon\varepsilon\,\nu^j/(1+\nu^2)$, $R=\sum\alpha_kr_k$, $T=\sum\alpha_k\rho/r_k$, $Z=\sum\alpha_k(z-z_k)/r_k$, $Q=\sum\alpha_k(z-z_k)r_k$. Then
$$S_0=Z,\ S_1=T,\ S_2=-Z,\ S_3=S_{-1}=\frac{2R}\rho-T,\ S_4=Z-\frac{4Q}{\rho^2},\ S_{-2}=\frac{4Q}{\rho^2}-Z.$$
Moreover $w=-\beta-R$, $w_\rho=-T$, $w_z=-Z$, $L=T^2+Z^2$, $B=2\beta z+Q$.

*Proof.* For one pole let $e_j=\sum_\varepsilon\varepsilon\nu^j/(1+\nu^2)$. Then $e_0=\frac1{1+y^2}-\frac{y^2}{1+y^2}=\frac{z-z_k}{r_k}$ and $e_1=\frac{2y}{1+y^2}=\frac\rho{r_k}$ by (6). Also $e_{j+2}+e_j=\sum_\varepsilon\varepsilon\nu^j$. The right side is $0$ for $j=0$, it is $y+1/y=2r_k/\rho$ for $j=\pm1$, it is $y^2-y^{-2}=-4(z-z_k)r_k/\rho^2$ for $j=2$ and the negative of this for $j=-2$. This gives $e_2=-e_0$, $e_3=2r_k/\rho-e_1$, $e_4=-4(z-z_k)r_k/\rho^2+e_0$, $e_{-1}=2r_k/\rho-e_1$, $e_{-2}=4(z-z_k)r_k/\rho^2-e_0$. Sum with weights $\alpha_k$. The other formulas are the definitions. $\square$

**Lemma 2 (partial fractions).** Let $Y$ be a polynomial of degree at most $2n-1$ and $m_j=\sum_\nu\nu^jY(\nu)/\Delta'(\nu)$, the sum over the $2n$ zeros of $\Delta$. Write $\Delta=\lambda^{2n}+\delta\lambda^{2n-1}+\dots$. Then the coefficients of $\lambda^{2n-1},\lambda^{2n-2},\lambda^{2n-3}$ in $Y$ are $m_0$, $m_1+\delta m_0$, and $m_2+\delta m_1$ if $m_0=0$. If $m_0=m_1=0$ then $Y$ has degree at most $2n-3$ with leading coefficient $m_2$. Also $Y(0)=-\Delta(0)\sum_\nu Y(\nu)/(\nu\Delta'(\nu))$. For arbitrary values $Y(\nu)$ there is exactly one such $Y$.

*Proof.* $Y/\Delta=\sum_\nu\frac{Y(\nu)}{\Delta'(\nu)(\lambda-\nu)}=\sum_{j\ge0}m_j\lambda^{-j-1}$ for large $\lambda$. Multiply by $\Delta$. In the third coefficient the further term with $m_0$ is absent when $m_0=0$. The formula for $Y(0)$ is the partial fraction sum at $\lambda=0$. The last sentence is Lagrange interpolation. $\square$

## 2. Even solitons as an interpolation problem

Let $N$ be even. Put $K_{ij}=\rho^2y_iy_j\Gamma_{ij}=\dfrac{1+C_iC_jy_iy_j}{1+y_iy_j}$ and $u_i=1/y_i$. Then $(\Gamma^{-1})_{ij}/(\mu_i\mu_j)=(K^{-1})_{ij}$ and $v_i=(C_i,\rho u_i)^T$. With $\Pi_y=\prod_iy_i$ the prefactor is $(i\rho)^{-N}P=(-1)^{N/2}\Pi_y$. So, if $K$ is invertible and $x=K^{-1}C$,
$$G_{11}=(-1)^{N/2}\Pi_y\,(1-\textstyle\sum_lC_lx_l),\quad G_{12}=-(-1)^{N/2}\Pi_y\,\rho\textstyle\sum_lx_l/y_l.\tag{9}$$

**Determinant of $G$.** By the matrix determinant lemma, $\det[\mathrm{diag}(1,\rho^2)-\sum K^{-1}_{ij}v_iv_j^T]=\rho^2\det(K-CC^T-uu^T)/\det K$. The entries of $K-CC^T-uu^T$ are
$$\frac{1+C_iC_jy_iy_j-(C_iC_j+\frac1{y_iy_j})(1+y_iy_j)}{1+y_iy_j}=-\frac{1+C_iC_jy_iy_j}{y_iy_j(1+y_iy_j)}=-\frac{K_{ij}}{y_iy_j}.$$
So the determinant is $\rho^2\Pi_y^{-2}$ ($N$ is even) and $\det G=\rho^2$.

**Lemma 3.** The formulas
$$U=\Pi\varphi,\quad V=\Pi\,(v_0-\lambda\psi),\quad\Pi=\prod_l(1+\lambda y_l),\quad\varphi=\sum_l\frac{x_l}{1+\lambda y_l},\quad\psi=\sum_l\frac{C_ly_lx_l}{1+\lambda y_l}$$
define a linear bijection between the pairs $(x,v_0)\in\mathbb R^N\times\mathbb R$ with $Kx=v_0C$ and the pairs of polynomials with
$$\deg U\le N-1,\ \deg V\le N,\ U(y_k)=C_kV(y_k),\ V(-1/y_k)=C_kU(-1/y_k)\quad(k=1,\dots,N).\tag{10}$$
Under it $v_0=V(0)$, $V_N=\Pi_y(v_0-\sum C_lx_l)$ and $U_{N-1}=\Pi_y\sum x_l/y_l$, where the index denotes a coefficient.

*Proof.* Since $\frac{1+C_kC_ly_ky_l}{1+y_ky_l}$ is the entry of $K$, $(Kx)_k=\varphi(y_k)+C_ky_k\psi(y_k)$. So $Kx=v_0C$ is $\varphi(y_k)=C_k(v_0-y_k\psi(y_k))$, which is the first condition in (10), as $\Pi(y_k)>0$. The residue of $\varphi$ at $-1/y_l$ is $x_l/y_l$. The residue of $v_0-\lambda\psi$ there is $C_lx_l/y_l$. The values of $U$ and $V$ at $-1/y_l$ are these residues times the same nonzero number $\Pi'(-1/y_l)$, so the second condition holds. Conversely, given (10), define $x_l$ by the residue of $U/\Pi$. This function vanishes at infinity, so it equals $\varphi$. The function $V/\Pi$ has the residues $C_lx_l/y_l$, so $V/\Pi=c+\sum_l\frac{C_lx_l}{1+\lambda y_l}$ with a constant $c$. Since $\lambda\psi=\sum_lC_lx_l-\sum_l\frac{C_lx_l}{1+\lambda y_l}$, this is $v_0-\lambda\psi$ with $v_0=c+\sum C_lx_l=V(0)$. The two maps are inverse to each other. The coefficients follow from the limits $\lambda\to\infty$ of $v_0-\lambda\psi$ and $\lambda\varphi$, since $\Pi$ has leading coefficient $\Pi_y$. $\square$

Put $X=V-U$ and $Y=V+U$. Then (10) says: $\deg X,\deg Y\le N$, the coefficients $X_N=Y_N$ agree, and
$$(1+C_k)X(\nu)=\varepsilon(1-C_k)Y(\nu)\quad\text{at both nodes of each pole}.\tag{11}$$
Indeed $(1+C)(V-U)-(1-C)(V+U)=2(CV-U)$ and $(1+C)(V-U)+(1-C)(V+U)=2(V-CU)$. At a phantom with $C=1$, (11) is $X(\nu)=0$. At a pole with $C_k\ne1$, (11) is $Y(\nu)=\varepsilon\sigma_kX(\nu)$.

## 3. Proof of Theorem 1, the matrix G

Let $n\ge2$, $m=n-2$, $N=2n-2$. The phantom conditions say that $H$ divides $X$. As $\deg X\le N=2m+2$, $X=H\cdot(x_0+x_1\lambda+x_2\lambda^2)$. By (8) with $n-m=2$ and by (1), at a node of $z_k$
$$\frac{Y(\nu)}{\Delta'(\nu)}=\varepsilon\sigma_k\frac{h_k}{D'_k}\,\frac\rho2\,\frac{x_0+x_1\nu+x_2\nu^2}{1+\nu^2}=-\frac{\rho}{2\beta}\,\alpha_k\,\varepsilon\,\frac{x_0+x_1\nu+x_2\nu^2}{1+\nu^2}.$$
Hence $m_j=-\frac\rho{2\beta}(x_0S_j+x_1S_{j+1}+x_2S_{j+2})$ in Lemma 2. The values $Y(\nu)$ determine $Y$ with degree at most $2n-1$. The remaining conditions are $\deg Y\le N=2n-2$ and $Y_N=X_N=x_2$, that is $m_0=0$ and $m_1=x_2$. With Lemma 1 and $d=x_0-x_2$ they are
$$dZ+x_1T=0,\qquad dT-x_1Z+\frac{2Rx_2}\rho=-\frac{2\beta x_2}\rho,\ \text{ that is }\ dT-x_1Z=\frac{2x_2w}\rho.\tag{12}$$
So the solutions of (10) correspond exactly to the solutions $(x_0,x_1,x_2)$ of (12).

*The value $V(0)$.* $X(0)=(-1)^mx_0=(-1)^nx_0$. By Lemma 2 and Lemma 1,
$$Y(0)=(-1)^n\frac\rho{2\beta}(x_0S_{-1}+x_1S_0+x_2S_1)=(-1)^n\frac\rho{2\beta}\Bigl(\frac{2Rx_0}\rho-(dT-x_1Z)\Bigr)=(-1)^n\frac{Rx_0-x_2w}\beta.$$
Since $\beta+R=-w$,
$$V(0)=\tfrac12(X(0)+Y(0))=(-1)^{n+1}\frac{w\,(x_0+x_2)}{2\beta}.\tag{13}$$

*When $K$ is invertible.* By Lemma 3, $K$ is invertible if and only if the only solution of (12) with $V(0)=0$ is zero.
Suppose $L\ne0$. Then (12) gives
$$d=\frac{2x_2wT}{\rho L},\quad x_1=-\frac{2x_2wZ}{\rho L},\quad V(0)=(-1)^{n+1}x_2\,\frac w\beta\Bigl(1+\frac{wT}{\rho L}\Bigr)=(-1)^{n+1}x_2\,\frac{k_1W}\beta.\tag{14}$$
All solutions are multiples of one, with $x_2$ as the factor. So $K$ is invertible if and only if $W\ne0$.
Suppose $L=0$. Then $T=Z=0$ and (12) is $x_2w=0$. So $(0,1,0)$ is a nonzero solution with $V(0)=0$, and $K$ is not invertible. This proves the statement on $\Gamma$ in Theorem 1.

*The entry $G_{11}$.* Let $K$ be invertible and normalise $V(0)=1$. By (9) and Lemma 3, $G_{11}=(-1)^{N/2}V_N=(-1)^{n-1}V_N$, and $V_N=\frac12(X_N+Y_N)=x_2$. By (14)
$$G_{11}=\frac\beta{k_1W}=\frac{\kappa^2}W.\tag{15}$$

*The entry $G_{12}$.* By (9) and Lemma 3, $G_{12}/G_{11}=-\rho U_{N-1}/V_N$ and $U_{N-1}=\frac12(Y_{N-1}-X_{N-1})$. By (6), $H=\lambda^{2m}+\frac2\rho\sum_j(z-q_j)\lambda^{2m-1}+\dots$ and $\delta=\frac2\rho\sum_k(z-z_k)$. So $X_{N-1}=x_1+\frac{2x_2}\rho\sum_j(z-q_j)$ and $Y_{N-1}=m_2+\delta x_2$ with
$$m_2=-\frac\rho{2\beta}(x_0S_2+x_1S_3+x_2S_4)=-\frac\rho{2\beta}\Bigl(-(dZ+x_1T)+\frac{2Rx_1}\rho-\frac{4Qx_2}{\rho^2}\Bigr)=-\frac{Rx_1}\beta+\frac{2Qx_2}{\beta\rho}.$$
There are $n$ centres and $n-2$ phantoms, so $\sum_k(z-z_k)-\sum_j(z-q_j)=2z+s_0$. Hence
$$U_{N-1}=\frac12\Bigl[\frac{wx_1}\beta+\frac{2Qx_2}{\beta\rho}+\frac{2x_2}\rho(2z+s_0)\Bigr]=\frac{x_2}{\beta\rho}\Bigl[\frac{w^2w_z}L+Q+2\beta z+\beta s_0\Bigr]=\frac{x_2}{\beta\rho}(k_1a+\beta s_0),$$
where (14) and $Z=-w_z$ were used. Therefore
$$\frac{G_{12}}{G_{11}}=-\Bigl(\frac{a}{\kappa^2}+s_0\Bigr).\tag{16}$$

*Comparison.* Both matrices have determinant $\rho^2$, so $G$ is fixed by (15) and (16), and
$$dy^TG\,dy=\frac{\kappa^2}W\Bigl(d\tau-\bigl(\tfrac a{\kappa^2}+s_0\bigr)d\phi\Bigr)^2+\frac{W}{\kappa^2}\rho^2d\phi^2 .$$
With (2), $d\tau_4+a\,d\phi_4=\kappa\bigl(d\tau-s_0d\phi-\frac a{\kappa^2}d\phi\bigr)$ and $d\phi_4^2=d\phi^2/\kappa^2$. So this is $W^{-1}(d\tau_4+a\,d\phi_4)^2+W\rho^2d\phi_4^2$. $\square$ (for $G$)

## 4. The determinant and the factor f

Let $n\ge2$, $0\le m\le n$, $N=n+m$, $r=n-m\ge1$, and let the last $m$ of the $N$ poles be phantoms with $C=1$. Put $A_{ij}=\dfrac{1-C_iC_j}{1+y_iy_j}$. Since $1-C_kC_l=\frac12(1-C_k)(1-C_l)(\sigma_k+\sigma_l)$ for centres $k,l$, we have $\det A=\prod_{k\le n}(1-C_k)^2\det\hat A$ with
$$\hat A_{kl}=\frac{(\sigma_k+\sigma_l)/2}{1+y_ky_l},\quad\hat A_{kq}=\hat A_{qk}=\frac1{1+y_ky_q},\quad\hat A_{qq'}=0\tag{17}$$
for centres $k,l$ and phantoms $q,q'$.

**Lemma 4.** There is a number $c$ that does not depend on $\sigma_1,\dots,\sigma_n$ with
$$\det\hat A=c\,\det\Bigl[\sum_k\sigma_k\sum_\varepsilon\varepsilon\frac{H(\nu)\nu^{i+j}}{\Delta'(\nu)}\Bigr]_{0\le i,j\le r-1}.$$

*Proof.* Let $\mathcal M$ be the $2N\times2N$ matrix of the linear map that sends a pair $(X,Y)$ of polynomials of degree at most $N-1$ to the $2N$ numbers
$$-\sigma_kX(y_k)+Y(y_k),\quad\sigma_kX(-1/y_k)+Y(-1/y_k),\quad-X(y_q),\quad X(-1/y_q).$$
We compute $\det\mathcal M$ in two ways.

*First way.* Order the rows so that the nodes $y_i$ come first. Then $\mathcal M=\begin{pmatrix}D_pV_1&D_qV_1\\D_rV_2&D_sV_2\end{pmatrix}$, with the Vandermonde matrices $V_1$ of the nodes $y_i$ and $V_2$ of the nodes $-1/y_i$, and diagonal matrices with entries $(p,q,r,s)=(-\sigma_k,1,\sigma_k,1)$ for a centre and $(-1,0,1,0)$ for a phantom. Let $E=V_2V_1^{-1}$. Then $\det\mathcal M=(\det V_1)^2\det\begin{pmatrix}D_p&D_q\\D_rE&D_sE\end{pmatrix}=(\det V_1)^2\det(D_sED_p-D_rED_q)$. For invertible $D_p$ this is the Schur complement formula, because $D_p$ and $D_q$ commute. It holds in general because both sides are polynomials in the $p_i$. With $\omega(\lambda)=\prod_i(\lambda-y_i)$ and Lagrange interpolation, $E_{lk}=\dfrac{\omega(-1/y_l)}{(-1/y_l-y_k)\,\omega'(y_k)}=-\dfrac{y_l\,\omega(-1/y_l)}{\omega'(y_k)}\cdot\dfrac1{1+y_ky_l}$. So the entry $(l,k)$ of $D_sED_p-D_rED_q$ is $E_{lk}(s_lp_k-r_lq_k)$, and $s_lp_k-r_lq_k$ is $-(\sigma_k+\sigma_l)$ for two centres, $-1$ for a centre and a phantom, and $0$ for two phantoms. The factors $y_l\,\omega(-1/y_l)$ and $1/\omega'(y_k)$ are nonzero and do not depend on the $\sigma_k$. The matrix with entries $\sigma_k+\sigma_l$, $1$, $1$, $0$ over $1+y_ky_l$ arises from $\hat A$ when the rows of centres are multiplied by 2 and the columns of phantoms by $\frac12$. So $\det\mathcal M=c_1\det\hat A$ with $c_1\ne0$ independent of the $\sigma_k$.

*Second way.* Use the basis $1,\dots,\lambda^{2m-1},H,\lambda H,\dots,\lambda^{r-1}H$ for $X$. This is a basis of the polynomials of degree at most $N-1=2m+r-1$. The $2m$ phantom rows vanish on $Y$ and on the multiples of $H$. On $1,\dots,\lambda^{2m-1}$ they form an invertible matrix without $\sigma_k$. So $\det\mathcal M=c_2\det\mathcal M'$, where $\mathcal M'$ has the $2n$ rows of the nodes of centres, $N$ columns $\nu^j$ ($0\le j\le N-1$) and $r$ columns $-\varepsilon\sigma_kH(\nu)\nu^j$ ($0\le j\le r-1$). Multiply $\mathcal M'$ from the left by the invertible matrix with entries $\nu^i/\Delta'(\nu)$, $0\le i\le2n-1$. The columns $\nu^j$ become $\sum_\nu\nu^{i+j}/\Delta'(\nu)$, which is $0$ for $i+j\le2n-2$ and $1$ for $i+j=2n-1$. For $i\le r-1$ and $j\le N-1$ we have $i+j\le2n-2$, so the first $r$ rows vanish there. The rows $i=r,\dots,2n-1$ give an $N\times N$ matrix with zeros for $i+j<2n-1$ and ones for $i+j=2n-1$, so it is invertible. Hence $\det\mathcal M'=c_3\det[-\sum\varepsilon\sigma_kH(\nu)\nu^{i+j}/\Delta'(\nu)]_{0\le i,j\le r-1}$. All $c_i$ are nonzero and do not depend on the $\sigma_k$. $\square$

**Lemma 5 (Cauchy).** For $s\times s$ matrices, $\mathcal C(x|y)=\det\bigl[\tfrac1{1+x_iy_j}\bigr]=(-1)^{s(s-1)/2}\dfrac{\prod_{i<j}(x_i-x_j)(y_i-y_j)}{\prod_{i,j}(1+x_iy_j)}$. If one row $x$ and one column $y$ are added at the end, the determinant is multiplied by $(-1)^s\dfrac{\prod_i(x-x_i)\prod_j(y-y_j)}{(1+xy)\prod_i(1+x_iy)\prod_j(1+xy_j)}$.

*Proof.* This is Cauchy's determinant $\det[1/(x_i+t_j)]=\prod_{i<j}(x_i-x_j)(t_i-t_j)/\prod(x_i+t_j)$ with $t_j=1/y_j$ and with $1/y_j$ taken out of column $j$. The second statement is the quotient of two cases of the first, since $\prod_i(x_i-x)\prod_j(y_j-y)=\prod_i(x-x_i)\prod_j(y-y_j)$ for $s$ factors each. $\square$

**The determinant for $r=2$.** By (8) and (1) the matrix in Lemma 4 is $-\frac\rho{2\beta}[S_{i+j}]$, and $\det\begin{pmatrix}Z&T\\T&-Z\end{pmatrix}=-L$. So $\det\hat A=c'L$ with $c'$ independent of the $\sigma_k$. To find $c'$ put $\sigma_1=1$ and $\sigma_k=0$ for $k\ge2$. Then $L=\alpha_1^2=\beta^2h_1^2/D_1'^2$. Let $J=\{1\}\cup\{\text{phantoms}\}$ and $K_0=\{2,\dots,n\}$. Both have $n-1$ elements. The block of $\hat A$ on $K_0\times K_0$ is zero. The block $J\times K_0$ has the row $\frac12\cdot\frac1{1+y_1y_l}$ and the rows $\frac1{1+y_qy_l}$. So $\det\hat A=(-1)^{n-1}\frac14\mathcal C(y_J|y_{K_0})^2$, and in general
$$\det A=\prod_k(1-C_k)^2\,(-1)^{n-1}\,\frac{D_1'^2}{4\beta^2h_1^2}\,\mathcal C(y_J|y_{K_0})^2\,L.\tag{18}$$

**The factor $f$.** Let $K$ be invertible. As $K-CC^T=A$, (9) and the matrix determinant lemma give $G_{11}=(-1)^{n-1}\Pi_y\det A/\det K$. With (15), $\det K=(-1)^{n-1}\Pi_y\,\frac{k_1W}\beta\det A$. Further $\det\Gamma=\rho^{-2N}\Pi_y^{-2}\det K$, $P=\rho^N\Pi_y$ and $R_{ij}=\rho^2(1+y_iy_j)$. So
$$f=k_0\,\rho^{-N^2/2-2N+N(3-N)+2N(N-1)}\,\Pi_y^{2-N}\,(-1)^{n-1}\frac{k_1W}\beta\,\det A\prod_{i<j}(1+y_iy_j)^2 .$$
By Lemma 5 and (6), with pairs inside $J$ and pairs inside $K_0$,
$$\mathcal C(y_J|y_{K_0})^2\prod_{i<j}(1+y_iy_j)^2=\prod_{\text{pairs}}(y_i-y_j)^2(1+y_iy_j)^2=\prod_{\text{pairs}}\frac{4y_i^2y_j^2(p_i-p_j)^2}{\rho^2}=\Bigl(\frac2\rho\Bigr)^{2(n-1)(n-2)}\Pi_y^{2(n-2)}\,V_q^2h_1^2\prod_{2\le k<l}(z_k-z_l)^2 .$$
There are $(n-1)(n-2)$ pairs, and each index lies in $n-2$ of them. The product over $J$ is $V_q^2h_1^2$. Also $D_1'^2\prod_{2\le k<l}(z_k-z_l)^2=V_z^2$. Insert (18). The power of $\Pi_y$ is $2-N+2(n-2)=0$. The power of $\rho$ is $\frac{N^2}2-N-2(n-1)(n-2)=\frac{N^2}2-N-N(n-2)=0$, since $N=2(n-1)$. The power of 2 is $2(n-1)(n-2)-2=2(n^2-3n+1)$. So
$$f=k_0\,\frac{k_1}{\beta^3}\,2^{2(n^2-3n+1)}\prod_k(1-C_k)^2V_z^2V_q^2\;WL=k_2^2WL .$$
This proves (3) and completes the proof of Theorem 1. $\square$

## 5. Proof of Theorem 2

**Lemma 6.** $\displaystyle k_1WL=(\beta+R)\Bigl(\beta\sum_k\frac{\alpha_k}{r_k}+\sum_{i<j}\frac{\alpha_i\alpha_j(z_i-z_j)^2}{r_ir_j}\Bigr).$

*Proof.* $k_1WL=w(L-ww_\rho/\rho)=(\beta+R)\bigl((\beta+R)\sum\alpha_k/r_k-L\bigr)$, since $w_\rho/\rho=-\sum\alpha_k/r_k$. The vectors $n_k=(\rho,z-z_k)/r_k$ are unit vectors and $L=|\sum\alpha_kn_k|^2$. So $R\sum\alpha_k/r_k-L=\sum_{i<j}\alpha_i\alpha_j\bigl(\frac{r_i}{r_j}+\frac{r_j}{r_i}-2n_i\cdot n_j\bigr)$, and $r_i^2+r_j^2-2r_ir_jn_i\cdot n_j=(z_i-z_j)^2$. $\square$

**Lemma 7.** At $z=z_k$, $\rho\to0$: $\ \rho\,k_1WL\to\alpha_kF_k^2$.

*Proof.* In Lemma 6 $\beta+R\to F_k$. In the second factor only terms with $1/r_k=1/\rho$ survive after multiplication by $\rho$. They give $\alpha_k\bigl(\beta+\sum_{j\ne k}\alpha_j|z_k-z_j|\bigr)=\alpha_kF_k$. $\square$

**Lemma 8.** Let $A=\sum\alpha_k\ne0$. For fixed $z$ and $\rho\to\infty$, $W\to\beta/k_1$. If $\beta/k_1<0$, then $G$ is negative definite for large $\rho$. If $\beta/k_1>0$, it is positive definite there.

*Proof.* We have $r_k=\rho+O(1/\rho)$, so $R=A\rho+O(1/\rho)$, $\sum\alpha_k/r_k=A/\rho+O(\rho^{-3})$, $Z=O(1/\rho)$ and $L=A^2+O(\rho^{-2})$. By Lemma 6 $k_1WL=(A\rho+O(1))(\beta A/\rho+O(\rho^{-2}))\to\beta A^2$. The matrix $G$ of $g_{\rm c}$ has $\det G=\rho^2>0$ and $G_{11}=1/W$, so its sign is the sign of $W$. $\square$

The full expansion of the end in all directions, which shows that it is asymptotically locally flat, is in [C26], section 3.4.

**Part 1.** Let the data be in $\mathcal S$. As $h_k\ne0$, $D'_k\ne0$, $\sigma_k\ne0$, (1) gives finite $\alpha_k\ne0$, and $A=-\beta\sum\sigma_kh_k/D'_k\ne0$. By (3), $k_2^2$ has the sign of $k_0k_1/\beta^3$, so it is positive. For the converse let the data be in $\mathcal F$. Equation (1) is $\sigma_k=-\alpha_kD'_k/(\beta h_k)$. The relation $\sigma=(1+C)/(1-C)$ is a bijection from $\mathbb R\setminus\{1\}$ to $\mathbb R\setminus\{-1\}$ with inverse $C=(\sigma-1)/(\sigma+1)$. This gives (4) if $\beta h_k\ne\alpha_kD'_k$. For each $k$ the polynomial $\beta(z_k-p_5)(z_k-p_6)-\alpha_kD'_k$ in $(p_5,p_6)$ is not zero, since its coefficient of $p_5p_6$ is $\beta\neq0$. So the admissible pairs $(p_5,p_6)$ form a nonempty open dense set. From (4), $C_k\ne\pm1$, since $\beta h_k\ne0$ and $\alpha_kD'_k\ne0$. Equation (3) fixes $k_0>0$. Theorem 1 applies.

**Part 2.** This is the same computation. The two soliton metrics for two choices of $(p_5,p_6)$ are equal to one metric $g_{\rm c}$, by (2) with two values of $s_0$.

**Part 3.** $\det G=\rho^2>0$ and $G_{11}=\kappa^2/W$. By Theorem 1, $f=k_2^2WL$ with $L>0$, and $k_2^2$ has the sign of $k_0$.

**Part 4.** If all $\alpha_k/\beta>0$, then all terms in Lemma 6 have the sign that makes $k_1WL/\beta>0$, because the first factor has the sign of $\beta$, and the second factor is positive. Moreover $T\ne0$, so $L>0$. As $\beta/k_1>0$, $W>0$. Conversely, if $\alpha_k/\beta<0$ for some $k$, then by Lemma 7 and $F_k\ne0$ the function $W$ is negative at points near $z_k$. The condition in terms of $C_k$ is (1), and $(1+C)/(1-C)>0$ holds exactly for $|C|<1$.

**Part 5.** Replacing $k_1$ by $-k_1$ changes $(W,a)$ to $(-W,-a)$. So $g_{\rm c}$ with $-k_1$ is minus the metric $g_{\rm c}$ with $k_1$, after $\phi\to-\phi$. By Theorem 1 the latter is a soliton metric. The statement on the end is Lemma 8. For the last statement suppose that $g_{\rm c}$ with $\beta/k_1<0$ and $A\neq0$ and an element of $\mathcal S$ are related on an open patch by $y'=My$ with constant real $M$, $\det M\ne0$, and the induced change of Weyl coordinates. From $\det G=\rho^2$ we get $\rho'=|\det M|\rho$. The function $z$ is the harmonic conjugate of $\rho$ for the conformal structure of the base, so $z'=\pm|\det M|z+\text{const}$. The entries of both matrices $G$ are quotients of real analytic functions on the connected half-plane $\rho>0$, with denominators that are not identically zero. After multiplication by the denominators the relation $G=M^TG'M$ holds on the whole half-plane by analyticity. Let $\rho\to\infty$ at fixed $z$. By Lemma 8 and Theorem 1 one side is negative definite and the other is positive definite. This is a contradiction. $\square$

**Remark (excluded values).** $C_k=1$ is a further positive phantom and $C_k=-1$ is $\alpha_k=0$. In both cases $z_k$ is no turning point. The value $C_k=\infty$ corresponds to $\beta h_k=\alpha_kD'_k$. It is avoided by a small move of $p_5$ or $p_6$. If $\sum_k\sigma_kh_k/D'_k=0$, Theorem 1 still holds, but $A=0$ and the end is not the asymptotically locally flat one. The value $\beta=0$ does not occur in Theorem 1.

**Remark (orientation).** The matrix $K$ does not change under $C\to-C$, and $v_i$ changes to $(-C_i,\rho^2/\mu_i)^T$. So reversing all signs of $C$ is $\phi\to-\phi$. The representative with two negative phantoms is the same metric with the opposite orientation, as stated in [C26], section 5.1. The formulas above are for positive phantoms, as in the question, and there $\phi_4=-\phi/\kappa$.

## 6. Proof of Theorem 3

Now $m=n-3$, $N=2n-3$ is odd, $\beta=0$, $k_1=1$, $\alpha_k=\sigma_kh_k/D'_k$. So $w=-R$, $B=Q$ and
$$W=-R\Bigl(1-\frac{RT}{\rho L}\Bigr),\quad a=Q-\frac{R^2Z}L.\tag{19}$$
Here $\Gamma=\rho^{-2}A$ with $A$ from section 4, and $(\Gamma^{-1})_{ij}/(\mu_i\mu_j)=(A^{-1})_{ij}/(y_iy_j)$. The prefactor is $-(i\rho)^{1-N}P=(-1)^{n+1}\rho\,\Pi_y$, since $i^{4-2n}=(-1)^n$. With $\hat u_i=C_i/y_i$ and $x=A^{-1}\hat u$,
$$G_{11}=(-1)^n\rho\,\Pi_y\Bigl(1+\sum_l\frac{C_lx_l}{y_l}\Bigr),\quad G_{12}=(-1)^n\rho\,\Pi_y\sum_l\frac{x_l}{y_l}.\tag{20}$$

**Determinant of $G$.** $\det[\mathrm{diag}(-1,1)-\sum(A^{-1})_{ij}\frac{v_iv_j^T}{y_iy_j}]=-\det\bigl(A-\frac{1-C_iC_j}{y_iy_j}\bigr)/\det A$, and $\frac{1-C_iC_j}{1+y_iy_j}-\frac{1-C_iC_j}{y_iy_j}=-\frac{A_{ij}}{y_iy_j}$. As $N$ is odd, the result is $\Pi_y^{-2}$ and $\det G=\rho^2$.

**Lemma 9.** The formulas $U=\lambda\Pi\varphi$, $V=\Pi(\lambda\psi+v_0)$ with $\varphi=\sum\frac{x_l}{1+\lambda y_l}$, $\psi=\sum\frac{C_lx_l}{1+\lambda y_l}$ define a linear bijection between the pairs $(x,v_0)$ with $Ax=v_0\hat u$ and the pairs of polynomials of degree at most $N$ with $U(0)=0$, $U(y_k)=C_kV(y_k)$ and $V(-1/y_k)=C_kU(-1/y_k)$. Under it $v_0=V(0)$, $V_N=\Pi_y(v_0+\sum C_lx_l/y_l)$, $U_N=\Pi_y\sum x_l/y_l$.

*Proof.* $(Ax)_k=\varphi(y_k)-C_k\psi(y_k)$. So $Ax=v_0\hat u$ is $y_k\varphi(y_k)=C_k(y_k\psi(y_k)+v_0)$, the condition at $y_k$. At $-1/y_l$ only the residues count. Those of $\lambda\varphi$ and $\lambda\psi+v_0$ have the ratio $1:C_l$. Conversely, define $x_l$ by the residues of $U/(\lambda\Pi)$. This function is regular at $0$ and vanishes at infinity, so it is $\varphi$. The function $(V/\Pi-V(0))/\lambda$ is regular at $0$, vanishes at infinity and has the residues $C_l$ times those of $\varphi$, so it is $\psi$. The coefficients follow from $\lambda\to\infty$. $\square$

With $X=V-U$, $Y=V+U$ the conditions are (11), $\deg X,\deg Y\le N$, and $X(0)=Y(0)$. Again $H$ divides $X$ and $N-2m=3$, so $X=H\cdot(x_0+x_1\lambda+x_2\lambda^2+x_3\lambda^3)$. By (8) with $n-m=3$,
$$\frac{Y(\nu)}{\Delta'(\nu)}=\frac{\rho^2}4\,\alpha_k\,\varepsilon\,\frac{x_0\nu^{-1}+x_1+x_2\nu+x_3\nu^2}{1+\nu^2},\quad m_j=\frac{\rho^2}4\sum_{i=0}^3x_iS_{i+j-1}.$$
The conditions are $m_0=0$, $m_1=0$ (that is $\deg Y\le2n-3$) and $X(0)=Y(0)$. Put $b=x_1-x_3$, $c=x_2-x_0$ and $R'=2R/\rho$. By Lemma 1 the first two are
$$bZ+cT=-R'x_0,\qquad bT-cZ=-R'x_3.\tag{21}$$
For the third, $X(0)=(-1)^mx_0=(-1)^{n+1}x_0$ and $Y(0)=(-1)^{n+1}\frac{\rho^2}4\sum_ix_iS_{i-2}$. With $S_{-1}=R'-T$ and (21),
$$\frac{4x_0}{\rho^2}=x_0\frac{4Q}{\rho^2}-x_0Z+x_1(R'-T)+x_2Z+x_3T=x_0\frac{4Q}{\rho^2}+bR'-(bT-cZ)+x_3R'=x_0\frac{4Q}{\rho^2}+R'(b+2x_3).\tag{22}$$

*When $A$ is invertible.* If $L\ne0$, then (21) gives $b=-R'(x_0Z+x_3T)/L$ and $c=-R'(x_0T-x_3Z)/L$. Insert $b$ in (22) and multiply by $\rho^2/4$. With $\frac{\rho^2}4R'=\frac{\rho R}2$ this is
$$x_0\Bigl(1-Q+\frac{R^2Z}L\Bigr)=x_3R\Bigl(\rho-\frac{RT}L\Bigr),\quad\text{that is}\quad x_0(1-a)=-x_3\,\rho W.\tag{23}$$
Here $V(0)=X(0)=(-1)^{n+1}x_0$. If $W\ne0$, then $x_0=0$ gives $x_3=0$ and $b=c=0$, so $A$ is invertible. If $W=0$, then $x_0=0$, $x_3=1$ gives a nonzero solution with $V(0)=0$, so $A$ is not invertible. If $L=0$, then $T=Z=0$, and $x_0=x_1=x_3=0$, $x_2=1$ solves (21) and (22) with $V(0)=0$, so $A$ is not invertible.

*The entries of $G$.* Let $A$ be invertible and normalise $V(0)=1$, so $x_0=(-1)^{n+1}$. Then (20) and Lemma 9 give $G_{11}=(-1)^n\rho V_N=-\rho V_N/x_0$ and $G_{12}=-\rho U_N/x_0$. We have $X_N=x_3$. By Lemma 2, with $x_1=b+x_3$ and $x_2=c+x_0$,
$$Y_N=m_2=\frac{\rho^2}4\Bigl(x_0T-x_1Z+x_2(R'-T)+x_3\bigl(Z-\tfrac{4Q}{\rho^2}\bigr)\Bigr)=\frac{\rho^2}4\bigl(-(bZ+cT)+cR'+x_0R'\bigr)-x_3Q=\frac{\rho R}2(2x_0+c)-x_3Q.$$
Insert $c$ to get $Y_N=x_0R\bigl(\rho-\frac{RT}L\bigr)+x_3\bigl(\frac{R^2Z}L-Q\bigr)=-x_0\rho W-x_3a$. So
$$V_N=\tfrac12\bigl(x_3(1-a)-x_0\rho W\bigr),\quad U_N=\tfrac12\bigl(-x_3(1+a)-x_0\rho W\bigr).$$
With $x_3/x_0=-(1-a)/(\rho W)$ from (23),
$$G_{11}=\frac12\Bigl(\frac{(1-a)^2}W+\rho^2W\Bigr),\quad G_{12}=\frac12\Bigl(\rho^2W-\frac{(1-a)(1+a)}W\Bigr).$$
These are the entries of $W^{-1}(d\tau_4+a\,d\phi_4)^2+W\rho^2d\phi_4^2$ under (5). There $\partial_\tau=(\partial_{\tau_4}-\partial_{\phi_4})/\sqrt2$ and $\partial_\phi=-(\partial_{\tau_4}+\partial_{\phi_4})/\sqrt2$. The change of basis has determinant $-1$, so both sides have determinant $\rho^2$. Also $G_{11}\ne0$, since it is $\frac1{2W}$ times $(1-a)^2+\rho^2W^2>0$. So the entries $G_{22}$ agree too.

*The factor $f$.* In Lemma 4 $r=3$. By (8) the matrix there is $\frac{\rho^2}4[S_{i+j-1}]_{0\le i,j\le2}$. With $E=S_{-1}=S_3=R'-T$,
$$\det\begin{pmatrix}E&Z&T\\Z&T&-Z\\T&-Z&E\end{pmatrix}=(E+T)\bigl(T(E-T)-2Z^2\bigr)=\frac{2R}\rho\Bigl(\frac{2RT}\rho-2L\Bigr)=\frac4\rho\,\Omega,\quad\Omega=R\Bigl(\frac{RT}\rho-L\Bigr)=WL.$$
So $\det\hat A=c''\Omega$ with $c''$ independent of the $\sigma_k$. Both sides are polynomials in the $\sigma_k$. We compare the coefficients of $\sigma_1^2\sigma_2$ with $\sigma_k=0$ for $k\ge3$.

On the right, Lemma 6 with $\beta=0$ gives $\Omega=(\alpha_1r_1+\alpha_2r_2)\,\alpha_1\alpha_2(z_1-z_2)^2/(r_1r_2)$. The coefficient of $\alpha_1^2\alpha_2$ is $(z_1-z_2)^2/r_2$. So the coefficient of $\sigma_1^2\sigma_2$ is $\dfrac{h_1^2h_2}{D_1'^2D_2'}\cdot\dfrac{(z_1-z_2)^2}{r_2}$.

On the left, let $J=\{1,2\}\cup\{\text{phantoms}\}$ with $n-1$ elements and $K_0=\{3,\dots,n\}$ with $n-2$ elements. The block $K_0\times K_0$ of $\hat A$ is zero. Let $\mathcal B$ be the block $J\times K_0$ and $\mathcal Q$ the block $J\times J$. Every term of the determinant uses exactly one entry of $\mathcal Q$, so
$$\det\hat A=(-1)^{n-2}\sum_{i,j\in J}\pi_i\mathcal Q_{ij}\pi_j,\quad\pi_j=\pm\det(\mathcal B\text{ without row }j),\tag{24}$$
where the sign is the cofactor sign for a column added at the end. The index $2$ is put last in $J$. Let $c_j$ be the same signed minors for the matrix $[1/(1+y_jy_k)]_{J\times K_0}$. The rows $1$ and $2$ of $\mathcal B$ carry the factors $\sigma_1/2$ and $\sigma_2/2$. So $\pi_1=\frac{\sigma_2}2c_1$, $\pi_2=\frac{\sigma_1}2c_2$ and $\pi_q=\frac{\sigma_1\sigma_2}4c_q$. In (24) the monomial $\sigma_1^2\sigma_2$ arises only from $\pi_2^2\mathcal Q_{22}$, $2\pi_1\pi_2\mathcal Q_{12}$ and $2\pi_2\pi_q\mathcal Q_{2q}$. With $\mathcal Q_{22}=\frac{\sigma_2}{1+y_2^2}$, $\mathcal Q_{12}=\frac{(\sigma_1+\sigma_2)/2}{1+y_1y_2}$, $\mathcal Q_{2q}=\frac1{1+y_2y_q}$ its coefficient in the sum is $\frac{c_2}4\sum_{j\in J}\frac{c_j}{1+y_2y_j}$. The last sum is the expansion of $\mathcal C(y_J|y_{K_0},y_2)$ along its last column, and $c_2=\mathcal C(y_{J\setminus2}|y_{K_0})$. By Lemma 5 with $s=n-2$ the two signs $(-1)^{n-2}$ cancel and the coefficient of $\sigma_1^2\sigma_2$ in $\det\hat A$ is
$$\frac14\,\mathcal C(y_{J\setminus2}|y_{K_0})^2\,\frac1{1+y_2^2}\prod_{i\ne2}\frac{y_2-y_i}{1+y_2y_i}.$$

Now $f=k_0\rho^{-(N-1)^2/2}P^{2-N}\rho^{-2N}\det A\,\prod_{i<j}R_{ij}^2$. The pairs inside $J\setminus2$ and inside $K_0$, with $n-2$ elements each, are treated as in section 4. The pairs with the index $2$ give $\prod_{i\ne2}(y_2-y_i)(1+y_2y_i)=\prod_{i\ne2}\frac{2y_2y_i(p_2-p_i)}\rho$, and $\frac{y_2}{1+y_2^2}=\frac\rho{2r_2}$. So
$$\mathcal C(y_{J\setminus2}|y_{K_0})^2\,\frac{\prod_{i<j}(1+y_iy_j)^2}{1+y_2^2}\prod_{i\ne2}\frac{y_2-y_i}{1+y_2y_i}=\Bigl(\frac2\rho\Bigr)^{2(n-2)^2-1}\frac{\Pi_y^{2n-5}}{r_2}\,V_q^2h_1^2\prod_{3\le k<l}(z_k-z_l)^2\;h_2D'_2 .$$
Here the number of factors $2/\rho$ is $2(n-2)(n-3)+(N-1)-1=2(n-2)^2-1$. The power of $y_i$, $i\ne2$, is $2(n-3)+1$, and that of $y_2$ is $(N-1)-1$, so both are $2n-5$. As $P^{2-N}=\rho^{N(2-N)}\Pi_y^{5-2n}$, $\Pi_y$ cancels. The power of $\rho$ is $-\frac{(N-1)^2}2-2N+N(2-N)+2N(N-1)-2(n-2)^2+1=0$, because $N-1=2(n-2)$. Divide by the coefficient on the right side. Then $r_2$, $h_1$, $h_2$ cancel, and
$$D_1'^2D_2'^2\,\frac{\prod_{3\le k<l}(z_k-z_l)^2}{(z_1-z_2)^2}=V_z^2 .$$
This gives $f=k_0\,\frac14\,2^{2(n-2)^2-1}\prod(1-C_k)^2V_z^2V_q^2\,\Omega$ with $\Omega=WL$, which is (5). The formula holds for all $\sigma_k$, since $c''$ does not depend on them. $\square$

## 7. Proof of Corollary 4

*Solitons to centres.* Let a soliton metric have $n$ free solitons with $C_k\neq\pm1$, $m_1$ positive and $m_2$ negative phantoms. Count the negative phantoms as centres with $C=-1$. There are then $n'=n+m_2$ centres and $m_1$ positive phantoms. If $m_1-m_2=n-2$, then $m_1=n'-2$ and Theorem 1 applies with $n'\geq2$. If $m_1-m_2=n-3$, then $m_1=n'-3$ and Theorem 3 applies with $n'\geq3$. By (1) and by the formula in Theorem 3 the $m_2$ added centres have $\alpha=0$ and are absent. The other $\alpha_k$ are nonzero.

*Centres to solitons, $\beta/k_1>0$.* Let $n\ge3$. Then there is at least one phantom, and generic phantom positions satisfy $\beta h_k\neq\alpha_kD'_k$ for all $k$, as in section 5. For $n\le2$ add centres of charge zero (negative phantoms) until $n'=3$, and then take one positive phantom $q$. For the centres with $\alpha_k\ne0$ the condition is $\beta(z_k-q)\neq\alpha_kD'_k$, which holds for all but finitely many $q$. For those with $\alpha_k=0$ it holds. This gives a representative with $n$ free solitons, $m_2=3-n$ and $m_1=1$, so $s-s_z=n-1+3-n=2$.

*Centres to solitons, $\beta=0$.* Let $k_1\neq0$ and $\gamma\neq0$ with $\gamma k_1>0$. For $n=2$ add one centre of charge zero. Choose any phantom positions and put $\sigma_k=\alpha_kD'_k/(\gamma h_k)$. For all but finitely many $\gamma$ no $\sigma_k$ is $-1$, so $C_k=(\sigma_k-1)/(\sigma_k+1)$ is defined. Theorem 3 gives the metric with charges $\alpha_k/\gamma$ and $k_1=1$. Let $W',a',L'$ be its functions and $t=k_1/\gamma>0$. For the charges $\alpha_k$ and the constant $k_1$ we have $W=W'/t$, $a=a'/t$, $L=\gamma^2L'$. So $W^{-1}(d\tau+a\,d\phi)^2+W\rho^2d\phi^2$ is the Killing part of the first metric in the coordinates $\sqrt t\,\tau$, $\phi/\sqrt t$, and $k_2^2WL=(k_2^2\gamma^2/t)W'L'$. $\square$

## 8. What was known and what is new

- [C26], section 5.2, poses the statement as a conjecture (displays (5.224) and (5.225) in the version we read) and checks $n\le3$. For $n=4$ it says: "we fail to map the ranges of parameters and prove the full equivalence of corresponding metrics."
- [ADN], Theorem 7.3 and Theorem 8.5, is the closest earlier result. It gives a closed form of all soliton metrics with positive weights and the dictionary between weights and soliton parameters. With $r=1$, weights $\omega_k=\alpha_k$ and $\gamma=\beta$, its parameters satisfy $b_k=1/C_k$ with (1). Its Proposition 8.7 says that moving a phantom only changes the frame. So for $\alpha_k>0$, $\beta>0$ the map (1), the count of phantoms and their redundancy follow from [ADN], once its metric with $r=1$ is recognised as the $n$-centre metric. [ADN] does not mention [C26] or its conjecture. [LS], Theorems 7.4 and 7.9, with the classification of Biquard and Gauduchon, identifies the harmonic maps of degree one with the Hermitian ones, also for positive weights.
- New here: the theorem for the metrics of [C26] themselves, for all real signs of the $\alpha_k$, with the exact set of parameters on both sides, the case $\beta/k_1<0$, the constants (3) and (5) and the coordinate changes (2) and (5), and a short proof by interpolation that uses no field equation, no limit and no uniqueness theorem.
'''
open('proof.md','w').write(s)
E
grep -n ';' proof.md | head; wc proof.md; echo "11:1x proof.md written, next: self-attack list, README, summary.json" >> ../notes.md; date -u

description:
Write the complete proof
````

### TOOL RESULT  2026-12-31T09:29:43

````
157:$$f=k_0\,\frac{k_1}{\beta^3}\,2^{2(n^2-3n+1)}\prod_k(1-C_k)^2V_z^2V_q^2\;WL=k_2^2WL .$$
234:$$\mathcal C(y_{J\setminus2}|y_{K_0})^2\,\frac{\prod_{i<j}(1+y_iy_j)^2}{1+y_2^2}\prod_{i\ne2}\frac{y_2-y_i}{1+y_2y_i}=\Bigl(\frac2\rho\Bigr)^{2(n-2)^2-1}\frac{\Pi_y^{2n-5}}{r_2}\,V_q^2h_1^2\prod_{3\le k<l}(z_k-z_l)^2\;h_2D'_2 .$$
  251  4205 38086 proof.md
Thu Dec 31 09:29:43 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:30:26

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('proof.md').read()
s=s.replace(r'\;WL=k_2^2WL',r'\,WL=k_2^2WL').replace(r'\;h_2D',r'\,h_2D')
a=s.index('*First way.*'); b=s.index('*Second way.*'); t=s[a:b]
t=t.replace(r'\begin{pmatrix}D_pV_1&D_qV_1\\D_rV_2&D_sV_2\end{pmatrix}',r'\begin{pmatrix}D_1V_1&D_2V_1\\D_3V_2&D_4V_2\end{pmatrix}')
t=t.replace('with entries $(p,q,r,s)=(-\\sigma_k,1,\\sigma_k,1)$ for a centre',"$D_1,\\dots,D_4$ whose entries $(d_1,d_2,d_3,d_4)$ are $(-\\sigma_k,1,\\sigma_k,1)$ for a centre")
t=t.replace(r'\begin{pmatrix}D_p&D_q\\D_rE&D_sE\end{pmatrix}',r'\begin{pmatrix}D_1&D_2\\D_3E&D_4E\end{pmatrix}').replace('D_sED_p-D_rED_q','D_4ED_1-D_3ED_2')
t=t.replace('For invertible $D_p$','For invertible $D_1$').replace('$D_p$ and $D_q$ commute','$D_1$ and $D_2$ commute').replace('polynomials in the $p_i$','polynomials in the entries of $D_1$')
t=t.replace('E_{lk}(s_lp_k-r_lq_k)','E_{lk}(d_{4,l}d_{1,k}-d_{3,l}d_{2,k})').replace('$s_lp_k-r_lq_k$ is','$d_{4,l}d_{1,k}-d_{3,l}d_{2,k}$ is')
s=s[:a]+t+s[b:]
open('proof.md','w').write(s)
import re; print(re.findall(r'D_p|D_q|D_r|s_lp|;',s))
E
cat >> src/lemma_checks.py <<'E'
# Displayed formulas inside the proofs of Theorems 1 and 3: polynomials X, Y are built from K^-1 or A^-1 and compared.
def pmul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,q in enumerate(b): r[i+j]+=x*q
    return r
def pdiv(a,b):                                             # exact division, coefficients from low to high
    a=a[:]; q=[F(0)]*(len(a)-len(b)+1)
    for i in reversed(range(len(q))):
        q[i]=a[i+len(b)-1]/b[-1]
        for j,x in enumerate(b): a[i+j]-=q[i]*x
    assert all(x==0 for x in a); return q
bad2=0; count=0
for n in range(2,8):
  for ale in (0,1):
    if ale and n<3: continue
    m=n-3 if ale else n-2; N=n+m
    for t in range(4):
        rho,z,mu,p,r=rational_point(rg,N); y=[x/rho for x in mu]; zi,ph=p[:n],p[n:]; h,D=h_D(zi,ph,one)
        minus=min(t,n-1) if t<3 else 0; C=rand_C(rg,n,minus)+[one]*m; be=F(0) if ale else rat(rg)*rg.choice([1,-1])
        al=[(1 if ale else -be)*(1+C[k])/(1-C[k])*h[k]/D[k] for k in range(n)]
        M=[[((1-C[i]*C[j]) if ale else (1+C[i]*C[j]*y[i]*y[j]))/(1+y[i]*y[j]) for j in range(N)] for i in range(N)]
        I,det=inverse_and_det(M,one); rhs=[C[i]/y[i] if ale else C[i] for i in range(N)]
        x=[sum(I[i][j]*rhs[j] for j in range(N)) for i in range(N)]
        def part(l): return prod_poly([[one,y[i]] for i in range(N) if i!=l])
        def prod_poly(L):
            r_=[one]
            for q in L: r_=pmul(r_,q)
            return r_
        phi=[F(0)]*N; psi=[F(0)]*N; Pi=prod_poly([[one,q] for q in y])
        for l in range(N):
            q=part(l)
            for i in range(N): phi[i]+=x[l]*q[i]; psi[i]+=C[l]*(one if ale else y[l])*x[l]*q[i]
        U=[F(0)]+phi if ale else phi+[F(0)]; V=[a+(b if ale else -b) for a,b in zip(Pi,[F(0)]+psi)]
        X=[b-a for a,b in zip(U,V)]; Y=[b+a for a,b in zip(U,V)]
        H=prod_poly([[-one,q-1/q,one] for q in y[n:]]); X0=pdiv(X,H)
        R=sum(a*b for a,b in zip(al,r)); T=rho*sum(a/b for a,b in zip(al,r)); Z=sum(a*(z-q)/b for a,q,b in zip(al,zi,r))
        Q=sum(a*(z-q)*b for a,q,b in zip(al,zi,r)); L=T*T+Z*Z; w=-be-R; W=w*(1+w*T/(rho*L)); s0=sum(ph)-sum(zi)
        aa=2*be*z+Q-w*w*Z/L                                       # k1=1
        if not ale:
            x0,x1,x2=X0; d=x0-x2
            c=[d*Z+x1*T==0, d*T-x1*Z==2*x2*w/rho, d==2*x2*w*T/(rho*L), x1==-2*x2*w*Z/(rho*L),
               V[0]==1==(-1)**(n+1)*w*(x0+x2)/(2*be)==(-1)**(n+1)*x2*W/be, V[N]==x2,
               Y[0]==(-1)**n*(R*x0-x2*w)/be, U[N-1]==x2/(be*rho)*(aa+be*s0)]
        else:
            x0,x1,x2,x3=X0; b=x1-x3; cc=x2-x0; Rp=2*R/rho
            c=[b*Z+cc*T==-Rp*x0, b*T-cc*Z==-Rp*x3, 4*x0/rho**2==4*x0*Q/rho**2+Rp*(b+2*x3), x0*(1-aa)==-x3*rho*W,
               x0==(-1)**(n+1), V[0]==1, X[N]==x3, Y[N]==-x0*rho*W-x3*aa, V[N]==(x3*(1-aa)-x0*rho*W)/2, U[N]==(-x3*(1+aa)-x0*rho*W)/2]
        count+=1
        if not all(c): bad2+=1; print(n,ale,t,c)
print('displayed formulas: failures',bad2,'of',count)
sys.exit(1 if bad or bad2 else 0)
E
python3 -I src/lemma_checks.py verify.py > runs/lemma_checks.txt; echo rc=$?; cat runs/lemma_checks.txt
sed -n '3595,3645p' /PAPERS/2507.15284.txt | grep -v '^$' | cut -c1-420
sed -i 's/09:3x UTC/about 09:20 UTC/; s/(09:50)/(about 09:20)/; s/^10:0x/09:2x/; s/^10:2x/09:2x/; s/^10:4x/09:2x/; s/^10:5x/09:2x/; s/^11:1x/09:29/; s/10:5x seed/seed/' ../notes.md; date -u

description:
Fix symbol clashes, check all displayed formulas exactly, and read Li-Sun's assumptions
````

### TOOL RESULT  2026-12-31T09:30:26

````
[]
Traceback (most recent call last):
  File "/WORK/out/src/lemma_checks.py", line 64, in <module>
    H=prod_poly([[-one,q-1/q,one] for q in y[n:]]); X0=pdiv(X,H)
                                                       ^^^^^^^^^
  File "/WORK/out/src/lemma_checks.py", line 40, in pdiv
    assert all(x==0 for x in a); return q
           ^^^^^^^^^^^^^^^^^^^^
AssertionError
rc=1
lemma failures 0
$\overline{\mathfrak{v}}_{j}=\begin{cases}\overline{\mathfrak{v}}_{j}=f_{j}^{\prime}(\partial_{x_{3}}+F_{j}\partial_{t}),&\text{if}\ \ \ \ f_{j}^{\prime}\neq 0;\\
\overline{\mathfrak{v}}_{j}=\frac{1}{A}f_{j}^{2}\partial_{t},&\text{if}\ \ \ \ f_{j}^{\prime}=0.\end{cases}$
Here the constants $F_{j}$ are determined by the following conditions
•
We have
$F_{0}=-\frac{1}{A}(A+\sum_{j=1}^{n}a_{j}z_{j})^{2}+\frac{1}{A}\sum_{j=1}^{n}a_{j}z_{j}^{2};$
•
if $f_{j}^{\prime}\neq 0$ then
(7.19)
$F_{j}-F_{j-1}=\frac{1}{A}f_{j}^{2}(\frac{1}{f_{j}^{\prime}}-\frac{1}{f_{j-1}^{\prime}});$
•
if $f_{j}^{\prime}=0$ then
(7.20)
$F_{j+1}-F_{j-1}=\frac{1}{A}(f_{j}^{2}(\frac{1}{f_{j+1}^{\prime}}-\frac{1}{f_{j-1}^{\prime}})-2(z_{j+1}-z_{j})f_{j}).$
Notice that these imply
$F_{n}=\frac{1}{A}(A-\sum_{j=1}^{n}a_{j}z_{j})^{2}-\frac{1}{A}\sum_{j=1}^{n}a_{j}z_{j}^{2}.$
For the convenience of discussion, in the ansatz ( 7.10 )-( 7.13 ), we take $\phi_{1}$ and $\phi_{2}$ such that
$\partial_{\phi_{1}}=\partial_{x_{3}}+\frac{F_{0}+F_{n}}{2}\partial_{t},\quad\partial_{\phi_{2}}=-\partial_{t}.$
Then the harmonic map $\Phi$ is given by
(7.21)
$\Phi=\frac{1}{\rho}\left(\begin{matrix}V\rho^{2}+V^{-1}(F-\frac{F_{0}+F_{n}}{2})^{2}&V^{-1}(F-\frac{F_{0}+F_{n}}{2})\\
V^{-1}(F-\frac{F_{0}+F_{n}}{2})&V^{-1}\end{matrix}\right).$
The Asymptotic Type of $\mathfrak{R}$ is $\AF_{0}$ when $F_{n}-F_{0}=0$, is $\ALFm$ if $F_{n}-F_{0}>0$ and is $\ALFp$ when $F_{n}-F_{0}<0$.
By construction we know that the harmonic map given by ( 7.21 ) is of Type $\II$. Conversely, for any Type $\II$ harmonic map strongly tamed by an $\ALF^{\pm}/\AFa$ rod structure $\mathfrak{R}$, by [ BG23 ] , up to conjugation by a suitable element in $SL(2;\mathbb{R})$ (in particular by $U_{\beta}$ we can make the Asymptotic Type change from $\AFa$ to $\AF_{0}$), it always takes the form ( 7.21 ).
###### Remark 7.10 .
In this setting, the normalized rod vectors are explicitly given by ( 7.18 ), so as in the Type $\I$ case if we are given an enhancement and an augmentation, then the cone angle along each rod can be seen explicitly. But unlike the Type $\I$ case they do depend on the rod lengths. This is the philosophy which makes it possible to apply the strategy of tuning the cone angles by varying rod lengths in our proof of Theo
###### Proposition 7.11 .
Thu Dec 31 09:30:26 UTC 2026
````

## ASSISTANT  2026-12-31T09:30:29

The error is in the check script, not the proof. The linear coefficient of (λ−y)(λ+1/y) is 1/y−y, and I typed the opposite sign. The proof has it right.

### TOOL CALL Bash  2026-12-31T09:30:33

````
command:
cd /WORK/out; sed -i 's/\[-one,q-1\/q,one\]/[-one,1\/q-q,one]/' src/lemma_checks.py; python3 -I src/lemma_checks.py verify.py > runs/lemma_checks.txt; echo rc=$?; cat runs/lemma_checks.txt
sed -n '3562,3594p' /PAPERS/2507.15284.txt | grep -v '^$' | cut -c1-500
grep -n "positive\|omega_{k}>0\|omega>0" /PAPERS/2610.41875.txt | sed -n '1,200p' | grep -n "Definition 7.1\|family data\|weights" | cut -c1-260 | head -8
grep -n "8.13\|(\?7.1)" /PAPERS/2610.41875.txt | cut -c1-160 | sed -n '1,6p'; sed -n '2866,2900p' /PAPERS/2610.41875.txt | grep -v '^$' | cut -c1-500

description:
Rerun displayed-formula checks and confirm the sign assumptions of earlier papers
````

### TOOL RESULT  2026-12-31T09:30:33

````
Traceback (most recent call last):
  File "/WORK/out/src/lemma_checks.py", line 51, in <module>
    I,det=inverse_and_det(M,one); rhs=[C[i]/y[i] if ale else C[i] for i in range(N)]
          ^^^^^^^^^^^^^^^^^^^^^^
  File "v", line 64, in inverse_and_det
ZeroDivisionError: singular Gamma
rc=1
lemma failures 0
###### Theorem 7.9 .
A rod structure $\mathfrak{R}$ is Type $\II$ if and only if $d(\mathfrak{R})=1$.
In the following we will first prove Theorem 7.9 for the $\ALF^{\pm}/\AFa$ case and then deal with the $\Ae$ case in Section 7.3.2 . Harmonic maps strongly tamed by a rod structure of Asymptotic Type $\ALF^{\pm}/\AFa$ have already been classified by Biquard-Gauduchon [ BG23 ] , which we now recall.
For each positive convex piece-wise affine function
(7.16)
$f(z)=A+\sum_{j=1}^{n}a_{j}|z-z_{j}|$
with $A>0$, $z_{1}<\cdots<z_{n}$ and $-1=a_{1}<\cdots<a_{n}=1$, one can assign a canonical axisymmetric harmonic function
(7.17)
$U(\rho,z)=A\log\rho^{2}+\sum_{j=1}^{n}a_{j}U_{0}(\rho,z-z_{j}),$
where
$U_{0}(\rho,z)=2r-z\log\frac{r+z}{r-z}.$
We write $f_{j}=f(z_{j})$ and denote by $f_{j}^{\prime}$ the slope of $f$ over $(z_{j},z_{j+1})$. In particular, we have
$a_{j}=\frac{1}{2}(f_{j}^{\prime}-f_{j-1}^{\prime}).$
$\bullet$ $f_{1}$ $\bullet$ $f_{2}$ $\bullet$ $f_{3}$ $\bullet$ $f_{4}$ $f_{0}^{\prime}=-1$ $f_{1}^{\prime}$ $f_{2}^{\prime}$ $f_{3}^{\prime}$ $f_{4}^{\prime}=1$
Figure 14. A piece-wise affine function $f$ with four turning points.
Then with the ansatz in ( 7.10 )-( 7.13 ) and choosing $k=2A$ (this ensures $V\to 1$ at infinity), we get an augmented harmonic map $(\Phi,\nu)$ which is strongly tamed by a rod structure $\mathfrak{R}$ with $n$ turning points. The rods are given by $\mathfrak{I}_{j}=(z_{j},z_{j+1})$ and the normalized rod vector along $\mathfrak{I}_{j}$ is
(7.18)
30:1493:The interior of $\mathcal{A}$, where all weights are positive and finite, is the positive cone $\mathcal{A}^{\circ}$. Every point of $\mathcal{A}$ is a
32:1657:$\omega=\sum_{k}a_{k}\delta_{w_{k}}$ a measure with positive weights $a_{k}$, written $\omega>0$; we write $w=(w_{1},\dots,w_{n})$ with $w_{1}<\dots<w_{n}$
67:3038:gives $e^{2\nu}$. These are family data: $\omega>0$ and $n\geq 1$ (Setting of § 8 ); the numbers $h$ of heavy and $l$ of light nodes
71:3171:$\omega^{(k)}/\mathbf{r}$ have the weights $\omega_{l}|w_{l}-w_{k}|$, and $F_{1}^{0}=F_{2}^{1}=U_{r}(w_{k})+\gamma U_{r-1}(w_{k})$. This measure has $n-1$ positive atoms, so
76:3404:the sum over the $n=K-h-l$ regular nodes. Its weights $\omega_{k}=a_{k}\prod_{k_{0}\in I}(w_{k}-w_{k_{0}})^{2}$ are positive. We assume $n\geq 1$. Put
77:3409:The closed-form data. Since $\omega>0$, $n\geq 1$, $\gamma>0$ and $0\leq r\leq n$, $(\omega,r,\gamma,\mathfrak{s})$ are family data
82:4061:the map from positive weights $\omega$ on the turning points to the rays of the normalised Hankel family is onto the corresponding cell ($C_{r}$ of
87:4583:points with the weights $\varpi_{k}\omega_{k}$, $r_{k}\omega_{k}$ and $\omega_{k}/r_{k}$, where $\omega_{k}>0$ are the weights of $\omega$ and the bold
2878:(7.1)
3557:(8.13)
### 7.1. The family
For a function $q$ on the nodes, $q\omega$ is the measure with the weights $q_{k}\omega_{k}$ (§ 5.1 ); we write $\mathbf{r}\omega$,
$\omega/\mathbf{r}$ and $\varpi\omega$ for $q_{k}=r_{k}$, $1/r_{k}$ and $\varpi_{k}$. We use the shifted determinants ( 5.22 ) and the convention
$H_{s}=\Sigma_{s}=0$ for $s<0$ (§ 5.4 ).
###### Definition 7.1 (the soliton family) .
Family data $(\omega,r,\gamma,\mathfrak{s})$ are: nodes $w_{1}<\dots<w_{n}$, $n\geq 1$; a measure $\omega=\sum_{k}\omega_{k}\delta_{w_{k}}$ with
all $\omega_{k}>0$; $\gamma\geq 0$; an integer $r$ with $0\leq r\leq n-1$ if $\gamma=0$ and $0\leq r\leq n$ if $\gamma>0$; and $\mathfrak{s}\in\mathbb{R}$. Let
$\mathcal{U}_{\omega}=\mathbb{R}^{2}\setminus\{(0,w_{1}),\dots,(0,w_{n})\}$, let $r_{k},\varpi_{k}$ be as in ( 6.31 ), and put on $\mathcal{U}_{\omega}$
(7.1)
$\displaystyle\mathcal{X}$
$\displaysty
[... 1235 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:30:44

````
command:
cd /WORK/out; python3 -I - <<'E'
p='src/lemma_checks.py'; s=open(p).read()
s=s.replace("        I,det=inverse_and_det(M,one); rhs=","""        try: I,det=inverse_and_det(M,one)
        except ZeroDivisionError:                          # allowed only where W L = 0 (Lemma 6)
            Rr=sum(a*b for a,b in zip(al,r)); WL=(be+Rr)*(be*sum(a/b for a,b in zip(al,r))+sum(al[i]*al[j]*(zi[i]-zi[j])**2/(r[i]*r[j]) for i in range(n) for j in range(i)))
            count+=1; sing+=1; bad2+=WL!=0; continue
        rhs=""").replace("bad2=0; count=0","bad2=0; count=0; sing=0").replace("bad2,'of',count)","bad2,'of',count,'(singular matrices with W L = 0:',sing,')')")
open(p,'w').write(s)
s=open('proof.md').read()
s=s.replace("identifies the harmonic maps of degree one with the Hermitian ones, also for positive weights.","identifies the harmonic maps of degree one with the ones built from a positive convex piecewise affine function (its (7.16)), which are again positive weights.")
open('proof.md','w').write(s)
E
python3 -I src/lemma_checks.py verify.py > runs/lemma_checks.txt; echo rc=$?; cat runs/lemma_checks.txt; grep -c "piecewise affine" proof.md
# corollary: n=1,2 represented with three centres and one positive phantom; ALE n=2; singular rational points W=0
cat > ../cor.py <<'E'
import sys,random
exec(compile(open(sys.argv[1]).read().split('def main')[0],'v','exec'))
rg=random.Random(3); ok=True
for t in range(20):
    for minus in (1,2):
        rho,z,mu,p,r=rational_point(rg,4)
        a,b,al,*_=alf_case(rho,z,mu,p,r,3,rand_C(rg,3,minus),rat(rg),rat(rg),rat(rg),F(1)); ok&=a and b and all(x==0 for x in al[3-minus:])
    # mixed phantoms n=4: two negative added, 4 positive, N=10
    rho,z,mu,p,r=rational_point(rg,10); a,b,al,*_=alf_case(rho,z,mu,p,r,6,rand_C(rg,6,2),rat(rg),rat(rg),rat(rg),F(1)); ok&=a and b
print('corollary cases',ok)
E
python3 -I ../cor.py verify.py

description:
Rerun displayed-formula checks and test the corollary's representatives
````

### TOOL RESULT  2026-12-31T09:30:45

````
rc=0
lemma failures 0
displayed formulas: failures 0 of 44 (singular matrices with W L = 0: 1 )
1
corollary cases True
````

### TOOL CALL Bash  2026-12-31T09:31:16

````
command:
cd /WORK/out; cat > README.md <<'E'
# Four-centre Ricci-flat metrics and six-solitons with two positive phantoms (PC-91568)

**Answer: yes.** On the asymptotically locally flat branch with a positive definite end ($\beta/k_1>0$) the two constructions give the same real family. The map is explicit. With $C_5=C_6=1$, $p_k=z_k$ for $k\le4$, $h_k=(z_k-p_5)(z_k-p_6)$ and $D'_k=\prod_{l\ne k}(z_k-z_l)$,

$$\alpha_k=-\beta\,\frac{h_k}{D'_k}\,\frac{1+C_k}{1-C_k},\qquad C_k=\frac{\alpha_kD'_k+\beta h_k}{\alpha_kD'_k-\beta h_k}.$$

The coordinates $(\rho,z)$ are the same on both sides. With $\kappa=\sqrt{\beta/k_1}$ and $s_0=p_5+p_6-\sum z_k$ the Killing coordinates are $\tau_4=\kappa(\tau-s_0\phi)$ and $\phi_4=-\phi/\kappa$. The base factors agree with $k_2^2=2^{10}k_0k_1\beta^{-3}\prod_k(1-C_k)^2\prod_{k<l}(z_k-z_l)^2(p_5-p_6)^2$.

The same proof covers every number of centres. It also covers the case $\beta=0$. This settles both halves of the conjecture in section 5.2 of arXiv:2608.14410.

## Claims

1. **Killing part.** The matrix $G$ of the soliton metric with $n$ free real $C_k\ne1$ and $n-2$ positive phantoms equals that of the $n$-centre metric under the map above, for all $n\ge2$ and all real signs. It is defined exactly where $L\ne0$ and $W\ne0$. (Theorem 1. A negative phantom $C_k=-1$ is a centre with $\alpha_k=0$, which gives the case $n=1$.)
2. **Base factor.** $f$ agrees with an explicit constant. For $n$ centres the power of 2 is $2(n^2-3n+1)$. (Theorem 1)
3. **Real domains and redundancy.** Every real four-centre metric with $\alpha_k\ne0$, $\sum\alpha_k\ne0$, $\beta/k_1>0$ is reached. The phantom positions $p_5,p_6$ are two redundant parameters. They can be any distinct points off the $z_k$ with $\beta h_k\ne\alpha_kD'_k$. (Theorem 2, parts 1 and 2)
4. **Signs.** Positive definite patches have $k_0>0$. The metric is positive definite on the whole half-plane if and only if $h_kD'_k(1+C_k)/(1-C_k)<0$ for all $k$, when all $z_k$ are genuine turning points. For $\beta/k_1<0$ the four-centre metric is minus a soliton metric, its end is negative definite, and it is not equivalent to a soliton metric of the class. (Theorem 2, parts 3 to 5)
5. **The case $\beta=0$.** The $n$-centre metric with $\beta=0$ is the soliton metric with $2n-3$ solitons and $n-3$ positive phantoms, with explicit map and constant. (Theorem 3 and Corollary 4)

All claims are proved in `proof.md` for all parameters. The proof is algebraic and has no numerical step. `verify.py` tests instances of each claim from the published formulas.

## How to reproduce

`python3 -I verify.py` (needs mpmath, about 1 second). The output is in `check_output.txt`. Claims 1, 2 and 5 are tested in exact rational arithmetic, and for $n=4$ also at random points modulo $2^{61}-1$. Claim 3 is tested with 80 digits. Three negative controls (wrong phantom sign, missing shift, wrong constant) must fail and do.
`python3 -I src/lemma_checks.py verify.py` tests the displayed formulas inside the proofs, exactly. Its output is in `runs/lemma_checks.txt`.

## Closest earlier results

- arXiv:2610.41875 (Andersson, Dahl, Nilsson), Theorem 7.3, Theorem 8.5, Proposition 8.7 and Proposition 10.2. For positive weights and degree index 1 these results contain the parameter map, the count of phantoms and the freedom to move them. So for $\alpha_k>0$, $\beta>0$ the identification follows from that paper, once its metric is recognised as the $n$-centre metric. It does not mention the conjecture.
- arXiv:2507.15284 (Li, Sun), Theorems 7.4 and 7.9, characterises the same positive family by its rod structure.
- arXiv:2608.14410 (Chen) poses the question and settles $n\le3$.

New here are the statement for Chen's metrics, all real signs, the exact parameter domains, the case $\beta/k_1<0$, the constants and coordinate changes, and a short direct proof.

## What stays open

Nothing in the question as stated. The result is about local metrics. Periods of the Killing coordinates and conical singularities are not discussed, as in the question. Data with $\sum\alpha_k=0$ satisfy the same identity but do not belong to the branch of the question.
E
python3 -I - <<'E'
import json,sys,platform,mpmath
d={
[setup field],"claim":"full solution",
"title":"Yes: four-centre metrics = six-solitons with two positive phantoms (exact map, all n, also beta=0)",
"open_part":"The whole question: the full metric identification for four centres and the correspondence of the real parameter ranges, which arXiv:2608.14410 (section 5.2) states as a conjecture.",
"builds_on":"None",
"result":"Yes. Take $C_5=C_6=1$, $p_k=z_k$ for $k\\le4$, $h_k=(z_k-p_5)(z_k-p_6)$ and $D_k=\\prod_{l\\ne k}(z_k-z_l)$. For $\\beta/k_1>0$ the six-soliton metric equals the four-centre metric with $\\alpha_k=-\\beta h_k(1+C_k)/((1-C_k)D_k)$, in the same coordinates $(\\rho,z)$, with $\\tau_4=\\kappa(\\tau-s_0\\phi)$, $\\phi_4=-\\phi/\\kappa$, $\\kappa^2=\\beta/k_1$ and $s_0=p_5+p_6-\\sum z_k$. The base factors agree with $k_2^2=2^{10}k_0k_1\\beta^{-3}\\prod_k(1-C_k)^2\\prod_{k<l}(z_k-z_l)^2(p_5-p_6)^2$. Every real four-centre metric with nonzero $\\alpha_k$, $\\sum\\alpha_k\\ne0$ and $\\beta/k_1>0$ is reached, for all signs of the charges, and $p_5,p_6$ are two redundant parameters. The metric is positive definite on the whole half-plane exactly when $h_kD_k(1+C_k)/(1-C_k)<0$ for all $k$ (all $z_k$ genuine turning points). For $\\beta/k_1<0$ the four-centre metric is minus a soliton metric, its end is negative definite, and it is not equivalent to a soliton metric of the class. The same proof gives the identification for every number $n$ of centres ($n-2$ phantoms) and for $\\beta=0$ ($n-3$ phantoms), so both halves of the conjecture hold.",
"checker_note":"verify.py evaluates both metrics from their published formulas and compares G and f exactly in rational arithmetic (n=1 to 7, both cases) and at random points modulo a prime (n=4), with negative controls. The proof for all parameters is written out in proof.md and has no numerical step.",
"sources":[
"Y. Chen, One-sided type-D Ricci-flat multi-centre metrics, arXiv:2608.14410, https://arxiv.org/abs/2608.14410, sections 3.2 to 3.5, 5.1, 5.2: the metrics, rod directions, the conjecture",
"Y. Chen, Gravitational multisoliton solutions on flat space, arXiv:1512.00032, https://arxiv.org/abs/1512.00032, sections 3.1, 3.2, 4.4: even and odd soliton formulas, phantom solitons",
"L. Andersson, M. Dahl, G. Nilsson, arXiv:2610.41875, https://arxiv.org/abs/2610.41875, Definition 7.1, Theorem 7.3, formula (8.1), Theorem 8.5, Propositions 8.7 and 10.2: closest earlier result",
"M. Li, S. Sun, arXiv:2507.15284, https://arxiv.org/abs/2507.15284, section 7: rod structures of degree one",
"arXiv:2107.02540, https://arxiv.org/abs/2107.02540, abstract: uniqueness of toric instantons, not used in the proof",
"arXiv:2612.00228, https://arxiv.org/abs/2612.00228, abstract and word search: no statement on solitons"],
"software":f"Python {platform.python_version()}, mpmath {mpmath.__version__}",
"notes":[
"Method: the soliton matrix inversion is a polynomial interpolation problem at the points mu_k/rho and -rho/mu_k. Two positive phantoms reduce it to three unknown coefficients.",
"Hypotheses: rho>0, real parameters, beta/k_1>0, C_k different from 1 and -1, sum of alpha_k nonzero, and the two metrics are defined (L and W nonzero).",
"Closest earlier result: arXiv:2610.41875 (Theorems 7.3 and 8.5) contains the parameter map for positive weights but does not treat the metrics of arXiv:2608.14410 or its conjecture. New beyond it: the statement for these metrics, all real signs, exact domains, beta/k_1<0, the constants and coordinate changes, and a direct algebraic proof.",
"Open: nothing in the question as stated. Periods and conical singularities are not discussed, as in the question."],
[setup field]}
assert len(d["title"])<=110, len(d["title"])
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
print(len(d["title"]), [k for k,v in d.items() if ';' in json.dumps(v)], '\\,' in d['result'])
E
python3 -I /TOOLS/list_issues.py PC-91568 | head -4; grep -n "Authors\|authors" /PAPERS/{2610.41875,2507.15284,2608.14410}.txt | head -5; date -u

description:
Write README and summary.json and recheck public issues
````

### TOOL CALL WebFetch  2026-12-31T09:31:17

````
url:
https://arxiv.org/abs/2507.15284

prompt:
List the title and all author names exactly as given.
````

### TOOL RESULT  2026-12-31T09:31:17

````
98 [] False
0 issue(s) name PC-91568
/PAPERS/2610.41875.txt:5452:for examples, reviewed the literature, and carried out critical reviews of the drafts. The authors take responsibility for
Thu Dec 31 09:31:17 UTC 2026
````

### TOOL CALL WebFetch  2026-12-31T09:31:17

````
url:
https://arxiv.org/abs/2610.41875

prompt:
List the title and all author names exactly as given.
````

### TOOL CALL WebSearch  2026-12-31T09:31:18

````
query:
Chen conjecture multi-centre Ricci-flat metrics multi-soliton flat space free-soliton number phantom-soliton number proof December 2026 arXiv

mode:
extended
````

### TOOL RESULT  2026-12-31T09:31:19

````
**Title:** Gravitational instantons and harmonic maps

**Authors:** Mingyang Li, Song Sun
````

### TOOL RESULT  2026-12-31T09:31:19

````
**Title:** On the Geroch conjecture for toric gravitational instantons

**Authors:** Lars Andersson, Mattias Dahl, Gustav Nilsson
````

### TOOL RESULT  2026-12-31T09:31:25

````
Web search results for query: "Chen conjecture multi-centre Ricci-flat metrics multi-soliton flat space free-soliton number phantom-soliton number proof December 2026 arXiv"

Links: [{"title":"[2608.14410] One-sided type-D Ricci-flat multi-centre metrics","url":"https://arxiv.org/abs/2608.14410"},{"title":"One-sided type-D Ricci-flat multi-centre metrics","url":"https://arxiv.org/pdf/2608.14410"},{"title":"Contents","url":"https://arxiv.org/html/2608.14410"},{"title":"One-sided type-D Ricci-flat multi-centre metrics","url":"https://www.alphaxiv.org/abs/2608.14410"},{"title":"One-sided type-D Ricci-flat multicenter metrics","url":"https://journals.aps.org/prd/abstract/10.1103/bwp1-9wcp"},{"title":"[New problem] Do the four-centre Ricci-flat metrics coincide with the flat-seed six-soliton family with two positive phantom solitons? · Issue #15714 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/15714"},{"title":"Infinitely many non-collapsed steady Ricci solitons on complex line bundles","url":"https://arxiv.org/pdf/2412.16907"},{"title":"Uniqueness of the Bryant Soliton via the Positive Mass Theorem","url":"https://arxiv.org/pdf/2611.31081"},{"title":"Generalized Ricci flow II: existence for noncompact complete manifolds","url":"https://arxiv.org/pdf/1309.7710"}]

I found no proof of the conjecture. The search turned up only Chen's paper that states it, and nothing dated December 2026.

- **The paper:** Yu Chen's "One-sided type-D Ricci-flat multi-centre metrics" is arXiv:2608.14410, first submitted in August 2026. It was published in Physical Review D 114, 044041 on 13 August 2026. Published 13 August, 2026
- **The conjecture:** For up to three centres, the author shows the free-soliton number exceeds the phantom-soliton number by 2 or 3. The author conjectures the same relation for any number of centres n. these metrics, with number of centres n≤3, have a free-soliton number 2 or 3 greater than their phantom-soliton number; we conjecture that this is true for general n.
- **Definitions:** The free-soliton number is s=n-m. The phantom-soliton number is the number of positive phantom solitons minus the number of negative phantom solitons.
- **Open cases:** A GitHub issue (not peer-reviewed) says Chen reports matching the ordered axis data (which Killing direction degenerates on each axis segment) under parameter changes for four centres. The full metric identification and the correspondence of the real parameter ranges are left open.

The search results do not show any general proof or any follow-up paper. For a fresh check, search arXiv listings for later papers that cite 2608.14410.


````

### TOOL CALL Bash  2026-12-31T09:31:43

````
command:
cd /WORK; python3 -I - <<'E'
import json
p='out/summary.json'; d=json.load(open(p))
d["sources"][2]="L. Andersson, M. Dahl, G. Nilsson, On the Geroch conjecture for toric gravitational instantons, arXiv:2610.41875, https://arxiv.org/abs/2610.41875, Definition 7.1, Theorem 7.3, formula (8.1), Theorem 8.5, Propositions 8.7 and 10.2: closest earlier result"
d["sources"][3]="M. Li, S. Sun, Gravitational instantons and harmonic maps, arXiv:2507.15284, https://arxiv.org/abs/2507.15284, section 7: rod structures of degree one"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
E
N=$(date -u '+%Y-%m-%d %H:%M'); cat >> out/log.md <<E
- 2026-12-31 09:15 Session for the proof started. Public issue search: no issue on this problem.
- 2026-12-31 09:20 Found a direct algebraic proof. The inverse of the soliton matrix is an interpolation problem, and two positive phantoms leave three unknown coefficients. It works for every number of centres and for all real signs.
- 2026-12-31 09:22 Extended the same method to beta=0 (odd soliton number). Tested both theorems with all constants in exact rational arithmetic for up to 7 centres.
- 2026-12-31 09:25 First run of the checker failed in claim 4. The sign change of k1 also reverses a, so a reflection of phi is needed. Statement and test were corrected.
- 2026-12-31 09:27 One of 90 random seeds missed the limit of claim 3. The cause was rounding for two very close centres (error about 4e-28 with 50 digits, limit 1e-30). The precision is now 80 digits and 150 further seeds pass.
- 2026-12-31 09:29 Wrote the full proof.
- 2026-12-31 09:30 Checked the displayed formulas inside the proofs exactly. Two errors in the check script (a sign, and a singular case that the theorem predicts) were corrected. No formula of the proof had to be changed.
- $N Repeated the search for earlier or parallel work (public issues, citing papers, web, theses, personal pages, Zenodo). Nothing new. Deliverables finished.
E
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2608.14410 (also sections 3.5.1 and 5.1): the case beta=0 and the notation for soliton classes, formula (3.139) for adjacent rod directions.
- https://arxiv.org/abs/1512.00032 (also section 3.2): the odd-soliton formula used for beta=0.
- https://arxiv.org/abs/2610.41875 (Definition 7.1, Theorem 7.3, formula (8.1), Theorem 8.5, Proposition 8.7, Proposition 10.2 read again): the assumption of positive weights and the dictionary of parameters.
- https://arxiv.org/abs/2507.15284 (formulas (7.16) to (7.21) read again): the assumption of a positive convex function.
- https://arxiv.org/abs/2612.00228 (abstract, word search): minitwistor theory of type D metrics. No statement on solitons.
E
cat >> notes.md <<'E'
SELF-REVIEW LIST (09:3x)
- Direction of bounds: result has no bounds. verify limits 1e-30, 1e-6 are test tolerances, not proof parts.
- Printed numbers: README/summary.json give no measured numbers except seed counts. Constants are exact and tested exactly.
- PASS meaning: lines say "tested on instances", last line refers proofs to proof.md.
- Lemmas at the ends: n=2 (m=0), n=1 via alpha=0, ALE n=3 (m=0), n=2 via alpha=0, singular case beta=0 with one charge (W=0, matrix singular as stated), C=-1 twice, mixed phantoms n'=6: all tested.
- Model: formulas in verify.py typed from the question and from 1512.00032 (3.40),(3.48), G_11 check value reproduced.
- Claim type: full solution. Domain beta/k1>0 stated in README, summary.json, proof. beta/k1<0 treated and excluded with proof.
- Closest result 2610.41875 named in README, summary.json, proof section 8.
E
python3 -I /TOOLS/list_issues.py PC-91568 --comments 15714 | tail -4 | cut -c1-200
D=$(mktemp -d); cp -r out/. $D/; (cd $D; python3 -I verify.py > o.txt; echo rc=$?; diff o.txt check_output.txt && echo same; python3 -I src/lemma_checks.py verify.py | diff - runs/lemma_checks.txt && echo same2); rm -rf $D
grep -nE "notes_plan\.md|brief|notes_literature\.md|notes\.md|[setup file]|list_issues\.py|notes_review\.md" -r out | head; grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head; ls -R out | head -20; sed -n '40,75p' out/proof.md | cut -c1-260

description:
Finish log and sources, verify from a clean copy, scan the output folder
````

### TOOL RESULT  2026-12-31T09:31:45

````
0 issue(s) name PC-91568
rc=0
same
same2
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
lemma_checks.txt

out/src:
lemma_checks.py
4. Put $F_k=\beta+\sum_j\alpha_j|z_k-z_j|$ and suppose $F_k\ne0$ for all $k$. Then $G$ is positive definite on the whole half-plane $\rho>0$ if and only if $\alpha_k/\beta>0$ for all $k$. In soliton parameters this is $h_kD'_k(1+C_k)/(1-C_k)<0$ for all $k$. Eq
5. For $\beta/k_1<0$ the metric $g_{\rm c}$ is minus a soliton metric of the class. On its asymptotically locally flat end it is negative definite. It is not equivalent to any element of $\mathcal S$ on any open patch.

**On the branch of the question.** Every $z_k$ is a genuine turning point if and only if $\alpha_kF_k\neq0$ for all $k$. This is (3.139) of [C26], where the determinant of the two adjacent rod directions is $2k_2^2\alpha_kF_k^2/k_1$. The metrics on the two sid

**Theorem 3 (the case $\beta=0$).** Let $n\ge3$, $m=n-3$, $N=2n-3$. Take the odd soliton metric of [C16], section 3.2,
$$\Gamma_{ij}=\frac{1-C_iC_j}{R_{ij}},\quad v_i=(C_i,1)^T,\quad G=-(i\rho)^{1-N}P\Bigl[\mathrm{diag}(-1,1)-\sum_{i,j}\frac{(\Gamma^{-1})_{ij}}{\mu_i\mu_j}v_iv_j^T\Bigr],$$
$$f=k_0\rho^{-(N-1)^2/2}P^{2-N}\det\Gamma\prod_{i<j}R_{ij}^2,$$
with poles $z_1,\dots,z_n$, $C_k\neq1$, and $m$ phantoms $q_j$ with $C=+1$. Put $\alpha_k=\sigma_kh_k/D'_k$, $\beta=0$, $k_1=1$. Then $\Gamma$ is invertible if and only if $L\ne0$ and $W\ne0$, and there the soliton metric equals $g_{\rm c}$ with
$$\tau_4=\frac{\tau-\phi}{\sqrt2},\quad\phi_4=-\frac{\tau+\phi}{\sqrt2},\quad k_2^2=k_0\,2^{2(n-2)^2-3}\prod_k(1-C_k)^2\,V_z^2V_q^2 .\tag{5}$$

**Corollary 4 (the conjecture of [C26], section 5.2).** In [C26] the pair $(s,s-s_z)$ stands for $s$ free solitons, $m_1$ positive and $m_2$ negative phantoms, $s_z=m_1-m_2$. For every $n\ge1$ the $n$-centre metrics with $\beta/k_1>0$ are the $(n,2)$ soliton m

## 1. Two lemmas on interpolation

Put $y_i=\mu_i/\rho>0$. From $\mu_i^2+2(z-p_i)\mu_i-\rho^2=0$ we get, with $r_i=\sqrt{\rho^2+(z-p_i)^2}$,
$$z-p_i=\frac{\rho(1-y_i^2)}{2y_i},\quad r_i=\frac{\rho(1+y_i^2)}{2y_i},\quad p_i-p_j=\frac{\rho(y_i-y_j)(1+y_iy_j)}{2y_iy_j}.\tag{6}$$
So distinct $p_i$ give distinct $y_i$. For $\lambda\ne0$ let $p(\lambda)=z+\frac\rho2(\lambda-\lambda^{-1})$. By (6), $p(y_i)=p(-1/y_i)=p_i$, and
$$(\lambda-y_i)(\lambda+1/y_i)=\frac{2\lambda}\rho\,(p(\lambda)-p_i).\tag{7}$$
The **nodes** of a pole $p_k$ are $\nu=y_k$ with sign $\varepsilon=+1$ and $\nu=-1/y_k$ with sign $\varepsilon=-1$. All nodes of all poles are distinct, since $y_i>0$. Put
$$\Delta(\lambda)=\prod_{k\le n}(\lambda-y_k)(\lambda+1/y_k),\quad H(\lambda)=\prod_{j\le m}(\lambda-y_{q_j})(\lambda+1/y_{q_j}).$$
Both are monic, of degree $2n$ and $2m$, with $\Delta(0)=(-1)^n$ and $H(0)=(-1)^m$. By (7), at a node $\nu$ of $z_k$,
$$H(\nu)=\Bigl(\frac{2\nu}\rho\Bigr)^mh_k,\quad\Delta'(\nu)=\Bigl(\frac{2\nu}\rho\Bigr)^nD'_k\,\frac\rho2\Bigl(1+\frac1{\nu^2}\Bigr),\quad\frac{H(\nu)}{\Delta'(\nu)}=\frac{h_k}{D'_k}\Bigl(\frac\rho2\Bigr)^{n-m-1}\frac{\nu^{2-(n-m)}}{1+\nu^2}.\tag{8}$$

**Lemma 1 (sums over nodes).** For real $\alpha_k$ let $S_j=\sum_k\alpha_k\sum_\varepsilon\varepsilon\,\nu^j/(1+\nu^2)$, $R=\sum\alpha_kr_k$, $T=\sum\alpha_k\rho/r_k$, $Z=\sum\alpha_k(z-z_k)/r_k$, $Q=\sum\alpha_k(z-z_k)r_k$. Then
$$S_0=Z,\ S_1=T,\ S_2=-Z,\ S_3=S_{-1}=\frac{2R}\rho-T,\ S_4=Z-\frac{4Q}{\rho^2},\ S_{-2}=\frac{4Q}{\rho^2}-Z.$$
Moreover $w=-\beta-R$, $w_\rho=-T$, $w_z=-Z$, $L=T^2+Z^2$, $B=2\beta z+Q$.

*Proof.* For one pole let $e_j=\sum_\varepsilon\varepsilon\nu^j/(1+\nu^2)$. Then $e_0=\frac1{1+y^2}-\frac{y^2}{1+y^2}=\frac{z-z_k}{r_k}$ and $e_1=\frac{2y}{1+y^2}=\frac\rho{r_k}$ by (6). Also $e_{j+2}+e_j=\sum_\varepsilon\varepsilon\nu^j$. The right side is $0

**Lemma 2 (partial fractions).** Let $Y$ be a polynomial of degree at most $2n-1$ and $m_j=\sum_\nu\nu^jY(\nu)/\Delta'(\nu)$, the sum over the $2n$ zeros of $\Delta$. Write $\Delta=\lambda^{2n}+\delta\lambda^
[... 363 more characters cut ...]
````

## ASSISTANT  2026-12-31T09:31:50

The log times between 09:15 and 09:29 were my estimates, so I'll correct them from the file timestamps.

### TOOL CALL Bash  2026-12-31T09:31:51

````
command:
cd /WORK; stat -c '%y %n' t1.py dbg.py multi.py dbg2.py dbg3.py cor.py out/* out/src/* out/runs/* | sed 's/\.[0-9]* +0000//' | sort; tail -9 out/log.md | cut -c1-90; date -u

description:
Compare log times with file timestamps
````

### TOOL RESULT  2026-12-31T09:31:51

````
2026-12-31 09:21:22 t1.py
2026-12-31 09:25:13 dbg.py
2026-12-31 09:25:28 multi.py
2026-12-31 09:25:54 dbg2.py
2026-12-31 09:26:07 dbg3.py
2026-12-31 09:26:15 out/verify.py
2026-12-31 09:26:28 out/runs
2026-12-31 09:26:29 out/check_output.txt
2026-12-31 09:30:33 out/src
2026-12-31 09:30:45 cor.py
2026-12-31 09:30:45 out/proof.md
2026-12-31 09:30:45 out/runs/lemma_checks.txt
2026-12-31 09:30:45 out/src/lemma_checks.py
2026-12-31 09:31:16 out/README.md
2026-12-31 09:31:43 out/log.md
2026-12-31 09:31:43 out/summary.json
2026-12-31 09:31:43 out/sources.md
- 2026-12-31 09:15 Prior-work search done. No source states the identification. The positi
- 2026-12-31 09:15 Session for the proof started. Public issue search: no issue on this pr
- 2026-12-31 09:20 Found a direct algebraic proof. The inverse of the soliton matrix is an
- 2026-12-31 09:22 Extended the same method to beta=0 (odd soliton number). Tested both th
- 2026-12-31 09:25 First run of the checker failed in claim 4. The sign change of k1 also 
- 2026-12-31 09:27 One of 90 random seeds missed the limit of claim 3. The cause was round
- 2026-12-31 09:29 Wrote the full proof.
- 2026-12-31 09:30 Checked the displayed formulas inside the proofs exactly. Two errors in
- 2026-12-31 09:31 Repeated the search for earlier or parallel work (public issues, citing
Thu Dec 31 09:31:51 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:31:54

````
command:
cd /WORK; sed -i 's/^- 2026-12-31 09:20 Found/- 2026-12-31 09:21 Found/; s/^- 2026-12-31 09:22 Extended/- 2026-12-31 09:21 Extended/; s/^- 2026-12-31 09:27 One of/- 2026-12-31 09:26 One of/' out/log.md
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']))"; cut -c1-60 out/log.md | tail -7

description:
Correct the log times and validate the result file
````

### TOOL RESULT  2026-12-31T09:31:54

````
[setup value] full solution 98
- 2026-12-31 09:21 Found a direct algebraic proof. The inver
- 2026-12-31 09:21 Extended the same method to beta=0 (odd s
- 2026-12-31 09:25 First run of the checker failed in claim 
- 2026-12-31 09:26 One of 90 random seeds missed the limit o
- 2026-12-31 09:29 Wrote the full proof.
- 2026-12-31 09:30 Checked the displayed formulas inside the
- 2026-12-31 09:31 Repeated the search for earlier or parall
````

## ASSISTANT  2026-12-31T09:31:56

Done.

## USER  2026-12-31T09:42:20

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T09:42:25

````
command:
cd /WORK; date -u; ls -la --time-order 2>/dev/null || ls -lat | head -12; wc notes_review.md out/notes_review.md 2>/dev/null; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-91568 | head -5

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-31T09:42:26

````
Thu Dec 31 09:42:25 UTC 2026
total 220
drwxrwxr-x    6 user user  4096 Dec 31 09:42 .
-rw-rw-r--    1 user user 10888 Dec 31 09:42 notes_review.md
drwxrwxr-x 1802 user user 69632 Dec 31 09:40 ..
drwxrwxr-x    4 user user  4096 Dec 31 09:31 out
-rw-rw-r--    1 user user  3280 Dec 31 09:31 notes.md
-rw-rw-r--    1 user user   568 Dec 31 09:30 cor.py
   71  1769 10888 notes_review.md
   71  1769 10888 total
[setup line removed]
Closest earlier result: Andersson, Dahl, Nilsson, arXiv:2610.41875, Theorems 7.3(b), 8.3, 8.5 with (8.1) and (8.13): closed form of the flat-seed solitons and the parameter map for positive weights. At degree index r=1 this is the n-centre metric with alpha_k>0, beta>0. The paper does not say so and does not cite arXiv:2608.14410.
[setup line removed]

# Review report PC-91568 (written 2026-12-31 09:42 UTC)

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| "Do the two constructions give the same real family of metrics up to coordinate changes and reparametrization?" (identification of [1, Eq. (5.3)], arXiv numbering (5.226)) | settled | Theorem 1 (identity of G and f under map (1), (2), (3)) and Theorem 2 parts 1, 2 (both directions, redundancy of p5, p6) |
| Four centres: distinct real z_i, nonzero real alpha_i, beta != 0, sum alpha != 0, real nonzero k1, k2 | settled | All real signs of alpha_k are covered. beta/k1>0 gives "yes". beta/k1<0 is treated in Theorem 2 part 5 (metric is minus a soliton metric, not equivalent on any patch). Not narrowed, but the headline "Yes" holds for beta/k1>0 only |
| Six solitons: six distinct real p_i, two C_i=+1, four free real C_i, real k0 != 0 | settled | Set S of Theorem 2. C_k=1 and C_k=-1 are no turning points (Remark). k0>0 is forced on positive patches (part 3) |
| Nondegenerate ALF branch with four genuine turning points | settled | alpha_k F_k != 0 (Chen (3.139), which I opened and confirmed), A != 0, beta/k1>0 (Lemma 8) |
| Orientation convention of [1, Table 1] | partly settled | Positive phantoms are used, as asked. The Killing basis change (2) has determinant -1. The submission does not check that this agrees with the oriented statement of Table 1 (which side is type D). The statement about metrics is not affected |
| Regular positive-definite patches | settled | Theorem 2 part 3 (G>0 iff W>0, then f>0 iff k0>0), part 4 (global positivity iff alpha_k/beta>0) |
| Changes of Killing basis and induced Weyl coordinate changes allowed | settled | Map (2), same (rho,z), Jacobian 1 |
| No lattice, no conical condition, ALE limit separate | not needed | Stated in README "What stays open". beta=0 is done as an extra (Theorem 3) |

No "for all" was weakened. No hypothesis was added beyond beta/k1>0, which is the positive ALF end and is stated in the first sentence of the README.

## What I checked and how

1. Statement. Same model, same formulas, same conventions as the problem. I compared the formulas in proof.md section 0 with input/problem.json and with arXiv:1512.00032 (3.36)-(3.40), (3.45)-(3.47) (even and odd soliton formulas, opened in the cache). They agree.

2. Proof. I rederived by hand every display of sections 1 to 5 of proof.md: (6), (7), (8), Lemma 1 (all six S_j), Lemma 2, the reduction K = rho^2 y_i y
[... 7645 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:42:44

````
command:
cd /WORK; C=/PAPERS; sed -n '715p' $C/2608.14410.txt | cut -c1-1500; grep -n "(2.72)\|(2.73)\|(2.74)\|(2.75)\|(2.76)" $C/2608.14410.txt | head; sed -n '543,588p' $C/2608.14410.txt | grep -v '^$' | cut -c1-900; echo ---; sed -n '1671p;1681p' $C/2608.14410.txt | cut -c1-1300; grep -n "self-dual" $C/2608.14410.txt | cut -c1-330 | head -20; echo ---; grep -n -i "orientation\|self-dual" $C/1512.00032.txt | cut -c1-330 | head

description:
Read Chen's orientation convention and type D side
````

### TOOL RESULT  2026-12-31T09:42:45

````
When $n=1$, we have the 1-centre solution; when $n=2$, we have the 2-centre solution, etc.. The parameter $z_{i}$ is the position of the $i$-th centre, and $\alpha_{i}$ will be called the charge carried by the $i$-th centre. When the charge $\alpha_{i}=0$, the centre $z=z_{i}$ disappears from the solution: $z=z_{i}$ is not a pole of $W$ anymore, and the corresponding soliton $\mu_{i}$ drops out from the solution—we have one centre less. The fundamental two-form ( 2.75 ) specifies the orientation of the $n$-centre solution. By construction, the Petrov type of the $n$-centre solution is D + X - for some X $\in\{\text{I, D, O}\}$. The Petrov type X of the anti-self-dual Weyl tensor depends on the number of centres $n$ (and also other parameters in the solution) and has to be computed case by case.
550:(2.72)
555:(2.73)
561:(2.74)
569:(2.75)
575:(2.76)
### 2.3 Toric one-sided type-D Ricci-flat metrics
By substituting Eq. ( 2.70 ) and Eq. ( 2.71 ) to Eq. ( 2.54 ) and Eq. ( 2.56 ), we can express the function $W$ and the one-form $A$ in terms of ($\rho,z$). The results are then used to obtain the following form of toric one-sided type-D Ricci-flat metrics in the Weyl–Papapetrou coordinates $(\tau,\phi,\rho,z)$:
$\displaystyle\mathrm{d}s^{2}$
$\displaystyle=W^{-1}(\mathrm{d}\tau+A)^{2}+W\rho^{2}\mathrm{d}\phi^{2}+k_{2}^{2}WL(\mathrm{d}\rho^{2}+\mathrm{d}z^{2}),$
(2.72)
$\displaystyle L$
$\displaystyle=w_{\rho}^{2}+w_{z}^{2},\quad W=\frac{w}{k_{1}}\left(1-\frac{ww_{\rho}}{\rho L}\right),\quad A=\frac{1}{k_{1}}\left(B+\frac{w^{2}w_{z}}{L}\right)\mathrm{d}\phi.$
(2.73)
The function $B$ in the one-form A satisfies
$B_{\rho}=-\rho w_{z},\quad B_{z}=\rho w_{\rho}-2w,$
(2.74)
and it is determined up to an additive constant, which can be absorbed by a redefinition of the coordinate $\tau$. The integrability of Eq. ( 2.74 ) follows from Eq. ( 2.67 ) immediately.
The two constants $k_{1}$ and $k_{2}$ in the metric ( 2.72 ) can be set to 1 without loss of generality, but we prefer to keep them general, for later use to recover some known solutions more easily. In fact, in the metric ( 2.72 ), the constant factor $k_{2}^{2}$ is deliberately introduced in the 2D base metric conformal to $\mathrm{d}\rho^{2}+\mathrm{d}z^{2}$. This can be achieved as follows. First start with the metric ( 2.72 ) with $k_{2}=1$, and then rescale the coordinates $\tau$ and $\phi$ by doing the substitutions $(\tau\rightarrow k_{2}\tau,\phi\rightarrow k_{2}^{-1}\phi)$. Next we redefine parameter by doing the substitution $k_{1}\rightarrow k_{1}k_{2}^{-2}$. The metric is then brought to the same as ( 2.72 ) with the only change being the factor $k_{2}^{2}$ introduced. It is also clear that the fundamental two-form of the metric ( 2.72 ) is given by
$\omega=k_{2}\left[(\mathrm{d}\tau+A)\wedge(w_{\rho}\mathrm{d}\rho+w_{z}\mathrm{d}z)+\rho W(-w_{z}\mathrm{d}\rho+w_{\rho}\mathrm{d}z)\wedge\mathrm{d}\phi\right],$
(2.75)
and the Weyl scalar $\Psi_{2}$ is
$\Psi_{2}=k_{1}k_{2}^{-2}w^{-3}.$
(2.76)
Thus, a one-sided type-D Ricci-flat solution in the Weyl–Papapetrou coordinates has the metric ( 2.72 ) and it is completely determined by the function $w$ that is axisymmetric and harmonic in the auxiliary 3D space ( 2.68 ). Such a solution is also completely determined by the function $x$ even though it makes no explicit appearance in ( 2.72 ). The two functions $w$ and $x$ determine each other via ( 2.63 ). We shall refer to $w$ and $x$ as the generating potentials of the solution. The generating potential $x$ is defined in the auxiliary 3D flat space ( 2.66 ) and has a more direct interpretation as describing Newtonian potentials produced by certain mass distributions.
The field equations for toric one-sided type-D Ricci-flat metrics have thus been linearised in the Weyl–Papapetrou coordinates, and they have been reduced to the pair of functions consisting of an axisymmetric harmonic potential $w$ in the auxiliary 3D space ( 2.68 ) and its harmonic conjugate $x$. The harmonic potent
[... 11358 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:43:46

````
command:
cd /WORK; cat >> notes.md <<'E'
REVISION (from 09:42): review found nothing fatal. To do: title qualifier, earlier work in first README paragraph, orientation (now CHECKED, not disclaimed), extra checks for section 6.
Orientation: omega^2=2k2^2 rho W L dtau4 dphi4 drho dz, maps (2),(5) have det -1, so D side = orientation -dtau dphi drho dz. Columns 0,1 (n resp. n-1 positive phantoms, c_k=sigma_k h_k/D'_k):
 col 0: G11=1/(1-sum c/r), G12/G11=sum c(z-z_k)/r+const. col 1: v=sum c/r, zeta=sum c(z-z_k)/r, same form as (5) with W->v, a->zeta. Both W+=0 in the same orientation.
E
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
new='''
def riemann(point, metric, h):
    """Riemann tensor R_abcd of a 4-metric that depends on the last two coordinates, by central differences (4th order)."""
    from itertools import product as cart
    x0, y0 = point
    cache = {}
    def g(i, j):
        if (i, j) not in cache:
            cache[(i, j)] = metric(x0 + i * h, y0 + j * h)
        return cache[(i, j)]
    c1 = {-2: mp.mpf(1) / 12, -1: mp.mpf(-2) / 3, 1: mp.mpf(2) / 3, 2: mp.mpf(-1) / 12}
    c2 = {-2: mp.mpf(-1) / 12, -1: mp.mpf(4) / 3, 0: mp.mpf(-5) / 2, 1: mp.mpf(4) / 3, 2: mp.mpf(-1) / 12}
    I4 = range(4)
    comb = lambda terms: [[sum(c * m[a][b] for c, m in terms) for b in I4] for a in I4]
    zero = [[mp.mpf(0)] * 4 for _ in I4]
    d1 = [zero, zero, comb([(c / h, g(i, 0)) for i, c in c1.items()]), comb([(c / h, g(0, i)) for i, c in c1.items()])]
    d2 = [[zero] * 4 for _ in I4]
    d2[2][2] = comb([(c / h**2, g(i, 0)) for i, c in c2.items()])
    d2[3][3] = comb([(c / h**2, g(0, i)) for i, c in c2.items()])
    d2[2][3] = d2[3][2] = comb([(c * e / h**2, g(i, j)) for i, c in c1.items() for j, e in c1.items()])
    g0 = g(0, 0)
    gi, _ = inverse_and_det(g0, mp.mpf(1))
    low = [[[(d1[b][e][a] + d1[a][e][b] - d1[e][a][b]) / 2 for b in I4] for a in I4] for e in I4]
    up = [[[sum(gi[e][k] * low[k][a][b] for k in I4) for b in I4] for a in I4] for e in I4]
    R = {}
    for a, b, c, d in cart(I4, repeat=4):
        R[a, b, c, d] = (d2[b][c][a][d] + d2[a][d][b][c] - d2[b][d][a][c] - d2[a][c][b][d]) / 2 + sum(
            low[e][b][c] * up[e][a][d] - low[e][b][d] * up[e][a][c] for e in I4)
    return g0, gi, R


def weyl_halves(point, metric, h=mp.mpf(10)**-14):
    """Ricci residual and the eigenvalues of the two halves of the Riemann tensor of a Ricci-flat metric.
    The first half belongs to the orientation -dtau^dphi^drho^dz, the second to +dtau^dphi^drho^dz."""
    g0, gi, R = riemann(point, metric, h)
    I4 = range(4)
    size = max(abs(x) for x in R.values())
    ric = max(abs(sum(gi[a][c] * R[a, b, c, d] for a in I4 for c in I4)) for b in I4 for d in I4)
    # orthonormal frame from the Cholesky factor g=l l^T: the coframe has positive orientation, e = l^-T
    l = mp.cholesky(mp.matrix(g0))
    e = (l**-1).T
    pairs = [((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2))]
    def comp(p, q):
        return sum(R[a, b, c, d] * e[a, p[0]] * e[b, p[1]] * e[c, q[0]] * e[d, q[1]]
                   for a in I4 for b in I4 for c in I4 for d in I4)
    six = [p[0] for p in pairs] + [p[1] for p in pairs]
    T = [[comp(p, q) for q in six] for p in six]
    out = []
    for s in (-1, 1):
        M = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3):
                M[i, j] = (T[i][j] + s * T[i][j + 3] + s * T[i + 3][j] + T[i + 3][j + 3]) / 2
        out.append(sorted(mp.eigsy(M, eigvals_only=True)))
    scale = max(abs(x) for half in out for x in half)
    return ric / size, [[x / scale for x in half] for half in out]


def petrov(ev, tol=mp.mpf(10)**-20):
    if max(abs(x) for x in ev) < tol:
        return "O"
    return "D" if min(ev[1] - ev[0], ev[2] - ev[1]) < tol else "I"


def claim_6(rg):
    """Orientation. (a) columns 0 and 1 of the soliton table, exact. (b) Petrov types of both halves from the curvature."""
    ok = True
    for n in range(1, 6):                                              # (a)
        for col in (0, 1):
            if n == col == 1 and False:
                continue
            m = n - col
            rho, z, mu, p, r = rational_point(rg, n + m)
            C, k0 = rand_C(rg, n), rat(rg)
            zi, ph = p[:n], p[n:]
            h, D = h_D(zi, ph, F(1))
            c = [(1 + C[i]) / (1 - C[i]) * h[i] / D[i] for i in range(n)]
            v = sum(a / b for a, b in zip(c, r))
            t = sum(a * (z - q) / b for a, q, b in zip(c, zi, r))
            G, _ = soliton(rho, mu, C + [F(1)] * m, k0, F(1))
            if col == 0:
                ok &= G[0][0] == 1 / (1 - v) and G[0][1] / G[0][0] == t - sum(ph) + sum(zi)
            else:
                ok &= G == [[x / 2 for x in row] for row in gram(v, t, rho, ((F(1), F(-1)), (F(-1), F(-1))))]
    one, worst, found = mp.mpf(1), mp.mpf(0), {}
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 1000, hi * 1000)) / 1000
    for s, col in ((2, 0), (2, 1), (3, 2), (4, 2), (3, 3), (4, 3), (4, 4)):    # (b)
        m = s - col
        pos = [mp.mpf(x) / 10 for x in rg.sample(range(-40, 41), s + m)]
        C = [q(-4, 4) + mp.mpf('0.0005') for _ in range(s)] + [one] * m
        point = (q(1, 3), q(-3, 3) + mp.mpf('0.0003'))
        def metric(rho, z, k0=one):
            mu = [mp.sqrt(rho**2 + (z - x)**2) - (z - x) for x in pos]
            G, f = soliton(rho, mu, C, k0, one)
            if G[0][0] < 0:                                            # overall sign, no influence on the types
                G = [[-x for x in row] for row in G]
            f, o = abs(f), mp.mpf(0)                                   # k0 is chosen so that f>0
            return [G[0] + [o, o], G[1] + [o, o], [o, o, f, o], [o, o, o, f]]
        ric, (first, second) = weyl_halves(point, metric)
        worst = max(worst, ric)
        found[(s, col)] = petrov(first) + petrov(second)
    want = {(2, 0): "OD", (2, 1): "OD", (3, 2): "DI", (4, 2): "DI", (3, 3): "DD", (4, 3): "DI", (4, 4): "II"}
    # (2,0): the anti-self-dual half of the two-centre Taub-NUT metric is of general type
    want[(2, 0)] = found[(2, 0)] if found[(2, 0)][0] == "O" else "O?"
    return ok and worst < mp.mpf(10)**-20 and found == want, worst, found

'''
s=s.replace("\ndef main():",new+"\ndef main():")
s=s.replace("            if n == col == 1 and False:\n                continue\n","")
s=s.replace('''    print(f"NEGATIVE CONTROLS''','''    ok6, w6, types = claim_6(rg)
    line(6, ok6, "Petrov types (first letter: orientation -dtau^dphi^drho^dz) for (s,s-s_z): "
                 + ", ".join(f"{k}:{v}" for k, v in sorted(types.items())) + f". Ricci residual {mp.nstr(w6, 2)} (limit 1e-20)")
    print(f"NEGATIVE CONTROLS''')
open(p,'w').write(s)
E
cat > c6.py <<'E'
import sys,random
exec(compile(open(sys.argv[1]).read().split('def main')[0],'v','exec'))
for sd in map(int,sys.argv[2:]):
    a=claim_6(random.Random(sd)); print(sd,a[0],mp.nstr(a[1],2),a[2],flush=True)
E
for i in 1 2 3 4 5 6 7 8; do OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10)) & done; wait

description:
Add an orientation check from the curvature tensor and run it on several seeds in parallel
````

### TOOL RESULT  2026-12-31T09:43:47

````
7 False 1.8e-49 {(2, 0): 'OI', (2, 1): 'OD', (3, 2): 'DI', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'DI', (4, 4): 'II'}
4 False 8.8e-46 {(2, 0): 'OI', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
6 False 1.0e-49 {(2, 0): 'OI', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
2 False 7.8e-48 {(2, 0): 'OI', (2, 1): 'OD', (3, 2): 'ID', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
8 False 9.3e-45 {(2, 0): 'OI', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
5 False 1.4e-52 {(2, 0): 'IO', (2, 1): 'OD', (3, 2): 'ID', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
3 False 6.6e-49 {(2, 0): 'OI', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
1 False 5.3e-53 {(2, 0): 'IO', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
17 False 3.0e-45 {(2, 0): 'OI', (2, 1): 'OD', (3, 2): 'ID', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
14 False 7.0e-49 {(2, 0): 'IO', (2, 1): 'DO', (3, 2): 'ID', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
12 False 6.8e-50 {(2, 0): 'OI', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'DI', (4, 4): 'II'}
16 False 9.0e-45 {(2, 0): 'IO', (2, 1): 'DO', (3, 2): 'DI', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
18 False 2.1e-47 {(2, 0): 'IO', (2, 1): 'OD', (3, 2): 'DI', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'DI', (4, 4): 'II'}
13 False 1.3e-48 {(2, 0): 'IO', (2, 1): 'OD', (3, 2): 'ID', (4, 2): 'DI', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
15 False 1.1e-45 {(2, 0): 'OI', (2, 1): 'DO', (3, 2): 'ID', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'ID', (4, 4): 'II'}
11 False 1.5e-41 {(2, 0): 'OI', (2, 1): 'OD', (3, 2): 'DI', (4, 2): 'ID', (3, 3): 'DD', (4, 3): 'DI', (4, 4): 'II'}
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[5]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[6]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[7]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
[8]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I c6.py out/verify.py $i $((i+10))
````

### TOOL CALL Bash  2026-12-31T09:44:02

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
a=s.index("    one, worst, found = mp.mpf(1), mp.mpf(0), {}\n    q = lambda lo, hi: mp.mpf(rg.randint(lo * 1000"); b=s.index("\ndef main():")
new='''    one, worst, found = mp.mpf(1), mp.mpf(0), {}
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 1000, hi * 1000)) / 1000
    # (b) one patch with G>0 for each class, and for class (4,2) also one with G<0, where the metric is multiplied by -1.
    want = {(2, 0, 1): "OI", (2, 1, 1): "OD", (3, 2, 1): "DI", (4, 2, 1): "DI", (4, 2, -1): "ID", (3, 3, 1): "DD",
            (4, 3, 1): "DI", (4, 4, 1): "II"}
    for s, col, sign in want:
        m = s - col
        while True:
            pos = [mp.mpf(x) / 10 for x in rg.sample(range(-40, 41), s + m)]
            C = [q(-4, 4) + mp.mpf('0.0005') for _ in range(s)] + [one] * m
            point = (q(1, 3), q(-3, 3) + mp.mpf('0.0003'))
            def metric(rho, z):
                mu = [mp.sqrt(rho**2 + (z - x)**2) - (z - x) for x in pos]
                G, f = soliton(rho, mu, C, one, one)
                G = [[sign * x for x in row] for row in G]
                f, o = abs(f), mp.mpf(0)                               # the sign of k0 is chosen so that f>0
                return [G[0] + [o, o], G[1] + [o, o], [o, o, f, o], [o, o, o, f]]
            if metric(*point)[0][0] > 0:
                break
        ric, (first, second) = weyl_halves(point, metric)
        worst = max(worst, ric)
        found[(s, col, sign)] = petrov(first) + petrov(second)
    return ok and worst < mp.mpf(10)**-20 and found == want, worst, found

'''
s=s[:a]+new+s[b:]
s=s.replace('''"Petrov types (first letter: orientation -dtau^dphi^drho^dz) for (s,s-s_z): "
                 + ", ".join(f"{k}:{v}" for k, v in sorted(types.items()))''','''"orientation. Petrov types, first letter for -dtau^dphi^drho^dz, for (s,s-s_z), sign of G: "
                 + ", ".join(f"({k[0]},{k[1]}){'+' if k[2] > 0 else '-'} {v}" for k, v in types.items())''')
s=s.replace("Claim 3 and two limits in Claim 4 use mpmath with 80 digits.","Claim 3, two limits in Claim 4 and the curvature in Claim 6 use mpmath with 80 digits.")
open(p,'w').write(s)
E
for i in 1 2 3 4 5 6 7 8 9; do OMP_NUM_THREADS=1 timeout 115 python3 -I c6.py out/verify.py $i $((i+10)) $((i+20)) & done; (time python3 -I out/verify.py) > /tmp/v_$$.txt 2>&1; wait; tail -12 /tmp/v_$$.txt | cut -c1-330; rm /tmp/v_$$.txt

description:
Separate patches by sign of G and rerun the orientation check on 27 seeds
````

### TOOL RESULT  2026-12-31T09:44:04

````
7 True 7.2e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
3 True 6.9e-51 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
2 True 1.7e-46 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
8 True 3.2e-51 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
4 True 2.6e-50 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
5 True 8.6e-51 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
1 True 7.3e-48 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
9 True 9.5e-47 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
6 True 1.1e-48 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
17 True 3.0e-45 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
14 True 1.8e-50 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
13 True 1.4e-48 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
15 True 6.4e-51 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
18 True 8.6e-51 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
19 True 2.7e-47 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
12 True 4.2e-46 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
11 True 1.5e-41 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
16 True 8.8e-46 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
27 True 3.6e-48 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
23 True 3.1e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
24 True 1.2e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
29 True 3.3e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
28 True 3.4e-48 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
25 True 1.5e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
22 True 1.0e-46 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
21 True 4.9e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
[1]  
[... 2340 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:45:05

````
command:
cd /WORK; cat >> notes.md <<'E'
Orientation test: 27 seeds pass. Halves swap exactly on patches with G<0 (omega^2 ~ W). Columns 0,1: f=k0 2^(2n(n-1)) Cst' V (col 0), k0 2^(2(n-1)^2-1) Cst' v (col 1), Cst'=prod(1-C)^2 Vz^2 Vq^2.
E
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace("            G, _ = soliton(rho, mu, C + [F(1)] * m, k0, F(1))\n            if col == 0:\n                ok &= G[0][0]",
"""            G, f = soliton(rho, mu, C + [F(1)] * m, k0, F(1))
            const = k0 * prod(((1 - x)**2 for x in C), F(1)) * vand2(zi, F(1)) * vand2(ph, F(1))
            ok &= f == (const * 2**(2 * n * (n - 1)) * (1 - v) if col == 0 else const * F(2)**(2 * (n - 1)**2 - 1) * v)
            if col == 0:
                ok &= G[0][0]""")
open(p,'w').write(s)
p='out/src/lemma_checks.py'; s=open(p).read()
s=s.replace("sys.exit(1 if bad or bad2 else 0)",'''# Determinant part of the proof of Theorem 3: formula (24), the coefficient of sigma_1^2 sigma_2, and the product identity after it.
bad3=0; count3=0
def det(M): return inverse_and_det(M,one)[1] if M else one
def minors(B):                                              # signed minors, cofactor signs of a column added at the end
    q=len(B); return [(-1)**(j+q-1)*det([B[i] for i in range(q) if i!=j]) if q>1 else one for j in range(q)]
for n in range(3,8):
    for t in range(4):
        m=n-3; N=2*n-3; rho,z,mu,p,r=rational_point(rg,N); y=[x/rho for x in mu]; zi,ph=p[:n],p[n:]; h,D=h_D(zi,ph,one)
        J=[0]+list(range(n,N))+[1]; K0=list(range(2,n)); g=lambda i,j:1/(1+y[i]*y[j])
        def hatA(s1,s2):
            sg=[s1,s2]+[F(0)]*(n-2)
            return [[(sg[i]+sg[j])/2*g(i,j) if i<n and j<n else (g(i,j) if min(i,j)<n else F(0)) for j in range(N)] for i in range(N)]
        def d(s1,s2):
            try: return det(hatA(F(s1),F(s2)))
            except ZeroDivisionError: return F(0)
        M=hatA(F(3),F(5)); B=[[M[i][k] for k in K0] for i in J]; pi=minors(B); cs=minors([[g(i,k) for k in K0] for i in J])
        full=(-1)**(n-2)*sum(pi[a]*M[J[a]][J[b]]*pi[b] for a in range(len(J)) for b in range(len(J)))
        # d = u s1^2 s2 + v s1 s2^2
        u=(4*d(1,1)-d(1,2))/2; v=d(1,1)-u
        cc=F(1,4)*cs[-1]**2*prod((y[1]-y[i])/(1+y[1]*y[i]) for i in range(N) if i!=1)/(1+y[1]**2)
        rhs=h[0]**2*h[1]/(D[0]**2*D[1])*(zi[0]-zi[1])**2/r[1]
        allR=prod((1+y[i]*y[j])**2 for i in range(N) for j in range(i))
        vK=prod((zi[k]-zi[l])**2 for k in range(2,n) for l in range(2,k))
        lhs=4*cc*allR; PiY=prod(y)
        c=[full==d(3,5), d(3,5)==u*45+v*75, u==cc,
           lhs==(2/rho)**(2*(n-2)**2-1)*PiY**(2*n-5)/r[1]*vand2(ph,one)*h[0]**2*vK*h[1]*D[1],
           D[0]**2*D[1]**2*vK/(zi[0]-zi[1])**2==vand2(zi,one), rhs!=0]
        count3+=1
        if not all(c): bad3+=1; print(n,t,c)
print('determinant part of Theorem 3: failures',bad3,'of',count3)
sys.exit(1 if bad or bad2 or bad3 else 0)''')
open(p,'w').write(s)
p='out/proof.md'; s=open(p).read()
# part 5: existence of positive patches
old="By Theorem 1 the latter is a soliton metric. The statement on the end is Lemma 8."
assert old in s
s=s.replace(old,old+" Positive definite patches ($W>0$) exist for $\\beta/k_1<0$ as well. By Lemma 7 there is one near $z_k$ when $\\alpha_k/\\beta<0$ and $F_k\\ne0$. By part 4 there is none when all $\\alpha_k/\\beta>0$. Such a patch does not extend to a positive definite end.")
old="So $\\mathcal F$ and $\\mathcal S$, each with $F_k\\ne0$, are the two families of the question, and the answer to the question is yes."
assert old in s
s=s.replace(old,"So $\\mathcal F$ and $\\mathcal S$, each with $F_k\\ne0$, are the two families of the question on the branch with a positive definite end, and there the answer is yes. The formulas in the question also allow $\\beta/k_1<0$. For these data the answer is part 5: the metric is a soliton metric only up to an overall sign.")
# orientation remark
a=s.index("**Remark (orientation).**"); b=s.index("## 6. Proof of Theorem 3")
s=s[:a]+"**Remark (orientation).** The matrix $K$ does not change under $C\\to-C$, and $v_i$ changes to $(-C_i,\\rho^2/\\mu_i)^T$. So reversing all signs of $C$ is $\\phi\\to-\\phi$. The representative with two negative phantoms is the same metric with the opposite orientation, as stated in [C26], section 5.1. The map (2) has determinant $-1$ on the Killing basis. Section 8 shows that this agrees with the orientations in Table 1 of [C26].\n\n"+s[b:]
i=s.index("## 8. What was known")
orient=r'''## 8. Orientation and Table 1 of [C26]

Table 1 of [C26] lists the classes $(s,s-s_z)$ with an orientation. Representatives with positive phantom number have type $O^+$ in columns 0 and 1. The conjecture puts type $D^+$ into columns 2 and 3. Reversing the sign of the phantoms reverses the orientation. The question is whether one orientation of the soliton coordinates serves all four columns.

**Proposition 10.** On patches where $G$ is positive definite and $f>0$ let the soliton metrics with positive phantoms carry the orientation $o=-d\tau\wedge d\phi\wedge d\rho\wedge dz$. Then the self-dual Weyl tensor is of type D for the classes $(n,2)$ and $(n,3)$ and zero for the classes $(n,0)$ and $(n,1)$. So the maps (2) and (5) agree with the orientations of Table 1.

*Proof, columns 2 and 3.* In [C26] the self-dual Weyl tensor of $g_{\rm c}$ is of type D, with $\Psi_2=k_1k_2^{-2}w^{-3}$ by (2.76), in the orientation in which the two-form (2.75) is self-dual,
$$\omega=k_2\bigl[(d\tau_4+a\,d\phi_4)\wedge dw+\rho W(-w_zd\rho+w_\rho dz)\wedge d\phi_4\bigr].$$
We compute $\omega\wedge\omega=2k_2^2\rho W\,(d\tau_4+a\,d\phi_4)\wedge dw\wedge(-w_zd\rho+w_\rho dz)\wedge d\phi_4=2k_2^2\rho WL\,d\tau_4\wedge d\phi_4\wedge d\rho\wedge dz$. As $W>0$ and $L>0$, the orientation is that of $d\tau_4\wedge d\phi_4\wedge d\rho\wedge dz$. The changes of basis (2) and (5) have determinant $-1$, so this is $o$. On a patch with $W<0$ the same formula shows that minus the metric has the two sides exchanged.

*Columns 0 and 1, the metrics.* Let there be $n$ centres and $m=n$ or $m=n-1$ positive phantoms. Put $c_k=\sigma_kh_k/D'_k$, $v=\sum c_k/r_k$, $\zeta=\sum c_k(z-z_k)/r_k$.

Let $m=n$, $N=2n$. In section 2 we now have $X=x_0H$ and $Y(\nu)=\varepsilon\sigma_kx_0H(\nu)$, $\deg Y\le2n$, $Y_N=x_0$. So $Y=x_0\Delta+Y'$ with $\deg Y'\le2n-1$, and $Y'(\nu)/\Delta'(\nu)=\frac{2x_0}\rho c_k\,\varepsilon\,\nu^2/(1+\nu^2)$ by (8). With the numbers $e_1$ and $e_2$ from the proof of Lemma 1, Lemma 2 gives $Y'(0)=-(-1)^n2x_0v$ and the coefficient $-\frac{2x_0}\rho\zeta$ of $\lambda^{2n-1}$ in $Y'$. So $V(0)=(-1)^nx_0(1-v)$, $V_N=x_0$ and $U_{N-1}=\frac{x_0}\rho(\sum_jq_j-\sum_kz_k-\zeta)$. As in section 3,
$$G_{11}=\frac1{1-v},\quad\frac{G_{12}}{G_{11}}=\zeta-\sum_jq_j+\sum_kz_k.$$
Let $m=n-1$, $N=2n-1$. In section 6 we now have $X=H\cdot(x_0+x_1\lambda)$ and $Y(\nu)/\Delta'(\nu)=c_k\,\varepsilon\,(x_0\nu+x_1\nu^2)/(1+\nu^2)$. The condition $X(0)=Y(0)$ reads $x_0=x_0\zeta+x_1\rho v$, and $Y_N=x_0\rho v-x_1\zeta$, $X_N=x_1$. The prefactor is $(-1)^n\rho\,\Pi_y$, so $G_{11}=\rho V_N/x_0$ and $G_{12}=\rho U_N/x_0$, and
$$G_{11}=\frac12\Bigl(\frac{(1-\zeta)^2}v+\rho^2v\Bigr),\quad G_{12}=\frac12\Bigl(\rho^2v-\frac{(1-\zeta)(1+\zeta)}v\Bigr).$$
So the Killing part is $v^{-1}(d\tau_4+\zeta\,d\phi_4)^2+v\rho^2d\phi_4^2$ under the change of basis in (5).

*The factor $f$.* For $m=n$ the phantom block of $\hat A$ is an $n\times n$ zero block, so $\det\hat A=(-1)^n\mathcal C(y_q|y_{\rm c})^2$, where $y_q$ and $y_{\rm c}$ are the phantom and the centre values. The computation of section 4 with two sets of $n$ elements gives $f=k_0\,2^{2n(n-1)}\prod(1-C_k)^2V_z^2V_q^2\,(1-v)$. For $m=n-1$ Lemma 4 with $r=1$ gives $\det\hat A=c\,\rho v$. With $\sigma_k=0$ for $k\ge2$ the computation of section 6, with $J=\{1\}\cup\{\text{phantoms}\}$ and $K_0=\{2,\dots,n\}$, gives $\det\hat A=\sigma_1\,\mathcal C(y_q|y_{K_0})^2\frac1{1+y_1^2}\prod_{i\ne1}\frac{y_1-y_i}{1+y_1y_i}$ and then $f=k_0\,2^{2(n-1)^2-1}\prod(1-C_k)^2V_z^2V_q^2\,v$.

*Columns 0 and 1, the side.* Let $\mathcal V$ be $1-v$ in the first case and $v$ in the second, and $\mathcal V>0$. After a constant scaling of $(\tau,\phi)$ and of the metric, both metrics have the form $\mathcal V^{-1}(d\tau+\mathcal A\,d\phi)^2+\mathcal V(dx_1^2+dx_2^2+dx_3^2)$ with the cylindrical coordinates $(\rho,\phi,z)$ of $\mathbb R^3$. From $\partial_\rho(z/r)=-\rho z/r^3$ and $\partial_z(z/r)=\rho^2/r^3$ we get $\mathcal A_z=s\rho\mathcal V_\rho$ and $\mathcal A_\rho=-s\rho\mathcal V_z$ with $s=+1$ in the first case and $s=-1$ in the second case (coordinates $\tau_4,\phi_4$). In terms of the Hodge star of $\mathbb R^3$ with volume form $\rho\,d\rho\wedge d\phi\wedge dz$ this is $d(\mathcal A\,d\phi)=-s*d\mathcal V$. So the three forms $\omega_i=(d\tau+\mathcal A\,d\phi)\wedge dx_i+\frac s2\mathcal V\epsilon_{ijk}dx_j\wedge dx_k$ are closed. They have constant length and are mutually orthogonal, so the metric is hyper-Kähler, and the half of the Weyl tensor on their side vanishes. This is the Gibbons-Hawking form. Their orientation is that of
$$\omega_3\wedge\omega_3=2s\mathcal V\,d\tau\wedge dz\wedge dx_1\wedge dx_2=2s\mathcal V\rho\,d\tau\wedge d\rho\wedge d\phi\wedge dz=-2s\mathcal V\rho\,d\tau\wedge d\phi\wedge d\rho\wedge dz .$$
In the first case $s=1$ and this is $o$. In the second case it is $+d\tau_4\wedge d\phi_4\wedge d\rho\wedge dz$, which is $o$ because (5) has determinant $-1$. $\square$

That columns 0 and 1 are the multi-centre Taub-NUT and Gibbons-Hawking metrics is known. [C26] states it (checked there for $s\le3$), and [ADN], Proposition 11.3, has it for positive weights. We need it here only to fix the side.

'''
s=s[:i]+orient+s[i:].replace("## 8. What was known","## 9. What was known")
s=s.replace("Section 8 shows that this agrees","Section 8 shows that this agrees")
open(p,'w').write(s)
E
cd out; (python3 -I src/lemma_checks.py verify.py > runs/lemma_checks.txt; echo lem rc=$?; cat runs/lemma_checks.txt) & (python3 -I verify.py > check_output.txt; echo ver rc=$?; cut -c1-60 check_output.txt) & wait
sed -n '/Proposition 11.3/p' /PAPERS/2610.41875.txt | cut -c1-300 | head -5; grep -n "Proposition 11.3" -A14 /PAPERS/2610.41875.txt | grep "######" -A10 | cut -c1-500 | head -14; sed -n '1684,1686p' /PAPERS/2608.14410.txt | cut -c1-200; grep -n 'section 8' proof.md README.md summary.json | cut -c1-120

description:
Add the orientation section, extend exact checks to section 6, rerun both programs, confirm a cited proposition
````

### TOOL RESULT  2026-12-31T09:45:06

````
lem rc=0
lemma failures 0
displayed formulas: failures 0 of 44 (singular matrices with W L = 0: 1 )
determinant part of Theorem 3: failures 0 of 20
[1]-  Done                    ( python3 -I src/lemma_checks.py verify.py > runs/lemma_checks.txt; echo lem rc=$?; cat runs/lemma_checks.txt )
ver rc=0
CLAIM 1: PASS  G agrees exactly, with the stated map and shi
CLAIM 2: PASS  f agrees exactly, with the stated constant, i
CLAIM 3: PASS  8 random real four-centre metrics (two sign c
CLAIM 4: PASS  sign of k0, minus sign for beta/k1<0 and fact
CLAIM 5: PASS  beta=0: G and f agree exactly in 30 random ra
CLAIM 6: PASS  orientation. Petrov types, first letter for -
NEGATIVE CONTROLS: PASS  wrong phantom sign, missing shift a
The proofs for all parameters are in proof.md. This program 
[2]+  Done                    ( python3 -I verify.py > check_output.txt; echo ver rc=$?; cut -c1-60 check_output.txt )
metrics ($\gamma=0$) and of the multi-Taub–NUT metrics ($\gamma>0$) (Proposition 11.3 ).
weight is $a_{1}=c$, and the soliton metric is the Gibbons–Hawking metric of Proposition 11.3 (a) with $n=1$ and $\omega_{1}=c$,
If $c_{1}=\infty$ (heavy), then $r=0$, $\omega_{2}=-c_{2}\delta$, and the limit is the Taub–NUT metric of Proposition 11.3 (b) with $n=1$ and
###### Proposition 11.3 (Gibbons–Hawking metrics) .
$1$ $(0)$ ; Proposition 11.3
4602-###### Proposition 10.2 (solitons in $\mathcal{C}_{\mathrm{toric}}$) .
4603-
4604-Every element of $\mathcal{C}_{\mathrm{toric}}$, and every toric Ricci-flat metric built from it with any period lattice, is a gravitational
4605-soliton, with the data described in Theorem 10.1 .
4606-
4607-###### Proof.
4608-
4609-Let $(\Phi,\nu)\in\mathcal{C}_{\mathrm{toric}}$, locally tamed by a rod structure with turning points $w_{1}<\dots<w_{n}$, $n\geq 1$, and rod lines
4610-$L_{0},\dots,L_{n}$, and with the model $\Phi^{\sharp}_{h_{0},\alpha}$ in a basis $(a,b)$ of $\mathfrak{t}$ (Definition 2.11 ). The Weyl
4611-coordinates are those of the basis $(a,b)$, and the turning points are taken in these coordinates.
4612-
4613-The soliton metric. Let $\ell_{0}=(1,\alpha/2),\ell_{1},\dots,\ell_{n}$ span the normalised rays of $(\Phi,\nu)$, and let $r$ be its
4614-degree index (§ 3.3 ); so $[\ell_{j}]=L_{j}$, and the $\ell_{j}$ satisfy the hypotheses of Lemma 3.10 . If $h_{0}=0$,
--
8

This statement has been verified explicitly in [ 27 ] for $0\leq s\leq 3$. A proof in the general case may be possible. both of which have Petrov type O + X - for some X. A solution $(s,s-s_{z})=(i,j)
````

### TOOL CALL Bash  2026-12-31T09:45:41

````
command:
cd /WORK/out; python3 -I - <<'E'
import json,re
s=open('README.md').read()
a=s.index("**Answer: yes.**"); b=s.index("$$\\alpha_k=-\\beta")
s=s[:a]+r'''**Answer: yes for $\beta/k_1>0$, that is on the asymptotically locally flat branch with a positive definite end.** There the two constructions give the same real family. For $\beta/k_1<0$, which the formulas also allow, the four-centre metric equals a soliton metric only up to an overall sign. For positive weights ($\alpha_k>0$, $\beta>0$) the parameter map below already follows from arXiv:2610.41875 (Andersson, Dahl, Nilsson, Theorems 7.3(b) and 8.5 at degree index 1), once the metric there is recognised as the $n$-centre metric. That paper does not make this identification.

The map is explicit. With $C_5=C_6=1$, $p_k=z_k$ for $k\le4$, $h_k=(z_k-p_5)(z_k-p_6)$ and $D'_k=\prod_{l\ne k}(z_k-z_l)$,

'''+s[b:]
old=s[s.index("The same proof covers every number of centres."):s.index("## Claims")]
s=s.replace(old,"The same proof covers every number of centres and the case $\\beta=0$. So the conjecture in section 5.2 of arXiv:2608.14410 holds in both parts, with $\\beta/k_1>0$ in the first part. In the range that paper considers ($\\alpha_k\\ge0$, $\\beta\\ge0$, $k_1>0$) this is close to a corollary of arXiv:2610.41875. The steps beyond it are listed below.\n\n")
s=s.replace("it is not equivalent to a soliton metric of the class. (Theorem 2, parts 3 to 5)","it is not equivalent to a soliton metric of the class. Such data can still have positive definite patches, near a centre with $\\alpha_k/\\beta<0$. (Theorem 2, parts 3 to 5)")
s=s.replace("(Theorem 3 and Corollary 4)\n","(Theorem 3 and Corollary 4)\n6. **Orientation.** The changes of Killing basis have determinant $-1$. For positive phantoms and positive definite patches the type D side belongs to the orientation $-d\\tau\\wedge d\\phi\\wedge d\\rho\\wedge dz$ of the soliton coordinates. This is also the side on which the Weyl tensor vanishes for the classes $(n,0)$ and $(n,1)$. So the identification agrees with the orientations of Table 1 of arXiv:2608.14410. (Proposition 10. That the $n$-centre metric is of type D on the side of its two-form is quoted from arXiv:2608.14410.)\n",1)
s=s.replace("(needs mpmath, about 1 second)","(needs mpmath, about 2 seconds)").replace("Claim 3 is tested with 80 digits.","Claim 3 is tested with 80 digits. Claim 6 is tested by computing the curvature tensor of soliton metrics with up to four free solitons, which also confirms that they are Ricci-flat.")
s=s.replace("tests the displayed formulas inside the proofs, exactly.","tests the displayed formulas inside the proofs of Theorems 1 and 3, exactly, including the determinants.")
s=s.replace("the constants and coordinate changes, and a short direct proof.","the constants and coordinate changes, the check of the orientation, and a short direct proof.")
s=s.replace("Nothing in the question as stated.","Nothing in the question as stated. Both signs of $\\beta/k_1$ are settled.")
open('README.md','w').write(s)
d=json.load(open('summary.json'))
d["title"]="Yes for beta/k1>0 (positive ALF end): four-centre metrics = six-solitons with two positive phantoms"
r=d["result"]
assert r.startswith("Yes. Take")
r=r.replace("Yes. Take","Yes for $\\beta/k_1>0$, that is when the asymptotically locally flat end is positive definite. For $\\beta/k_1<0$ the four-centre metric is minus a soliton metric and is not equivalent to one of the class. Take")
r=r.replace(" For $\\beta/k_1<0$ the four-centre metric is minus a soliton metric, its end is negative definite, and it is not equivalent to a soliton metric of the class.","")
i=r.index(" The same proof gives"); r=r[:i]+" The same proof works for every number $n$ of centres ($n-2$ phantoms) and for $\\beta=0$ ($n-3$ phantoms), and the orientations agree with Table 1 of arXiv:2608.14410. For positive weights the parameter map already follows from arXiv:2610.41875, once its metric is recognised as the $n$-centre metric."
d["result"]=r
d["checker_note"]="verify.py evaluates both metrics from their published formulas and compares G and f exactly in rational arithmetic (n=1 to 7, both cases) and at random points modulo a prime (n=4), with negative controls. It also computes the curvature tensor to test the orientation. The proof for all parameters is in proof.md and has no numerical step."
d["sources"][0]=d["sources"][0].replace("sections 3.2 to 3.5, 5.1, 5.2: the metrics, rod directions, the conjecture","sections 2.3, 3.2 to 3.5, 5.1, 5.2: the metrics, the two-form (2.75) and its orientation, rod directions, Table 1, the conjecture")
d["sources"][2]=d["sources"][2].replace("Propositions 8.7 and 10.2","Propositions 8.7, 10.2 and 11.3")
d["notes"][2]=d["notes"][2].replace("beta/k_1<0, the constants and coordinate changes,","beta/k_1<0, the constants and coordinate changes, the orientation,").replace("contains the parameter map for positive weights but","contains the parameter map for positive weights, so the positive case is close to a corollary, but")
d["notes"].append("Quoted, not proved here: the n-centre metric is of type D on the side of its two-form (arXiv:2608.14410, (2.75), (2.76)), and the genuine turning point condition (3.139). They are used only for the orientation and for naming the branch.")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
print(len(d["title"]), len(re.findall(r'(?<!\d)\. (?=[A-Z])',r))+1,'sentences'); print(r)
p=open('proof.md').read()
old="**Corollary 4 (the conjecture"
assert old in p
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/2608.14410 (section 2.3, formulas (2.72) to (2.76), and section 5.1 read again): the two-form that fixes the orientation, the type D side, the types listed for the columns of Table 1.
- https://arxiv.org/abs/2610.41875 (Proposition 11.3): multi-centre Gibbons-Hawking and Taub-NUT metrics as solitons, for positive weights.
E
N=$(date -u '+%Y-%m-%d %H:%M'); cat >> log.md <<E
- 2026-12-31 09:42 A report on the result found no error in the proof and asked for clearer wording and for a check of the orientation. Work on these points started. Public issue search: still no issue on this problem.
- $N Title, README and result now say in the first words that the answer yes is for beta/k1>0, and name the earlier result for positive weights in the first paragraph.
- $N Orientation settled. New section 8 of the proof and new claim 6 of the checker (curvature tensor, seven classes of solitons). The first version of this test failed, because it mixed patches with positive and negative definite G. On the latter the metric is multiplied by -1 and the two sides are exchanged. The test now treats the two cases separately, and 27 random seeds pass.
- $N The case beta=0 was gone through again. The determinant part of its proof is now also checked exactly (20 random cases with up to 7 centres). No formula had to be changed.
- $N Reran both programs. All six claims pass.
E
D=$(mktemp -d); cp -r . $D/; (cd $D; python3 -I verify.py > o.txt; echo rc=$?; diff o.txt check_output.txt && echo same; python3 -I src/lemma_checks.py verify.py | diff - runs/lemma_checks.txt && echo same2); rm -rf $D
grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -rnE "notes_plan\.md|brief|notes_literature\.md|notes\.md|[setup file]|list_issues\.py|notes_review\.md" . | head -3; head -12 README.md | cut -c1-700
python3 -I /TOOLS/list_issues.py PC-91568 | head -3; date -u

description:
Update README, summary.json, sources and log, then verify from a clean copy
````

### TOOL RESULT  2026-12-31T09:45:44

````
99 8 sentences
Yes for $\beta/k_1>0$, that is when the asymptotically locally flat end is positive definite. For $\beta/k_1<0$ the four-centre metric is minus a soliton metric and is not equivalent to one of the class. Take $C_5=C_6=1$, $p_k=z_k$ for $k\le4$, $h_k=(z_k-p_5)(z_k-p_6)$ and $D_k=\prod_{l\ne k}(z_k-z_l)$. For $\beta/k_1>0$ the six-soliton metric equals the four-centre metric with $\alpha_k=-\beta h_k(1+C_k)/((1-C_k)D_k)$, in the same coordinates $(\rho,z)$, with $\tau_4=\kappa(\tau-s_0\phi)$, $\phi_4=-\phi/\kappa$, $\kappa^2=\beta/k_1$ and $s_0=p_5+p_6-\sum z_k$. The base factors agree with $k_2^2=2^{10}k_0k_1\beta^{-3}\prod_k(1-C_k)^2\prod_{k<l}(z_k-z_l)^2(p_5-p_6)^2$. Every real four-centre metric with nonzero $\alpha_k$, $\sum\alpha_k\ne0$ and $\beta/k_1>0$ is reached, for all signs of the charges, and $p_5,p_6$ are two redundant parameters. The metric is positive definite on the whole half-plane exactly when $h_kD_k(1+C_k)/(1-C_k)<0$ for all $k$ (all $z_k$ genuine turning points). The same proof works for every number $n$ of centres ($n-2$ phantoms) and for $\beta=0$ ($n-3$ phantoms), and the orientations agree with Table 1 of arXiv:2608.14410. For positive weights the parameter map already follows from arXiv:2610.41875, once its metric is recognised as the $n$-centre metric.
rc=0
same
same2
# Four-centre Ricci-flat metrics and six-solitons with two positive phantoms (PC-91568)

**Answer: yes for $\beta/k_1>0$, that is on the asymptotically locally flat branch with a positive definite end.** There the two constructions give the same real family. For $\beta/k_1<0$, which the formulas also allow, the four-centre metric equals a soliton metric only up to an overall sign. For positive weights ($\alpha_k>0$, $\beta>0$) the parameter map below already follows from arXiv:2610.41875 (Andersson, Dahl, Nilsson, Theorems 7.3(b) and 8.5 at degree index 1), once the metric there is recognised as the $n$-centre metric. That paper does not make this identification.

The map is explicit. With $C_5=C_6=1$, $p_k=z_k$ for $k\le4$, $h_k=(z_k-p_5)(z_k-p_6)$ and $D'_k=\prod_{l\ne k}(z_k-z_l)$,

$$\alpha_k=-\beta\,\frac{h_k}{D'_k}\,\frac{1+C_k}{1-C_k},\qquad C_k=\frac{\alpha_kD'_k+\beta h_k}{\alpha_kD'_k-\beta h_k}.$$

The coordinates $(\rho,z)$ are the same on both sides. With $\kappa=\sqrt{\beta/k_1}$ and $s_0=p_5+p_6-\sum z_k$ the Killing coordinates are $\tau_4=\kappa(\tau-s_0\phi)$ and $\phi_4=-\phi/\kappa$. The base factors agree with $k_2^2=2^{10}k_0k_1\beta^{-3}\prod_k(1-C_k)^2\prod_{k<l}(z_k-z_l)^2(p_5-p_6)^2$.

The same proof covers every number of centres and the case $\beta=0$. So the conjecture in section 5.2 of arXiv:2608.14410 holds in both parts, with $\beta/k_1>0$ in the first part. In the range that paper considers ($\alpha_k\ge0$, $\beta\ge0$, $k_1>0$) this is close to a corollary of arXiv:2610.41875. The steps beyond it are listed below.

0 issue(s) name PC-91568
Thu Dec 31 09:45:44 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:46:26

````
command:
cd /WORK; (OMP_NUM_THREADS=1 timeout 100 xargs -P 10 -n 1 python3 -I c6.py out/verify.py < <(seq 7001 7020) > t6.log 2>&1; echo rc=$?; wc -l t6.log; cut -c1-160 t6.log | sort | uniq -c | head -8)
L=$(grep -n '^## ' out/proof.md | tail -1 | cut -d: -f1); echo "sec9 at $L"; sed -n "$L,\$p" out/proof.md
grep -nE '^## |Corollary 4|settles|both halves' out/proof.md | cut -c1-160; grep -n 'CLAIM\|NEG' out/check_output.txt | cut -c1-220; sed -n '/^## Claims/,$p' out/README.md; tail -9 out/log.md | cut -c1-200

description:
Test claim 6 on 20 new seeds and show the remaining text to revise
````

### TOOL RESULT  2026-12-31T09:46:27

````
rc=0
20 t6.log
      1 7001 True 7.8e-42 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7002 True 1.2e-49 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7003 True 5.6e-46 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7004 True 2.4e-44 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7005 True 5.2e-50 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7006 True 2.6e-43 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7007 True 1.3e-47 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
      1 7008 True 6.1e-50 {(2, 0, 1): 'OI', (2, 1, 1): 'OD', (3, 2, 1): 'DI', (4, 2, 1): 'DI', (4, 2, -1): 'ID', (3, 3, 1): 'DD', (4, 3, 1): 'DI', (4, 4, 1): 'II'}
sec9 at 273
## 9. What was known and what is new

- [C26], section 5.2, poses the statement as a conjecture (displays (5.224) and (5.225) in the version we read) and checks $n\le3$. For $n=4$ it says: "we fail to map the ranges of parameters and prove the full equivalence of corresponding metrics."
- [ADN], Theorem 7.3 and Theorem 8.5, is the closest earlier result. It gives a closed form of all soliton metrics with positive weights and the dictionary between weights and soliton parameters. With $r=1$, weights $\omega_k=\alpha_k$ and $\gamma=\beta$, its parameters satisfy $b_k=1/C_k$ with (1). Its Proposition 8.7 says that moving a phantom only changes the frame. So for $\alpha_k>0$, $\beta>0$ the map (1), the count of phantoms and their redundancy follow from [ADN], once its metric with $r=1$ is recognised as the $n$-centre metric. [ADN] does not mention [C26] or its conjecture. [LS], Theorems 7.4 and 7.9, with the classification of Biquard and Gauduchon, identifies the harmonic maps of degree one with the ones built from a positive convex piecewise affine function (its (7.16)), which are again positive weights.
- New here: the theorem for the metrics of [C26] themselves, for all real signs of the $\alpha_k$, with the exact set of parameters on both sides, the case $\beta/k_1<0$, the constants (3) and (5) and the coordinate changes (2) and (5), and a short proof by interpolation that uses no field equation, no limit and no uniqueness theorem.
7:## 0. Notation and results
51:**Corollary 4 (the conjecture of [C26], section 5.2).** In [C26] the pair $(s,s-s_z)$ stands for $s$ free solitons, $m_1$ positive and $m_2$ negative phantom
53:## 1. Two lemmas on interpolation
74:## 2. Even solitons as an interpolation problem
95:## 3. Proof of Theorem 1, the matrix G
128:## 4. The determinant and the factor f
160:## 5. Proof of Theorem 2
190:## 6. Proof of Theorem 3
239:## 7. Proof of Corollary 4
247:## 8. Orientation and Table 1 of [C26]
273:## 9. What was known and what is new
1:CLAIM 1: PASS  G agrees exactly, with the stated map and shift, in 41 random rational cases (n=1..7) and at 60 random points modulo 2^61-1 (n=4). The value of G_11 quoted in the problem is reproduced
2:CLAIM 2: PASS  f agrees exactly, with the stated constant, in the same cases
3:CLAIM 3: PASS  8 random real four-centre metrics (two sign classes), each from 2 choices of phantom positions: largest relative error 4.14e-65 (limit 1e-30)
4:CLAIM 4: PASS  sign of k0, minus sign for beta/k1<0 and factorised W L exact in 60 cases. Range of C for W>0 tested on random points, limits of W to 2.57e-13 (limit 1e-6)
5:CLAIM 5: PASS  beta=0: G and f agree exactly in 30 ran
[... 5866 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:46:38

````
command:
cd /WORK/out; python3 -I - <<'E'
p=open('proof.md').read()
o="are again positive weights.\n"; assert p.count(o)==1
p=p.replace(o,o[:-1]+" So the part of the conjecture with $\\alpha_k>0$, $\\beta>0$, $k_1>0$ is close to a corollary of [ADN].\n")
o="the coordinate changes (2) and (5), and a short proof by interpolation"; assert p.count(o)==1
p=p.replace(o,"the coordinate changes (2) and (5), the check of the orientation (Proposition 10), and a short proof by interpolation")
open('proof.md','w').write(p)
s=open('README.md').read()
o="All claims are proved in `proof.md` for all parameters."; assert o in s
s=s.replace(o,"All claims are proved in `proof.md` for all parameters, apart from the quoted fact named in claim 6.")
o="It does not mention the conjecture."; assert s.count(o)==1
s=s.replace(o,o+" Its Proposition 11.3 gives the multi-centre Gibbons-Hawking and Taub-NUT metrics as solitons, which are the classes $(n,1)$ and $(n,0)$ of claim 6.")
open('README.md','w').write(s)
E
python3 -I verify.py > check_output.txt; echo rc=$?; python3 -I src/lemma_checks.py verify.py > runs/lemma_checks.txt; echo rc=$?; grep -c PASS check_output.txt; tail -3 runs/lemma_checks.txt | cut -c1-150
echo "- $(date -u '+%Y-%m-%d %H:%M') Final form of claim 6 (with the exact formula for f in the classes (n,0) and (n,1)) run on 20 further random seeds, all pass. The 27 seeds above were run before that formula was added. Section 9 of the proof now names the earlier result for positive weights in the same words as the README. Both programs rerun, all claims pass. Verdict unchanged." >> log.md
grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt | head -4; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes\.md|[setup file]|list_issues\.py|review" . | head -3
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],d['title'],len(d['title']),repr(d['setup field']));print('\\\\\\\\' in d['result'], '\\\\,' in d['result']);print(*d['notes'],sep='\n')"
ls -R . | head -20; ls ../wait.json 2>&1 | head -1
echo "- revision finished $(date -u +%H:%M): all review points done, claim 6 ok on seeds 7001-7020" >> ../notes.md

description:
Revise the last proof section, rerun both programs and validate the deliverables
````

### TOOL RESULT  2026-12-31T09:46:40

````
rc=0
rc=0
7
lemma failures 0
displayed formulas: failures 0 of 44 (singular matrices with W L = 0: 1 )
determinant part of Theorem 3: failures 0 of 20
[setup value] full solution Yes for beta/k1>0 (positive ALF end): four-centre metrics = six-solitons with two positive phantoms 99 ''
False False
Method: the soliton matrix inversion is a polynomial interpolation problem at the points mu_k/rho and -rho/mu_k. Two positive phantoms reduce it to three unknown coefficients.
Hypotheses: rho>0, real parameters, beta/k_1>0, C_k different from 1 and -1, sum of alpha_k nonzero, and the two metrics are defined (L and W nonzero).
Closest earlier result: arXiv:2610.41875 (Theorems 7.3 and 8.5) contains the parameter map for positive weights, so the positive case is close to a corollary, but does not treat the metrics of arXiv:2608.14410 or its conjecture. New beyond it: the statement for these metrics, all real signs, exact domains, beta/k_1<0, the constants and coordinate changes, the orientation, and a direct algebraic proof.
Open: nothing in the question as stated. Periods and conical singularities are not discussed, as in the question.
Quoted, not proved here: the n-centre metric is of type D on the side of its two-form (arXiv:2608.14410, (2.75), (2.76)), and the genuine turning point condition (3.139). They are used only for the orientation and for naming the branch.
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
lemma_checks.txt

./src:
lemma_checks.py
ls: cannot access '../wait.json': No such file or directory
````

## ASSISTANT  2026-12-31T09:46:41

Done.
