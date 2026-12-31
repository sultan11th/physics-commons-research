# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91664. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T17:08:14 to 2026-12-31T17:45:24.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T17:08:14

[Instruction text removed. It starts the work on PC-91664 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T17:08:17

````
command:
cd /WORK/PC-9016405; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -120; ls [agent-state path redacted]

description:
List folder and read the plan
````

### TOOL RESULT  2026-12-31T17:08:17

````
Thu Dec 31 17:08:17 UTC 2026
.:
total 144
drwxrwxr-x    7 user user  4096 Dec 31 17:08 .
drwxrwxr-x 1931 user user 69632 Dec 31 17:08 ..
-rw-rw-r--    1 user user  6565 Dec 31 17:07 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 31 17:04 dl
drwxrwxr-x    2 user user  4096 Dec 31 17:04 input
drwxrwxr-x    2 user user  4096 Dec 31 17:07 out
-rw-rw-r--    1 user user  5046 Dec 31 17:07 notes_plan.md
-rw-rw-r--    1 user user   547 Dec 31 17:08 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 17:06 probe
drwxrwxr-x    2 user user  4096 Dec 31 17:06 runs
-rw-rw-r--    1 user user     0 Dec 31 17:08 setup_record.json.lock

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 31 17:04 .
drwxrwxr-x 7 user user 4096 Dec 31 17:08 ..
-rw-rw-r-- 1 user user    2 Dec 31 17:04 accepted_results.json
-rw-rw-r-- 1 user user 6426 Dec 31 17:04 problem.json
-rw-rw-r-- 1 user user 1525 Dec 31 17:04 proposal_comments.md
-rw-rw-r-- 1 user user 6127 Dec 31 17:04 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 31 17:04 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 17:04 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 17:07 .
drwxrwxr-x 7 user user 4096 Dec 31 17:08 ..
-rw-rw-r-- 1 user user  735 Dec 31 17:07 log.md
-rw-rw-r-- 1 user user  802 Dec 31 17:07 sources.md
   66   848  5046 notes_plan.md
   76  1120  6565 notes_statement.md
    5   105   547 notes_literature.md
  147  2073 12158 total
[setup line removed]

## Main target
Theorem for ALL 0 < r < 1: explicit L(r) <= mu(1,r) <= U(r) with
- L(r) > P(r) := (1 + r + sqrt(1 + 6r + r^2))/2 (span-1 partially directed walks),
- U(r) < U410(r) := rho(G(4,10)(r))^(1/6) (rebuilt He matrix),
plus exact rational brackets at r = 1/10, 1/4, 1/2, 3/4, where L must beat BOTH free lower bounds (P and sqrt(r)*2.633324430227...)
and U must beat U410. The proposal calls the four benchmarks alone "partial progress", so the all-r theorem is mandatory.

## What counts as settled
1. A proof for every r in (0,1) of both strict inequalities, with explicit L and U.
2. Exact rationals at the four benchmarks, with a standalone exact-arithmetic verifier and certificates.

## Routes
Upper bound, all r (route U, best):
1. mu <= rho(G(m,n))^(1/(n-m)) for the weighted Alm matrix. Known (He Theorem 2.2), also provable in five lines.
2. G(4,16) <= G(4,10)^2 entrywise as polynomials in r (cut a 16-step walk into two overlapping 10-step walks). Routine, checked exactly.
3. Strict somewhere, and G(4,10) is primitive with a zero pattern that does not depend on r > 0. So Perron-Frobenius gives
   rho(G(4,16)) < rho(G(4,10))^2 for EVERY r > 0. Known theorem, hypotheses checked exactly.
   Hence U(r) = rho(G(4,16)(r))^(1/12) < U410(r). Same argument for G(4,4+6k).
Lower bound, all r (route L, best):
1. Kesten renewal with x-bridges: if A(z) = sum of weighted irreducible bridges and a partial sum equals 1 at z, then mu >= 1/z. Known, short proof.
2. Span 1 gives z(1+rz)/(1-rz) = 1, which is exactly P(r). Routine.
3. Add any irreducible bridge of span 2 (E E N W N E and its mirror, weight 2 r^2 z^6). The root 1/z strictly increases for every r. Routine.
Lower bound at benchmarks (hardest numerical step, r = 3/4):
1. Irreducible bridges up to span S from an infinite-height strip transfer matrix. Known method. S = 11 is enough, S = 12 has comfortable margin.
2. Certify in integers. Routine, but the renewal subtraction A_S = B_S - sum A_i B_(S-i) needs two-sided bounds on B_S (see brief).
Alternative routes: length-truncated bridge polynomials w
[... 2889 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:08:18

````
command:
cd /WORK/PC-9016405; python3 -I /TOOLS/list_issues.py PC-9016405 | head -40; head -c 9000 notes_statement.md; echo; echo =====; head -c 7000 notes_literature.md

description:
List public issues and read the brief and prior work
````

### TOOL RESULT  2026-12-31T17:08:18

````
0 issue(s) name PC-9016405
# Brief: PC-9016405 (pending proposal #16405)

## Exact statement
W_n = n-step SAWs on Z^2 from the origin, v(w) = number of vertical steps, c_n(1,r) = sum r^(v(w)), mu(1,r) = lim c_n^(1/n) = inf c_n^(1/n).
Copied: "Prove rigorous lower bounds and tighter two-sided rational brackets L(1, r) <= mu(1, r) <= U(1, r) for 0 < r < 1 ...
benchmark targets ... r = 1/10, 1/4, 1/2, 3/4: at each benchmark require L strictly above both displayed free lower comparisons and U strictly
below the upper bound from the rebuilt (4, 10) matrix. A single side, a subset, or all four discrete benchmarks counts as partial progress on
(0, 1); a full solution proves explicit bounds strictly improving on the span-1 partially-directed-walk lower bound and the (4, 10) upper bound
across all 0 < r < 1. Every submission provides exact rational bounds, a proof, and standalone exact-arithmetic verification code (with any
certificates)."
Success = all-r theorem (both sides) AND the four rational brackets AND an exact verifier.

## The bar
| r | P(r) span-1 | sqrt(r)*mu_K | L must exceed | U must be below (4,10) root |
|---|---|---|---|---|
| 1/10 | 1.1844288770 | 0.8327303018 | 1.1844288770 | (1.284577, 1.284578) |
| 1/4 | 1.4253905297 | 1.3166622151 | 1.4253905297 | (1.594024, 1.594025) |
| 1/2 | 1.7807764064 | 1.8620415617 | 1.8620415617 | (2.023183, 2.023184) |
| 3/4 | 2.1061072252 | 2.2805258530 | 2.2805258530 | (2.403980, 2.403981) |
P(r) = (1+r+sqrt(1+6r+r^2))/2. mu_K = 2^64/7005116370000000000. Source: input/proposal_issue.md. Compare in exact arithmetic by squaring.

## Upper bound, all r
G(m,n)_{ij}(r) = weighted number of n-step SAWs whose first m steps are walk i and last m steps are (a translate of) walk j. Weight only the last
n-m steps, or only the first n-m steps, consistently. Use all 100 four-step SAWs. The D_2 reduction is optional and has the same Perron root.
- Validity: c_(m+k(n-m)) <= max weight of an m-step walk times 1^T G^k 1, so mu <= rho(G)^(1/(n-m)). Also He Theorem 2.2 (needs primitivity).
- G(4,16) <= G(4,10)^2 coefficientwise: the first 10 and last 10 steps of a 16-step SAW overlap in 4 steps, and the pair determines the walk.
- Strict in at least one coefficient, G(4,10)^2 positive for r > 0, so rho(G(4,16)) < rho(G(4,10))^2 for all r > 0.
- U(r) = rho(G(4,16)(r))^(1/12). Rational certificates: positive integer vector v with G v <= lambda v, then check lambda <= U^12.
- Float values of U: 1.2753095, 1.5791987, 2.0031948, 2.3799592. G(4,22) is stronger and also covered (4+6k). Its cost was not tested.
  For other n the dominance argument needs n-4 to be a multiple of 6.

## Lower bound, all r
Bridge (x-direction): x(w_0) < x(w_i) <= x(w_n) for i >= 1. Horizontal step weight z, vertical r z.
B(z) = 1/(1-A(z)), A = irreducible bridges, A_1 = z(1+rz)/(1-rz), and A_1 = 1 gives exactly 1/z = P(r).
If a partial sum of A is >= 1 at z then B diverges at z, or the bridge sums do not decay, so mu(1,r) >= 1/z. Write this out from c_n >= b_n and b_n <= mu^n.
Span 2: E E N W N E and its mirror are irreducible (gap 0-1 is crossed once, but x = 1 is revisited, so there is no cut). Weight r^2 z^6 each.
L(r) = 1/z with z(1+rz)/(1-rz) + 2 r^2 z^6 = 1. All terms increase in z, so L(r) > P(r) strictly for all r > 0.
Float check: 1.19155, 1.44025, 1.79742, 2.12062. Better: use the full A_1 + ... + A_S (rational functions of z and r) as L_S(r).
Optional extras: L_S(r) increases to mu(1,r) (needs bridge constant = mu, Grimmett-Li Theorem 2.5), and
rho(G(4,n))^(1/(n-4)) <= (max row sum)^(1/(n-4)) <= (C c_n)^(1/(n-4)), which tends to mu(1,r).

## Benchmark lower bounds
B_S(z) = z * (sum over SAWs in the infinite vertical strip of S columns from the left column to the right column, up to vertical shift).
A_S = B_S - sum_{i<S} A_i B_(S-i). Float roots of sum_{s<=S} A_s = 1:
| S | r=.1 | r=.25 | r=.5 | r=.75 |
|---|---|---|---|---|
| 2 | 1.1945986 | 1.4573981 | 1.8424284 | 2.1906194 |
| 3 | 1.2021132 | 1.4755324 | 1.8710399 | 2.22
[... 3118 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:08:22

````
command:
cd /WORK/PC-9016405; cat input/proposal_issue.md; echo; echo ====; cat input/proposal_comments.md; echo ====; cat out/log.md out/sources.md; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<150 else '...') for k,v in d.items()})"; grep -o '"community_issue[^,]*\|"proposal_issue[^,]*' input/problem.json; python3 -c "import numpy,sympy,mpmath,scipy,sys;print(sys.version,numpy.__version__)"

description:
Read the proposal and initial logs
````

### TOOL RESULT  2026-12-31T17:08:23

````
# [New problem] Rigorous two-sided bounds on the connective constant of weighted square-lattice self-avoiding walks

### Field
Statistical physics (Percolation & random geometry)

### Statement
Let W_n be the set of n-step nearest-neighbour self-avoiding walks w = (w_0, ..., w_n) on Z^2 starting at (0, 0). Writing v(w) for the number of vertical steps (+-e_2), assign weight r^(v(w)) for r > 0 (horizontal weight 1, vertical weight r) and set c_n(1, r) = sum_{w in W_n} r^(v(w)). By submultiplicativity, mu(1, r) = lim_{n -> infinity} c_n(1, r)^(1/n) = inf_{n >= 1} c_n(1, r)^(1/n) exists and is finite. By axis swap, mu(1, r) = r * mu(1, 1/r), so 0 < r < 1 covers all anisotropic ratios.

**Problem:** Prove rigorous lower bounds and tighter two-sided rational brackets L(1, r) <= mu(1, r) <= U(1, r) for 0 < r < 1, pursuing the lower-bound direction proposed in Qidong He (2025, Section 5) and improving on published upper bounds. Our proposed benchmark targets (not posed in He 2025) are r = 1/10, 1/4, 1/2, 3/4: at each benchmark require L strictly above both displayed free lower comparisons and U strictly below the upper bound from the rebuilt (4, 10) matrix. A single side, a subset, or all four discrete benchmarks counts as partial progress on (0, 1); a full solution proves explicit bounds strictly improving on the span-1 partially-directed-walk lower bound and the (4, 10) upper bound across all 0 < r < 1. Every submission provides exact rational bounds, a proof, and standalone exact-arithmetic verification code (with any certificates).

### Best known result
- Published upper bounds: Qidong He (*J. Phys. A* 58 (2025) 505003, Table 1) prints closed-form upper bounds up to (m, n) = (1, 4): mu(1, r) <= ((1 + 12\*r\*(1 + r) + r^3 + sqrt(1 + 24\*r + 136\*r^2 + 254\*r^3 + 136\*r^4 + 24\*r^5 + r^6)) / 2)^(1/3), giving 1.3164848290, 1.6655348142, 2.1365726830, 2.5466582665 at r = 1/10, 1/4, 1/2, 3/4. Figure 1 plots contours up to (4, 10) without a table; our own exact reconstruction of He's (4, 10) matrices (not printed in He 2025) places the sixth roots of their Perron roots in (1.284577, 1.284578), (1.594024, 1.594025), (2.023183, 2.023184), (2.403980, 2.403981).
- Lower bounds and open direction: He (2025, Section 5) proposes extending unweighted lower-bound methods to weighted walks. General weighted lower bounds exist in Grimmett and Li (arXiv:1804.05380v2): finite-length bridge bounds w(beta_n) <= beta^n = mu^n ((2.10) and Theorem 2.5) and the continuity lower bound of Theorem 2.7 ((2.14), from which our own specialisation gives mu(1, r) >= r * mu(1, 1)).
- Free comparison bounds (at r = 1/10, 1/4, 1/2, 3/4): span-1 partially directed walks give (1 + r + sqrt(1 + 6*r + r^2)) / 2: 1.1844288770, 1.4253905297, 1.7807764064, 2.1061072252; the quarter-turn AM-GM bound sqrt(r) * mu(1, 1) with Kamieth's unrefereed unweighted lower bound mu(1, 1) > 2^64/7005116370000000000 (2.633324430227..., 26 December 2026) gives 0.8327303018, 1.3166622151, 1.8620415617, 2.2805258530; monotonicity mu(1, r) <= mu(1, 1) with Tomar's unrefereed unweighted upper bound 105432502045487/39656386815908 (< 2.6586513, 28 November 2026) is weaker than He's Table 1 at all four ratios.

### Why it matters
Upper bounds U on mu(1, r) give sufficient conditions for convergence of the anisotropic SAW generating function (step fugacity below 1/U) and can inform Peierls estimates for anisotropic contour models (He 2025, Sections 4 and 5); Grimmett and Li (2019) treat weighted walks and bridges. Physics Commons tracks the isotropic constant mu(1, 1) under PC-843 and PC-15457; the anisotropic case tests weighted transfer-matrix and bridge methods away from D_4 symmetry.

### How an answer can be checked
A submission provides exact rational bounds L(1, r) and/or U(1, r), a proof, and standalone exact-arithmetic verification code (with any certificates). Weighted D_2 Alm matrices or dead-cell bridge automata can be checked in exact integer arithmetic via transitions and Collatz-W
[... 5679 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:08:23

````
command:
cd /WORK/PC-9016405; wc -l probe/*; cat probe/bridge.cpp; cat probe/dom.cpp; cat runs/dom.log

description:
Read the probe programs
````

### TOOL RESULT  2026-12-31T17:08:23

````
54 probe/alm
    15 probe/alm.cpp
    42 probe/bridge
    41 probe/bridge.cpp
    36 probe/check
    50 probe/check.cpp
    41 probe/dom
    12 probe/dom.cpp
    42 probe/margin
    42 probe/margin.cpp
    10 probe/simple.py
   385 total
// weighted bridges of span S (x-direction), horizontal weight x, vertical r*x. float probe
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; 
struct T{int from,to;int e;}; // e: 0 none 1 top 2 right 3 both ; to=-1 complete
struct TM{int S; vector<vector<T>> tr; vector<int> n; int empty0;
 static int g(u s,int p){return (s>>(3*p))&7;} static u st(u s,int p,int v){return (s&~(7ULL<<(3*p)))|((u)v<<(3*p));}
 static int partner(u s,int p){int v=g(s,p),d=v==1?1:-1,c=0;for(int q=p;;q+=d){int w=g(s,q);if(w==1)c++;if(w==2)c--;if(c==0)return q;}}
 TM(int S):S(S){ // rows: states at row start: pos0=0 (left edge), pos i = bottom of col i
  vector<unordered_map<u,int>> id(S+1); vector<vector<u>> L(S+1); tr.resize(S);
  id[0][0]=0;L[0].push_back(0); vector<size_t> done(S,0); bool ch=true;
  auto get=[&](int k,u s){auto it=id[k].find(s);if(it!=id[k].end())return it->second;int j=L[k].size();id[k][s]=j;L[k].push_back(s);return j;};
  while(ch){ch=false;for(int i=1;i<=S;i++){for(;done[i-1]<L[i-1].size();done[i-1]++){ch=true;int f=done[i-1];u s=L[i-1][f];
   int a=g(s,i-1),b=g(s,i);bool h3=false,h4=false;for(int q=0;q<=S;q++){h3|=g(s,q)==3;h4|=g(s,q)==4;}
   u z=st(st(s,i-1,0),i,0);
   auto out=[&](u t,int e){ if(i==S){ if(g(t,S))return; t<<=3; if(t==0)return; tr[i-1].push_back({f,get(0,t),e});} else tr[i-1].push_back({f,get(i,t),e});};
   auto comp=[&](u t){if(t==0)tr[i-1].push_back({f,-1,0});};
   bool cs=(i==1&&!h3),ce=(i==S&&!h4);
   if(!a&&!b){ if(i==S&&z==0){} else out(z,0); out(st(st(z,i-1,1),i,2),3);
     if(cs){out(st(z,i-1,3),1);out(st(z,i,3),2);} if(ce){out(st(z,i-1,4),1);} if(cs&&ce)comp(z);}
   else if(!a||!b){int v=a?a:b,p=a?i-1:i; out(st(z,i-1,v),1);out(st(z,i,v),2);
     if(cs){if(v==4)comp(z);else {out(st(z,partner(s,p),3),0);}}
     if(ce){if(v==3)comp(z);else {out(st(z,partner(s,p),4),0);}} }
   else { if(a==1&&b==2)continue; if(a>=3&&b>=3){comp(z);continue;}
     if(a>=3){out(st(z,partner(s,i),a),0);} else if(b>=3){out(st(z,partner(s,i-1),b),0);}
     else if(a==2&&b==1)out(z,0); else if(a==1){int q=partner(s,i);out(st(z,q,1),0);} else {int q=partner(s,i-1);out(st(z,q,2),0);} }
  }}}
  for(int k=0;k<S;k++)n.push_back(L[k].size());
 }
 double eval(double x,double r){vector<double> v(n[0],0.0),w;v[0]=1;double tot=0;double W[4]={1,r*x,x,r*x*x};
  for(int it=0;it<5000;it++){double add=0;for(int k=0;k<S;k++){int m=k+1<S?n[k+1]:n[0];w.assign(m,0.0);
    for(auto&t:tr[k]){double q=v[t.from]*W[t.e];if(t.to<0)add+=q;else w[t.to]+=q;}v.swap(w);}
   tot+=add; if(it>5&&add<1e-13*tot)break; if(tot>1e6)return 1e6;} return tot*x;}
};
int main(int c,char**a){int M=atoi(a[1]);vector<TM*> t;double rs[4]={.1,.25,.5,.75},prev[4]={1.18,1.42,1.78,2.10};
 for(int S=1;S<=M;S++){t.push_back(new TM(S));printf("S=%d states=%d",S,t.back()->n[0]);
  for(int j=0;j<4;j++){double r=rs[j];auto F=[&](double mu){double x=1/mu;vector<double>B(S+1),A(S+1);B[0]=1;double s=0;
     for(int k=1;k<=S;k++){B[k]=t[k-1]->eval(x,r);A[k]=B[k];for(int i=1;i<k;i++)A[k]-=A[i]*B[k-i];s+=A[k];}return s-1;};
   double m0=prev[j],m1=m0*1.004,f0=F(m0),f1=F(m1);for(int i=0;i<6&&fabs(m1-m0)>1e-9;i++){double m2=m1-f1*(m1-m0)/(f1-f0);m0=m1;f0=f1;m1=m2;f1=F(m1);}
   prev[j]=m1;printf("  r=%.2f mu>=%.7f",r,m1);}
  puts("");fflush(stdout);}
}
// coefficientwise check G(4,16) <= G(4,10)^2 as polynomials in r; primitivity of G(4,10)
#include <bits/stdc++.h>
using namespace std; int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1}; typedef long long ll; typedef vector<vector<vector<ll>>> P;
int m=4; bool occ[80][80]; int d[64]; map<vector<int>,int> id;
int key(int f){return id.at(vector<int>(d+f,d+f+m));}
void pre(int k,int x,int y){if(k==m){int s=id.size();id[vector<int>(d,d+m)]=s;return;}for(int i=0;i<4;i++){int X=x+dx[i],Y=y+dy[i];if(occ[X]
[... 1284 more characters cut ...]
````

## ASSISTANT  2026-12-31T17:09:28

Plan is clear. First I test two ideas that could tighten the brackets a lot. One is bridges in the other direction, and the other is finite-memory automata for the upper side.

### TOOL CALL Bash  2026-12-31T17:09:38

````
command:
cd /WORK/PC-9016405; mkdir -p out/src out/runs work; cat runs/bridge.log | cut -c1-140; cat runs/alm16.log
sed -e 's/double W\[4\]={1,r\*x,x,r\*x\*x}/double W[4]={1,x,r*x,r*x*x}/' -e 's/return tot\*x;/return tot*x*r;/' -e 's/it<5000/it<100000/' probe/bridge.cpp > work/ybridge.cpp
g++ -O2 -o work/ybridge work/ybridge.cpp && time timeout 600 work/ybridge 10
cat > work/mem.cpp <<'E'
// memory-k automaton (no loop of length <=k), state = set of (dx,dy,remaining) still dangerous; float power iteration, D2 not used
#include <bits/stdc++.h>
using namespace std; typedef array<signed char,3> C; typedef vector<C> St;
int main(int c,char**a){int k=atoi(a[1]);map<St,int> id;vector<St> L;vector<array<int,4>> tr;
 int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};
 auto canon=[&](St&s){sort(s.begin(),s.end());};
 auto get=[&](St s){ // reflect canon
   St best;for(int f=0;f<4;f++){St t=s;for(auto&q:t){if(f&1)q[0]=-q[0];if(f&2)q[1]=-q[1];}canon(t);if(f==0||t<best)best=t;}
   auto it=id.find(best);if(it!=id.end())return it->second;int j=L.size();id[best]=j;L.push_back(best);return j;};
 get(St());for(size_t i=0;i<L.size();i++){St s=L[i];array<int,4> t;for(int e=0;e<4;e++){bool bad=false;St n;
   for(auto&q:s)if(q[0]==dx[e]&&q[1]==dy[e])bad=true; if(bad){t[e]=-1;continue;}
   // cells: q=(pos rel to head, remaining steps budget)
   for(auto q:s){C p={(signed char)(q[0]-dx[e]),(signed char)(q[1]-dy[e]),(signed char)(q[2]-1)};if(abs(p[0])+abs(p[1])<=p[2])n.push_back(p);}
   C o={(signed char)-dx[e],(signed char)-dy[e],(signed char)(k-1)};n.push_back(o);t[e]=get(n);}
  tr.push_back(t);}
 int N=L.size();printf("k=%d states %d",k,N);double rs[5]={.1,.25,.5,.75,1};
 for(double r:rs){vector<double>v(N,1),w(N);double lo=0,hi=9;for(int it=0;it<3000;it++){lo=1e9;hi=0;for(int i=0;i<N;i++){double q=v[i]*0;for(int e=0;e<4;e++)if(tr[i][e]>=0)q+=(e&1?r:1)*v[tr[i][e]];w[i]=q;}
   double m=0;for(int i=0;i<N;i++){double z=w[i]/v[i];hi=max(hi,z);if(i)lo=min(lo,z);m=max(m,w[i]);}for(int i=0;i<N;i++)v[i]=(w[i]/m+v[i]*0.3)/1.3;if(hi-lo<1e-8)break;}printf(" %.7f",hi);}puts("");}
E
g++ -O2 -o work/mem work/mem.cpp && for k in 4 6 8 10 12 14 16; do timeout 300 work/mem $k; done

description:
Test y-direction bridges and memory automata in floating point

timeout:
600000
````

### TOOL RESULT  2026-12-31T17:09:56

````
S=1 states=3  r=0.10 mu>=1.1844289  r=0.25 mu>=1.4253905  r=0.50 mu>=1.7807764  r=0.75 mu>=2.1061072
S=2 states=7  r=0.10 mu>=1.1945986  r=0.25 mu>=1.4573981  r=0.50 mu>=1.8424284  r=0.75 mu>=2.1906194
S=3 states=17  r=0.10 mu>=1.2021132  r=0.25 mu>=1.4755324  r=0.50 mu>=1.8710399  r=0.75 mu>=2.2262091
S=4 states=42  r=0.10 mu>=1.2077161  r=0.25 mu>=1.4867254  r=0.50 mu>=1.8869180  r=0.75 mu>=2.2451141
S=5 states=106  r=0.10 mu>=1.2119712  r=0.25 mu>=1.4941853  r=0.50 mu>=1.8968786  r=0.75 mu>=2.2566952
S=6 states=272  r=0.10 mu>=1.2152721  r=0.25 mu>=1.4994673  r=0.50 mu>=1.9036649  r=0.75 mu>=2.2644633
S=7 states=708  r=0.10 mu>=1.2178871  r=0.25 mu>=1.5033854  r=0.50 mu>=1.9085643  r=0.75 mu>=2.2700070
S=8 states=1865  r=0.10 mu>=1.2199993  r=0.25 mu>=1.5063988  r=0.50 mu>=1.9122553  r=0.75 mu>=2.2741454
S=9 states=4963  r=0.10 mu>=1.2217352  r=0.25 mu>=1.5087833  r=0.50 mu>=1.9151280  r=0.75 mu>=2.2773423
S=10 states=13323  r=0.10 mu>=1.2231839  r=0.25 mu>=1.5107139  r=0.50 mu>=1.9174222  r=0.75 mu>=2.2798791
S=11 states=36037  r=0.10 mu>=1.2244092  r=0.25 mu>=1.5123068  r=0.50 mu>=1.9192929  r=0.75 mu>=2.2819365
(4,16) size 100  r=0.10 U=1.2753095  r=0.25 U=1.5791987  r=0.50 U=2.0031948  r=0.75 U=2.3799592  r=1.00 U=2.7307632
r=0.10 biased-ratio est(gamma=43/32): 1.23453 1.23375
r=0.25 biased-ratio est(gamma=43/32): 1.52485 1.52402
r=0.50 biased-ratio est(gamma=43/32): 1.93295 1.93199
r=0.75 biased-ratio est(gamma=43/32): 2.29621 2.29510
r=1.00 biased-ratio est(gamma=43/32): 2.63460 2.63334
S=1 states=3  r=0.10 mu>=1.1844289  r=0.25 mu>=1.4253905  r=0.50 mu>=1.7807764  r=0.75 mu>=2.1061072
S=2 states=7  r=0.10 mu>=1.2133706  r=0.25 mu>=1.4790988  r=0.50 mu>=1.8585516  r=0.75 mu>=2.1988884
S=3 states=17  r=0.10 mu>=1.2228474  r=0.25 mu>=1.4972359  r=0.50 mu>=1.8864160  r=0.75 mu>=2.2339937
S=4 states=42  r=0.10 mu>=1.2273604  r=0.25 mu>=1.5060263  r=0.50 mu>=1.9002693  r=0.75 mu>=2.2518345
S=5 states=106  r=0.10 mu>=1.2299423  r=0.25 mu>=1.5111226  r=0.50 mu>=1.9084377  r=0.75 mu>=2.2624955
S=6 states=272  r=0.10 mu>=1.2315895  r=0.25 mu>=1.5144080  r=0.50 mu>=1.9137710  r=0.75 mu>=2.2695239
S=7 states=708  r=0.10 mu>=1.2327198  r=0.25 mu>=1.5166814  r=0.50 mu>=1.9174988  r=0.75 mu>=2.2744738
S=8 states=1865  r=0.10 mu>=1.2335370  r=0.25 mu>=1.5183366  r=0.50 mu>=1.9202353  r=0.75 mu>=2.2781299
S=9 states=4963  r=0.10 mu>=1.2341516  r=0.25 mu>=1.5195889  r=0.50 mu>=1.9223199  r=0.75 mu>=2.2809293
S=10 states=13323  r=0.10 mu>=1.2346283  r=0.25 mu>=1.5205652  r=0.50 mu>=1.9239547  r=0.75 mu>=2.2831343

real	0m11.405s
user	0m11.385s
sys	0m0.015s
k=4 states 9 1.3048239 1.6324670 2.0763171 2.4674391 2.8311772
k=6 states 33 1.2911321 1.6037314 2.0355928 2.4189143 2.7755911
k=8 states 147 1.2817871 1.5873609 2.0133156 2.3919132 2.7444582
k=10 states 727 1.2750539 1.5766570 1.9990262 2.3747971 2.7247990
k=12 states 3813 1.2700039 1.5691346 1.9891645 2.3630068 2.7112523
k=14 states 20793 1.2660967 1.5635802 1.9819550 2.3544043 2.7013743
k=16 states 116821 1.2629969 1.5593190 1.9764571 2.3478501 2.6938489
````

### TOOL CALL Bash  2026-12-31T17:11:38

````
command:
cd /WORK/PC-9016405; cat > notes.md <<'E'
# Notes
- y-direction bridges (span vertical) much better than x: S=10 gives 1.2346283 1.5205652 1.9239547 2.2831343 (work/ybridge.cpp).
- memory-k walks U_k (every k-step window SAW): k=12 beats G(4,16). k=16: 1.2629969 1.5593190 1.9764571 2.3478501 (work/mem.cpp)
- all-r upper: U_k<=U_10<=rho(B)^(1/12)<U410, B=16-step memory-10 walks grouped by first/last 4, B<=G(4,10)^2, one witness, G^2>0.
- all-r lower: A_1=q(1+z)/(1-z), q=rz; A_2=2q^4F^2/(1-q^2a^2), a=z/(1-z), F=z(1+z+z^2)/((1-z)^2(1+z)); L_2 root of A1+A2=1.
- convergence: L_S->mu (weighted Hammersley-Welsh), U_k<=c_k^(1/k)->mu.
- certify strip Green function by super/sub-solutions in integers.
E
cat > work/l2.py <<'E'
def L2(r):
    lo,hi=1e-6,1-1e-9
    for _ in range(200):
        z=(lo+hi)/2;q=r*z;a=z/(1-z);F=z*(1+z+z*z)/((1-z)**2*(1+z))
        ok=q*q*a*a<1 and q*(1+z)/(1-z)+2*q**4*F*F/(1-q*q*a*a)<1
        lo,hi=(z,hi) if ok else (lo,z)
    return 1/lo
print([round(L2(r),7) for r in(.1,.25,.5,.75,1)])
E
python3 -I work/l2.py
sed -e 's|C o={|St m2;/*geo*/C o={|' work/mem.cpp > work/geo.cpp
python3 - <<'E'
p='work/geo.cpp';s=open(p).read()
s=s.replace("n.push_back(o);t[e]=get(n);","n.push_back(o);prune(n);t[e]=get(n);")
s=s.replace(" get(St());for(size_t i=0"," auto prune=[&](St&n){static int D[64][64];for(;;){memset(D,-1,sizeof D);for(auto&q:n)D[q[0]+32][q[1]+32]=-2-0;vector<pair<int,int>>Q{{32,32}};D[32][32]=0;map<pair<int,int>,int> hit;for(size_t h=0;h<Q.size();h++){auto [x,y]=Q[h];if(D[x][y]>=k-1)break;for(int e=0;e<4;e++){int X=x+dx[e],Y=y+dy[e];if(X<1||Y<1||X>62||Y>62)continue;if(D[X][Y]==-2){if(!hit.count({X,Y}))hit[{X,Y}]=D[x][y]+1;}else if(D[X][Y]==-1){D[X][Y]=D[x][y]+1;Q.push_back({X,Y});}}}St m;for(auto&q:n){auto it=hit.find({q[0]+32,q[1]+32});if(it!=hit.end()&&it->second<=q[2])m.push_back(q);}if(m.size()==n.size())break;n=m;}};\n get(St());for(size_t i=0",1)
open(p,'w').write(s)
E
g++ -O2 -std=c++17 -o work/geo work/geo.cpp && for k in 10 12 14 16 18; do (timeout 100 work/geo $k > runs/geo$k.log 2>&1 &) ; done; (timeout 100 work/ybridge 12 > runs/yb12.log &); sleep 75; cat runs/geo*.log; tail -n +11 runs/yb12.log; head -5 notes_literature.md | cut -c1-600

description:
Check the span-2 formula and the pruned automaton in parallel
````

### TOOL RESULT  2026-12-31T17:12:54

````
[1.2133706, 1.4790988, 1.8585516, 2.1988884, 2.5173673]
k=10 states 535 1.2750958 1.5767726 1.9991897 2.3749924 2.7250231
k=12 states 4429 1.2700511 1.5692423 1.9893194 2.3631965 2.7114714
k=14 states 36257 1.2661396 1.5636664 1.9820816 2.3545612 2.7015559
k=16 states 337597 1.2630373 1.5593975 1.9765724 2.3479918 2.6940126
S=11 states=36037  r=0.10 mu>=1.2350073  r=0.25 mu>=1.5213448  r=0.50 mu>=1.9252671  r=0.75 mu>=2.2849110
The search for earlier work is still running (started 2026-12-31 17:08 UTC).
````

### TOOL CALL Bash  2026-12-31T17:15:07

````
command:
cd /WORK/PC-9016405; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: two-sided bounds on the connective constant mu(1,r) of weighted square-lattice SAWs.

  python3 -I verify.py               all claims, one line per claim, exit code 0 only if all pass
  python3 -I verify.py --part NAME   one part: algebra, matrix, lower:J, upper:J  (J = 0..3)
  python3 -I verify.py --r 2/5       certified rational bracket for another rational ratio

Floating point is used only to propose vectors.  Every accepted inequality is tested in integers."""
import sys, time
from fractions import Fraction as Fr
from array import array
from itertools import product
import numpy as np
from scipy.sparse import csr_matrix

RS = [Fr(1, 10), Fr(1, 4), Fr(1, 2), Fr(3, 4)]
SPAN, MEM = 12, 18
# printed brackets, in units of 10^-6 (these are the digits of the README)
LOW = [0, 0, 0, 0]
UPP = [0, 0, 0, 0]
HE = [(1284577, 1284578), (1594024, 1594025), (2023183, 2023184), (2403980, 2403981)]
M6 = 10**6
DX, DY = (1, 0, -1, 0), (0, 1, 0, -1)
T0 = time.time()

def say(*a):
    print(*a, flush=True)

# ---------------------------------------------------------------- strip transfer matrix (vertical bridges)
# Frontier word: S+1 plugs, 3 bits each. 0 none, 1 "(", 2 ")", 3 joined to the start, 4 joined to the end.
# Edge class of a transition: 0 none, 1 along the strip (z), 2 across the strip (q = r z), 3 both.
def partner(s, p):
    d = 3 if (s >> p) & 7 == 1 else -3
    c = 0
    while True:
        w = (s >> p) & 7
        if w == 1: c += 1
        elif w == 2: c -= 1
        if c == 0: return p
        p += d

def strip(S):
    """layers[i] = (from, to, class) arrays for site i+1 of a row, finals[i] = (from, class 0), sizes."""
    ids = [dict() for _ in range(S)]
    lst = [[] for _ in range(S)]
    tr = [(array('i'), array('i'), array('b')) for _ in range(S)]
    fin = [array('i') for _ in range(S)]
    ids[0][0] = 0; lst[0].append(0)
    done = [0] * S
    m3 = sum(1 << (3 * k) for k in range(S + 1))
    while any(done[i] < len(lst[i]) for i in range(S)):
        for i in range(1, S + 1):
            L = lst[i - 1]; F, T, E = tr[i - 1]; fi = fin[i - 1]
            last = i == S
            ni = 0 if last else i
            D, N = ids[ni], lst[ni]
            pa, pb = 3 * (i - 1), 3 * i
            j = done[i - 1]
            while j < len(L):
                s = L[j]
                a, b = (s >> pa) & 7, (s >> pb) & 7
                z = s & ~((7 << pa) | (7 << pb))
                lo, hi1, hi2 = s & m3, (s >> 1) & m3, (s >> 2) & m3
                cs = i == 1 and not (lo & hi1)     # start may be placed here
                ce = last and not hi2              # end may be placed here
                out = []; comp = False
                if not a and not b:
                    if not (last and z == 0): out.append((z, 0))
                    out.append((z | 1 << pa | 2 << pb, 3))
                    if cs: out.append((z | 3 << pa, 1)); out.append((z | 3 << pb, 2))
                    if ce: out.append((z | 4 << pa, 1))
                    comp = cs and ce
                elif not a or not b:
                    v = a or b; p = pa if a else pb
                    out.append((z | v << pa, 1)); out.append((z | v << pb, 2))
                    if cs:
                        if v == 4: comp = True
                        else:
                            q = partner(s, p); out.append((z & ~(7 << q) | 3 << q, 0))
                    if ce:
                        if v == 3: comp = True
                        else:
                            q = partner(s, p); out.append((z & ~(7 << q) | 4 << q, 0))
                elif a == 1 and b == 2: pass       # would close a loop
                elif a >= 3 and b >= 3: comp = True
                elif a >= 3:
                    q = partner(s, pb); out.append((z & ~(7 << q) | a << q, 0))
                elif b >= 3:
                    q = partner(s, pa); out.append((z & ~(7 << q) | b << q, 0))
                elif a == 2 and b == 1: out.append((z, 0))
                elif a == 1:
                    q = partner(s, pb); out.append((z & ~(7 << q) | 1 << q, 0))
                else:
                    q = partner(s, pa); out.append((z & ~(7 << q) | 2 << q, 0))
                if comp and z == 0: fi.append(j)
                for t, e in out:
                    if last:
                        if (t >> pb) & 7: continue
                        t <<= 3
                        if t == 0: continue
                    k = D.get(t)
                    if k is None:
                        k = D[t] = len(N); N.append(t)
                    F.append(j); T.append(k); E.append(e)
                j += 1
            done[i - 1] = j
    return tr, fin, [len(x) for x in lst]

def strip_series(S, nmax):
    """exact coefficients {(horizontal, vertical): count} of B_S up to total length nmax."""
    tr, fin, n = strip(S)
    adj = []
    for F, T, E in tr:
        d = {}
        for f, t, e in zip(F, T, E): d.setdefault(f, []).append((t, e))
        adj.append(d)
    cost = [(0, 0), (1, 0), (0, 1), (1, 1)]
    res, cur = {}, {(0, 0, 0): 1}
    while cur:
        for i in range(S):
            fs, nxt = set(fin[i]), {}
            for (s, h, v), c in cur.items():
                if s in fs: res[h, v + 1] = res.get((h, v + 1), 0) + c
                for t, e in adj[i].get(s, ()):
                    a, b = h + cost[e][0], v + cost[e][1]
                    if a + b + 1 <= nmax: nxt[t, a, b] = nxt.get((t, a, b), 0) + c
            cur = nxt
    return res

def brute_bridges(nmax):
    """direct enumeration of vertical bridges: {span: {(h, v): count}}, and the irreducible ones."""
    allb, irr = {}, {}
    path = [(0, 0)]; occ = {(0, 0)}
    def rec(h, v, top):
        x, y = path[-1]
        if y == top and y > 0:
            d = allb.setdefault(y, {}); d[h, v] = d.get((h, v), 0) + 1
            cut = False
            for lev in range(1, y):
                if sum(1 for a, b in zip(path, path[1:]) if {a[1], b[1]} == {lev, lev + 1}) == 1: cut = True
            if not cut:
                d = irr.setdefault(y, {}); d[h, v] = d.get((h, v), 0) + 1
        if h + v == nmax: return
        for e in range(4):
            p = (x + DX[e], y + DY[e])
            if p[1] <= 0 or p in occ: continue
            path.append(p); occ.add(p)
            rec(h + (e % 2 == 0), v + (e % 2), max(top, p[1]))
            path.pop(); occ.remove(p)
    rec(0, 0, 0)
    return allb, irr

# ---------------------------------------------------------------- certified strip sums
SC = 56            # vectors are integers in units of 2^-56
WB = 31            # weights are integers in units of 2^-31
MASK = (1 << WB) - 1

def scaled(w, x, up):
    """floor or ceil of w*x/2^31 for 0 <= w < 2^62, 0 <= x < 2^31, exact in int64."""
    lo = (w & MASK) * x
    if up: lo = lo + MASK
    return (w >> WB) * x + (lo >> WB)

class Strip:
    def __init__(self, S):
        tr, fin, self.n = strip(S)
        self.S, self.lay = S, []
        for i in range(S):
            F, T, E = (np.frombuffer(a, dtype=t) for a, t in zip(tr[i], (np.int32, np.int32, np.int8)))
            m = self.n[(i + 1) % S]
            if len(T) == 0:
                self.lay.append((F, T, E, T, T, m)); continue
            o = np.argsort(T, kind='stable'); F, T, E = F[o], T[o], E[o]
            st = np.flatnonzero(np.r_[True, T[1:] != T[:-1]])
            self.lay.append((F, T, E, st, T[st], m))
        self.fin = [np.frombuffer(a, dtype=np.int32) if len(a) else np.zeros(0, np.int32) for a in fin]
        self.maxdeg = max([1] + [int(np.diff(np.r_[l[3], len(l[1])]).max()) for l in self.lay if len(l[1])])

    def bounds(self, z, r, need_upper=True):
        """rational lo <= C_S(z) <= hi, C_S = weighted walks inside the strip. hi=None if not wanted."""
        S = self.S; q = r * z
        ex = [Fr(1), z, q, z * q]
        wl = [int(x * 2**WB) for x in ex]
        wu = [-int(-(x * 2**WB) // 1) for x in ex]
        assert all(0 <= Fr(a, 2**WB) <= x <= Fr(b, 2**WB) for a, x, b in zip(wl, ex, wu))
        res = []
        for up in (True, False):                   # the upper vector is also needed for the lower bound
            w = np.array(wu if up else wl, dtype=np.int64)
            eps = 2.0**-46; infl = 1 + 1e-11 if up else 1 - 1e-11
            mats = [csr_matrix((w[E] / 2.0**WB * infl, (T, F)), shape=(m, self.n[i]))
                    for i, (F, T, E, _, _, m) in enumerate(self.lay)]
            x = [np.zeros(k) for k in self.n]
            for it in range(4000):
                old = x[0]
                for i in range(S):
                    y = mats[i] @ x[i]
                    if (i + 1) % S == 0: y[0] += 1.0
                    y = y + eps if up else np.maximum(y - eps, 0.0)
                    if i + 1 < S: x[i + 1] = y
                x[0] = y
                if it > 3 and np.max(np.abs(y - old)) < 2.0**-50: break
            else: raise RuntimeError('no convergence')
            # one more sweep so that all layers belong to the same vector
            for i in range(S - 1):
                y = mats[i] @ x[i]; x[i + 1] = y + eps if up else np.maximum(y - eps, 0.0)
            X = [np.floor(v * 2.0**SC).astype(np.int64) for v in x]
            mx = max(int(v.max()) for v in X)
            assert mx * (self.maxdeg + 1) < 2**62 and min(int(v.min()) for v in X) >= 0
            # exact test: up: X >= source + X T + 1 unit ; down: X <= source + X T
            for i in range(S):
                F, T, E, st, tt, m = self.lay[i]
                rhs = np.zeros(m, dtype=np.int64)
                if len(T): rhs[tt] = np.add.reduceat(scaled(X[i][F], w[E], up), st)
                if (i + 1) % S == 0: rhs[0] += 1 << SC
                Y = X[(i + 1) % S]
                ok = np.all(Y >= rhs + 1) if up else np.all(Y <= rhs)
                if not ok: raise RuntimeError('certificate rejected (S=%d, upper=%s)' % (S, up))
            res.append(Fr(sum(int(X[i][self.fin[i]].sum(dtype=object)) if len(self.fin[i]) else 0
                              for i in range(S)), 2**SC))
        return res[1], res[0]

_strips = {}
def get_strip(S):
    if S not in _strips: _strips[S] = Strip(S)
    return _strips[S]

def renewal_mass(L, r, S):
    """certified lower bound of A_1+...+A_S at z = 1/L."""
    z = 1 / L; q = r * z
    Bl, Bu, Al, Au = [Fr(1)], [Fr(1)], [Fr(0)], [Fr(0)]
    for s in range(1, S + 1):
        lo, hi = get_strip(s).bounds(z, r)
        Bl.append(q * lo); Bu.append(q * hi)
        Al.append(max(Fr(0), Bl[s] - sum(Au[i] * Bu[s - i] for i in range(1, s))))
        Au.append(Bu[s] - sum(Al[i] * Bl[s - i] for i in range(1, s)))
    return sum(Al), sum(Au)

# ---------------------------------------------------------------- memory automaton
def automaton(k):
    """states: forbidden sites near the head with remaining time, up to the reflections of the two axes."""
    code = lambda x, y, m: (x + 32) << 12 | (y + 32) << 6 | m
    tab = {}
    for e in range(4):
        for fx in (1, -1):
            for fy in (1, -1):
                t = {}
                for x in range(-k, k + 1):
                    for y in range(-k + abs(x), k - abs(x) + 1):
                        for m in range(1, k):
                            X, Y = x - DX[e], y - DY[e]
                            t[code(x, y, m)] = code(fx * X, fy * Y, m - 1) if abs(X) + abs(Y) <= m - 1 else 0
                tab[e, fx, fy] = t
    # after step e reflect so that the last step points in a positive direction. One free reflection remains.
    opts = []
    for e in range(4):
        fx = [DX[e]] * 2 if DX[e] else [1, -1]
        fy = [DY[e]] * 2 if DY[e] else [1, -1]
        new = code(-abs(DX[e]), -abs(DY[e]), k - 1)
        opts.append(tuple((tab[e, a, b].__getitem__, new) for a, b in zip(fx, fy)))
    hit = [{code(DX[e], DY[e], m) for m in range(1, k)} for e in range(4)]
    ids = {(): 0}; lst = [()]; nxt = array('i')
    j = 0
    while j < len(lst):
        s = lst[j]; j += 1
        for e in range(4):
            if not hit[e].isdisjoint(s): nxt.append(-1); continue
            best = None
            for g, new in opts[e]:
                t = [c for c in map(g, s) if c]; t.append(new); t.sort(); t = tuple(t)
                if best is None or t < best: best = t
            i = ids.get(best)
            if i is None: i = ids[best] = len(lst); lst.append(best)
            nxt.append(i)
    return np.frombuffer(nxt, dtype=np.int32).reshape(-1, 4)

def upper_vector(nx, r, sweeps=3000, tol=2e-8):
    n = len(nx); rows, cols, val = [], [], []
    for e in range(4):
        ok = np.flatnonzero(nx[:, e] >= 0)
        rows.append(ok); cols.append(nx[ok, e]); val.append(np.full(len(ok), float(r) if e % 2 else 1.0))
    A = csr_matrix((np.concatenate(val), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    v = np.ones(n)
    for it in range(sweeps):
        w = A @ v
        if it % 20 == 19:
            q = w / v
            if q.max() - np.median(q) < tol: break
        v = w + 0.3 * w.max() / v.max() * v; v /= v.max()
    return v, float((A @ v / v).max())

def upper_check(nx, v, r, lam):
    """exact test of T V <= lam V with V a positive integer vector, lam in units of 10^-6."""
    V = np.maximum(np.floor(v * 2.0**33).astype(np.int64), 1)
    p, q = r.numerator, r.denominator
    assert 2 * (p + q) * M6 < 2**29 and lam * q < 2**29 and int(V.max()) <= 2**33
    s = np.zeros(len(nx), dtype=np.int64)
    for e in range(4):
        t = nx[:, e]
        s += np.where(t >= 0, V[np.maximum(t, 0)], 0) * (p if e % 2 else q)
    return bool(np.all(s * M6 <= lam * q * V))

# ---------------------------------------------------------------- the (4,10) matrix
def alm410():
    walks = []
    def rec(path, dirs, n):
        if len(dirs) == n: walks.append(tuple(dirs)); return
        x, y = path[-1]
        for e in range(4):
            p = (x + DX[e], y + DY[e])
            if p in path: continue
            path.append(p); dirs.append(e); rec(path, dirs, n); path.pop(); dirs.pop()
    rec([(0, 0)], [], 4); four = {w: i for i, w in enumerate(walks)}
    walks = []; rec([(0, 0)], [], 10)
    G = np.zeros((100, 100, 7), dtype=np.int64)
    for w in walks: G[four[w[:4]], four[w[-4:]], sum(e % 2 for e in w[4:])] += 1
    return four, G, len(walks)

def simple(ds):
    p = (0, 0); seen = {p}
    for e in ds:
        p = (p[0] + DX[e], p[1] + DY[e])
        if p in seen: return False
        seen.add(p)
    return True

# ---------------------------------------------------------------- parts
def series_sub(B, nmax):
    """A_s from B_s = sum A_i B_{s-i}, truncated polynomials."""
    A = {}
    for s in sorted(B):
        d = dict(B[s])
        for i in range(1, s):
            for (a, b), c in A[i].items():
                for (h, v), k in B[s - i].items():
                    if a + b + h + v <= nmax: d[a + h, b + v] = d.get((a + h, b + v), 0) - c * k
        A[s] = {k: c for k, c in d.items() if c}
    return A

def part_algebra():
    import sympy as sp
    nmax = 13
    allb, irr = brute_bridges(nmax)
    ok = True
    top = 6
    TM = {s: strip_series(s, nmax) for s in range(1, top + 1)}
    ok &= all(TM[s] == allb[s] for s in TM)
    say('  strip matrix = direct enumeration of bridges, spans 1-%d, length <= %d:' % (top, nmax), ok)
    A = series_sub(TM, nmax)
    k = all(A[s] == irr.get(s, {}) for s in A); ok &= k
    say('  renewal subtraction = direct count of irreducible bridges:', k)
    z, q, r, m, t = sp.symbols('z q r m t')
    a = z / (1 - z); F = z * (1 + z + z**2) / ((1 - z)**2 * (1 + z))
    A1 = q * (1 + z) / (1 - z); A2 = 2 * q**4 * F**2 / (1 - q**2 * a**2)
    for s, f in ((1, A1), (2, A2)):
        # z -> t z, q -> t q marks the length. Compare all coefficients up to nmax.
        n_, d_ = sp.fraction(sp.together(f)); n_, d_ = sp.Poly(n_, z, q), sp.Poly(d_, z, q)
        lhs = {}
        for (i, j), c in d_.terms():
            for (h, v), k in irr[s].items():
                if i + j + h + v <= nmax: lhs[i + h, j + v] = lhs.get((i + h, j + v), 0) + int(c) * k
        rhs = {(i, j): int(c) for (i, j), c in n_.terms() if i + j <= nmax}
        k = {x: c for x, c in lhs.items() if c} == {x: c for x, c in rhs.items() if c}; ok &= k
        say('  closed form of A_%d matches the enumeration up to length %d:' % (s, nmax), k)
    P = (1 + r + sp.sqrt(1 + 6 * r + r**2)) / 2
    k = sp.simplify(sp.expand(P**2 - (1 + r) * P - r)) == 0 and \
        sp.simplify(sp.together(A1.subs(q, r * z).subs(z, 1 / m) - 1) * m * (m - 1) + (m**2 - (1 + r) * m - r)) == 0
    ok &= bool(k); say('  A_1 = 1 is m^2 - (1+r) m - r = 0 with root P(r):', bool(k))
    bad = dict(TM[2]); bad[2, 4] = bad.get((2, 4), 0) + 1
    k = series_sub({1: TM[1], 2: bad}, nmax)[2] != irr[2]; ok &= k
    say('  negative control, one wrong coefficient is detected:', k)
    return bool(ok)

def part_matrix():
    four, G, n10 = alm410(); ok = len(four) == 100 and n10 == 44100
    pat = (G.sum(axis=2) > 0).astype(np.int64)
    k = bool(np.all(pat @ pat > 0)); ok &= k
    say('  4-step walks %d, 10-step walks %d, square of the zero pattern of G has no zero:' % (len(four), n10), k)
    # a 16-step walk with self-avoiding first and last 10 steps that contains a loop of 10 steps
    loop = (0, 0, 0, 1, 1, 2, 2, 2, 3, 3); wit = None
    for pre in product(range(4), repeat=3):
        for suf in product(range(4), repeat=3):
            w = pre + loop + suf
            if simple(w[:10]) and simple(w[-10:]) and not simple(w[3:13]): wit = w; break
        if wit: break
    ok &= wit is not None; say('  witness for the strict inequality:', ''.join('ENWS'[e] for e in wit))
    he = True
    for r, (lo, hi) in zip(RS, HE):
        p, q = r.numerator, r.denominator
        H = sum(G[:, :, v].astype(object) * (p**v * q**(6 - v)) for v in range(7))
        Hf = H.astype(float); x = np.ones(100)
        for _ in range(300): x = Hf @ x; x /= x.max()
        X = np.array([int(c * 2**40) for c in x], dtype=object); Y = H.dot(X)
        # lo^6 X < G X < hi^6 X, strictly, componentwise
        a = all(X > 0) and all(y * M6**6 > lo**6 * q**6 * c for y, c in zip(Y, X)) \
            and all(y * M6**6 < hi**6 * q**6 * c for y, c in zip(Y, X))
        he &= a
    say('  sixth roots of the Perron roots of G lie in the four stated brackets:', he)
    return bool(ok), bool(he)

def part_lower(r, L, control=False):
    lo, hi = renewal_mass(Fr(L, M6), r, SPAN)
    say('  r=%s  L=%.6f  renewal mass up to span %d in [%.9f, %.9f]' % (r, L / M6, SPAN, float(lo) - 5e-10, float(hi) + 5e-10))
    ok = lo >= 1
    if control:
        l2, h2 = renewal_mass(Fr(L + 200, M6), r, SPAN); k = h2 < 1; ok &= k
        say('  negative control, L + 0.0002 has mass below 1 and is not accepted:', k)
    return bool(ok)

def part_upper(nx, r, U, control=False):
    v, est = upper_vector(nx, r)
    ok = upper_check(nx, v, r, U)
    say('  r=%s  U=%.6f  states %d  T V <= U V: %s' % (r, U / M6, len(nx), ok))
    if control:
        k = not upper_check(nx, v, r, U - 100); ok &= k
        say('  negative control, U - 0.0001 is rejected:', k)
    return bool(ok)

def comparisons():
    ok = True
    for r, l, u, (h, _) in zip(RS, LOW, UPP, HE):
        L = Fr(l, M6); mk = Fr(2**64, 7005116370000000000)
        a = L * L - (1 + r) * L - r > 0          # L > P(r), the positive root
        b = L * L > r * mk * mk                  # L > sqrt(r) mu_K
        c = L < Fr(u, M6) < Fr(h, M6)            # U below the lower end of the (4,10) bracket
        ok &= a and b and c
        say('  r=%s  L > span-1: %s  L > sqrt(r) mu_K: %s  L < U < (4,10): %s' % (r, a, b, c))
    return ok

def search(r):
    """propose a bracket in floating point (secant on the exact routine), then certify it."""
    nx = automaton(14); v, est = upper_vector(nx, r); U = int(est * M6) + 2
    assert upper_check(nx, v, r, U)
    S = 9; lo, hi = 1000000, U
    while hi - lo > 1:
        mid = (lo + hi) // 2
        try: good = renewal_mass(Fr(mid, M6), r, S)[0] >= 1
        except (RuntimeError, AssertionError): good = False; lo = mid; continue   # z beyond the strip radius
        if good: lo = mid
        else: hi = mid
    assert renewal_mass(Fr(lo, M6), r, S)[0] >= 1
    say('r = %s: %d/10^6 <= mu(1,r) <= %d/10^6 (certified, span %d, memory 14)' % (r, lo, U, S))

def main(argv):
    if argv[:1] == ['--r']: search(Fr(argv[1])); return 0
    part = argv[1] if argv[:1] == ['--part'] else None
    if part:
        name, _, j = part.partition(':')
        if name == 'algebra': ok = part_algebra()
        elif name == 'matrix': ok = all(part_matrix())
        elif name == 'lower': ok = part_lower(RS[int(j)], LOW[int(j)], j == '3')
        elif name == 'upper': ok = part_upper(automaton(MEM), RS[int(j)], UPP[int(j)], j == '3')
        say('part', part, 'PASS' if ok else 'FAIL', '%.0f s' % (time.time() - T0)); return 0 if ok else 1
    res = []
    def claim(n, ok, text):
        res.append(ok); say('CLAIM %d: %s  %s  [%.0f s]' % (n, 'PASS' if ok else 'FAIL', text, time.time() - T0))
    claim(1, part_algebra(), 'finite facts behind the lower bound for all r (the theorem itself is proved in proof.md)')
    mat, he = part_matrix()
    claim(2, mat, 'finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is proved in proof.md)')
    claim(3, all([part_lower(r, l, r == RS[3]) for r, l in zip(RS, LOW)]), 'certified lower bounds at r = 1/10, 1/4, 1/2, 3/4')
    nx = automaton(MEM)
    claim(4, all([part_upper(nx, r, u, r == RS[3]) for r, u in zip(RS, UPP)]), 'certified upper bounds at r = 1/10, 1/4, 1/2, 3/4')
    claim(5, he and comparisons(), 'the benchmark comparisons hold with strict inequality')
    say('ALL PASS' if all(res) else 'SOME CLAIM FAILED')
    return 0 if all(res) else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
E
cat > work/find.py <<'E'
# usage: find.py lower S J | upper k J ; proposes the printed digits
import sys,time;sys.path.insert(0,'out');import verify as V
t=time.time();mode,k,j=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);r=V.RS[j]
if mode=='upper':
    nx=V.automaton(k);t1=time.time();v,e=V.upper_vector(nx,r);U=int(e*1e6)+1
    while not V.upper_check(nx,v,r,U):U+=1
    print('upper',k,r,len(nx),'gen %.1f'%(t1-t),e,U,'%.1f s'%(time.time()-t))
else:
    from fractions import Fraction as F
    a=[1.2346,1.5205,1.9239,2.2831][j] if k>=10 else [1.2323,1.514,1.9135,2.2690][j]
    f=lambda m:float(V.renewal_mass(F(round(m*1e6),10**6),r,k)[0])-1
    b=a+.001;fa,fb=f(a),f(b);t1=time.time()
    for _ in range(4):
        c=b-fb*(b-a)/(fb-fa)
        if abs(c-b)<4e-7:break
        a,fa,b,fb=b,fb,c,f(c)
    L=int(c*1e6)
    lo,hi=V.renewal_mass(F(L,10**6),r,k)
    print('lower',k,r,c,L,lo>=1,float(lo),float(hi),'%.1f s'%(time.time()-t))
E
export OMP_NUM_THREADS=1
(python3 -I out/verify.py --part algebra > runs/p_alg.log 2>&1 &); (python3 -I out/verify.py --part matrix > runs/p_mat.log 2>&1 &)
(python3 work/find.py lower 6 0 > runs/f0.log 2>&1 &); (python3 work/find.py lower 8 3 > runs/f1.log 2>&1 &); (python3 work/find.py upper 12 0 >runs/f2.log 2>&1 &); (python3 work/find.py upper 16 3 >runs/f3.log 2>&1 &)
sleep 45; tail -n 9 runs/p_alg.log runs/p_mat.log runs/f?.log | cut -c1-200

description:
Write the verifier and run its parts in parallel on small cases
````

### TOOL RESULT  2026-12-31T17:15:52

````
==> runs/p_alg.log <==
  strip matrix = direct enumeration of bridges, spans 1-6, length <= 13: True
  renewal subtraction = direct count of irreducible bridges: True
  closed form of A_1 matches the enumeration up to length 13: True
  closed form of A_2 matches the enumeration up to length 13: True
  A_1 = 1 is m^2 - (1+r) m - r = 0 with root P(r): True
  negative control, one wrong coefficient is detected: True
part algebra PASS 1 s

==> runs/p_mat.log <==
  4-step walks 100, 10-step walks 44100, square of the zero pattern of G has no zero: True
  witness for the strict inequality: EEEEEENNWWWSSEEN
  sixth roots of the Perron roots of G lie in the four stated brackets: True
part matrix PASS 0 s

==> runs/f0.log <==
    f=lambda m:float(V.renewal_mass(F(round(m*1e6),10**6),r,k)[0])-1
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9016405/out/verify.py", line 232, in renewal_mass
    lo, hi = get_strip(s).bounds(z, r)
             ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9016405/out/verify.py", line 208, in bounds
    assert mx * (self.maxdeg + 1) < 2**62 and min(int(v.min()) for v in X) >= 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

==> runs/f1.log <==
lower 8 3/4 2.278129966940916 2278129 True 1.0000016219510928 1.0000025129516004 0.6 s

==> runs/f2.log <==
upper 12 1/10 3813 gen 0.0 1.270003942926625 1270005 0.0 s

==> runs/f3.log <==
````

## ASSISTANT  2026-12-31T17:16:00

The closed form and the matrix facts pass. One overflow guard fired because the vector scale was too fine at small r. I lower the scale and run the big cases in parallel.

### TOOL CALL Bash  2026-12-31T17:16:04

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
sed -i 's/^SC = 56            # vectors are integers in units of 2^-56/SC = 52            # vectors are integers in units of 2^-52/; s/eps = 2.0\*\*-46/eps = 2.0**-43/' out/verify.py; sed -i "s/r,len(nx),'gen/r,len(nx),'gen/" work/find.py
cat runs/f3.log
P=""; for j in 0 1 2 3; do timeout 110 python3 work/find.py lower 10 $j > runs/l10_$j.log 2>&1 & P="$P $!"; timeout 110 python3 work/find.py upper 16 $j > runs/u16_$j.log 2>&1 & P="$P $!"; done
timeout 110 python3 work/find.py lower 11 3 > runs/l11_3.log 2>&1 & P="$P $!"
timeout 110 python3 work/find.py upper 18 0 > runs/u18_0.log 2>&1 & P="$P $!"
wait $P; tail -qn 1 runs/l10_* runs/l11_3.log runs/u16_* runs/u18_0.log; cut -c1-900 notes_literature.md | head -30

description:
Run the bound searches in parallel with time limits

timeout:
130000
````

### TOOL RESULT  2026-12-31T17:17:54

````
[1]   Exit 1                  timeout 110 python3 work/find.py lower 10 $j > runs/l10_$j.log 2>&1
[3]   Done                    timeout 110 python3 work/find.py lower 10 $j > runs/l10_$j.log 2>&1
[5]   Done                    timeout 110 python3 work/find.py lower 10 $j > runs/l10_$j.log 2>&1
[7]   Done                    timeout 110 python3 work/find.py lower 10 $j > runs/l10_$j.log 2>&1
[9]-  Done                    timeout 110 python3 work/find.py lower 11 3 > runs/l11_3.log 2>&1
[2]   Exit 124                timeout 110 python3 work/find.py upper 16 $j > runs/u16_$j.log 2>&1
[4]   Exit 124                timeout 110 python3 work/find.py upper 16 $j > runs/u16_$j.log 2>&1
[6]   Exit 124                timeout 110 python3 work/find.py upper 16 $j > runs/u16_$j.log 2>&1
[8]-  Exit 124                timeout 110 python3 work/find.py upper 16 $j > runs/u16_$j.log 2>&1
[10]+  Exit 124                timeout 110 python3 work/find.py upper 18 0 > runs/u18_0.log 2>&1
ZeroDivisionError: float division by zero
lower 10 1/4 1.5205650268672464 1520565 False 0.9999992559247352 1.0000031742230915 5.3 s
lower 10 1/2 1.9239545550192467 1923954 True 1.0000014515151578 1.000004565700602 3.6 s
lower 10 3/4 2.2831337218721597 2283133 True 1.0000019707158931 1.000004848808212 2.4 s
lower 11 3/4 2.2849097064170936 2284909 True 1.0000030313570032 1.000008125938802 7.9 s
[setup line removed]
Closest earlier result: Q. He, arXiv:2508.01993, Theorem 2.2 with inequality (2.9) (upper half: G(m,2n-m) <= G(m,n)^2, so G(4,16) <= G(4,10)^2 is the case m=4, n=10). It has no lower bounds (Section 5 leaves them open).

Papers: web searches on weighted, anisotropic, bridges, partially directed. Opened He, Grimmett-Li, Jensen, Borgs-Chayes-King-Madras, Glazman (abstract and headings). No weighted numerical lower bound for Z^2 found.
Citing papers: the script FAILED for 2508.01993. OpenAlex lists 1 citing work (Zenodo 25643706, upper bound on the unweighted cubic lattice, title only). Semantic Scholar gave rate-limit errors. For 1804.05380 the script lists 6 papers, 3 match the words, none on the target except He.
Public issues: nothing names PC-9016405. Thread #16405 has only the automatic reply. Issue searches "self-avoiding anisotropic" and "self-avoiding weighted connective" (5 hits each) show no other issue on this target by title. PC-843 (2 issues) and PC-15457 (1 issue) are unweighted.
Theses: two thesis searches (50 titles each, first 25 of each read) and two web searches. No matching title. No thesis was opened.
GitHub: all 55 files of the code search downloaded and scanned for weighted/anisotropic/bridge. None has a weighted lower bound. He's repository has code for upper bounds only. NMAIResearch results repository: only PC-5142 seen in the first 50 paths, last push 2026-12-31 06:13 UTC.
Zenodo and personal pages: three Zenodo queries (first 25 hits, page 2, and anisotropic/weighted) and two web searches with github.io/Zenodo. Eleven PDFs scanned. No weighted Z^2 bound. The certified bridge method is public there (Hernandez, record 24625408).

## Target 1a: lower bound for all r
Statement: for SAWs on Z^2 with weight r per vertical step, growth rate > (1+r+sqrt(1+6r+r^2))/2 for every r in (0,1), with an explicit algebraic L(r).
Opened: Grimmett-Li cache lines 375-475 ((2.10), Theorems 2.5 and 2.7), He lines 614-630, Jensen (grep on irreducible bridges), Hernandez Sections 2-3, Borgs et al. Prop. 2.2.
Found: no source states it. The tools are all known:
- Weighted bridges have the same constant as walks (Grimmett-Li Theorem 2.5).
- Kesten's criterion: partial sum of irreducible bridges >= 1 at x gives mu >= 1/x (Hernandez Theorem 2, unweighted. His proof uses only b_n <= c_n, unique factorisation and the definition of mu, so weights change nothing).
- Borgs et al. Prop. 2.2(ii): log of the growth rate is convex in the log weights. By symmetry this gives the comparison sqrt(r)*mu(1,1). Cite it.
New: the explicit weighted L(r) and its strictness. The step is short, so the nov
[... 1132 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:18:29

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
cat > work/patch.py <<'E'
p='out/verify.py';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("SC = 52            # vectors are integers in units of 2^-52","SC = 56            # vectors are integers in units of 2^-56")
R("eps = 2.0**-43","eps = 2.0**-49")
R("            mx = max(int(v.max()) for v in X)\n            assert mx * (self.maxdeg + 1) < 2**62 and min(int(v.min()) for v in X) >= 0\n",
"            assert max(int(v.max()) for v in X) < 2**62 and min(int(v.min()) for v in X) >= 0\n")
R("                if len(T): rhs[tt] = np.add.reduceat(scaled(X[i][F], w[E], up), st)\n",
"""                if len(T):
                    c = scaled(X[i][F], w[E], up)
                    # no int64 overflow: the floating-point sums (relative error below 1e-12) stay under 2^61
                    assert np.add.reduceat(c.astype(np.float64), st).max() < 2.0**61
                    rhs[tt] = np.add.reduceat(c, st)
""")
a=s.index("def upper_check"); b=s.index("# ----",a)
s=s[:a]+'''def upper_check(nx, v, r, lam, repairs=60):
    """exact test of T V <= lam V with V a positive integer vector, lam in units of 10^-6.
    V starts as the rounded float vector and is raised where the test fails (V = ceil(T V / lam))."""
    V = np.floor(v * 2.0**32).astype(np.int64) + 1
    p, q = r.numerator, r.denominator
    assert 2 * (p + q) * M6 < 2**29 and lam * q < 2**29
    for _ in range(repairs):
        assert int(V.max()) <= 2**33 and int(V.min()) >= 1        # keeps all products below 2^62
        s = np.zeros(len(nx), dtype=np.int64)
        for e in range(4):
            t = nx[:, e]
            s += np.where(t >= 0, V[np.maximum(t, 0)], 0) * (p if e % 2 else q)
        s *= M6
        if np.all(s <= lam * q * V): return True
        V = np.maximum(V, -(-s // (lam * q)))
    return False

'''+s[b:]
open(p,'w').write(s)
p='work/find.py';s=open(p).read()
s=s.replace("    for _ in range(4):\n","    for _ in range(4):\n        if fa==fb:break\n").replace("t1=time.time();v,e=V.upper_vector(nx,r)","t1=time.time();v,e=V.upper_vector(nx,r);t2=time.time();print('vec %.1f'%(t2-t1),flush=True)").replace("    while not","    while U<e*1e6+9 and not")
s=s.replace("e,U,'%.1f s'","e,U,V.upper_check(nx,v,r,U),'%.1f s'")
open(p,'w').write(s)
E
python3 -I work/patch.py
P=""; for j in 0 1 2 3; do timeout 58 python3 work/find.py lower 10 $j > runs/l10_$j.log 2>&1 & P="$P $!"; timeout 58 python3 work/find.py upper 14 $j > runs/u14_$j.log 2>&1 & P="$P $!"; done
timeout 58 python3 work/find.py upper 16 3 > runs/u16_3.log 2>&1 & P="$P $!"
timeout 58 python3 work/find.py upper 16 0 > runs/u16_0.log 2>&1 & P="$P $!"
wait $P 2>/dev/null; tail -qn 2 runs/l10_* runs/u14_* runs/u16_3.log runs/u16_0.log

description:
Patch the rounding steps and rerun small cases in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-31T17:18:35

````
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
lower 10 1/4 1.5205650291768529 1520565 False 0.9999992614418479 1.0000031687054678 5.7 s
lower 10 1/2 1.9239545582746758 1923954 True 1.0000014572110896 1.0000045600034888 3.8 s
lower 10 3/4 2.28313372652191 2283133 True 1.0000019769412065 1.0000048425806745 2.3 s
vec 0.0
upper 14 1/10 20793 gen 0.2 1.2660966694256657 1266097 True 0.2 s
vec 0.0
upper 14 1/4 20793 gen 0.2 1.5635801634939306 1563581 True 0.2 s
vec 0.0
upper 14 1/2 20793 gen 0.2 1.9819550314441003 1981956 True 0.2 s
vec 0.0
upper 14 3/4 20793 gen 0.1 2.3544042731751884 2354405 True 0.1 s
vec 0.1
upper 16 3/4 116821 gen 0.9 2.3478501023615994 2347851 True 1.0 s
vec 0.1
upper 16 1/10 116821 gen 0.8 1.2629968647571137 1262997 True 0.8 s
````

## ASSISTANT  2026-12-31T17:18:49

The memory automaton is much cheaper than expected (memory 16 in about one second), so I try memory 18 and 20. I also look at the size guard that fires at r = 1/10.

### TOOL CALL Bash  2026-12-31T17:18:53

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
grep -n "assert\|line" runs/l10_0.log | tail -4
sed -i 's/^            assert max(int(v.max()) for v in X) < 2\*\*62 and/            self.top = max(float(v.max()) for v in x)\n            assert self.top < 2.0**(61 - SC) and/' out/verify.py
cat > work/top.py <<'E'
import sys;sys.path.insert(0,'out');import verify as V
from fractions import Fraction as F
import numpy as np
for S in (4,7,9,10):
    s=V.get_strip(S)
    for L in (1.2336,1.2346):
        try: lo,hi=s.bounds(1/F(int(L*10000),10000),F(1,10)); print(S,L,float(lo),float(hi),s.top,s.maxdeg)
        except Exception as e: print(S,L,repr(e),getattr(s,'top',0),s.maxdeg)
E
P=""; timeout 50 python3 work/top.py > runs/top.log 2>&1 & P="$P $!"
timeout 58 python3 work/find.py upper 18 0 > runs/u18_0.log 2>&1 & P="$P $!"
timeout 58 python3 work/find.py upper 18 3 > runs/u18_3.log 2>&1 & P="$P $!"
(/usr/bin/time -v timeout 170 python3 work/find.py upper 20 3 > runs/u20_3.log 2>&1 &)
wait $P 2>/dev/null; cat runs/top.log; tail -qn 1 runs/u18_*; head -3 runs/u20_3.log; free -g | head -2

description:
Diagnose the size guard and test larger memories

timeout:
90000
````

### TOOL RESULT  2026-12-31T17:18:59

````
5:  File "/WORK/PC-9016405/work/find.py", line 11, in <lambda>
8:  File "/WORK/PC-9016405/out/verify.py", line 235, in renewal_mass
11:  File "/WORK/PC-9016405/out/verify.py", line 215, in bounds
12:    assert np.add.reduceat(c.astype(np.float64), st).max() < 2.0**61
4 1.2336 AssertionError() 34.5944595590383 4
4 1.2346 AssertionError() 33.98568245756557 4
7 1.2336 AssertionError() 41.89600664685286 6
7 1.2346 AssertionError() 40.77140038787537 6
9 1.2336 AssertionError() 44.81319742241645 7
9 1.2346 AssertionError() 43.34065998562495 7
10 1.2336 AssertionError() 46.02648645986967 7
10 1.2346 AssertionError() 44.372172174024996 7
upper 18 1/10 672335 gen 4.9 1.2604860413487655 1260487 True 5.4 s
upper 18 3/4 672335 gen 5.0 2.342689585633289 2342690 True 5.4 s
               total        used        free      shared  buff/cache   available
Mem:            1007           8         700           0         298         992
````

### TOOL CALL Bash  2026-12-31T17:19:07

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
sed -i 's/^SC = 56            # vectors are integers in units of 2^-56/SC = 54            # vectors are integers in units of 2^-54/' out/verify.py
python3 - <<'E'
p='work/find.py';s=open(p).read()
s=s.replace("a=[1.2346,1.5205,1.9239,2.2831][j]","a={10:[1.2346,1.5205,1.9239,2.2831],11:[1.23495,1.5213,1.9252,2.2849],12:[1.23530,1.5219,1.9263,2.2863]}[k][j]")
s=s.replace("b=a+.001","b=a+.0003").replace("for _ in range(4)","for _ in range(3)")
s=s.replace("    print('lower'","    while lo<1:\n        L-=1;lo,hi=V.renewal_mass(F(L,10**6),r,k)\n    print('lower'")
open(p,'w').write(s)
E
P=""; for j in 0 1 2 3; do for k in 11 12; do timeout 115 python3 work/find.py lower $k $j > runs/l${k}_$j.log 2>&1 & P="$P $!"; done; done
wait $P 2>/dev/null; tail -qn 1 runs/l11_* runs/l12_*; grep -v "^ *[A-Z][a-z].*: 0$" runs/u20_3.log | grep -i "upper\|maximum\|elapsed\|error"

description:
Search certified lower bounds for spans 11 and 12 in parallel

timeout:
125000
````

### TOOL RESULT  2026-12-31T17:20:43

````
lower 11 1/10 1.23500674278568 1235006 True 1.000018961496772 1.000029779938529 34.5 s
lower 11 1/4 1.5213443005824998 1521344 True 1.0000032055369064 1.0000099189728722 16.0 s
lower 11 1/2 1.925266282434434 1925266 True 1.0000017672790125 1.000007190431451 10.0 s
lower 11 3/4 2.2849101737357658 2284910 True 1.0000002093704383 1.0000052775276256 7.9 s
lower 12 1/10 1.2353141099770142 1235314 True 1.0000064692602706 1.0000246413758216 95.7 s
lower 12 1/4 1.5219791479306257 1521979 True 1.0000020729754282 1.0000135389597526 49.2 s
lower 12 1/2 1.926339892208017 1926339 True 1.0000038620130893 1.000013289685323 26.3 s
lower 12 3/4 2.2863685553674102 2286368 True 1.0000005853788196 1.0000095039139019 20.8 s
upper 20 3/4 3947021 gen 32.7 2.3385208553504078 2338521 True 35.9 s
	Command being timed: "timeout 170 python3 work/find.py upper 20 3"
	Elapsed (wall clock) time (h:mm:ss or m:ss): 0:36.06
	Maximum resident set size (kbytes): 1141912
````

## ASSISTANT  2026-12-31T17:20:53

Memory 20 needs only 36 s and 1.1 GB, so I use it together with span 12. Next I propose the memory-20 digits, fill in the printed brackets, and run the verifier parts in parallel.

### TOOL CALL Bash  2026-12-31T17:21:00

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
python3 - <<'E'
p='out/verify.py';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("SPAN, MEM = 12, 18","SPAN, MEM = 12, 20")
R("LOW = [0, 0, 0, 0]","LOW = [1235314, 1521979, 1926339, 2286368]")
R("                    y = y + eps if up else np.maximum(y - eps, 0.0)\n","                    y = y + eps if up else np.maximum(y - eps, 0.0)\n                    if y.max() > 2.0**(61 - SC): raise RuntimeError('strip sum too large')\n")
R("    S = 9; lo, hi = 1000000, U\n","    S = 8; lo, hi = int(root2(r) * M6) - 1, U\n")
R("        except (RuntimeError, AssertionError): good = False; lo = mid; continue   # z beyond the strip radius\n","        except RuntimeError: good = True          # sums diverge at 1/mid. The final value is certified below.\n")
R("def search(r):\n",'''def root2(r):
    """L_2(r) in floating point: 1/z with A_1 + A_2 = 1."""
    r = float(r); lo, hi = 0.0, 1.0
    for _ in range(100):
        z = (lo + hi) / 2; q = r * z; a = z / (1 - z); F = z * (1 + z + z * z) / ((1 - z)**2 * (1 + z))
        if q * a < 1 and q * (1 + z) / (1 - z) + 2 * q**4 * F * F / (1 - q * q * a * a) < 1: lo = z
        else: hi = z
    return 1 / hi

def search(r):
''')
R("(secant on the exact routine)","(bisection with the exact routine)")
open(p,'w').write(s)
open('work/u20.py','w').write('''import sys;sys.path.insert(0,'out');import verify as V
nx=V.automaton(20)
for r in V.RS:
    v,e=V.upper_vector(nx,r);U=int(e*1e6)+1;print(r,len(nx),e,U,V.upper_check(nx,v,r,U),V.upper_check(nx,v,r,U-1),flush=True)
''')
E
P=""; timeout 115 python3 work/u20.py > runs/u20.log 2>&1 & P="$P $!"
for j in 0 1 2 3; do timeout 115 python3 -I out/verify.py --part lower:$j > runs/v_l$j.log 2>&1 & P="$P $!"; done
for r in 2/5 9/10 1/100; do timeout 115 python3 -I out/verify.py --r $r > runs/v_r${r/\//_}.log 2>&1 & P="$P $!"; done
wait $P 2>/dev/null; cat runs/u20.log runs/v_l?.log; tail -qn 1 runs/v_r*

description:
Certify the printed digits and test the any-ratio mode in parallel

timeout:
125000
````

### TOOL RESULT  2026-12-31T17:22:05

````
1/10 3947021 1.258416174462469 1258417 True False
1/4 3947021 1.553220641304917 1553221 True False
1/2 3947021 1.968625715653783 1968626 True False
3/4 3947021 2.3385208553504078 2338521 True False
  r=1/10  L=1.235314  renewal mass up to span 12 in [1.000006469, 1.000024642]
part lower:0 PASS 24 s
  r=1/4  L=1.521979  renewal mass up to span 12 in [1.000002072, 1.000013539]
part lower:1 PASS 14 s
  r=1/2  L=1.926339  renewal mass up to span 12 in [1.000003862, 1.000013290]
part lower:2 PASS 10 s
  r=3/4  L=2.286368  renewal mass up to span 12 in [1.000000585, 1.000009504]
  negative control, L + 0.0002 has mass below 1 and is not accepted: True
part lower:3 PASS 15 s
RuntimeError: strip sum too large
r = 2/5: 1766604/10^6 <= mu(1,r) <= 1822065/10^6 (certified, span 8, memory 14)
r = 9/10: 2480431/10^6 <= mu(1,r) <= 2564941/10^6 (certified, span 8, memory 14)
````

### TOOL CALL Bash  2026-12-31T17:22:29

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
python3 - <<'E'
p='out/verify.py';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("eps = 2.0**-49","eps = 2.0**(5 - SC)")
R('''    """propose a bracket in floating point (bisection with the exact routine), then certify it."""
''','''    """propose a bracket (bisection with the exact routine), then certify it."""
    global SC
    if not (Fr(1, 100) <= r <= 1 and r.numerator + r.denominator <= 268):
        raise SystemExit('use r = p/q with 1/100 <= r <= 1 and p + q <= 268. For r > 1 use mu(1,r) = r mu(1,1/r).')
    if r < Fr(1, 20): SC = 46                      # larger strip sums need more room
''')
open(p,'w').write(s)
E
cat > out/src/enum.cpp <<'E'
// Independent test data. Direct enumeration of n-step SAWs by the number of vertical steps, first step fixed.
// usage: enum N K  (first step K = 0 horizontal, 1 vertical). Prints n, v, count (count includes the mirror image).
#include <cstdio>
#include <cstdlib>
int N; static bool o[128][128]; static unsigned long long c[64][64];
void go(int x,int y,int n,int v){c[n][v]++; if(n==N)return; o[x][y]=true;
 if(!o[x+1][y])go(x+1,y,n+1,v); if(!o[x-1][y])go(x-1,y,n+1,v);
 if(!o[x][y+1])go(x,y+1,n+1,v+1); if(!o[x][y-1])go(x,y-1,n+1,v+1); o[x][y]=false;}
int main(int,char**a){N=atoi(a[1]);int K=atoi(a[2]);o[64][64]=true; if(K)go(64,65,1,1);else go(65,64,1,0);
 for(int n=1;n<=N;n++)for(int v=0;v<=n;v++)if(c[n][v])printf("%d %d %llu\n",n,v,2*c[n][v]);}
E
g++ -O3 -o work/enum out/src/enum.cpp
P=""; (timeout 100 work/enum 21 0 > runs/e0.txt) & P="$P $!"; (timeout 100 work/enum 21 1 > runs/e1.txt) & P="$P $!"
timeout 100 python3 -I out/verify.py --r 1/100 > runs/v_r1_100.log 2>&1 & P="$P $!"; timeout 100 python3 -I out/verify.py --r 1/1 > runs/v_r1.log 2>&1 & P="$P $!"
wait $P 2>/dev/null; tail -qn 1 runs/v_r1_100.log runs/v_r1.log
cat > work/ratio.py <<'E'
import collections
c=collections.defaultdict(dict)
for f in('runs/e0.txt','runs/e1.txt'):
    for l in open(f):
        n,v,k=map(int,l.split());c[n][v]=c[n].get(v,0)+k
N=max(c);print('N',N,sum(c[N].values()))
import math
for r in(.1,.25,.5,.75,1):
    w={n:sum(k*r**v for v,k in c[n].items()) for n in c}
    print(r,'inf bound %.6f'%w[N]**(1/N) if 0 else 'c_N^(1/N)=%.5f'%(w[N]**(1/N)),[round(math.sqrt(w[n+2]/w[n])*(n/(n+2))**(11/64),5) for n in range(5,N-1,2)])
E
python3 work/ratio.py

description:
Enumerate walks independently and compare the ratio trend with the bounds

timeout:
125000
````

### TOOL RESULT  2026-12-31T17:22:59

````
RuntimeError: no convergence
r = 1: 2611526/10^6 <= mu(1,r) <= 2701376/10^6 (certified, span 8, memory 14)
N 21 2408806028
0.1 c_N^(1/N)=1.30941 [1.2162, 1.22488, 1.22925, 1.23176, 1.23333, 1.23437, 1.23509, 1.23561]
0.25 c_N^(1/N)=1.61921 [1.50858, 1.51621, 1.51998, 1.52216, 1.5235, 1.52438, 1.52499, 1.52543]
0.5 c_N^(1/N)=2.05259 [1.91428, 1.92295, 1.92728, 1.92981, 1.93134, 1.93233, 1.93302, 1.93351]
0.75 c_N^(1/N)=2.43814 [2.27469, 2.28441, 2.28961, 2.29254, 2.29432, 2.29547, 2.29626, 2.29683]
1 c_N^(1/N)=2.79739 [2.61009, 2.62107, 2.62707, 2.63041, 2.63245, 2.63376, 2.63466, 2.63531]
````

### TOOL CALL Bash  2026-12-31T17:23:23

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
python3 - <<'E'
p='out/verify.py';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("if it > 3 and np.max(np.abs(y - old)) < 2.0**-50: break","if it > 3 and np.max(np.abs(y - old)) < 2.0**-48 * max(1.0, y.max()): break")
R("def part_matrix():\n",'''def automaton_counts(k, nmax):
    """{(n, v): number of memory-k walks with n steps, v vertical} from the automaton."""
    nx = automaton(k); cur = {(0, 0): 1}; res = {}
    for n in range(1, nmax + 1):
        new = {}
        for (s, v), c in cur.items():
            for e in range(4):
                t = int(nx[s, e])
                if t >= 0: new[t, v + e % 2] = new.get((t, v + e % 2), 0) + c
        cur = new
        for (s, v), c in cur.items(): res[n, v] = res.get((n, v), 0) + c
    return res

def direct_counts(k, nmax):
    """the same numbers by listing the walks: no site is visited twice within k steps."""
    res = {}
    def rec(path, v):
        n = len(path) - 1
        if n: res[n, v] = res.get((n, v), 0) + 1
        if n == nmax: return
        x, y = path[-1]
        for e in range(4):
            p = (x + DX[e], y + DY[e])
            if p in path[-k:]: continue
            path.append(p); rec(path, v + e % 2); path.pop()
    rec([(0, 0)], 0)
    return res

def part_matrix():
''')
R("    he = True\n    for r, (lo, hi)",'''    k = all(automaton_counts(m, 10) == direct_counts(m, 10) for m in (4, 6, 8, 12)); ok &= k
    say('  automaton counts = direct counts of memory-k walks, k = 4, 6, 8, 12, up to 10 steps:', k)
    k = automaton_counts(6, 10) != direct_counts(8, 10); ok &= k
    say('  negative control, memory 6 and memory 8 counts differ:', k)
    he = True
    for r, (lo, hi)''')
R("    z, q, r, m, t = sp.symbols('z q r m t')\n",'''    rng = np.random.default_rng(1)
    w = np.r_[rng.integers(0, 2**62, 20000), rng.integers(0, 2**33, 20000), 0, 1, 2**31 - 1, 2**31, 2**62 - 1]
    x = np.r_[rng.integers(0, 2**31, 40000), 2**31 - 1, 2**31 - 1, 2**31 - 1, 1, 2**31 - 1]
    k = all(int(a) == (int(u) * int(y)) >> 31 and int(b) == -((-int(u) * int(y)) >> 31)
            for u, y, a, b in zip(w, x, scaled(w, x, False), scaled(w, x, True))); ok &= k
    say('  rounded products agree with exact integer arithmetic on 40005 cases:', k)
    z, q, r, m = sp.symbols('z q r m')
''')
open(p,'w').write(s)
E
cat > work/poly.py <<'E'
import sympy as sp
m,r=sp.symbols('m r',positive=True);z=1/m;q=r*z;a=z/(1-z);F=z*(1+z+z*z)/((1-z)**2*(1+z))
e=sp.together(q*(1+z)/(1-z)+2*q**4*F**2/(1-q**2*a**2)-1);n,d=sp.fraction(sp.cancel(e));print(sp.factor(d));print(sp.collect(sp.expand(n),m))
P=(1+r+sp.sqrt(1+6*r+r*r))/2
print(sp.simplify(sp.factor(2*q**4*F**2/(1-q**2*a**2))))
E
P=""; for t in algebra matrix; do timeout 58 python3 -I out/verify.py --part $t > runs/v_$t.log 2>&1 & P="$P $!"; done
timeout 58 python3 -I out/verify.py --r 1/100 > runs/v_r1_100.log 2>&1 & P="$P $!"; timeout 58 python3 -I out/verify.py --r 1/10 > runs/v_r1_10.log 2>&1 & P="$P $!"
timeout 58 python3 -I work/poly.py > runs/poly.log 2>&1 & P="$P $!"
wait $P 2>/dev/null; cat runs/v_algebra.log runs/v_matrix.log runs/poly.log; tail -qn 1 runs/v_r1_100.log runs/v_r1_10.log
(setsid nohup sh -c 'cd out && /usr/bin/time -v python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo exit $? >> ../runs/time.log' >/dev/null 2>&1 &)
date -u

description:
Add direct tests, derive the polynomial, start the full verification

timeout:
90000
````

### TOOL CALL Bash  2026-12-31T17:23:26

````
command:
cd /WORK/; P=PC-9016405; sed -n '/## /p' $P/notes_literature.md | tail -n +4; tail -n 25 $P/notes_literature.md | cut -c1-900; (timeout 50 python3 -I /TOOLS/read_paper.py 2508.01993 --lines 175-260 | cut -c1-600 | head -90) & (timeout 50 python3 -I /TOOLS/read_paper.py 1804.05380 --lines 378-470 | cut -c1-500 | head -95 > $P/runs/gl.txt) & wait; sed -n '1,95p' $P/runs/gl.txt; timeout 30 python3 -I /TOOLS/read_paper.py 2508.01993 --grep "lower bounds" | cut -c1-400 | head -12

description:
Read the rest of the prior-work report and the cited theorems

timeout:
110000
````

### TOOL RESULT  2026-12-31T17:23:48

````
strip matrix = direct enumeration of bridges, spans 1-6, length <= 13: True
  renewal subtraction = direct count of irreducible bridges: True
  rounded products agree with exact integer arithmetic on 40005 cases: True
  closed form of A_1 matches the enumeration up to length 13: True
  closed form of A_2 matches the enumeration up to length 13: True
  A_1 = 1 is m^2 - (1+r) m - r = 0 with root P(r): True
  negative control, one wrong coefficient is detected: True
part algebra PASS 1 s
  4-step walks 100, 10-step walks 44100, square of the zero pattern of G has no zero: True
  witness for the strict inequality: EEEEEENNWWWSSEEN
  automaton counts = direct counts of memory-k walks, k = 4, 6, 8, 12, up to 10 steps: True
  negative control, memory 6 and memory 8 counts differ: True
  sixth roots of the Perron roots of G lie in the four stated brackets: True
part matrix PASS 0 s
m**2*(m - 1)**2*(m + 1)**2*(-m**2 + m + r)*(m**2 - m + r)
m**10 + m**9*(-r - 2) - m**8 + m**7*(3*r + 4) + m**6*(-r**2 - 1) + m**5*(r**3 - 3*r - 2) + m**4*(-2*r**4 + 2*r**3 + 2*r**2 + 1) + m**3*(-4*r**4 + r) + m**2*(-6*r**4 - 2*r**3 - r**2) + m*(-4*r**4 - r**3) - 2*r**4
-2*r**4*(m**2 + m + 1)**2/(m**2*(m - 1)**2*(m + 1)**2*(-m**2 + m + r)*(m**2 - m + r))
RuntimeError: no convergence
r = 1/10: 1233536/10^6 <= mu(1,r) <= 1266098/10^6 (certified, span 8, memory 14)
Thu Dec 31 17:23:48 UTC 2026
````

### TOOL RESULT  2026-12-31T17:23:48

````
## Convergence add-on (L_S(r) to mu, G(4,n) roots to mu)
## Verdict
Opened: Grimmett-Li cache lines 375-475 ((2.10), Theorems 2.5 and 2.7), He lines 614-630, Jensen (grep on irreducible bridges), Hernandez Sections 2-3, Borgs et al. Prop. 2.2.
Found: no source states it. The tools are all known:
- Weighted bridges have the same constant as walks (Grimmett-Li Theorem 2.5).
- Kesten's criterion: partial sum of irreducible bridges >= 1 at x gives mu >= 1/x (Hernandez Theorem 2, unweighted. His proof uses only b_n <= c_n, unique factorisation and the definition of mu, so weights change nothing).
- Borgs et al. Prop. 2.2(ii): log of the growth rate is convex in the log weights. By symmetry this gives the comparison sqrt(r)*mu(1,1). Cite it.
New: the explicit weighted L(r) and its strictness. The step is short, so the novelty is modest.

## Target 1b: upper bound for all r
Statement: rho(G(4,16)(r))^(1/12) < rho(G(4,10)(r))^(1/6) for every r > 0.
Opened: He lines 175-345.
Found: the weak inequality is a direct corollary of He (2.9) plus monotonicity of the spectral radius. He says from Figure 1 that the bounds get tighter as m and n increase, as an observation, not a theorem.
New: only strictness for all r (Perron-Frobenius with one strict entry) and the explicit numbers. PARTLY KNOWN taken alone. Cite (2.9), do not present the dominance as new.

## Target 2: rational brackets at r = 1/10, 1/4, 1/2, 3/4
Found: no weighted lower number and no value from (4,16) in any opened source. He's paper prints closed forms up to (1,4) and contour plots beyond.
Method is public: Hernandez evaluates each span at one point with a strip transfer matrix. His Section 2.1 gives the two-sided recursion for A_l, needing only a lower bound for the top span. His Lemma 5 is a row-ratio tail bound. This settles the open choice (a)-(c) in the brief. With weights the row operator changes but these arguments do not use the weights.
New: the certified numbers.

## Convergence add-on (L_S(r) to mu, G(4,n) roots to mu)
Lower side follows from Grimmett-Li Theorem 2.5. Upper side is a short estimate. I did not search for it separately. Do not sell it as a main result.

## Verdict
The full target (1a, 1b and 2 together) is still worth the work, because no source gives the two-sided statement and He names the lower side as open.
The risk is low novelty of method, not an earlier result. State plainly that Kesten, Alm-He, Grimmett-Li and Hernandez supply the tools.
Limits: citing data for He is thin, thesis check is by title, and the proposer could post at any time. Repeat the issue and repository check just before release.
  175: In the case that $A$ is primitive , i.e., $A$ is nonnegative and some positive-integer power of $A$ is positive, we denote by $\lambda_{1}(A)$ its dominant eigenvalue, which exists uniquely and is positive by the Perron–Frobenius theorem [ 15 , Theorem 8.4.4] .
  176: 
  177: The following theorem is our main result, which establishes an upper bound on ${\bm{\mu}}$ in terms of the dominant eigenvalue of ${\mathbf{G}}^{\mathcal{P}}(m,n)$, assuming that the matrix is primitive.
  178: It combines the ideas of [ 1 , Theorems 1 and 2] into a single, unified result, while allowing us to circumvent some delicate technicalities in practical applications of the theorem that Alm did not address in detail; see Remark 2.5 after the proof of the theorem.
  179: 
  180: ###### Theorem 2.2 (Upper bound on ${\bm{\mu}}$) .
  181: 
  182: If ${\mathbf{G}}^{\mathcal{P}}(m,n)$ is primitive, then
  183: 
  184: ${\bm{\mu}}\leq\lambda_{1}({\mathbf{G}}^{\mathcal{P}}(m,n))^{1/(n-m)}.$
  185: 
  186: (2.8)
  187: 
  188: ###### Proof.
  189: 
  190: Let $1\leq r,s\leq t$.
  191: Consider two $n$-step SAWs, one starting with a fixed $\gamma_{r}(m)\in\mathcal{P}_{r}(m)$ and ending with some $m$-step SAW $\gamma^{\prime}(m)$, and another starting with the same $\gamma^{\prime}(m)$ and ending with a translation of any $\gamma_{s}(m)\in\mathcal{P}_{s}(m)$.
  192: Joining
[... 11083 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:24:02

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1; grep -i "exit\|elapsed\|maximum" runs/time.log; grep CLAIM out/check_output.txt; tail -2 out/check_output.txt
python3 - <<'E'
p='out/verify.py';s=open(p).read()
s=s.replace("Fr(1, 100) <= r <= 1","Fr(1, 20) <= r <= 1").replace("1/100 <= r <= 1","1/20 <= r <= 1").replace("    if r < Fr(1, 20): SC = 46                      # larger strip sums need more room\n","    if r < Fr(1, 10): SC = 50                      # larger strip sums need more room\n")
open(p,'w').write(s)
E
timeout 58 python3 -I out/verify.py --r 1/20 | tail -1 & (timeout 40 python3 -I /TOOLS/list_issues.py PC-9016405 --comments 16405 | tail -5 | cut -c1-300) & wait; date -u

description:
Check the full run, the small-ratio mode and the public thread

timeout:
70000
````

### TOOL CALL WebSearch  2026-12-31T17:24:02

````
query:
Pönitz Tittmann "Improved upper bounds for self-avoiding walks in Z^d" finite memory automaton connective constant

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T17:24:03

````
query:
rigorous lower and upper bounds connective constant anisotropic weighted self-avoiding walks square lattice irreducible bridges vertical step weight

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T17:24:04

````
query:
thesis anisotropic self-avoiding walk connective constant bounds bridges finite memory walks weighted "partially directed" zenodo github.io 2026

mode:
standard
````

### TOOL RESULT  2026-12-31T17:24:13

````
CLAIM 1: PASS  finite facts behind the lower bound for all r (the theorem itself is proved in proof.md)  [1 s]
CLAIM 2: PASS  finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is proved in proof.md)  [2 s]
  sixth roots of the Perron roots of G lie in the four stated brackets: True
CLAIM 2: PASS  finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is proved in proof.md)  [2 s]
0 issue(s) name PC-9016405
r = 1/20: 1123704/10^6 <= mu(1,r) <= 1149149/10^6 (certified, span 8, memory 14)
[1]-  Done                    timeout 58 python3 -I out/verify.py --r 1/20 | tail -1
[2]+  Done                    ( timeout 40 python3 -I /TOOLS/list_issues.py PC-9016405 --comments 16405 | tail -5 | cut -c1-300 )
Thu Dec 31 17:24:13 UTC 2026
````

### TOOL RESULT  2026-12-31T17:24:18

````
Web search results for query: "Pönitz Tittmann "Improved upper bounds for self-avoiding walks in Z^d" finite memory automaton connective constant"

Links: [{"title":"Mathematics > Combinatorics","url":"https://arxiv.org/abs/2211.16146"},{"title":"Improved Upper Bounds for Self-Avoiding","url":"https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r21/pdf"},{"title":"Improved Upper Bounds for Self-Avoiding Walks in ${\\bf Z}^{d}$","url":"https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21"},{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/html/2508.01993v3"},{"title":"New Upper Bound for the Connective Constant for square-lattice Self-Avoiding Walks","url":"https://ar5iv.labs.arxiv.org/html/2211.16146"},{"title":"New upper bound for the connective constant for square-lattice self-avoiding walks","url":"https://arxiv.org/pdf/2211.16146"},{"title":"Existence and bounds of growth constants for restricted walks, surfaces, and generalisations","url":"https://arxiv.org/pdf/2509.04568"},{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/pdf/2508.01993"},{"title":"Self AvoidingWalkConnectiveConstant","url":"https://mathworld.wolfram.com/Self-AvoidingWalkConnectiveConstant.html"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0409381"}]

The search turned up the original paper and several papers that build on it.

- **The paper:** Pönitz and Tittmann's "Improved Upper Bounds for Self-Avoiding Walks in Z^d" appeared in the Electronic Journal of Combinatorics (vol. 7, 2000, article R21). The authors are André Pönitz and Peter Tittmann, of Hochschule Mittweida in Germany.
- **Method:** The paper obtains its bounds by generating finite automata automatically to count walks with finite memory. The abstract describes this as automatic generation of finite automata for counting walks with finite memory. Their reported two-dimensional bound is 2.679192495 (the upper bound in dimension two).
- **Approach:** The automaton tracks walks that avoid cycles up to a chosen length k. The authors considered paths without cycles up to a certain length k in order to get an upper bound for μ2. Their reported values for k from 14 to 22 range from 2.8312 down to 2.6792 (ranging from 2.8312 to 2.6792).
- **Later work:** Couronné modified this automaton and, by considering loops up to length 26, reached a bound of about 2.662343 for the square lattice. The connective constant for the lattice Z² satisfies μ₂ < 2.662342426.
- **Other references:** MathWorld lists the paper as a reference for the general bounds on walk counts and the square-lattice upper bound. Another 2025 paper cites the 2.6792 figure as the square-lattice SAW upper bound from this work (μ□^SAW ≤ 2.6792 (Pönitz and Tittmann, 2000)).

I did not open the full text of the paper, so the details above come from abstracts and secondary citations. The automaton construction itself is only described second-hand.


````

### TOOL RESULT  2026-12-31T17:24:19

````
Web search results for query: "thesis anisotropic self-avoiding walk connective constant bounds bridges finite memory walks weighted "partially directed" zenodo github.io 2026"

Links: [{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/html/2508.01993v3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1704.05884"},{"title":"tr 99 62","url":"https://microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-62.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0409381v2"},{"title":"Lectures on Self-Avoiding Walks","url":"https://arxiv.org/pdf/1206.2092"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9302003"},{"title":"personal.math.ubc.ca","url":"https://personal.math.ubc.ca/~slade/kahane.pdf"},{"title":"Borel type bounds for the self-avoiding walk connective constant","url":"https://arxiv.org/pdf/0911.5163"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/9302003"},{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/pdf/2508.01993"}]

I ran one search and did not find a thesis matching all of your criteria (Zenodo or github.io, finite-memory walks, partially directed walks, 2026). The results point to related work, though.

- **Weighted SAW bounds:** A 2025 arXiv paper by Qidong He gives a method for upper bounds on the connective constant of weighted self-avoiding walks, building on Alm's earlier method. Its data and code are on GitHub under qhe28. Building on a work by Alm, we consider a model of weighted self-avoiding walks on a lattice and develop a method for computing upper bounds on the corresponding weighted connective constant. The data availability statement links to a repository (https://github.com/qhe28/weighted_connective_constant).
- **Anisotropic SAWs:** Borgs, Chayes, King and Madras studied anisotropic walks, where the weights differ by direction. Their technical report shows that if the weights are asymmetric then a typical N-step self-avoiding walk has order N distance between its endpoints. The paper was later published in the Journal of Mathematical Physics in 2000.
- **Weighted case with an exact result:** Glazman's 2015 paper treats a weighted self-avoiding walk on Z² and computes its connective constant (Electronic Communications in Probability).
- **Bridges and bounds:** Grimmett and Li survey the connective constant and bridge constant for quasi-transitive graphs (arXiv:1704.05884). Hara, Slade and Sokal give rigorous lower bounds using loop erasure (arXiv:hep-lat/9302003). Jensen uses Kesten's irreducible-bridge method for lower bounds in two dimensions (cond-mat/0409381).

I did not find anything on finite-memory or partially directed walks, or a 2026 thesis on Zenodo or github.io. A narrower search for "partially directed self-avoiding walk" or a Zenodo-specific query may turn it up.


````

### TOOL RESULT  2026-12-31T17:24:19

````
Web search results for query: "rigorous lower and upper bounds connective constant anisotropic weighted self-avoiding walks square lattice irreducible bridges vertical step weight"

Links: [{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/html/2508.01993v3"},{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/pdf/2508.01993"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0409381v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1402.5376v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1709.09223"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0409381"},{"title":"Mathematics > Combinatorics","url":"https://arxiv.org/abs/2211.16146"},{"title":"Self-avoiding walks and connective constants","url":"https://arxiv.org/pdf/1704.05884"},{"title":"New upper bound for the connective constant for square-lattice self-avoiding walks","url":"https://arxiv.org/pdf/2211.16146"},{"title":"Self-avoiding Walks of Lattice Strips","url":"https://arxiv.org/pdf/1709.09223"}]

I found no paper that gives rigorous lower and upper bounds for the connective constant of anisotropic weighted SAWs on the square lattice with a vertical step weight. The closest work has an explicit gap in that area.

- **Upper bounds for weighted SAWs:** He (2025) develops a method for rigorous upper bounds on the weighted connective constant. It is built on Alm's method and is applied to weighted SAWs on the square lattice, with bounds given as functions of the edge weights. The method has been implemented in a publicly available software package, and such bounds imply the convergence of the anisotropic generating function for SAWs and SATs on specific domains in the parameter space.
- **Lower bounds for weighted SAWs:** The same paper leaves these open. It suggests generalizing existing methods in the literature for unweighted SAWs, which points to Kesten's approach.
- **Unweighted background:** Kesten's irreducible-bridge method gives the lower bounds. Jensen (2004) used it to calculate improved lower bounds for the connective constants on several 2D lattices, including the square lattice. Jensen also compared them with upper bounds from exact enumeration data.
- **Current unweighted square-lattice values:** One survey gives 2.6256 ≤ μ(Z²) ≤ 2.6792, and a 2022 preprint reports 2.662343 as an upper bound for the connective constant in the lattice Z². The survey's bounds may be dated, so check the newer one.

A search aimed at the vertical-weight anisotropic case, such as arXiv or Journal of Statistical Physics, may turn up something the single search missed.


````

### TOOL CALL Bash  2026-12-31T17:24:33

````
command:
cd /WORK/PC-9016405; T=/TOOLS; UA='Mozilla/5.0 (compatible; generic-research-client)'; mkdir -p dl/pt dl/zen dl/gh
(timeout 50 python3 -I $T/read_paper.py 2211.16146 > runs/cour.txt 2>&1; timeout 50 python3 -I $T/read_paper.py 2211.16146 --grep "automat" 2>&1 | cut -c1-300 | head -8 >> runs/cour.txt) &
(timeout 50 python3 -I $T/read_paper.py cond-mat/0409381 --grep "irreducible" 2>&1 | cut -c1-350 | head -12 > runs/jen.txt) &
(timeout 50 curl -sL -A "$UA" https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21 -o dl/pt/abs.html) &
(timeout 50 curl -sL -A "$UA" https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-62.pdf -o dl/pt/tr9962.pdf) &
(timeout 50 curl -sL -A "$UA" https://zenodo.org/api/records/24625408 -o dl/zen/rec.json) &
(timeout 50 curl -sL -A "$UA" 'https://zenodo.org/api/records?q=%22self-avoiding%22%20AND%20(anisotropic%20OR%20weighted)&size=25&sort=mostrecent' -o dl/zen/q.json) &
(timeout 50 curl -sL -A "$UA" 'https://api.github.com/repos/NMAIResearch/physics-commons-results/commits?per_page=5' -o dl/gh/c.json) &
(timeout 55 python3 -I $T/list_citing.py 2508.01993 --grep weighted,lower,anisotropic > runs/cit1.txt 2>&1) &
(timeout 55 python3 -I $T/list_citing.py 1804.05380 --grep weighted,lower,anisotropic,square > runs/cit2.txt 2>&1) &
wait
head -12 runs/cour.txt | cut -c1-500; tail -8 runs/cour.txt; cat runs/jen.txt; python3 -I - <<'E'
import json,re,html
s=open('dl/pt/abs.html',errors='ignore').read();i=s.find('Abstract');print('PT',re.sub(r'\s+',' ',re.sub('<[^>]+>','',html.unescape(s[i:i+2500])))[:700])
for f in('dl/zen/rec.json','dl/zen/q.json'):
    try:
        d=json.load(open(f))
        if 'metadata' in d:print(d['metadata']['title'],[c['name'] for c in d['metadata']['creators']],re.sub('<[^>]+>','',d['metadata'].get('description',''))[:900],[x['key'] for x in d.get('files',[])])
        else:
            for h in d['hits']['hits']:print(' -',h['id'],h['metadata']['title'][:110])
    except Exception as e:print(f,repr(e),open(f).read()[:200])
try:
    for c in json.load(open('dl/gh/c.json')):print(c['commit']['committer']['date'],c['commit']['message'][:90])
except Exception as e:print(repr(e))
E
tail -8 runs/cit1.txt | cut -c1-250; tail -8 runs/cit2.txt | cut -c1-250; which pdftotext; file dl/pt/tr9962.pdf; grep CLAIM out/check_output.txt | cut -c1-60; cat runs/time.log 2>/dev/null | grep -i "elapsed\|maximum\|exit"

description:
Open the method sources and repeat the prior-work checks in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-31T17:25:28

````
[1]   Done                    ( timeout 50 python3 -I $T/read_paper.py 2211.16146 > runs/cour.txt 2>&1; timeout 50 python3 -I $T/read_paper.py 2211.16146 --grep "automat" 2>&1 | cut -c1-300 | head -8 >> runs/cour.txt )
[2]   Done                    ( timeout 50 python3 -I $T/read_paper.py cond-mat/0409381 --grep "irreducible" 2>&1 | cut -c1-350 | head -12 > runs/jen.txt )
[3]   Done                    ( timeout 50 curl -sL -A "$UA" https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21 -o dl/pt/abs.html )
[4]   Done                    ( timeout 50 curl -sL -A "$UA" https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-62.pdf -o dl/pt/tr9962.pdf )
[5]   Done                    ( timeout 50 curl -sL -A "$UA" https://zenodo.org/api/records/24625408 -o dl/zen/rec.json )
[6]   Done                    ( timeout 50 curl -sL -A "$UA" 'https://zenodo.org/api/records?q=%22self-avoiding%22%20AND%20(anisotropic%20OR%20weighted)&size=25&sort=mostrecent' -o dl/zen/q.json )
[7]   Done                    ( timeout 50 curl -sL -A "$UA" 'https://api.github.com/repos/NMAIResearch/physics-commons-results/commits?per_page=5' -o dl/gh/c.json )
[8]-  Exit 124                ( timeout 55 python3 -I $T/list_citing.py 2508.01993 --grep weighted,lower,anisotropic > runs/cit1.txt 2>&1 )
[9]+  Exit 124                ( timeout 55 python3 -I $T/list_citing.py 1804.05380 --grep weighted,lower,anisotropic,square > runs/cit2.txt 2>&1 )
cache file: /PAPERS/2211.16146.txt (360 lines)
# New upper bound for the connective constant for square-lattice self-avoiding walks

arXiv:2211.16146 (fetched 2026-12-22)

## Abstract

By modifying the automaton used by P{ö}nitz and Tittman [4], and considering loops of length up to 26, we obtain 2.662343 as an upper bound for the connective constant in the lattice Z 2 .

Full text source: arxiv html

section headings:
  224: ## 6. Results and Discussion
  320: ## References
    7: By modifying the automaton used by P{ö}nitz and Tittman [4], and considering loops of length up to 26, we obtain 2.662343 as an upper bound for the connective constant in the lattice Z 2 .
   24: By modifying the automaton used by Pönitz and Tittman [ 4 ] , and considering loops of length up to $26$, we obtain $2.662343$ as an upper bound for the connective constant in the lattice $\mathbb{Z}^{2}$.
   36: In this article, we modify the automaton used in [ 4 ] and, with of course the help of more powerful computers than in $2000$ which allows us to consider loops of length up to $26$ instead of $22$, we obtain
   44: This article is organized as follows. In section 2 we describe the technique used in [ 4 ] , with the paths without loops up to a certain size and the corresponding automaton. We also precise some definitions and notations. In section 3 , we expose our main improvement, which consists of cons
   48: We recall here the automaton used in [ 4 ] . In order to get an upper bound for $\mu_{2}$, the authors considered paths without cycles up to a certain length $k$. The cardinal of these paths of length $n$ is of course greater than $c_{2}(n)$. Starting from $k=14$ up to $k=22$ (and note that t
   78: From the state $3$ there is two possibilities. One to state $1$, and the other to state $2$. So the automaton is composed of the three states represented here:
    7: We calculate improved lower bounds for the connective constants for self-avoiding walks on the square, hexagonal, triangular, $(4.8^2)$, and $(3.12^2)$ lattices. The bound is found by Kesten's method of irreducible bridges. This involves using transfer-matrix techniques to exactly enumerate the numb
   29: The bound is found by Kesten’s method of irreducible bridges. This involves using
  102: that any bridge can be decomposed into irreducible bridges , i.e.,
  104: denote the number of $n$-step irreducible bridges. It is now easy
  106: to the generating function for irreducible bridges $A(x)$
  122: It is not easy to calculate the number of irreducible bri
[... 4069 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:25:31

````
command:
cd /WORK/PC-9016405; head -c 1500 runs/time.log; echo; tail -6 out/check_output.txt; pdftotext dl/pt/tr9962.pdf - 2>/dev/null | grep -n -i "convex\|Proposition 2.2\|anisotrop" | head -8

description:
Inspect the message from the full run and the comparison source
````

### TOOL RESULT  2026-12-31T17:25:31

````
/WORK/PC-9016405/out/verify.py:310: RuntimeWarning: divide by zero encountered in floor_divide
  V = np.maximum(V, -(-s // (lam * q)))

  r=3/4  L=2.286368  renewal mass up to span 12 in [1.000000585, 1.000009504]
  negative control, L + 0.0002 has mass below 1 and is not accepted: True
CLAIM 3: PASS  certified lower bounds at r = 1/10, 1/4, 1/2, 3/4  [45 s]
  r=1/10  U=0.000000  states 3947021  T V <= U V: False
  r=1/4  U=0.000000  states 3947021  T V <= U V: False
  r=1/2  U=0.000000  states 3947021  T V <= U V: False
````

### TOOL CALL Bash  2026-12-31T17:25:44

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
sed -i 's/^UPP = \[0, 0, 0, 0\]/UPP = [1258417, 1553221, 1968626, 2338521]/' out/verify.py; grep -n "^LOW\|^UPP" out/verify.py
for p in $(pgrep -u "$(id -u)" -f "verify.py"); do [ "$(readlink /proc/$p/cwd)" = "$PWD/out" ] && echo stop $p && kill $p; done
sleep 1
(setsid nohup sh -c 'cd out && /usr/bin/time -v python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo exit $? >> ../runs/time.log' >/dev/null 2>&1 &)
cat >> notes.md <<'E'
- Certified: L=1.235314 1.521979 1.926339 2.286368 (span 12), U=1.258417 1.553221 1.968626 2.338521 (memory 20). First full run failed only since UPP digits were not filled in.
- L_2 polynomial and factor in runs/poly.log. Upper repair V=max(V,ceil(TV/lam)) needed (near-trapped states).
- Sources for method: Poenitz-Tittmann (R21), Couronne 2211.16146, Jensen cond-mat/0409381, Hernandez zenodo 24625408.
- Prior search 17:26 UTC: nothing on weighted two-sided bounds. list_citing.py timed out for both papers.
E
ls dl/pt; which pdftotext mutool; date -u
cat > work/l2tab.py <<'E'
import sys;sys.path.insert(0,'out');import verify as V,math
from fractions import Fraction as F
def g(m,r):  # polynomial form, L_2 = largest root of Q
    return (m*m-(1+r)*m-r)*m*(m-1)*(m+1)**2*(m*m-m-r)*(1)-0
for r in (.001,.01,.1,.25,.5,.75,1,3): 
    P=(1+r+math.sqrt(1+6*r+r*r))/2;print(r,'%.7f %.7f %.2e'%(P,V.root2(r),V.root2(r)-P))
import sympy as sp
m,r=sp.symbols('m r')
Q=sp.sympify(open('runs/poly.log').read().splitlines()[1]); print(sp.factor(Q))
G=(m**2-(1+r)*m-r)*m*(m-1)*(m+1)**2*(m**2-m-r)*(m**2-m+r)
H=sp.expand(Q-0); 
z=1/m;q=r*z;A1=q*(1+z)/(1-z);D=m**2*(m-1)**2*(m+1)**2*((m*m-m)**2-r*r)
print(sp.factor(sp.together(1-A1)*D), sp.simplify(sp.expand(sp.cancel(sp.together((1-A1)*D)))-2*r**4*(m*m+m+1)**2-Q))
E
python3 work/l2tab.py

description:
Fill in the upper digits, restart the full check, tabulate the closed form
````

### TOOL RESULT  2026-12-31T17:25:46

````
19:LOW = [1235314, 1521979, 1926339, 2286368]
20:UPP = [1258417, 1553221, 1968626, 2338521]
abs.html
tr9962.pdf
Thu Dec 31 17:25:46 UTC 2026
0.001 1.0019980 1.0023925 3.95e-04
0.01 1.0198058 1.0236143 3.81e-03
0.1 1.1844289 1.2133706 2.89e-02
0.25 1.4253905 1.4790988 5.37e-02
0.5 1.7807764 1.8585516 7.78e-02
0.75 2.1061072 2.1988884 9.28e-02
1 2.4142136 2.5173673 1.03e-01
3 4.6457513 4.7743463 1.29e-01
m**10 - m**9*r - 2*m**9 - m**8 + 3*m**7*r + 4*m**7 - m**6*r**2 - m**6 + m**5*r**3 - 3*m**5*r - 2*m**5 - 2*m**4*r**4 + 2*m**4*r**3 + 2*m**4*r**2 + m**4 - 4*m**3*r**4 + m**3*r - 6*m**2*r**4 - 2*m**2*r**3 - m**2*r**2 - 4*m*r**4 - m*r**3 - 2*r**4
m*(m - 1)*(m + 1)**2*(-m**2 + m + r)*(m**2 - m + r)*(-m**2 + m*r + m + r) 0
````

## ASSISTANT  2026-12-31T17:26:20

The closed form is clean. L_2(r) is the unique root m > P(r) of m(m-1)(m+1)²(m²-m-r)(m²-m+r)(m²-(1+r)m-r) = 2r⁴(m²+m+1)². While the full check runs, I write the proof.

### TOOL CALL Bash  2026-12-31T17:27:30

````
command:
cd /WORK/PC-9016405/out; cat > proof.md <<'E'
# Two-sided bounds for the connective constant of weighted square-lattice self-avoiding walks

## 0. Setting and results

A self-avoiding walk (SAW) on Z^2 has weight r^v, where v is its number of vertical steps and r > 0. The total weight of the n-step SAWs from the origin is c_n = c_n(1,r), and mu = mu(1,r) = lim c_n^(1/n) = inf c_n^(1/n). For a formal length variable z, write q = r z. A horizontal step has weight z and a vertical step has weight q.

P(r) = (1 + r + sqrt(1 + 6r + r^2))/2 is the bound from span-1 partially directed walks.

G = G(4,10)(r) is the 100 x 100 matrix indexed by the 4-step SAWs (up to translation). Its entry G_ij is the sum of r^(vertical steps among the last 6 steps) over the 10-step SAWs whose first 4 steps are i and whose last 4 steps are j. U_410(r) = rho(G)^(1/6), with rho the spectral radius. This is the (4,10) bound of He's method. (He groups walks by symmetry. The positive eigenvector of G is constant on the classes of a weight-preserving symmetry, so the grouped matrix has the same Perron root.)

**Bridges.** A bridge of span s >= 1 is a SAW with y(w_0) < y(w_i) <= y(w_n) for 1 <= i <= n and y(w_n) - y(w_0) = s. It is irreducible if there is no level h with y(w_0) < h < y(w_n) such that the walk is at height at most h up to some time and at height above h after that time. B_s(z) and A_s(z) are the generating functions (weights z and q) of all bridges and of the irreducible bridges of span s. Set S_s(z) = A_1(z) + ... + A_s(z).

**Memory-k walks.** A memory-k walk is a nearest-neighbour walk with w_i != w_j whenever 0 < |i - j| <= k. Its weight is again r^v. Let c_n^(k) be the total weight of the n-step ones from the origin, and U_k(r) = lim (c_n^(k))^(1/n). The limit exists because c^(k)_(m+n) <= c^(k)_m c^(k)_n.

**Theorem 1 (lower bounds, every r > 0).** For s >= 1 let z_s be the unique positive solution of S_s(z) = 1, and L_s(r) = 1/z_s. Then

P(r) = L_1(r) < L_2(r) < L_3(r) < ... , every L_s(r) <= mu(1,r), and L_s(r) -> mu(1,r).

L_2(r) is explicit. It is the unique root m > P(r) of

m (m-1) (m+1)^2 (m^2-m-r) (m^2-m+r) (m^2-(1+r)m-r) = 2 r^4 (m^2+m+1)^2.

**Theorem 2 (upper bounds, every r > 0).** mu(1,r) <= U_(k+1)(r) <= U_k(r) <= c_k(1,r)^(1/k), so U_k(r) -> mu(1,r). For every k >= 10, U_k(r) < U_410(r). U_k(r) is the spectral radius of an explicit finite matrix with entries that are polynomials in r (Section 3).

**Theorem 3 (rational brackets).**

| r | lower bound | upper bound |
|---|---|---|
| 1/10 | 1235314/10^6 | 1258417/10^6 |
| 1/4 | 1521979/10^6 | 1553221/10^6 |
| 1/2 | 1926339/10^6 | 1968626/10^6 |
| 3/4 | 2286368/10^6 | 2338521/10^6 |

Theorems 1 and 2 together give, for all 0 < r < 1, P(r) < L_2(r) <= mu(1,r) <= U_10(r) < U_410(r).

## 1. Proof of Theorem 1

**Lemma 1 (renewal).** With B_0 = 1, B_s = sum_{i=1..s} A_i B_(s-i) for s >= 1, as power series with nonnegative coefficients.

*Proof.* Let w be a bridge with y(w_0) = 0 and span s. Call h in {1,...,s-1} a cut level if there is a time i with y(w_j) <= h for j <= i and y(w_j) > h for j > i. Then the step after time i goes from height h to height h+1, so y(w_i) = h. The walk up to time i is a bridge of span h, since its heights are positive after time 0 and at most h = y(w_i). The walk from time i on is a bridge of span s-h. Let h be the smallest cut level, or s if there is none. A cut level of the first piece would be a cut level of w, so the first piece is irreducible. Conversely, take an irreducible bridge of span i and a bridge of span s-i and join them. The first piece lies at heights at most i and the second one, after its first site, at heights above i. The result is self-avoiding, it is a bridge, i is a cut level, and there is no smaller one. Weights multiply. QED

**Lemma 2 (criterion of Kesten type).** If z > 0 and S_s(z) >= 1 for some s, then mu >= 1/z.

*Proof.* Suppose mu < 1/z. Then sum_n c_n z^n converges. Bridges are SAWs, so the sum of all bridge weights is finite. By Lemma 1, applied repeatedly, sequences of irreducible bridges of span at most s correspond one to one to distinct bridges. Hence sum_{j>=0} S_s(z)^j is finite, so S_s(z) < 1. This is a contradiction. QED

**Lemma 3 (rationality).** B_s and A_s are rational functions of z with nonnegative Taylor coefficients at 0. S_s is continuous and strictly increasing on [0,R_s), where R_s is its radius of convergence, R_s <= 1, and S_s(z) -> infinity as z -> R_s.

*Proof.* Section 2 writes B_s as q times a matrix element of sum_n T^n, with T a finite matrix whose entries are polynomials in z without negative coefficients. So B_s is rational. By Lemma 1, A_s is a polynomial in B_1,...,B_s, so it is rational too. Its coefficients count walks with positive weights. A nonconstant rational power series with nonnegative coefficients and finite radius of convergence R has a singularity at R (Pringsheim), which is a pole, so the series tends to infinity there. S_s contains A_1 = q(1+z)/(1-z) (Lemma 4), so R_s <= 1. QED

So z_s exists and is unique. By Lemma 2, L_s <= mu.

*Strict growth.* For s >= 2 there is an irreducible bridge of span s: s steps up, one step right, s-1 steps down, one step right, s-1 steps up. It uses each vertical gap between consecutive levels in {1,...,s} three times, so no h in {1,...,s-1} is a cut level. So A_s(z) > 0 for z > 0. If z_s >= R_(s+1), then z_(s+1) < R_(s+1) <= z_s. Otherwise S_(s+1)(z_s) = 1 + A_(s+1)(z_s) > 1, hence z_(s+1) < z_s. In both cases L_(s+1) > L_s.

**Lemma 4 (spans 1 and 2).** With a = z/(1-z) and F = z(1+z+z^2)/((1-z)^2(1+z)),

A_1 = q (1+z)/(1-z), and A_2 = 2 q^4 F^2 / (1 - q^2 a^2).

*Proof.* A bridge of span 1 is one vertical step followed by a straight horizontal run of length j >= 0. Runs with j >= 1 have two directions. So A_1 = q(1 + 2a) = q(1+z)/(1-z). There are no cut levels.

A bridge of span 2 is one vertical step to level 1 followed by a SAW from level 1 to level 2 inside the two levels. Let k be the number of vertical steps of that SAW between levels 1 and 2. It is odd. If k = 1, then 1 is a cut level. If k >= 3, the gap is used more than once and the bridge is irreducible. So we need the SAWs with odd k >= 3. Let x_1,...,x_k be the abscissas of these vertical steps in order. They are distinct, because both sites of a vertical step are used up. By reflection we may assume x_1 < x_2 and multiply by 2.

*Claim: x_1 < x_2 < ... < x_k.* Suppose x_1 < ... < x_j with 2 <= j < k. After step j the walk is at abscissa x_j on some level. On that level it has already used the site x_(j-1), and on the other level it has used the whole segment from x_(j-1) to x_j. If it turned left, it would stay strictly between x_(j-1) and x_j, and each vertical step there would hit the used segment on the other level. So the next vertical step has x_(j+1) > x_j.

*Free choices.* Between vertical steps j and j+1 with 2 <= j <= k-2 there is a horizontal run of length d >= 1, weight a in total. These are k-3 runs. For the first gap, let d = x_2 - x_1 >= 1, weight z^d. The starting site on level 1 is either at distance l >= 0 to the left of x_1 (total weight 1/(1-z)), or at distance l to the right of x_1. In the second case the walk first runs left. The site (x_2, level 1) is used by the second vertical step and the walk leaves it to the right, so exactly 1 <= l <= d-1 is allowed. The factor for the first gap is

sum_{d>=1} z^d (1/(1-z) + (z - z^d)/(1-z)) = (1/(1-z)) ( (1+z) z/(1-z) - z^2/(1-z^2) ) = z(1+z+z^2)/((1-z)^2(1+z)) = F.

Reversal of the walk and exchange of the levels turns the last gap into the first gap, so its factor is F too. For k >= 3 the first and last gaps are different, and the two choices do not interact: the sites chosen at the start have abscissa below x_2 and those at the end have abscissa above x_(k-1) >= x_2. All combinations give SAWs. Hence

A_2 = q * 2 * sum_{k=3,5,...} q^k F^2 a^(k-3) = 2 q^4 F^2/(1 - q^2 a^2). QED

*Consequences.* Put m = 1/z. Then A_1 = r(m+1)/(m(m-1)), so A_1 = 1 is m^2 - (1+r)m - r = 0. The positive root is P(r), and L_1 = P. Also

A_2 = 2 r^4 (m^2+m+1)^2 / ( m^2 (m-1)^2 (m+1)^2 (m^2-m-r)(m^2-m+r) ), and 1 - A_1 = (m^2-(1+r)m-r)/(m(m-1)).

Multiplying 1 - A_1 = A_2 by the denominator of A_2 gives the equation in Theorem 1. For m >= P(r) we have m^2 - m >= r(m+1) > r, so the denominator is positive and q a = r/(m^2-m) < 1, that is, z = 1/m is inside the region of convergence. There A_1 + A_2 is strictly decreasing in m. It exceeds 1 at m = P(r) and tends to 0 as m -> infinity, so the root m > P(r) is unique and equals L_2(r).

**Lemma 5 (bridges have the full growth rate).** Let b_n be the total weight of the n-step bridges from the origin, b_0 = 1. Then b_n^(1/n) -> mu.

This is a case of Theorem 2.5 of Grimmett and Li (arXiv:1804.05380). The argument of Hammersley and Welsh, with weights, is as follows.

*Proof.* Let h_n be the total weight of the n-step SAWs from the origin with y(w_i) > y(w_0) for i >= 1, h_0 = 1. Let D_n be the number of finite strictly decreasing sequences of positive integers with sum at most n (the empty one included). Such a sequence has at most sqrt(2n) terms, each in {1,...,n}, so D_n <= (n+1)^(sqrt(2n)+1).

*Step 1: h_n <= D_n b_n.* Let w be such a walk, n >= 1. Let A_1 be the maximal height above y(w_0) and n_1 the last time it is attained. If n_1 = n the walk is a bridge. Otherwise reflect the part after n_1 in the horizontal line through w_(n_1). That part was strictly below the line, so the new walk is self-avoiding, and it is still above y(w_0). Its maximal height is A_1 + A_2, where A_2 is the largest depth below the line reached after n_1, and 1 <= A_2 < A_1 because the old walk stayed above y(w_0). Let n_2 be the last time the new maximum is attained and repeat. The sites after n_2 lie strictly above the old line, so the next depth A_3 satisfies A_3 < A_2. The procedure stops with a bridge of span A_1 + ... + A_j <= n, with A_1 > ... > A_j >= 1. Given the sequence, the walk can be recovered: the last reflection happened at the last visit of the final bridge to height A_1 + ... + A_(j-1), and so on backwards. Reflections in horizontal lines keep the number of vertical steps, so weights are kept. This proves Step 1.

*Step 2.* Let w be an n-step SAW and m the last time at which its height is minimal. The part from time m on is counted in h_(n-m). The part before, reversed, with the site w_m - (0,1) put in front, is counted in h_(m+1), with one extra vertical step. So

c_n <= (1/r) sum_{m=0..n} h_(n-m) h_(m+1) <= (1/r)(n+1) D_(n+1)^2 b_(n+1),

where b_i b_j <= b_(i+j) (join two bridges) was used. Since b_n <= c_n and D_n^(1/n) -> 1, the claim follows. QED

*Convergence L_s -> mu.* Let z > 1/mu. By Lemma 5, sum_n b_n z^n = infinity. By Lemma 1, this sum is sum_j A(z)^j with A(z) = sup_s S_s(z). So A(z) >= 1. For z' > z, A(z') > 1 (it is infinite, or strictly larger than A(z)), so S_s(z') > 1 for some s, and L_s >= 1/z'. Since z' > 1/mu was arbitrary and L_s <= mu, L_s -> mu. This completes the proof of Theorem 1.

## 2. The lower bounds in Theorem 3

**The strip matrix.** A bridge of span s is one vertical step followed by a SAW inside the strip with levels 1,...,s from level 1 to level s, up to horizontal translation. So B_s = q C_s, where C_s is the weighted sum of these SAWs. We scan the sites (x,i) of the strip in the order x = 0,1,2,..., and i = 1,...,s for each x. The translation is fixed by requiring that the first column x = 0 contains a site of the walk. After each site, record for the s+1 edges that join scanned to unscanned sites whether they are unused (0), are the first or second end of the same scanned path piece (1 and 2, as brackets), or belong to the piece with the starting site (3) or the final site (4) of the walk. Pieces in the plane do not cross, so the brackets determine the pairing.

At a site with incoming edges a (from level i-1) and b (from column x-1) the possibilities are as follows.
- a = b = 0: the site is unused, or it is a new piece with two outgoing edges, or it is the starting site (only i = 1, if no 3 is present), or the final site (only i = s, if no 4 is present), with one outgoing edge. For s = 1 it can be both, and then the walk is complete.
- Exactly one is used: the walk goes on through one of the two outgoing edges, or the site is the starting or the final site (same restrictions) and the other end of the piece gets label 3 or 4. If the piece already has the other end of the walk, the walk is complete.
- Both are used: the two pieces are joined and the labels at the far ends are updated. Joining the two ends of one piece (a = 1, b = 2) is forbidden. If both labels are 3 or 4, the walk is complete.

A complete walk is accepted only if no other edge is in use. An outgoing edge above level s is not allowed. A column that ends with no used edge and no complete walk is dropped, so column 0 must contain a site. Each outgoing edge along the strip has weight z and each outgoing edge across has weight q. Every SAW from level 1 to level s determines its sequence of transitions, and every accepted sequence gives one such SAW: all sites have degree 2 except the starting and the final site, no closed piece occurs, and there is one piece. So C_s = e (sum_n T^n) f, where T is the finite transition matrix over all positions i, e is the unit vector at the empty word before site (0,1), and f is the 0-1 vector of accepted completions. The checker compares this matrix with a direct list of all bridges with at most 13 steps for spans 1 to 6.

**Lemma 6 (certificates).** Let T_lo <= T <= T_hi entrywise, all nonnegative. Let X be a vector with positive entries and eta > 0 with X >= e + X T_hi + eta (entrywise). Let Y >= 0 with Y <= e + Y T_lo. Then Y f <= C_s <= X f, and C_s is finite.

*Proof.* X >= e + X T. By iteration X >= e(1 + T + ... + T^(n-1)) + X T^n for every n. So the sum converges and is at most X. Next, X T <= X - eta <= (1-c) X with c = eta/max(X), and 0 < c <= 1. Hence X T^n <= (1-c)^n X -> 0. Since X is positive, Y <= K X for some K, so Y T^n -> 0. Iterating Y <= e + Y T gives Y <= e(1 + ... + T^(n-1)) + Y T^n, and n -> infinity gives Y <= e sum T^n. QED

**From C_s to A_1 + ... + A_12.** Let z = 1/L with L from the table. The checker gets rational bounds B_s^lo <= B_s <= B_s^hi for s <= 12 and uses Lemma 1 in the form A_s = B_s - sum_{i<s} A_i B_(s-i):

A_s^lo = max(0, B_s^lo - sum A_i^hi B_(s-i)^hi), A_s^hi = B_s^hi - sum A_i^lo B_(s-i)^lo.

These are bounds because all quantities are nonnegative and finite. If the sum of the A_s^lo, s <= 12, is at least 1, then mu >= L by Lemma 2. The results are as follows.

| r | L | bounds for A_1 + ... + A_12 at z = 1/L |
|---|---|---|
| 1/10 | 1.235314 | 1.000006 to 1.000025 |
| 1/4 | 1.521979 | 1.000002 to 1.000014 |
| 1/2 | 1.926339 | 1.000003 to 1.000014 |
| 3/4 | 2.286368 | 1.0000005 to 1.000010 |

**Arithmetic.** X and Y are proposed in floating point and rounded to integers in units of 2^-54. The weights z, q, zq are replaced by integers in units of 2^-31, rounded down for T_lo and up for T_hi. Each product of an entry and a weight is computed exactly in two 31-bit halves and rounded down for Y and up for X. The two inequalities of Lemma 6 are then tested as integer inequalities, with eta equal to one unit. The allowances in the floating-point step (a factor 1 +- 1e-11 and 32 units per entry) only help the proposal to pass. No bound relies on them. After this, all numbers are exact fractions.

## 3. Proof of Theorem 2 and the upper bounds in Theorem 3

**Elementary part.** SAWs are memory-(k+1) walks and memory-(k+1) walks are memory-k walks. So c_n <= c_n^(k+1) <= c_n^(k), and mu <= U_(k+1) <= U_k. A memory-k walk of jk steps splits into j pieces of k steps, and each piece is self-avoiding. So c_(jk)^(k) <= c_k^j and U_k <= c_k^(1/k). Since c_k^(1/k) -> mu, U_k -> mu.

**Lemma 7.** For every r > 0 and k >= 10, U_k(r) < U_410(r).

*Proof.* As U_k <= U_10 it suffices to treat k = 10. Let H be the 100 x 100 matrix whose entry H_ij is the sum of r^(vertical steps among the last 12 steps) over the 16-step memory-10 walks with first 4 steps i and last 4 steps j. A memory-10 walk of 4 + 12n steps is covered by n blocks of 16 steps, and consecutive blocks share 4 steps. So c^(10)_(4+12n) <= K 1^T H^n 1, with K the largest weight of a 4-step SAW, and U_10 <= rho(H)^(1/12).

*H <= G^2 entrywise.* In a 16-step memory-10 walk the first 10 steps and the last 10 steps are self-avoiding. They share steps 7 to 10, which form a 4-step SAW l. The pair determines the walk. The pair is counted in G_il G_lj, with weight r to the number of vertical steps among steps 5 to 10 and 11 to 16, which are the last 12 steps. So H_ij <= sum_l G_il G_lj.

*H != G^2.* Take the walk E E E E E E N N W W W S S E E N (E, N, W, S are the unit steps). Its first 10 and its last 10 steps are self-avoiding, so it contributes a positive weight to an entry of G^2. Its steps 4 to 13 form a closed loop of 10 steps, so it is not a memory-10 walk. Hence that entry of H is strictly smaller, for every r > 0.

*G^2 is positive.* The entry G_ij is a polynomial in r with nonnegative coefficients. Whether it vanishes does not depend on r > 0. The checker lists the 44100 SAWs with 10 steps and finds that the square of the zero pattern of G has no zero.

*Conclusion.* Let M = G^2 > 0, H <= M, H != M. Suppose rho(H) = rho(M) = rho. Then rho > 0. Let u >= 0, u != 0, be a left eigenvector of H for rho, and let y > 0 be the right Perron eigenvector of M. Then u M >= u H = rho u, and (u M - rho u) y = rho u y - rho u y = 0. As y > 0, u M = rho u, and u M > 0 since M > 0, so u > 0. Now u (M - H) = 0 with u > 0 and M - H >= 0 forces M = H, a contradiction. By monotonicity rho(H) <= rho(M), so rho(H) < rho(G)^2, and U_10 <= rho(H)^(1/12) < rho(G)^(1/6) = U_410. QED

**The automaton.** For a memory-k walk ending at w_n, keep the pairs (w_j - w_n, k - (n-j)) for the earlier times j with 1 <= n-j <= k-1 for which the L1 norm of w_j - w_n is at most k - (n-j). The second entry is the number of later steps during which a return to w_j is still forbidden. A step onto a kept site is forbidden, since it closes a loop of length n-j+1 <= k. All other steps are allowed. A dropped pair never matters again: the distance falls by at most 1 per step and the second entry falls by 1 per step. So the number of allowed continuations, with weights, depends only on the set of kept pairs. The next set is computed from the current set and the step. Reflections in the two axes keep all weights, so sets that differ by a reflection are identified. This gives finitely many states and a matrix T_k with entries that are sums of 1 and r, with c_n^(k) = (T_k^n 1)(empty set). Every state is reached from the empty set, so U_k = rho(T_k).

**Certificate.** If V is a vector with positive entries and T_k V <= U V, then c_n^(k) = (T_k^n 1)(empty) <= (T_k^n V)(empty)/min V <= U^n V(empty)/min V, so mu <= U_k <= U. The checker builds the automaton for k = 20 (3947021 states), proposes V in floating point, rounds it to positive integers, and tests q' (T_20 V) 10^6 <= (10^6 U) q' V in 64-bit integers without overflow, where r = p'/q'. Where the rounded vector fails, the entry is replaced by the rounded-up value of (T V)/U, and the whole test is run again. Only the final full test counts.

## 4. The benchmark comparisons

At each of the four ratios the checker tests with exact fractions:
- L > P(r), in the form L^2 - (1+r)L - r > 0 with L > 0.
- L > sqrt(r) * 2^64/7005116370000000000, by squaring.
- U < the lower end of the bracket for U_410(r) in the problem statement. The checker confirms these brackets on the rebuilt G by the inequalities lo^6 X < G X < hi^6 X with a positive integer vector X.

The number 2^64/7005116370000000000 is an unrefereed unweighted bound of Kamieth. It is used only as a number to compare with. No proof here uses it.

## 5. What stays open

The exact value of mu(1,r) is not known for any r > 0. The brackets of Theorem 3 have relative width below 2.3 percent. For r close to 1, L_12(r) is below sqrt(r) mu(1,1). A lower bound above that comparison for every r in (0,1) would need nearly the best unweighted bound. The question does not ask for it.
E
grep -c ";" proof.md; cat check_output.txt | tail -12; grep -i "exit\|elapsed\|maximum\|warn" ../runs/time.log
python3 -c "
for a,b in((1235314,1258417),(1521979,1553221),(1926339,1968626),(2286368,2338521)):print(b/a-1)"

description:
Write the full proof and look at the full check
````

### TOOL RESULT  2026-12-31T17:27:30

````
0
  r=1/10  U=1.258417  states 3947021  T V <= U V: True
  r=1/4  U=1.553221  states 3947021  T V <= U V: True
  r=1/2  U=1.968626  states 3947021  T V <= U V: True
  r=3/4  U=2.338521  states 3947021  T V <= U V: True
  negative control, U - 0.0001 is rejected: True
CLAIM 4: PASS  certified upper bounds at r = 1/10, 1/4, 1/2, 3/4  [93 s]
  r=1/10  L > span-1: True  L > sqrt(r) mu_K: True  L < U < (4,10): True
  r=1/4  L > span-1: True  L > sqrt(r) mu_K: True  L < U < (4,10): True
  r=1/2  L > span-1: True  L > sqrt(r) mu_K: True  L < U < (4,10): True
  r=3/4  L > span-1: True  L > sqrt(r) mu_K: True  L < U < (4,10): True
CLAIM 5: PASS  the benchmark comparisons hold with strict inequality  [93 s]
ALL PASS
	Elapsed (wall clock) time (h:mm:ss or m:ss): 1:33.65
	Maximum resident set size (kbytes): 1322704
	Exit status: 0
exit 0
0.018702127556232684
0.020527221466261958
0.021952003255917063
0.022810413721675582
````

### TOOL CALL Bash  2026-12-31T17:28:08

````
command:
cd /WORK/PC-9016405/out; export OMP_NUM_THREADS=1
python3 - <<'E'
s=open('verify.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("HE = [(","MASS = [('1.000006', '1.000025'), ('1.000001', '1.000014'), ('1.000003', '1.000014'), ('1.0000001', '1.00001')]\nHE = [(")
R("    ok = lo >= 1\n","    a, b = MASS[RS.index(r)]\n    ok = lo >= 1 and Fr(a) <= lo and hi <= Fr(b)     # the table of proof.md, Section 2\n    say('  inside the printed bounds %s and %s: %s' % (a, b, ok))\n")
open('verify.py','w').write(s)
p=open('proof.md').read()
for a,b in(("1.000002 to 1.000014","1.000001 to 1.000014"),("1.0000005 to 1.000010","1.0000001 to 1.00001"),("The exact value of mu(1,r) is not known for any r > 0.","We know of no exact value of mu(1,r) for any r > 0.")):
    assert p.count(a)==1;p=p.replace(a,b)
open('proof.md','w').write(p)
E
cp ../work/mem.cpp src/memory_float.cpp; cp ../work/ybridge.cpp src/bridge_float.cpp
cat > src/random_check.py <<'E'
"""Floating-point test of P < L_2 < L_3 < L_4 < L_5 < U_14 < U_12 < U_10 < U_410 at random and extreme ratios.
usage: python3 random_check.py DIR_OF_VERIFY"""
import sys, random
import numpy as np
sys.path.insert(0, sys.argv[1]); import verify as V
random.seed(7)
rs = [1e-3, 1e-2, .999, 1.0, 50.0, 1e3] + [random.random() for _ in range(12)] + [random.uniform(1, 5) for _ in range(3)]
four, G, _ = V.alm410(); au = {k: V.automaton(k) for k in (10, 12, 14)}
strips = {S: V.strip(S) for S in range(1, 6)}
def C(S, z, r):                       # dense linear solve, independent of the certificate code
    tr, fin, n = strips[S]; off = np.r_[0, np.cumsum(n)]; N = off[-1]; T = np.zeros((N, N)); f = np.zeros(N)
    W = [1, z, r * z, r * z * z]
    for i, (F, To, E) in enumerate(tr):
        for a, b, e in zip(F, To, E): T[off[i] + a, off[(i + 1) % S] + b] += W[e]
        for a in fin[i]: f[off[i] + a] += 1
    if max(abs(np.linalg.eigvals(T))) >= 1: return np.inf
    return np.linalg.solve(np.eye(N) - T, f)[0]
def mass(S, z, r):
    B, A = [1.0], [0.0]
    for s in range(1, S + 1):
        c = C(s, z, r)
        if not np.isfinite(c): return np.inf
        B.append(r * z * c); A.append(B[s] - sum(A[i] * B[s - i] for i in range(1, s)))
    return sum(A)
def L(S, r):
    lo, hi = 0.0, 1.0
    for _ in range(36):
        m = (lo + hi) / 2
        if mass(S, m, r) < 1: lo = m
        else: hi = m
    return 1 / hi
bad = 0
for r in rs:
    P = (1 + r + (1 + 6 * r + r * r)**.5) / 2
    U4 = max(abs(np.linalg.eigvals(sum(G[:, :, v] * float(r)**v for v in range(7)))))**(1 / 6)
    seq = [P, V.root2(r)] + [L(S, r) for S in (3, 4)] + [V.upper_vector(au[k], r)[1] for k in (14, 12, 10)] + [U4]
    ok = all(a < b for a, b in zip(seq, seq[1:])) and abs(L(2, r) - seq[1]) < 1e-6 * seq[1]; bad += not ok
    print('%10.5f ' % r, ' '.join('%.6f' % x for x in seq), ok, flush=True)
print('failures:', bad)
E
sed -i 's/ < L_5 < U_14/ < U_14/' src/random_check.py
cd ..; P=""; (timeout 58 python3 out/src/random_check.py out > out/runs/random_check.log 2>&1) & P="$P $!"
for k in 10 12 14 16; do (timeout 58 work/mem $k > runs/m$k.txt) & P="$P $!"; done
(timeout 58 python3 - > runs/r1.log 2>&1 <<'E'
import sys;sys.path.insert(0,'out');import verify as V
from fractions import Fraction as F
print('r=1, L=2.6256, span 12 mass bounds',[float(x) for x in V.renewal_mass(F(26256,10000),F(1),12)])
E
) & P="$P $!"
wait $P; cat out/runs/random_check.log; cat runs/m1?.txt | tee out/runs/memory_float.log; cat runs/r1.log; cat runs/yb12.log > out/runs/bridge_float.log; cat runs/e0.txt runs/e1.txt > out/runs/enum21.txt; rm -rf out/__pycache__
(setsid nohup sh -c 'cd out && /usr/bin/time -v python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo exit $? >> ../runs/time.log' >/dev/null 2>&1 &)

description:
Test the printed mass table, random ratios and cross-checks in parallel, then restart the full check

timeout:
75000
````

### TOOL RESULT  2026-12-31T17:28:24

````
[1]   Done                    ( timeout 58 python3 out/src/random_check.py out > out/runs/random_check.log 2>&1 )
[2]   Done                    ( timeout 58 work/mem $k > runs/m$k.txt )
[3]   Done                    ( timeout 58 work/mem $k > runs/m$k.txt )
[4]   Done                    ( timeout 58 work/mem $k > runs/m$k.txt )
[5]-  Done                    ( timeout 58 work/mem $k > runs/m$k.txt )
[6]+  Done                    ( timeout 58 python3 - > runs/r1.log 2>&1 <<'E'
import sys;sys.path.insert(0,'out');import verify as V
from fractions import Fraction as F
print('r=1, L=2.6256, span 12 mass bounds',[float(x) for x in V.renewal_mass(F(26256,10000),F(1),12)])
E
 )
   0.00100  1.001998 1.002393 1.002522 1.002583 1.003953 1.003959 1.003965 1.003971 True
   0.01000  1.019806 1.023614 1.024859 1.025446 1.036285 1.036645 1.037030 1.037486 True
   0.99900  2.413006 2.516125 2.557094 2.578331 2.700023 2.709897 2.723436 2.757004 True
   1.00000  2.414214 2.517367 2.558358 2.579608 2.701374 2.711252 2.724799 2.758383 True
  50.00000  51.962237 51.996502 52.028655 52.058761 53.388621 53.437024 53.491066 53.560921 True
1000.00000  1001.998006 1001.999990 1002.001959 1002.003932 1003.953404 1003.959062 1003.964768 1003.970873 True
   0.32383  1.534823 1.597111 1.618518 1.628977 1.694192 1.700286 1.708584 1.728326 True
   0.15085  1.269660 1.308534 1.321377 1.327530 1.373460 1.378100 1.384264 1.397207 True
   0.65093  1.979734 2.067273 2.099708 2.116054 2.210602 2.218670 2.229722 2.257017 True
   0.07244  1.136190 1.158730 1.166087 1.169579 1.203524 1.206808 1.210932 1.218035 True
   0.53588  1.828891 1.909220 1.938236 1.952709 2.037536 2.044955 2.055109 2.080048 True
   0.36569  1.594966 1.661472 1.684559 1.695887 1.765209 1.771584 1.780280 1.801189 True
   0.05800  1.110239 1.129050 1.135183 1.138089 1.168980 1.171813 1.175293 1.180935 True
   0.50744  1.790794 1.869112 1.897218 1.911202 1.993543 2.000797 2.010719 2.035041 True
   0.03750  1.072458 1.085420 1.089644 1.091642 1.116855 1.118817 1.121129 1.124495 True
   0.43365  1.690209 1.762793 1.788400 1.801050 1.876761 1.883569 1.892872 1.915499 True
   0.06986  1.131588 1.153482 1.160627 1.164017 1.197452 1.200663 1.204682 1.211534 True
   0.09071  1.168355 1.195234 1.204025 1.208206 1.245435 1.249159 1.253933 1.262693 True
   2.69808  4.322299 4.450147 4.514559 4.551791 4.784972 4.802260 4.825846 4.882616 True
   4.30741  6.022614 6.149859 6.223605 6.269755 6.593762 6.617073 6.648580 6.720540 True
   1.49521  2.994522 3.110614 3.160773 3.187716 3.344575 3.356786 3.373513 3.414846 True
failures: 0
k=10 states 727 1.2750539 1.5766570 1.9990262 2.3747971 2.7247990
k=12 states 3813 1.2700039 1.5691346 1.9891645 2.3630068 2.7112523
k=14 states 20793 1.2660967 1.5635802 1.9819550 2.3544043 2.7013743
k=16 states 116821 1.2629969 1.5593190 1.9764571 2.3478501 2.6938489
r=1, L=2.6256, span 12 mass bounds [0.9917028183455173, 0.9917112696021237]
````

## ASSISTANT  2026-12-31T17:28:29

Twenty-one random and extreme ratios, from r = 0.001 to 1000, all satisfy the proved ordering. While the final full check runs, I write the remaining deliverables.

### TOOL CALL Bash  2026-12-31T17:28:54

````
command:
cd /WORK/PC-9016405; cat > out/README.md <<'E'
# Two-sided bounds for the connective constant mu(1,r) of weighted square-lattice self-avoiding walks

Vertical steps have weight r, horizontal steps have weight 1. The question asks for explicit bounds, for every 0 < r < 1, that are strictly better than the span-1 partially directed bound P(r) = (1 + r + sqrt(1 + 6r + r^2))/2 from below and than the (4,10) matrix bound U_410(r) from above, and for exact rational brackets at r = 1/10, 1/4, 1/2, 3/4. Both parts are answered.

## Result

**For every r > 0:** P(r) < L_2(r) <= mu(1,r) <= U_10(r) < U_410(r).

- L_2(r) is the unique root m > P(r) of m(m-1)(m+1)^2(m^2-m-r)(m^2-m+r)(m^2-(1+r)m-r) = 2r^4(m^2+m+1)^2.
- U_k(r) is the growth rate of walks that visit no site twice within k steps. It is the spectral radius of an explicit finite matrix with entries that are sums of 1 and r.
- L_2 is the second member of a strictly increasing sequence L_s(r) (irreducible bridges of span at most s, vertical direction). Both L_s(r) and U_k(r) converge to mu(1,r) for every r > 0.

**Exact rational brackets** (L_12 and U_20, rounded outward):

| r | lower bound | upper bound | span-1 bound | sqrt(r) x unweighted bound | (4,10) bound |
|---|---|---|---|---|---|
| 1/10 | 1.235314 | 1.258417 | 1.184429 | 0.832730 | 1.284577 |
| 1/4 | 1.521979 | 1.553221 | 1.425391 | 1.316662 | 1.594024 |
| 1/2 | 1.926339 | 1.968626 | 1.780776 | 1.862042 | 2.023183 |
| 3/4 | 2.286368 | 2.338521 | 2.106107 | 2.280526 | 2.403980 |

The first two number columns are exact decimals. The last three are rounded comparison values. The checker compares with the exact quantities.

## Claims

1. For every r > 0, P(r) = L_1(r) < L_2(r) < L_3(r) < ... , all are lower bounds for mu(1,r), they converge to mu(1,r), and L_2(r) has the closed form above. Proved in `proof.md`, Section 1. The checker tests the finite facts: the strip matrix and both closed forms against direct enumeration up to 13 steps.
2. For every r > 0 and k >= 10, mu(1,r) <= U_k(r) < U_410(r), and U_k(r) decreases to mu(1,r) (not necessarily strictly). Proved in `proof.md`, Section 3. The checker tests the finite facts: positivity of the squared zero pattern, the witness walk, and the automaton counts up to 10 steps.
3. The four lower bounds in the table hold. Certified by `verify.py` in integer arithmetic, with Lemmas 1, 2 and 6.
4. The four upper bounds in the table hold. Certified by `verify.py` in integer arithmetic, with Section 3.
5. At each of the four ratios the lower bound is strictly above both lower comparison values, and the upper bound is strictly below the (4,10) bound. Checked with exact fractions.

## How to reproduce

`python3 -I verify.py` runs all claims in about 2 minutes on one core with 1.4 GB of memory (Python 3 with numpy, scipy, sympy). The output is in `check_output.txt`. Floating point only proposes vectors. Every inequality that carries a bound is tested in integers. The run also contains negative controls that must fail.

`python3 -I verify.py --r 2/5` gives a certified rational bracket for another ratio r = p/q with 1/20 <= r <= 1 and p + q <= 268.

`src/` has independent programs: floating-point versions of both matrices in C++, a direct enumeration, and a test of the order of the bounds at 21 ratios between 0.001 and 1000. Their output is in `runs/`.

## Earlier work and what is new

- The closest earlier result is He, arXiv:2508.01993. It gives upper bounds only, with closed forms up to (1,4) and plots up to (4,10), and names weighted lower bounds as an open direction (Section 5).
- The tools are known. Irreducible bridges as a lower-bound method go back to Kesten and are used by Jensen (cond-mat/0409381). Hernandez (Zenodo 24625408, unrefereed) evaluates unweighted irreducible bridges at one point with a strip transfer matrix. Finite-memory automata for upper bounds are due to Ponitz and Tittmann, with a later version by Couronne (arXiv:2211.16146). The equality of the bridge constant and mu for weighted walks is Theorem 2.5 of Grimmett and Li (arXiv:1804.05380).
- New here: the weighted lower bounds for every r with the closed form for span 2, the strict inequality U_k(r) < U_410(r) for every r and every k >= 10, and the certified brackets.

## What stays open

The exact value of mu(1,r). The brackets have relative width below 2.3 percent. A lower bound that beats sqrt(r) times the best unweighted bound for every r up to 1 is not claimed. The question asks for that comparison only at the four ratios.
E
cat > out/sources.md <<'E'
# Sources opened

- He, "Upper bounds for the connective constant of weighted self-avoiding walks", https://arxiv.org/abs/2508.01993 . Theorem 2.2 with (2.9), Remark 2.5, Table 1, the caption of Figure 1, and the open direction in Section 5. Definition of the (m,n) matrix bound.
- Grimmett and Li, "Weighted self-avoiding walks", https://arxiv.org/abs/1804.05380 . Weighted bridges, (2.10), Theorem 2.5 (bridge constant equals the connective constant), Theorem 2.7 with (2.14).
- Jensen, "Improved lower bounds on the connective constants for two-dimensional self-avoiding walks", https://arxiv.org/abs/cond-mat/0409381 . Irreducible bridges and their generating functions by span, unweighted. Known method.
- Couronne, "New upper bound for the connective constant for square-lattice self-avoiding walks", https://arxiv.org/abs/2211.16146 . Abstract and the description of the Ponitz-Tittmann automaton in Section 2. Known method.
- Ponitz and Tittmann, "Improved Upper Bounds for Self-Avoiding Walks in Z^d", Electronic Journal of Combinatorics 7 (2000) R21, https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21 . Abstract page only. Finite-memory automata.
- Hernandez, "Irreducible bridges evaluated at a point: certified lower bounds for self-avoiding-walk connective constants on the square, triangular, kagome and five other Archimedean lattices", https://zenodo.org/records/24625408 . Record page and abstract in this session, Sections 2 and 3 in the prior-work search. Unrefereed. Closest earlier method for the lower bound.
- Kamieth, README of saw-c38a-lean, https://raw.githubusercontent.com/brainsandmolecules/saw-c38a-lean/main/README.md . The unrefereed unweighted lower bound 2^64/7005116370000000000, used only as a comparison number.
- Table of constants, entry 38a, https://raw.githubusercontent.com/teorth/optimizationproblems/main/constants/38a.md . List of unweighted bounds. It has no weighted entry.
E
cat >> out/log.md <<E
- 2026-12-31 17:11 UTC. Bridges in the vertical direction give much better lower bounds than horizontal ones (floating point, span 10: 1.23463 against 1.22318 at r = 1/10). Changed the lower route to vertical bridges.
- 2026-12-31 17:11 UTC. Finite-memory automata beat the (4,16) matrix already at memory 12. Changed the upper route to them. The comparison with the (4,10) matrix for every r still works by Perron-Frobenius.
- 2026-12-31 17:14 UTC. Closed form for span 2 agrees with the strip matrix. Dead end: an automaton that also drops sites blocked by obstacles is not better and has more states from memory 12 on.
- 2026-12-31 17:18 UTC. Dead end: plain rounding of the upper vector fails at nearly trapped states. Repaired by raising entries to ceil(T V / U) and testing again.
- 2026-12-31 17:21 UTC. Span 12 and memory 20 certified at all four ratios.
- 2026-12-31 17:22 UTC. A rough ratio estimate from short walks at r = 1/10 was below the certified lower bound. Direct enumeration to 21 steps shows that the estimate still increases and passes the bound, so there is no conflict.
- 2026-12-31 17:25 UTC. First full run: the upper claims failed because the printed upper digits had not been entered. Entered them. The next full run passed.
- 2026-12-31 17:26 UTC. Repeated the search for earlier work (web, Zenodo, public issues, the proposer's repository). No weighted two-sided bound found. The search for citing papers timed out for both main papers.
- 2026-12-31 17:30 UTC. Wrote the proof. Tested the order of all bounds at 21 ratios between 0.001 and 1000 without a failure. Added a test of the printed table of bridge sums.
E
date -u; timeout 30 python3 -I /TOOLS/read_paper.py 2211.16146 --lines 1-12 | grep -i "author\|couron" ; timeout 30 python3 -I /TOOLS/read_paper.py cond-mat/0409381 --lines 1-4; grep -i "exit\|elapsed" runs/time.log

description:
Write README, sources and log
````

### TOOL RESULT  2026-12-31T17:28:54

````
Thu Dec 31 17:28:54 UTC 2026
   11: # New Upper Bound for the Connective Constant for square-lattice Self-Avoiding Walks Thanks: The author is supported by the Labex MME-DII funded by ANR,
    1: # Improved lower bounds on the connective constants for two-dimensional self-avoiding walks
    2: 
    3: arXiv:cond-mat/0409381 (fetched 2026-12-27)
    4:
````

### TOOL CALL Bash  2026-12-31T17:29:15

````
command:
cd /WORK/PC-9016405; T=/TOOLS
for a in 2508.01993 1804.05380; do (timeout 170 python3 -I $T/list_citing.py $a --grep weighted,lower,anisotropic > runs/cit_$a.txt 2>&1 &) ; done
for f in runs/geo10.log runs/yb12.log work/patch.py runs/u16_3.log runs/l12_0.log runs/v_l0.log runs/e1.txt runs/poly.log dl/zen/q.json work/l2tab.py out/proof.md out/runs/random_check.log out/README.md; do echo "$(date -u -r $f +%H:%M) $f"; done
python3 -c "import numpy,scipy,sympy,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__)"; g++ --version | head -1
cat > work/mk.py <<'E'
import json
d=dict([setup field],claim="full solution",
title="Explicit L_2(r) <= mu(1,r) <= U_10(r) beat both reference bounds for all r, brackets within 2.3%",
open_part="The whole question: explicit bounds strictly better than the span-1 bound and the (4,10) matrix bound for every 0 < r < 1, and exact rational brackets at r = 1/10, 1/4, 1/2, 3/4. This is the lower-bound direction named as open in He (arXiv:2508.01993, Section 5), together with better upper bounds.",
builds_on="None",
result="For every r > 0 we prove $P(r) < L_2(r) \\le \\mu(1,r) \\le U_{10}(r) < U_{410}(r)$, where $P(r) = (1+r+\\sqrt{1+6r+r^2})/2$ is the span-1 bound and $U_{410}(r)$ is the bound from the (4,10) matrix. $L_2(r)$ is the unique root $m > P(r)$ of $m(m-1)(m+1)^2(m^2-m-r)(m^2-m+r)(m^2-(1+r)m-r) = 2r^4(m^2+m+1)^2$. It comes from the irreducible vertical bridges of span at most 2. $U_k(r)$ is the growth rate of walks that visit no site twice within k steps, which is the spectral radius of an explicit finite matrix, and $U_k(r) < U_{410}(r)$ holds for every $k \\ge 10$. The bounds $L_s(r)$ from spans at most s increase strictly in s, and both $L_s(r)$ and $U_k(r)$ converge to $\\mu(1,r)$ for every r > 0. Certified rational brackets (span 12, memory 20): 1.235314 <= mu(1,1/10) <= 1.258417, 1.521979 <= mu(1,1/4) <= 1.553221, 1.926339 <= mu(1,1/2) <= 1.968626, 2.286368 <= mu(1,3/4) <= 2.338521. At each of the four ratios the lower bound is strictly above both free comparison bounds and the upper bound is strictly below the (4,10) bound.",
checker_note="verify.py tests the four brackets in exact integer arithmetic (floating point only proposes the vectors), the comparisons with exact fractions, and the finite facts used by the proofs, with negative controls. The statements for all r rest on the written proof in proof.md.",
sources=["He, Upper bounds for the connective constant of weighted self-avoiding walks, arXiv:2508.01993, https://arxiv.org/abs/2508.01993, Theorem 2.2, (2.9), Table 1, open direction in Section 5",
"Grimmett and Li, Weighted self-avoiding walks, arXiv:1804.05380, https://arxiv.org/abs/1804.05380, weighted bridges, (2.10), Theorems 2.5 and 2.7",
"Jensen, Improved lower bounds on the connective constants for two-dimensional self-avoiding walks, https://arxiv.org/abs/cond-mat/0409381, method of irreducible bridges by span",
"Couronne, New upper bound for the connective constant for square-lattice self-avoiding walks, arXiv:2211.16146, https://arxiv.org/abs/2211.16146, description of the finite-memory automaton",
"Ponitz and Tittmann, Improved Upper Bounds for Self-Avoiding Walks in Z^d, https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21, abstract page, finite-memory automata",
"Hernandez, Irreducible bridges evaluated at a point, Zenodo 24625408, https://zenodo.org/records/24625408, abstract and Sections 2 and 3, unweighted pointwise evaluation of irreducible bridges (unrefereed)",
"Kamieth, README of saw-c38a-lean, https://raw.githubusercontent.com/brainsandmolecules/saw-c38a-lean/main/README.md, unweighted lower bound used only as a comparison number (unrefereed)",
"Table of constants, entry 38a, https://raw.githubusercontent.com/teorth/optimizationproblems/main/constants/38a.md, list of unweighted bounds"],
software="SOFT",
notes=["Method: irreducible vertical bridges with a strip transfer matrix for the lower bounds, finite-memory automata with positive integer test vectors for the upper bounds, Perron-Frobenius for the strict comparison with the (4,10) matrix.",
"Hypotheses: none beyond r > 0. No unproved assumption is used. The unrefereed unweighted bound enters only as a number to compare with.",
"Closest earlier result: He, arXiv:2508.01993, upper bounds only, with weighted lower bounds left open. New beyond it: lower bounds for every r with a closed form, a strict improvement of the (4,10) bound for every r, and certified brackets.",
"The tools (irreducible bridges, pointwise strip evaluation, finite-memory automata) are known from the unweighted case and are cited.",
"Open: the exact value of mu(1,r). For r close to 1 the lower bounds given here do not beat sqrt(r) times the best unweighted bound. The question asks for that comparison only at the four ratios."],
[setup field])
import sys
d["software"]=sys.argv[1]
assert len(d["title"])<=110,len(d["title"])
s=json.dumps(d,indent=1);assert ';' not in s and '\\,' not in d['result'];open('out/summary.json','w').write(s);print(len(d["title"]))
E
python3 work/mk.py "Python 3.12.9, numpy $(python3 -c 'import numpy;print(numpy.__version__)'), scipy $(python3 -c 'import scipy;print(scipy.__version__)'), sympy $(python3 -c 'import sympy;print(sympy.__version__)'), $(g++ --version | head -1 | awk '{print "gcc",$NF}')"
grep -c ";" out/README.md out/sources.md out/log.md; grep -n "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|notes_review.md" -r out | head

description:
Collect real timestamps, retry the citing search, write summary.json
````

### TOOL RESULT  2026-12-31T17:29:16

````
17:11 runs/geo10.log
17:12 runs/yb12.log
17:18 work/patch.py
17:18 runs/u16_3.log
17:20 runs/l12_0.log
17:21 runs/v_l0.log
17:22 runs/e1.txt
17:23 runs/poly.log
17:24 dl/zen/q.json
17:25 work/l2tab.py
17:28 out/proof.md
17:28 out/runs/random_check.log
17:28 out/README.md
3.12.9 2.3.4 1.16.3 1.14.0
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
96
out/README.md:0
out/sources.md:0
out/log.md:0
````

### TOOL CALL Bash  2026-12-31T17:29:26

````
command:
cd /WORK/PC-9016405; python3 - <<'E'
p='out/log.md';s=open(p).read()
for a,b in (("17:11 UTC. Bridges","17:12 UTC. Bridges"),("17:11 UTC. Finite","17:12 UTC. Finite"),("17:14 UTC. Closed","17:12 UTC. Closed"),("17:26 UTC. Repeated","17:24 UTC. Repeated"),("17:30 UTC. Wrote","17:28 UTC. Wrote")):
    assert s.count(a)==1,a;s=s.replace(a,b)
open(p,'w').write(s)
E
cat >> notes.md <<'E'
## Self-review checklist (step 3)
- Direction of bounds: weights rounded down for Y (lower), up for X (upper), asserted with Fractions. scaled() tested vs exact ints. A_s^lo subtracts products of upper bounds, A_s^hi subtracts products of lower bounds. eps and infl only in the proposal. No stored decimal constant carries a bound. HE digits tested both ways.
- Printed numbers: LOW, UPP, MASS are exactly the printed digits and are tested. Comparison columns labelled as rounded, tested exactly by squaring.
- PASS meaning: claims 1 and 2 say "finite facts", theorem rests on proof.md.
- Ends of parameter range: S=1 single-site walk, k=3 rungs, l=0, z->R_s, r=1e-3..1e3 (random_check). L_12(1)<2.6256 confirms the open remark.
- Model: same c_n, all SAWs, mu as in the question, U_410 = sixth root of rho(G(4,10)), brackets of the question reproduced.
- Claim type: all r and four benchmarks both settled, no condition.
- Closest earlier: He 2508.01993, Hernandez zenodo 24625408 (method).
E
sleep 25; grep -i "exit\|elapsed\|maximum\|warn" runs/time.log; grep "CLAIM\|ALL\|False" out/check_output.txt; grep "inside" out/check_output.txt; wc -c runs/cit_*; tail -5 runs/cit_2508.01993.txt | cut -c1-200; (timeout 40 python3 -I /TOOLS/list_issues.py PC-9016405 --comments 16405 | cut -c1-200 | head -8)

description:
Fix log times, record the self-review, check the final run and the public thread
````

### TOOL RESULT  2026-12-31T17:29:51

````
CLAIM 1: PASS  finite facts behind the lower bound for all r (the theorem itself is proved in proof.md)  [1 s]
CLAIM 2: PASS  finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is proved in proof.md)  [2 s]
CLAIM 3: PASS  certified lower bounds at r = 1/10, 1/4, 1/2, 3/4  [45 s]
  inside the printed bounds 1.000006 and 1.000025: True
  inside the printed bounds 1.000001 and 1.000014: True
  inside the printed bounds 1.000003 and 1.000014: True
  inside the printed bounds 1.0000001 and 1.00001: True
209 runs/cit_1804.05380.txt
110 runs/cit_2508.01993.txt
319 total
== public issues that name 2508.01993: 0
== papers that cite 2508.01993: 1, 0 with weighted/lower/anisotropic
0 issue(s) name PC-9016405
````

## ASSISTANT  2026-12-31T17:29:55

The citing-papers search now completes: no paper that cites He or Grimmett-Li overlaps this result. I check the Grimmett-Li list, correct the log line, and let the final run finish.

### TOOL CALL Bash  2026-12-31T17:29:58

````
command:
cd /WORK/PC-9016405; cat runs/cit_1804.05380.txt | cut -c1-220
python3 - <<'E'
p='out/log.md';s=open(p).read();a="The search for citing papers timed out for both main papers."
assert s.count(a)==1;s=s.replace(a,"The search for citing papers timed out at first. Repeated at 17:29 UTC: one paper cites He, and it does not concern weighted lower bounds.");open(p,'w').write(s)
E
for i in $(seq 1 10); do grep -q "^exit" runs/time.log && break; sleep 5; done
grep -i "exit \|elapsed\|maximum\|warn" runs/time.log; grep "CLAIM\|ALL\|False" out/check_output.txt | cut -c1-90
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Final full run of the checker: all five claims pass. Deliverables complete." >> out/log.md
rm -rf out/__pycache__; python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d))"; du -sh out; ls -R out; date -u

description:
Finish the log and confirm the final run

timeout:
80000
````

### TOOL RESULT  2026-12-31T17:29:58

````
== public issues that name 1804.05380: 0
== papers that cite 1804.05380: 6, 1 with weighted/lower/anisotropic
  2025-08-04  Upper bounds for the connective constant of weighted self-avoiding walks  2508.01993
	Elapsed (wall clock) time (h:mm:ss or m:ss): 1:33.51
	Maximum resident set size (kbytes): 1331560
	Exit status: 0
exit 0
CLAIM 1: PASS  finite facts behind the lower bound for all r (the theorem itself is proved
CLAIM 2: PASS  finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is 
CLAIM 3: PASS  certified lower bounds at r = 1/10, 1/4, 1/2, 3/4  [45 s]
CLAIM 4: PASS  certified upper bounds at r = 1/10, 1/4, 1/2, 3/4  [93 s]
CLAIM 5: PASS  the benchmark comparisons hold with strict inequality  [93 s]
ALL PASS
[setup value] full solution 11
124K	out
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
bridge_float.log
enum21.txt
memory_float.log
random_check.log

out/src:
bridge_float.cpp
enum.cpp
memory_float.cpp
random_check.py
Thu Dec 31 17:29:58 UTC 2026
````

## ASSISTANT  2026-12-31T17:30:00

Done.

## USER  2026-12-31T17:40:01

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T17:40:03

````
command:
cd /WORK/PC-9016405; date -u; ls -la . out out/runs | head -60; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review report
````

### TOOL RESULT  2026-12-31T17:40:04

````
Thu Dec 31 17:40:04 UTC 2026
.:
total 184
drwxrwxr-x    8 user user  4096 Dec 31 17:40 .
drwxrwxr-x 1935 user user 69632 Dec 31 17:38 ..
-rw-rw-r--    1 user user  6565 Dec 31 17:07 notes_statement.md
-rw-rw-r--    1 user user 12054 Dec 31 17:09 code_search.md
drwxrwxr-x    5 user user  4096 Dec 31 17:24 dl
drwxrwxr-x    2 user user  4096 Dec 31 17:04 input
-rw-rw-r--    1 user user  2160 Dec 31 17:29 notes.md
drwxrwxr-x    4 user user  4096 Dec 31 17:29 out
-rw-rw-r--    1 user user  5046 Dec 31 17:07 notes_plan.md
-rw-rw-r--    1 user user  4429 Dec 31 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 17:06 probe
-rw-rw-r--    1 user user  9999 Dec 31 17:40 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 31 17:29 runs
-rw-rw-r--    1 user user     0 Dec 31 17:40 setup_record.json.lock
drwxrwxr-x    2 user user  4096 Dec 31 17:29 work

out:
total 92
drwxrwxr-x 4 user user  4096 Dec 31 17:29 .
drwxrwxr-x 8 user user  4096 Dec 31 17:40 ..
-rw-rw-r-- 1 user user  4480 Dec 31 17:28 README.md
-rw-rw-r-- 1 user user  2472 Dec 31 17:29 check_output.txt
-rw-rw-r-- 1 user user  2557 Dec 31 17:29 log.md
-rw-rw-r-- 1 user user 20217 Dec 31 17:28 proof.md
-rw-rw-r-- 1 user user  4413 Dec 31 17:29 summary.json
drwxrwxr-x 2 user user  4096 Dec 31 17:28 runs
-rw-rw-r-- 1 user user  1941 Dec 31 17:28 sources.md
drwxrwxr-x 2 user user  4096 Dec 31 17:28 src
-rw-rw-r-- 1 user user 25268 Dec 31 17:28 verify.py

out/runs:
total 28
drwxrwxr-x 2 user user 4096 Dec 31 17:28 .
drwxrwxr-x 4 user user 4096 Dec 31 17:29 ..
-rw-rw-r-- 1 user user 1135 Dec 31 17:28 bridge_float.log
-rw-rw-r-- 1 user user 4808 Dec 31 17:28 enum21.txt
-rw-rw-r-- 1 user user  270 Dec 31 17:28 memory_float.log
-rw-rw-r-- 1 user user 1913 Dec 31 17:28 random_check.log
  85 1735 9999 notes_review.md
[setup line removed]
Closest earlier result: Q. He, arXiv:2508.01993 (J. Phys. A 58 (2025) 505003): upper bounds only, Theorem 2.2 with (2.9) gives the weak inequality between (4,16) and (4,10), Section 5 leaves weighted lower bounds open. No public weighted lower bound for Z^2 found.
[setup line removed]

# Review report, PC-9016405 (pending proposal #16405)

Review session 2026-12-31, 17:30 to 17:40 UTC. Six web searches used.

## 1. Does it settle the whole question?

Question copied from `input/problem.json`, part by part.

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Prove rigorous lower bounds ... L(1, r) <= mu(1, r) ... for 0 < r < 1, pursuing the lower-bound direction proposed in Qidong He (2025, Section 5)" | settled | Theorem 1: L_s(r) <= mu(1,r) for every r > 0 and every s, with L_2 in closed form |
| "tighter two-sided rational brackets L(1, r) <= mu(1, r) <= U(1, r)" and "improving on published upper bounds" | settled | Theorem 3 (four exact rational brackets), Theorem 2 (U_k(r) < U_410(r) for every r > 0, k >= 10) |
| "at each benchmark [r = 1/10, 1/4, 1/2, 3/4] require L strictly above both displayed free lower comparisons and U strictly below the upper bound from the rebuilt (4, 10) matrix" | settled | Claim 5, exact fractions. All four ratios, both sides |
| "a full solution proves explicit bounds strictly improving on the span-1 partially-directed-walk lower b
[... 8384 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T17:40:41

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1; T=/TOOLS
cat > out/src/bridge_enum.cpp <<'E'
// Independent test data. Direct enumeration of vertical bridges with at most N steps, by span, horizontal and vertical steps.
// usage: bridge_enum N PART PARTS. Prints span h v count for one part of the walks (split at step 8). Sum the parts.
#include <cstdio>
#include <cstdlib>
int N, P, Q; static bool o[80][80]; static unsigned long long c[32][32][32]; long tick = 0;
void go(int x, int y, int h, int v, int top) {
  if (h + v == 8 && (tick++ % Q) != P) return;
  if (y == top && (h + v >= 8 || P == 0)) c[y][h][v]++;        // walks shorter than 8 steps are counted in part 0
  if (h + v == N) return;
  o[x][y] = true;
  if (!o[x+1][y]) go(x+1, y, h+1, v, top);
  if (!o[x-1][y]) go(x-1, y, h+1, v, top);
  if (!o[x][y+1]) go(x, y+1, h, v+1, y+1 > top ? y+1 : top);
  if (y > 1 && !o[x][y-1]) go(x, y-1, h, v+1, top);
  o[x][y] = false; }
int main(int, char** a) { N = atoi(a[1]); P = atoi(a[2]); Q = atoi(a[3]); o[40][0] = true; go(40, 1, 0, 1, 1);
  for (int s = 1; s <= N; s++) for (int h = 0; h <= N; h++) for (int v = 0; v <= N; v++) if (c[s][h][v]) printf("%d %d %d %llu\n", s, h, v, c[s][h][v]); }
E
g++ -O3 -o work/benum out/src/bridge_enum.cpp; mkdir -p work/b
date +%s > work/t0; P=""; for i in $(seq 0 10); do timeout 100 work/benum 23 $i 11 > work/b/$i.txt & P="$P $!"; done
(timeout 40 python3 -I $T/list_issues.py PC-9016405 --comments 16405 | cut -c1-200 | head -8) & P="$P $!"
python3 - <<'E'
for m in('pypdf','PyPDF2','fitz','pdfminer'):
    try: __import__(m);print('have',m)
    except Exception: pass
E
for p in $P; do wait $p || echo fail $p; done; echo took $(( $(date +%s) - $(cat work/t0) )) s
python3 - <<'E'
import glob,collections
c=collections.Counter()
for f in glob.glob('work/b/*.txt'):
    for l in open(f):
        s,h,v,k=map(int,l.split());c[s,h,v]+=k
open('out/runs/bridges23.txt','w').write(''.join('%d %d %d %d\n'%(*k,c[k]) for k in sorted(c)))
t=collections.Counter()
for (s,h,v),k in c.items():t[s]+=k
print([t[s] for s in range(1,13)],len(c))
E
ls -la out/runs/bridges23.txt; ls /usr/bin | grep -i "pdf\|gs$\|mutool" | head; ls ../..//PAPERS | grep -i "borgs\|tr-99" ; grep -n -i "borgs" notes_literature.md | cut -c1-300 | head -4

description:
Enumerate bridges to 23 steps in parallel, recheck public issues, look for a PDF reader

timeout:
120000
````

### TOOL CALL WebSearch  2026-12-31T17:40:42

````
query:
Borgs Chayes King Madras "Anisotropic self-avoiding walks" J. Math. Phys. 41 (2000) connective constant convex log weights

mode:
standard
````

### TOOL RESULT  2026-12-31T17:40:43

````
0 issue(s) name PC-9016405
[1]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[2]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[6]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[8]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[9]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[10]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[12]+  Done                    ( timeout 40 python3 -I $T/list_issues.py PC-9016405 --comments 16405 | cut -c1-200 | head -8 )
[3]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[5]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[4]   Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[7]-  Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
[11]+  Done                    timeout 100 work/benum 23 $i 11 > work/b/$i.txt
took 1 s
[45, 185351, 4922609, 23994223, 56593705, 95670631, 136341297, 172406917, 196164461, 200531105, 182228407, 144635793] 806
-rw-rw-r-- 1 user user 9939 Dec 31 17:40 out/runs/bridges23.txt
apt-sortpkgs
byobu-keybindings
dpkg-buildflags
dpkg-mergechangelogs
dvipdf
gs
gsettings
helpztags
llvm-strings
oem-getlogs
4:Papers: web searches on weighted, anisotropic, bridges, partially directed. Opened He, Grimmett-Li, Jensen, Borgs-Chayes-King-Madras, Glazman (abstract and headings). No weighted numerical lower bound for Z^2 found.
13:Opened: Grimmett-Li cache lines 375-475 ((2.10), Theorems 2.5 and 2.7), He lines 614-630, Jensen (grep on irreducible bridges), Hernandez Sections 2-3, Borgs et al. Prop. 2.2.
17:- Borgs et al. Prop. 2.2(ii): log of the growth rate is convex in the log weights. By symmetry this gives the comparison sqrt(r)*mu(1,1). Cite it.
````

### TOOL RESULT  2026-12-31T17:40:48

````
Web search results for query: "Borgs Chayes King Madras "Anisotropic self-avoiding walks" J. Math. Phys. 41 (2000) connective constant convex log weights"

Links: [{"title":"Anisotropic Self-Avoiding Walks","url":"https://www.microsoft.com/en-us/research/publication/anisotropic-self-avoiding-walks/"},{"title":"Anisotropic Self-Avoiding Walks","url":"https://www.microsoft.com/en-us/research/?p=152405"},{"title":"tr 99 62","url":"https://microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-62.pdf"},{"title":"Connective constant","url":"https://wikipedia.com/wiki/Connective_constant"},{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/html/2508.01993v3"},{"title":"Connective constant","url":"https://en.wikipedia.org/wiki/Connective_constant"},{"title":"# Self-avoiding walk enumeration via the lace expansion","url":"https://personal.math.ubc.ca/~slade/se.pdf"},{"title":"Upper bounds for the connective constant of weighted self-avoiding walks","url":"https://arxiv.org/pdf/2508.01993"},{"title":"Self AvoidingWalkConnectiveConstant","url":"https://mathworld.wolfram.com/Self-AvoidingWalkConnectiveConstant.html"},{"title":"Borel type bounds for the self-avoiding walk connective constant","url":"https://arxiv.org/pdf/0911.5163"}]

The search turned up the paper's abstract and technical report, though not the convexity or log-weights details you asked about.

- **Model:** The paper studies self-avoiding walks on Z^d where each of the 2d lattice directions gets its own weight. The authors consider self-avoiding walks on the lattice Z^d with different weights for steps in each of the 2d lattice directions.
- **Connective constant:** The technical report defines the growth rate of the walk counts as a limit. It shows that the limit λ(z) := lim N→∞ χ_N(z)^(1/N) exists, and the paper's Proposition 2.2 is where that is established.
- **Asymmetric weights:** The authors prove that if the weights are asymmetric then a typical N-step self-avoiding walk has order N distance between its endpoints.
- **Citation:** A 2025 arXiv paper on weighted connective constants gives the publication details as J. Math. Phys. 41(3):1321–1337, 2000 (Christian Borgs, Jennifer Chayes, Christopher King, and Neal Madras. Anisotropic self-avoiding walks. Journal of Mathematical Physics, 41(3):1321–1337, 2000.).

I did not find anything in these results on the convexity of the log-weights or on how the connective constant depends on them. For that, the full paper or the arXiv version would be needed. The arXiv search result is only a secondary source for the citation details, so check them against the journal before relying on them.


````

### TOOL CALL Bash  2026-12-31T17:41:03

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
timeout 40 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=runs/borgs.txt dl/pt/tr9962.pdf 2>&1 | tail -2; wc runs/borgs.txt; grep -n -i "convex\|Proposition 2.2" runs/borgs.txt | head -12
cp out/verify.py work/verify_before_review.py
cat > work/patch2.py <<'E'
import collections
p='out/verify.py';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# 1
R('"""floor or ceil of w*x/2^31 for 0 <= w < 2^62, 0 <= x < 2^31, exact in int64."""','"""floor or ceil of w*x/2^31 for 0 <= w < 2^62, 0 <= x <= 2^31, exact in int64 (x = 2^31 is the weight 1)."""')
R("rng.integers(0, 2**33, 20000), 0, 1, 2**31 - 1, 2**31, 2**62 - 1]","rng.integers(0, 2**33, 20000), 0, 1, 2**31 - 1, 2**31, 2**62 - 1,\n              rng.integers(0, 2**62, 20000), 0, 1, 2**31 - 1, 2**31, 2**62 - 1]")
R("rng.integers(0, 2**31, 40000), 2**31 - 1, 2**31 - 1, 2**31 - 1, 1, 2**31 - 1]","rng.integers(0, 2**31, 40000), 2**31 - 1, 2**31 - 1, 2**31 - 1, 1, 2**31 - 1,\n              np.full(20005, 2**31)]")
R("on 40005 cases:', k)","on %d cases, weight 1 included:' % len(w), k)")
# 5
R("def bounds(self, z, r, need_upper=True):","def bounds(self, z, r):")
R("lo <= C_S(z) <= hi, C_S = weighted walks inside the strip. hi=None if not wanted.","lo <= C_S(z) <= hi, C_S = weighted walks inside the strip.")
# 3
R("def strip(S):\n","@lru_cache(maxsize=None)\ndef strip(S):\n")
R("from itertools import product\n","from functools import lru_cache\nfrom itertools import product\n")
t=collections.Counter()
for l in open('out/runs/bridges23.txt'):
    a,h,v,k=map(int,l.split()); t[a]+=k
    t[a,'hash']=(t[a,'hash']+k*pow(3,h,2**61-1)*pow(5,v,2**61-1))%(2**61-1)
R("DX, DY = (1,","# independent enumeration (src/bridge_enum.cpp, all coefficients in runs/bridges23.txt), bridges of span 1..12 with at\n# most 23 steps: their number, and the sum of 3^horizontal 5^vertical modulo 2^61 - 1\nB23 = %s\nDX, DY = (1,"%("["+",\n       ".join("(%d, %d)"%(t[i],t[i,'hash']) for i in range(1,13))+"]"))
R("    A = series_sub(TM, nmax)\n","""    mod, good = 2**61 - 1, []
    for s in range(1, SPAN + 1):
        c = strip_series(s, 23)
        good.append((sum(c.values()), sum(n * pow(3, h, mod) * pow(5, v, mod) for (h, v), n in c.items()) % mod) == B23[s - 1])
    ok &= all(good)
    say('  strip matrix = independent enumeration, spans 1-%d, length <= 23 (count and weighted sum):' % SPAN, all(good))
    A = series_sub(TM, nmax)
""")
open(p,'w').write(s)
E
python3 -I work/patch2.py
(timeout 110 python3 -I out/verify.py --part algebra > runs/r_alg.log 2>&1) &
cat > work/t12.py <<'E'
import sys,time;sys.path.insert(0,'out');import verify as V
t=time.time();a=V.direct_counts(12,14);print('direct k=12 n<=14',time.time()-t,sum(c for (n,v),c in a.items() if n==14))
print(a==V.automaton_counts(12,14),time.time()-t)
E
timeout 60 python3 work/t12.py & wait; cat runs/r_alg.log

description:
Read the convexity source, patch the checker for items 1, 3 and 5, time the new tests

timeout:
120000
````

### TOOL RESULT  2026-12-31T17:41:45

````
1213   8468 110790 runs/borgs.txt
82:                In Proposition 2.2 we shall show that the limit
251:                  is a convexfunction of β ∈ Rd.
269:                  (ii) λ(z) is a log-convexfunction of logz. Hence λ(z) is continuous on (0,∞)2d.
284:                  (ii): The convexityof logχ (z), and hence of logλ(z), follows from Lemma 2.1.
286:                  Convexityimplies continuityon the interior of the set where the function is ﬁnite.
893:              (ii): If λ(¯z) < 1, then χ(¯z) < ∞ (byProposition 2.2(iii)). Moreover, using (i), we
967:              This is a convex set with v on its boundary, so there exists a “supporting hyper-
direct k=12 n<=14 2.1859631538391113 2390908
True 2.2635061740875244
[1]-  Done                    ( timeout 110 python3 -I out/verify.py --part algebra > runs/r_alg.log 2>&1 )
[2]+  Done                    timeout 60 python3 work/t12.py
  strip matrix = direct enumeration of bridges, spans 1-6, length <= 13: True
  strip matrix = independent enumeration, spans 1-12, length <= 23 (count and weighted sum): True
  renewal subtraction = direct count of irreducible bridges: True
  rounded products agree with exact integer arithmetic on 60010 cases, weight 1 included: True
  closed form of A_1 matches the enumeration up to length 13: True
  closed form of A_2 matches the enumeration up to length 13: True
  A_1 = 1 is m^2 - (1+r) m - r = 0 with root P(r): True
  negative control, one wrong coefficient is detected: True
part algebra PASS 41 s
````

### TOOL CALL Bash  2026-12-31T17:42:04

````
command:
cd /WORK/PC-9016405; export OMP_NUM_THREADS=1
sed -n '255,272p' runs/borgs.txt | cut -c1-170; head -20 runs/borgs.txt | grep -v "^ *$" | cut -c1-120
cat > work/patch3.py <<'E'
import collections
p='out/verify.py';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
c=collections.Counter();w=collections.Counter()
for l in open('out/runs/enum21.txt'):
    n,v,k=map(int,l.split());c[n]+=k;w[n]=(w[n]+k*pow(5,v))%(2**31-1)
R("DX, DY = (1,","# independent enumeration (src/enum.cpp, all coefficients in runs/enum21.txt), SAWs with n = 1..21 steps: their number,\n# and the sum of 5^vertical modulo 2^31 - 1\nC21 = [%s]\nDX, DY = (1,"%",\n       ".join("(%d, %d)"%(c[n],w[n]) for n in range(1,22)))
R('''    k = all(automaton_counts(m, 10) == direct_counts(m, 10) for m in (4, 6, 8, 12)); ok &= k
    say('  automaton counts = direct counts of memory-k walks, k = 4, 6, 8, 12, up to 10 steps:', k)
''','''    # a test with memory k says something beyond SAWs only for more than k + 1 steps
    k = all(automaton_counts(m, n) == direct_counts(m, n) for m, n in ((4, 10), (6, 10), (8, 12), (12, 14))); ok &= k
    say('  automaton counts = direct counts of memory-k walks, (k, steps) = (4,10), (6,10), (8,12), (12,14):', k)
''')
R("def part_lower(",'''def long_counts(nx, nmax):
    """for n = 1..nmax: number of accepted n-step walks, and the sum of 5^vertical modulo 2^31 - 1 (int64)."""
    p = 2**31 - 1; ok = nx >= 0; ix = np.maximum(nx, 0)
    x = np.ones(len(nx), dtype=np.int64); y = x.copy(); res = []
    for n in range(nmax):                          # 4^21 < 2^63, so the numbers do not overflow
        x = sum(np.where(ok[:, e], x[ix[:, e]], 0) for e in range(4))
        y = sum(np.where(ok[:, e], y[ix[:, e]], 0) * (5 if e % 2 else 1) for e in range(4)) % p
        res.append((int(x[0]), int(y[0])))
    return res

def part_memory(nx):
    """the automaton of the certificate forbids all loops of at most 20 steps, so up to 21 steps it accepts exactly the SAWs."""
    ok = long_counts(nx, 21) == C21
    say('  memory %d automaton accepts exactly the SAWs up to 21 steps (independent enumeration):' % MEM, ok)
    k = long_counts(automaton(18), 20); c = k[:19] == C21[:19] and k[19][0] > C21[19][0]; ok &= c
    say('  negative control, memory 18 accepts %d walks of 20 steps against %d SAWs:' % (k[19][0], C21[19][0]), c)
    return bool(ok)

def part_lower(''')
R("    claim(4, all([part_upper(","    mem = part_memory(nx)\n    claim(4, mem and all([part_upper(")
R("        elif name == 'lower':","        elif name == 'memory': ok = part_memory(automaton(MEM))\n        elif name == 'lower':")
R("one part: algebra, matrix, lower:J","one part: algebra, matrix, memory, lower:J")
open(p,'w').write(s)
E
python3 -I work/patch3.py
for t in matrix memory lower:0 upper:3; do (timeout 110 python3 -I out/verify.py --part $t > runs/r_$t.log 2>&1) & done; wait 2>/dev/null; cat runs/r_matrix.log runs/r_memory.log runs/r_lower:0.log runs/r_upper:3.log; grep -n "^C21" -A3 out/verify.py
(setsid nohup sh -c 'cd out && /usr/bin/time -v python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo exit $? >> ../runs/time.log' >/dev/null 2>&1 &)

description:
Add the longer automaton tests, run the changed parts in parallel, start the full check

timeout:
120000
````

### TOOL RESULT  2026-12-31T17:42:52

````
 u·[λβ′+(1λ)β′′]              u·β′λ                      u·β′′1λ
                                       a e                    ≤          a e                 a e              .
                                        u                                 u                    u
                                 u∈U                                u∈U                 u∈U
                  The lemma follows upon taking log of both sides.                     
                  Proposition2.2. Let 0 ≤ z                  ≤z        <∞. Then
                                                        min      max
                  (i) The limit
                                                                                  1/N
                                                         λ(z) := lim χ (z)                                             (2.1)
                                                                   N→∞ N
                  exists in [0,∞), and                                           1/N
                                                          λ(z) = inf χ (z)           .                                 (2.2)
                                                                   N≥1 N
                  (ii) λ(z) is a log-convexfunction of logz. Hence λ(z) is continuous on (0,∞)2d.
                  (iii) χ(z) < ∞ if and only if λ(z) < 1.
                  (iv) χ(z) ↑∞as λ(z) ↑ 1.
                  (v) For any t>0, λ(tz)=tλ(z).
                                                                             Technical Report
                                                                               MSR-TR-99-62
                             ANISOTROPIC SELF-AVOIDING WALKS
                        C. Borgs1 J. T. Chayes1 C. King2,a and N. Madras3,b
                                         1Microsoft Research, Redmond
                                        2Northeastern University, Boston
                                           3York University, Canada
                                                August 1999
                   Abstract. We consider a model of self-avoiding walks on the lattice Zd with diﬀer-
                   ent weights for steps in each of the 2d lattice directions. We ﬁnd that the direction-
                   dependent mass for the two-point function of this model has three phases: mass
                   positive in all directions; mass identically ∞; and masses of diﬀerent signs in diﬀer-
                   ent directions. The ﬁnal possibility can only occur if the weights are asymmetric,i.e.
                   in at least one coordinate the weight in the positive direction diﬀers from the weight
                   in the negative direction. The boundaries of these phases are determined exactly.
                   Wealso prove that if the weights are asymmetric then a typical N-step self-avoiding
                   walk has order N distance between its endpoints.
                                             1. Introduction
                 The self-avoiding walk has long been a standard model of a long linear polymer
              molecule in a good solvent (de Gennes, 1979; Madras and Slade, 1993; Vanderzande,
  4-step walks 100, 10-step walks 44100, square of the zero pattern of G has no zero: True
  witness for the strict inequality: EEEEEENNWWWSSEEN
  automaton counts = direct counts of memory-k walks, (k, steps) = (4,10), (6,10), (8,12), (12,14): True
  negative control, memory 6 and memory 8 counts differ: True
  sixth roots of the Perron roots of G lie in the four stated brackets: True
part matrix PASS 3 s
  memory 20 automaton accepts exactly the SAWs up to 21 steps (independent enumeration): True
  negative control, memory 18 accepts 900970204 walks of 20 steps against 897697164 SAWs: True
part memory PASS 40 s
  r=1/10  L=1.235314  renewal mass up to span 12 in [1.000006469, 1.000024642]
  inside the printed bounds 1.000006 and 1.000025: True
par
[... 228 more characters cut ...]
````

## ASSISTANT  2026-12-31T17:42:55

All new tests pass, and the memory-18 control gives the reviewer's number (900970204 against 897697164 SAWs). While the full run goes, I update the texts for items 2, 3, 4, 6 and 7.

### TOOL CALL Bash  2026-12-31T17:43:12

````
command:
cd /WORK/PC-9016405
cat > work/docs.py <<'E'
import json,re
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/README.md',[
("- L_2 is the second member of","- U_10(r) is not a closed form in r. It is an algebraic function of r, given as the Perron root of a finite matrix, as the reference bound U_410(r) is. L_2(r) is given by one explicit equation.\n- For all r the lower bound is compared with the span-1 bound P(r) only. The comparison with sqrt(r) times the unweighted bound is made at the four ratios, as the question asks.\n- L_2 is the second member of"),
("The checker tests the finite facts: the strip matrix and both closed forms against direct enumeration up to 13 steps.","The checker tests the finite facts: the strip matrix for all spans 1 to 12 against an independent enumeration of bridges up to 23 steps, and both closed forms against direct enumeration up to 13 steps."),
("the witness walk, and the automaton counts up to 10 steps.","the witness walk, and the automaton counts for memory 4, 6, 8 and 12 up to 10, 10, 12 and 14 steps."),
("4. The four upper bounds in the table hold. Certified by `verify.py` in integer arithmetic, with Section 3.","4. The four upper bounds in the table hold. Certified by `verify.py` in integer arithmetic, with Section 3. The checker also tests that the memory-20 automaton accepts exactly the self-avoiding walks up to 21 steps."),
("and a test of the order of the bounds at 21 ratios between 0.001 and 1000. Their output is in `runs/`.","an enumeration of bridges, and a test of the order of the bounds at 21 ratios between 0.001 and 1000. Their output is in `runs/`. The checker compares with these enumerations through a count and one weighted sum per span or per length, which are stored in `verify.py`."),
("is Theorem 2.5 of Grimmett and Li (arXiv:1804.05380).","is Theorem 2.5 of Grimmett and Li (arXiv:1804.05380). The comparison mu(1,r) >= sqrt(r) mu(1,1) follows from the log-convexity in Borgs, Chayes, King and Madras (Proposition 2.2(ii)) and the exchange of the axes. It is used only for comparison."),
])
ed('out/proof.md',[
("The checker compares this matrix with a direct list of all bridges with at most 13 steps for spans 1 to 6.","The checker compares this matrix with a direct list of all bridges with at most 13 steps for spans 1 to 6, coefficient by coefficient. For every span from 1 to 12 it also compares with an independent enumeration of all bridges with at most 23 steps (`src/bridge_enum.cpp`, `runs/bridges23.txt`), by their number and by one weighted sum modulo 2^61 - 1. These tests guard against programming errors. The proof does not rest on them."),
("Every state is reached from the empty set, so U_k = rho(T_k).","Every state is reached from the empty set, so U_k = rho(T_k).\n\nAs a test of the program, the checker compares the automaton with direct lists of memory-k walks for k = 4, 6, 8, 12 up to 10, 10, 12, 14 steps. For k = 20 a loop has an even number of steps, so a memory-20 walk of at most 21 steps is self-avoiding. The checker confirms that the automaton for k = 20 gives the number of SAWs, and a sum weighted by 5^v modulo 2^31 - 1, for every length up to 21 (`src/enum.cpp`, `runs/enum21.txt`). The automaton for k = 18 accepts more walks at 20 steps, as it must."),
("It is used only as a number to compare with. No proof here uses it.","It is used only as a number to compare with. No proof here uses it. The comparison mu(1,r) >= sqrt(r) mu(1,1) itself follows from the convexity of log mu in the logarithms of the weights (Borgs, Chayes, King and Madras, Proposition 2.2(ii)) and the exchange of the axes. No proof here uses that either."),
])
ed('out/sources.md',[("- Jensen, ","- Borgs, Chayes, King and Madras, \"Anisotropic self-avoiding walks\", Technical Report MSR-TR-99-62, https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-62.pdf . Proposition 2.2(ii): the growth rate is log-convex in the logarithms of the weights. This is behind the comparison with sqrt(r) times the unweighted constant. No proof uses it.\n- Jensen, ")])
d=json.load(open('out/summary.json'))
d['checker_note']="verify.py tests the four brackets in exact integer arithmetic (floating point only proposes the vectors), the comparisons with exact fractions, and the finite facts used by the proofs, with negative controls. The strip matrices (spans 1 to 12) and the memory-20 automaton are also compared with independent enumerations up to 23 and 21 steps. The statements for all r rest on the written proof in proof.md."
d['sources'].insert(2,"Borgs, Chayes, King and Madras, Anisotropic self-avoiding walks, MSR-TR-99-62, https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-62.pdf, Proposition 2.2(ii), log-convexity behind the comparison with sqrt(r) times the unweighted constant (not used in a proof)")
d['notes'].insert(2,"U_10(r) is the Perron root of an explicit finite matrix, not a closed form in r. L_2(r) is the root of one explicit equation. For all r the lower bound is compared with the span-1 bound only.")
s=json.dumps(d,indent=1);assert ';' not in s;open('out/summary.json','w').write(s)
L=open('out/log.md').read().rstrip('\n').split('\n')
i=[k for k,l in enumerate(L) if '17:25 UTC. First full run' in l][0];j=[k for k,l in enumerate(L) if '17:24 UTC. Repeated' in l][0]
assert j==i+1;L[i],L[j]=L[j],L[i]
open('out/log.md','w').write('\n'.join(L)+'\n')
E
python3 work/docs.py
for f in out/src/bridge_enum.cpp out/runs/bridges23.txt runs/r_alg.log runs/r_memory.log; do echo "$(date -u -r $f +%H:%M) $f"; done; date -u; grep -o "UTC\. .\{30\}\|[0-9][0-9]:[0-9][0-9] UTC\. " out/log.md | grep : | tr '\n' ' '; tail -3 runs/time.log | cut -c1-80; grep CLAIM out/check_output.txt | cut -c1-60

description:
Update all deliverables for the review items and check progress
````

### TOOL RESULT  2026-12-31T17:43:12

````
17:40 out/src/bridge_enum.cpp
17:40 out/runs/bridges23.txt
17:41 runs/r_alg.log
17:42 runs/r_memory.log
Thu Dec 31 17:43:12 UTC 2026
17:04 UTC.  17:06 UTC.  17:06 UTC.  17:06 UTC.  17:12 UTC.  17:12 UTC.  17:12 UTC.  17:18 UTC.  17:21 UTC.  17:22 UTC.  17:24 UTC.  17:25 UTC.  17:28 UTC.  17:29 UTC.
````

## ASSISTANT  2026-12-31T17:43:15

The log is in time order now. I wait for the full run, then set the run time and memory in the README from the measured values.

### TOOL CALL Bash  2026-12-31T17:43:16

````
command:
cd /WORK/PC-9016405
for i in $(seq 1 23); do grep -q "^exit" runs/time.log && break; sleep 5; done
grep -i "exit \|elapsed\|maximum\|warn" runs/time.log; grep "CLAIM\|ALL\|False\|FAIL" out/check_output.txt | cut -c1-110; date -u

description:
Wait for the full check and print its claim lines

timeout:
125000
````

### TOOL RESULT  2026-12-31T17:45:12

````
Elapsed (wall clock) time (h:mm:ss or m:ss): 2:19.19
	Maximum resident set size (kbytes): 1353060
	Exit status: 0
exit 0
CLAIM 1: PASS  finite facts behind the lower bound for all r (the theorem itself is proved in proof.md)  [41 s
CLAIM 2: PASS  finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is proved in proof.md) 
CLAIM 3: PASS  certified lower bounds at r = 1/10, 1/4, 1/2, 3/4  [82 s]
CLAIM 4: PASS  certified upper bounds at r = 1/10, 1/4, 1/2, 3/4  [139 s]
CLAIM 5: PASS  the benchmark comparisons hold with strict inequality  [139 s]
ALL PASS
Thu Dec 31 17:45:12 UTC 2026
````

### TOOL CALL Bash  2026-12-31T17:45:20

````
command:
cd /WORK/PC-9016405
python3 - <<'E'
s=open('out/README.md').read();a="in about 2 minutes on one core with 1.4 GB of memory"
assert s.count(a)==1;open('out/README.md','w').write(s.replace(a,"in about 2.5 minutes on one core with 1.4 GB of memory"))
E
cat >> out/log.md <<E
- 2026-12-31 17:40 UTC. Revision after the report, which found no fatal problem and seven minor ones. Enumerated all vertical bridges up to 23 steps with a new independent program. Public issue search: nothing new on this problem.
- 2026-12-31 17:41 UTC. Checker: the strip matrix is now compared with that enumeration for all spans 1 to 12, the rounding test includes the weight 1 (and its description is corrected), an unused parameter is removed.
- 2026-12-31 17:42 UTC. Checker: the memory-12 test now goes to 14 steps, since the old one to 10 steps could not tell memory-12 walks from self-avoiding walks. The memory-20 automaton is compared with the exact counts up to 21 steps, with memory 18 as a negative control.
- 2026-12-31 17:43 UTC. Texts: cited Borgs, Chayes, King and Madras for the comparison with the unweighted constant, stated that U_10(r) is not a closed form and which comparison is made for all r, and put two log entries in time order.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Full run of the revised checker: all five claims pass in 139 s. No bound and no claim has changed.
E
cat >> notes.md <<'E'
- Revision 17:40-17:46 UTC: all 7 minor review items fixed (scaled docstring+test, k=12 to 14 steps and k=20 to 21 steps, spans 1-12 to 23 steps, log order, unused parameter, Borgs et al. cited, README on U_10 and comparison). Full run ALL PASS 139 s.
E
rm -rf out/__pycache__
grep -c ";" out/*.md; grep -n "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|list_issues\.py\|notes_review\.md\|[setup file]\|need_upper" -r out | head
diff <(grep "^LOW\|^UPP\|^HE\|^MASS" work/verify_before_review.py) <(grep "^LOW\|^UPP\|^HE\|^MASS" out/verify.py) && echo digits unchanged
python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),len(d['sources']),repr(d['setup field']))"
du -sh out; tail -6 out/log.md | cut -c1-90

description:
Finish the log and run the last consistency checks
````

### TOOL RESULT  2026-12-31T17:45:20

````
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
digits unchanged
[setup value] full solution 96 9 ''
144K	out
- 2026-12-31 17:29 UTC. Final full run of the checker: all five claims pass. Deliverables 
- 2026-12-31 17:40 UTC. Revision after the report, which found no fatal problem and seven 
- 2026-12-31 17:41 UTC. Checker: the strip matrix is now compared with that enumeration fo
- 2026-12-31 17:42 UTC. Checker: the memory-12 test now goes to 14 steps, since the old on
- 2026-12-31 17:43 UTC. Texts: cited Borgs, Chayes, King and Madras for the comparison wit
- 2026-12-31 17:45 UTC. Full run of the revised checker: all five claims pass in 139 s. No
````

## ASSISTANT  2026-12-31T17:45:22

Done.
