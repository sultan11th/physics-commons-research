# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-8718. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T00:23:21 to 2026-12-23T01:02:16.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on the grades of earlier results. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T00:23:21

[Instruction text removed. It starts the work on PC-8718 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T00:23:24

````
command:
cd /WORK/PC-8718; date -u; ls -la . input out 2>&1 | head -40; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-8718 | head -40
````

### TOOL CALL Bash  2026-12-23T00:23:25

````
command:
cd /WORK/PC-8718; head -c 14000 notes_plan.md; echo; echo =====; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-23T00:23:25

````
Wed Dec 23 00:23:24 UTC 2026
.:
total 72
drwxrwxr-x   7 user user  4096 Dec 23 00:23 .
drwxrwxr-x 119 user user  4096 Dec 23 00:14 ..
-rw-rw-r--   1 user user  5174 Dec 23 00:19 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 23 00:20 code
drwxrwxr-x   5 user user  4096 Dec 23 00:22 dl
drwxrwxr-x   2 user user  4096 Dec 23 00:14 input
drwxrwxr-x   2 user user  4096 Dec 23 00:19 out
-rw-rw-r--   1 user user  3686 Dec 23 00:19 notes_plan.md
-rw-rw-r--   1 user user  6699 Dec 23 00:23 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 00:20 runs

input:
total 32
drwxrwxr-x 2 user user 4096 Dec 23 00:14 .
drwxrwxr-x 7 user user 4096 Dec 23 00:23 ..
-rw-rw-r-- 1 user user  587 Dec 23 00:14 accepted_results.json
-rw-rw-r-- 1 user user 6309 Dec 23 00:14 problem.json
-rw-rw-r-- 1 user user  548 Dec 23 00:14 related_index.md
-rw-rw-r-- 1 user user 4150 Dec 23 00:14 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 00:19 .
drwxrwxr-x 7 user user 4096 Dec 23 00:23 ..
-rw-rw-r-- 1 user user 1253 Dec 23 00:23 log.md
-rw-rw-r-- 1 user user 2303 Dec 23 00:23 sources.md
   66   982  5174 notes_statement.md
   38   655  3686 notes_plan.md
   81  1145  6699 notes_literature.md
   10    57   587 input/accepted_results.json
  113   751  6309 input/problem.json
    4    77   548 input/related_index.md
   14   410  4150 input/related_issues.json
  446  5721 37178 total
#4320 by QingyunQian, 2026-12-20T16:48:14Z, labels type:solution,no-checker,accepted
  [PC-8718] Solution: No isotropic CHSH distillation through eleven boxes for the full nonlocal interval
  Result: For every real $v\in[1/2,1]$ and every wiring of at most eleven isotropic PR boxes, including adaptive local orders and shared randomness, the CHSH score is at most $4v$. Using one box attains equality. Below $1/2$ locality precludes any nonlocal output. 

1 issue(s) name PC-8718
````

### TOOL RESULT  2026-12-23T00:23:25

````
[setup line removed]

## Main target
Prove that the answer is no: for every v in (1/2, 1/sqrt2), every finite n and every wiring with shared randomness, the CHSH score is at most 4v. The tool is the hypercontractivity (HC) ribbon, which is monotone under wirings for any number of copies.

It is enough to show that no two-input, two-output no-signaling box with S > 4v has an HC ribbon containing the ribbon of P_v.

[section on alternative targets removed]

## The bar (with sources)
- arXiv:1409.3665, Theorem 10: no conversion to a stronger isotropic box with common randomness, any n, for v >= 1/sqrt2. Theorem 9: all v, but without common randomness.
- Commons issue #4320 (accepted): no gain for n <= 11, all v in [1/2, 1].
- arXiv:1105.1357: exclusion on rational grids of v through nine copies (as described in the #4320 check report, table not re-read here).
- arXiv:1108.0537 claimed the full result but is withdrawn. A mirror quotes the notice: it "crucially depends on arXiv:1105.2513 which is flawed". It is not part of the bar.
- Two quick searches found no newer proof below 1/sqrt2.

## Open statement
- arXiv:1409.3665, Section 8: "We leave the study of this conjecture for the range of parameters eta_1, eta_2 in [1/2, 1/sqrt2], and investigating the success of the above approaches for future works." (formulas transcribed to plain text)
- Bell nonlocality review, arXiv:1303.2849, Sec. V.2: "Partial no-go theorems have been derived [ 432 , 182 , 194 ] , but a full proof is still missing."

## Route
1. Reduce to boxes. Fix the shared randomness, so one deterministic wiring has S >= 4v' > 4v. By Theorem 3 its ribbon contains that of P_v, hence its s* is at most v^2. Every box with S = 4v' is c PR + (1-c) (mixture of the 8 deterministic boxes with S = 2), c = 2v'-1.
2. Prove or certify that max_{x,y} s* >= v'^2 for such boxes when v' >= v0. Handle the neighbourhood of the isotropic box by a local expansion (it is the apparent minimiser, with value exactly v'^2), and the rest by explicit test distributions or interval branch and bound over 7 weights.
3. Close the gap (1/2, v0) with other ribbon points. First compute the full ribbon at the bad boxes near v = 1/2. If some bad box has a ribbon containing that of P_v, the ribbon method cannot finish, so go to fallback 1.

## Risks
- The numerics are a heuristic search (Nelder-Mead, finite grids), not a proof.
- s* alone fails near 1/2. At v = 0.5001 a box has s* about 0.168, below v^2 = 0.2501. Adding the symmetric ribbon point still leaves about 0.197. The full ribbon is untested.
- The minimum is degenerate at the isotropic box, so plain interval arithmetic will not close there. A second-order argument is needed.
- The inequality has 7 free weights. Certification may be slow without a reduction to fewer variables.

## Problem faults
None that change the question. Minor: arXiv:0808.3317 is listed twice (posed and progress), and the entry does not mention the withdrawn claim arXiv:1108.0537.

=====
# Brief for PC-8718

## Exact statement
Box P_v = v PR + (1-v) uniform noise. Inputs x,y and outputs a,b are bits. PR: uniform outputs with a xor b = xy.
S = sum_{x,y} (-1)^(xy) E[(-1)^(a xor b) | x,y] = 4v. Local boundary v = 1/2, quantum maximum v = 1/sqrt2.
Question: "For some v strictly between the loc
[... 4866 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:23:25

````
command:
cd /WORK/PC-8718; head -c 14000 notes_literature.md; grep -o '"[a-z]*_issue"[^,]*' input/problem.json
````

### TOOL RESULT  2026-12-23T00:23:25

````
[setup line removed]
Closest earlier result: Beigi and Gohari, arXiv:1409.3665, Theorem 10 (all n, shared randomness, only v >= 1/sqrt2), and below 1/sqrt2 Dukaric and Wolf, arXiv:0808.3317, Theorem 2 and Corollary 1 (all n, shared randomness, but only a weaker cap above 4v)

No public proof of any target was found. The absence of a paper is evidence from searches, not a guarantee. The plan's bar misses one all-copies result (Dukaric and Wolf). It must be added, see below.
Line numbers refer to the paper cache (`/PAPERS/ID.txt`).

## What must be added to the bar

**Dukaric and Wolf, arXiv:0808.3317** (lines 481-485, 690-696). This is an all-n bound inside the quantum range.
- Theorem 2: no protocol takes isotropic q-boxes to a p-box with p > q + g(q), for q in [3/4, (2+sqrt2)/4], with g(q) = 3/4 - q + ((sqrt2-1)/4) sqrt(4(2q-1)^2 - 1).
- In our notation q = (1+v)/2. The output visibility is at most 1/2 + ((sqrt2-1)/2) sqrt(4v^2 - 1). (My conversion.)
- Corollary 1: there are infinitely many q in that range where no distillation is possible. arXiv:1402.2850 (line 182) notes that the proof identifies none of these values.

| v | their cap on output v |
|---|---|
| 0.501 | 0.51311 |
| 0.514 | 0.54935 |
| 0.55 | 0.59491 |
| 0.60 | 0.63738 |
| 0.65 | 0.67204 |
| 0.70 | 0.70292 |

Consequences:
- "Nothing is known for all n below 1/sqrt2" would be false. Do not write it.
- A proof of no gain at named v is still new, since their cap is strictly above v in the open interval.
- In fallback 1, the remark that v < v0 never exceeds 4 v0 is not the best bound everywhere. For v0 = 0.514 their cap is smaller when v < about 0.50114. For v0 = 0.508 it is smaller when v < about 0.50037. State the minimum of the two.

## Main target

**Abstract statement.** Let q be a 2x2x2x2 no-signaling box obtained by local adaptive wiring of n copies of P_v, plus shared randomness. Then the CHSH functional of q is at most that of P_v, for every n and every v in (1/2, 1/sqrt2). Method form: if S(q) > S(P_v), then the hypercontractivity ribbon of q does not contain that of P_v.

**Searched.** Isotropic boxes with wirings and hypercontractivity ribbon. Impossibility of distillation below the Tsirelson bound, 2024 to 2026. Resolution of the Beigi-Gohari conjecture. Closed sets and continuum of closed sets under wirings. Dukaric and Forster theses. OpenAlex list of works citing arXiv:1409.3665 (about 40 titles read) and OpenAlex titles with "nonlocality distillation". Public issue search for PC-8718, and the thread of #4320.

**Found.**
- arXiv:1409.3665, Theorems 9 and 10 and Section 8 (lines 1186-1276). The range [1/2, 1/sqrt2] with common randomness is left for future work. The HC ribbon, the MC ribbon and s* are named there as the routes to try. So the method is suggested in public, but not carried out.
- arXiv:1108.0537 and arXiv:1105.2513 (Dukaric) claimed the result. Both are withdrawn. The notice of the second cites an error in Lemma 2. Search engines still show the first as a proof.
- arXiv:2310.16386, Theorem 3 (lines 199-205). Some isotropic quantum boxes cannot reach the Tsirelson point, even asymptotically. Line 199 says the conjecture is proved only for 1/sqrt2 < eta1 < eta2 < 1. This is much weaker than the target.
- arXiv:2510.09457 (2025 thesis), section "Isotropic Boxes Cannot be Distilled". With shared randomness it cites only Theorem 10 of arXiv:1409.3665, for post-quantum boxes.
- arXiv:1105.1357: finite n, grids. Issue #4320: all v, n <= 11. Its thread has two automatic or closing comments and no sketch of an all-n proof.
- arXiv:1903.09289: distillation of other faces (quantum voids). No proof for the full isotropic line.
- Zenodo record 24425650 (2026): two copies and a restricted family of wirings. Only the description was read.

**Still new.** The whole statement.

## Fallback 1

**Abstract statement.** The same for all v in [v0, 1/sqrt2) with an explicit v0 near 0.51.

**Searched and found.** Same sources. No paper names a single v in (1/2, 1/sqrt2) at wh
[... 2698 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:26:37

````
command:
cd /WORK/PC-8718; cat out/log.md | tail -8; tail -5 out/sources.md; mkdir -p out/src out/runs
cat > out/src/psi_scan.cpp <<'E'
// Psi_v(m,n): least upper bound on E over the HC tests (p,s,t); then max over the 4-cycle.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
int main(int c,char**a){double v=atof(a[1]);int N=atoi(a[2]);int rev=c>3?atoi(a[3]):0;int sonly=c>4?atoi(a[4]):0;
 vector<double> S;for(double z:{.01,.03,.06,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.94,.97,.99,1.})S.push_back(z);
 int L=S.size();vector<double>T;for(int i=L-1;i>=0;i--)T.push_back(-S[i]);for(double z:S)T.push_back(z);int K=T.size();
 vector<double> P; // p-1 = v*exp(u)
 double us[]={0,.2,.4,.7,1.,1.4,1.9,2.5,3.2,4.2,5.5};
 vector<double> U;for(double u:us){U.push_back(u);if(u>0)U.push_back(-u);} if(sonly)U={5.5,-5.5};
 int M=2*N+1;vector<double> Psi(M*M,9);
 for(int i=0;i<M;i++)for(int j=0;j<M;j++){double m=(i-N)/(double)N,n=(j-N)/(double)N;Psi[i*M+j]=1-fabs(m-n);}
 auto run=[&](double p,double q,int sg){ // sg=1 forward st>0, sg=-1 reverse st<0
  vector<double>A(M*K),B(M*K);
  for(int i=0;i<M;i++)for(int k=0;k<K;k++){double m=(i-N)/(double)N,s=T[k];
   auto nm=[&](double r){double x=(1+m)/2*pow(1+s,r)+(1-m)/2*pow(1-s,r);return x>0?pow(x,1/r):0.;};
   A[i*K+k]=nm(p);B[i*K+k]=nm(q);}
  for(int i=0;i<M;i++)for(int j=0;j<M;j++){double m=(i-N)/(double)N,n=(j-N)/(double)N,b=Psi[i*M+j];
   for(int k=0;k<K;k++)for(int l=0;l<K;l++){double s=T[k],t=T[l];if(s*t*sg<=0)continue;
    double x=(A[i*K+k]*B[j*K+l]-1-m*s-n*t)/(s*t);if(x==x&&x<b)b=x;}
   Psi[i*M+j]=b;}};
 for(double u:U){double e=v*exp(u),f=v*v/e;run(1+e,1+f,1);if(rev&&e<.999&&f<.999)run(1-e,1-f,-1);}
 double best=-9;int b[4]={0};
 for(int j=0;j<M;j++)for(int k=0;k<M;k++){double x=-9,y=-9;int xi=0,yi=0;for(int i=0;i<M;i++){double w=Psi[i*M+j]+Psi[i*M+k];if(w>x)x=w,xi=i;w=Psi[i*M+j]+Psi[i*M+M-1-k];if(w>y)y=w,yi=i;}
  if(x+y>best){best=x+y;b[0]=xi;b[1]=yi;b[2]=j;b[3]=k;}}
 printf("v=%.4f rev=%d s*only=%d  maxS/4=%.6f excess=%.6f at m=(%.3f,%.3f) n=(%.3f,%.3f) Psi00=%.5f\n",v,rev,sonly,best/4,best/4-v,(b[0]-N)/(double)N,(b[1]-N)/(double)N,(b[2]-N)/(double)N,(b[3]-N)/(double)N,Psi[N*M+N]);
}
E
g++ -O3 -march=native -o out/runs/psi out/src/psi_scan.cpp
for o in "0 1" "0 0" "1 0"; do for v in .5001 .503 .506 .51 .52 .55 .6; do echo $v 40 $o; done; done | time xargs -P5 -L1 out/runs/psi | sort
````

### TOOL RESULT  2026-12-23T00:26:39

````
- Decision: attempt a proof by the hypercontractivity ribbon.

## 2026-12-23 00:23:14 UTC: prior-work search
- Searched the physics and information theory literature, the works citing arXiv:1409.3665 and the public issues. Found no proof of the full statement or of any named v below 1/sqrt2 for all n with shared randomness.
- Found an all-copies cap in arXiv:0808.3317 (Theorem 2) that must be cited. It is weaker than no gain.
- Confirmed that arXiv:1108.0537 and arXiv:1105.2513 are both withdrawn.
- Found that the s* inequality for v >= 1/sqrt2 already follows from Lemma 5 and Corollary 5 of arXiv:1409.3665.
- Found Phi-ribbon monotonicity (arXiv:2503.03754v1, Theorem 5) as a possible extra tool near v = 1/2.
- https://arxiv.org/abs/1903.09289: passages on isotropic lines. Distillation in quantum voids.
- https://arxiv.org/abs/2510.09457: passage on isotropic boxes. Cites only the post-quantum result with shared randomness.
- https://arxiv.org/abs/1108.0537 and https://arxiv.org/abs/1105.2513: abstract pages. Both withdrawn by the author.
- https://people.eecs.berkeley.edu/~ananth/2011+/Anantharam_Gohari_Kamath_Nair_HCBoolean_Allerton2013.pdf: Conjecture 4, skimmed.
- https://zenodo.org/records/24425650: description only. Two copies, restricted wirings.
5.76user 0.03system 0:01.39elapsed 414%CPU (0avgtext+0avgdata 3856maxresident)k
0inputs+0outputs (0major+4019minor)pagefaults 0swaps
v=0.5001 rev=0 s*only=0  maxS/4=0.504604 excess=0.004504 at m=(0.425,0.850) n=(0.850,-0.425) Psi00=0.50011
v=0.5001 rev=0 s*only=1  maxS/4=0.642591 excess=0.142491 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.64259
v=0.5001 rev=1 s*only=0  maxS/4=0.500119 excess=0.000019 at m=(0.000,0.075) n=(0.050,-0.050) Psi00=0.50011
v=0.5030 rev=0 s*only=0  maxS/4=0.505607 excess=0.002607 at m=(-0.825,-0.400) n=(-0.825,-0.400) Psi00=0.50301
v=0.5030 rev=0 s*only=1  maxS/4=0.645365 excess=0.142365 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.64536
v=0.5030 rev=1 s*only=0  maxS/4=0.503006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.50301
v=0.5060 rev=0 s*only=0  maxS/4=0.507440 excess=0.001440 at m=(-0.475,0.225) n=(-0.225,-0.475) Psi00=0.50601
v=0.5060 rev=0 s*only=1  maxS/4=0.648223 excess=0.142223 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.64822
v=0.5060 rev=1 s*only=0  maxS/4=0.506006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.50601
v=0.5100 rev=0 s*only=0  maxS/4=0.510718 excess=0.000718 at m=(-0.450,-0.225) n=(-0.450,-0.225) Psi00=0.51001
v=0.5100 rev=0 s*only=1  maxS/4=0.652016 excess=0.142016 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.65202
v=0.5100 rev=1 s*only=0  maxS/4=0.510006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.51001
v=0.5200 rev=0 s*only=0  maxS/4=0.520136 excess=0.000136 at m=(-0.050,-0.050) n=(-0.075,0.000) Psi00=0.52001
v=0.5200 rev=0 s*only=1  maxS/4=0.661411 excess=0.141411 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.66141
v=0.5200 rev=1 s*only=0  maxS/4=0.520006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.52001
v=0.5500 rev=0 s*only=0  maxS/4=0.550036 excess=0.000036 at m=(0.025,0.050) n=(0.050,-0.025) Psi00=0.55001
v=0.5500 rev=0 s*only=1  maxS/4=0.688852 excess=0.138852 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.68885
v=0.5500 rev=1 s*only=0  maxS/4=0.550006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.55001
v=0.6000 rev=0 s*only=0  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
v=0.6000 rev=0 s*only=1  maxS/4=0.732230 excess=0.132230 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.73223
v=0.6000 rev=1 s*only=0  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
````

### TOOL CALL Bash  2026-12-23T00:27:13

````
command:
cd /WORK/PC-8718; 
sed -i 's/int sonly=c>4?atoi(a\[4\]):0;/int sonly=0,fwd=atoi(a[4]);double um=atof(a[5]);/; s/if(sonly)U={5.5,-5.5};/{vector<double>W;for(double u:U)if(fabs(u)<=um)W.push_back(u);U=W;}/; s/;run(1+e,1+f,1);if/;if(fwd)run(1+e,1+f,1);if/' out/src/psi_scan.cpp
sed -i 's/s\*only=%d/fwd=%d/; s/,v,rev,sonly,/,v,rev,fwd,/' out/src/psi_scan.cpp
g++ -O3 -march=native -o out/runs/psi out/src/psi_scan.cpp
for o in "1 1 9" "1 0 9" "1 0 0.5" "1 0 0" "1 1 0"; do for v in .5 .5001 .51 .55 .6 .65 .7; do echo $v 80 $o; done; done | xargs -P5 -L1 sh -c 'echo "um=$4 $(out/runs/psi $0 $1 $2 $3 $4)"' | sort
````

### TOOL RESULT  2026-12-23T00:27:17

````
um=0 v=0.5000 rev=1 fwd=0  maxS/4=0.512881 excess=0.012881 at m=(0.000,0.800) n=(0.662,-0.662) Psi00=0.50001
um=0 v=0.5000 rev=1 fwd=1  maxS/4=0.503314 excess=0.003314 at m=(-0.725,0.512) n=(-0.237,-0.812) Psi00=0.50001
um=0 v=0.5001 rev=1 fwd=0  maxS/4=0.512921 excess=0.012821 at m=(-0.662,-0.662) n=(-0.800,0.000) Psi00=0.50011
um=0 v=0.5001 rev=1 fwd=1  maxS/4=0.503354 excess=0.003254 at m=(-0.725,-0.512) n=(-0.812,-0.237) Psi00=0.50011
um=0 v=0.5100 rev=1 fwd=0  maxS/4=0.517177 excess=0.007177 at m=(-0.588,-0.575) n=(-0.725,-0.013) Psi00=0.51001
um=0 v=0.5100 rev=1 fwd=1  maxS/4=0.510012 excess=0.000012 at m=(-0.125,-0.075) n=(-0.150,-0.037) Psi00=0.51001
um=0 v=0.5500 rev=1 fwd=0  maxS/4=0.550006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.55001
um=0 v=0.5500 rev=1 fwd=1  maxS/4=0.550006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.55001
um=0 v=0.6000 rev=1 fwd=0  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
um=0 v=0.6000 rev=1 fwd=1  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
um=0 v=0.6500 rev=1 fwd=0  maxS/4=0.650006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.65001
um=0 v=0.6500 rev=1 fwd=1  maxS/4=0.650006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.65001
um=0 v=0.7000 rev=1 fwd=0  maxS/4=0.700006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.70001
um=0 v=0.7000 rev=1 fwd=1  maxS/4=0.700006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.70001
um=0.5 v=0.5000 rev=1 fwd=0  maxS/4=0.508457 excess=0.008457 at m=(-0.438,0.812) n=(0.450,-0.812) Psi00=0.50001
um=0.5 v=0.5001 rev=1 fwd=0  maxS/4=0.508489 excess=0.008389 at m=(-0.450,0.812) n=(0.438,-0.812) Psi00=0.50011
um=0.5 v=0.5100 rev=1 fwd=0  maxS/4=0.513100 excess=0.003100 at m=(-0.637,-0.312) n=(-0.637,-0.312) Psi00=0.51001
um=0.5 v=0.5500 rev=1 fwd=0  maxS/4=0.550006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.55001
um=0.5 v=0.6000 rev=1 fwd=0  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
um=0.5 v=0.6500 rev=1 fwd=0  maxS/4=0.650006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.65001
um=0.5 v=0.7000 rev=1 fwd=0  maxS/4=0.700006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.70001
um=9 v=0.5000 rev=1 fwd=0  maxS/4=0.508457 excess=0.008457 at m=(-0.438,0.812) n=(0.450,-0.812) Psi00=0.50001
um=9 v=0.5000 rev=1 fwd=1  maxS/4=0.500040 excess=0.000040 at m=(0.025,0.062) n=(0.062,-0.025) Psi00=0.50001
um=9 v=0.5001 rev=1 fwd=0  maxS/4=0.508489 excess=0.008389 at m=(-0.450,0.812) n=(0.438,-0.812) Psi00=0.50011
um=9 v=0.5001 rev=1 fwd=1  maxS/4=0.500139 excess=0.000039 at m=(-0.062,-0.025) n=(-0.062,-0.025) Psi00=0.50011
um=9 v=0.5100 rev=1 fwd=0  maxS/4=0.513100 excess=0.003100 at m=(-0.637,-0.312) n=(-0.637,-0.312) Psi00=0.51001
um=9 v=0.5100 rev=1 fwd=1  maxS/4=0.510006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.51001
um=9 v=0.5500 rev=1 fwd=0  maxS/4=0.550006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.55001
um=9 v=0.5500 rev=1 fwd=1  maxS/4=0.550006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.55001
um=9 v=0.6000 rev=1 fwd=0  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
um=9 v=0.6000 rev=1 fwd=1  maxS/4=0.600006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.60001
um=9 v=0.6500 rev=1 fwd=0  maxS/4=0.650006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.65001
um=9 v=0.6500 rev=1 fwd=1  maxS/4=0.650006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.65001
um=9 v=0.7000 rev=1 fwd=0  maxS/4=0.700006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.70001
um=9 v=0.7000 rev=1 fwd=1  maxS/4=0.700006 excess=0.000006 at m=(0.000,0.000) n=(0.000,0.000) Psi00=0.70001
````

### TOOL CALL Bash  2026-12-23T00:30:33

````
command:
cd /WORK/PC-8718; cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: key idea, add reverse hypercontractivity
- Grid scan (src/psi_scan.cpp) of the largest correlation allowed per input pair. Forward tests alone fail for v below about 0.52. Reverse tests alone fail near v = 1/2.
- Forward and reverse tests together leave no gain at any scanned v from 0.5 to 0.7. This opens the full question.
E
python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
cat > out/src/edge_scan.py <<'E'
import numpy as np
for v in (.5,.505,.51,.52,.53):
    g=1/(1-v*v);L=np.sqrt(np.log(2));res=[]
    for d in (.2,.15,.1,.07,.05,.03,.01):
        u0=np.sqrt(np.log(1/d));x=np.linspace(u0,u0+8,1601);u,w=np.meshgrid(x,x)
        ok=(w<2*v*u+L)&(u<2*v*w+L)
        ea=np.exp(-g*np.maximum(w-v*u,0)**2);eb=np.exp(-g*np.maximum(u-v*w,0)**2)
        with np.errstate(all='ignore'):
            be=v*u+np.sqrt(-np.log(1-ea)/g);al=v*w+np.sqrt(-np.log(1-eb)/g)
        z=(u*u+w*w-2*v*u*w)-(al*al+be*be+2*v*al*be)
        z=np.where(ok,np.nan_to_num(z,nan=-9,neginf=-9),9);k=np.unravel_index(z.argmin(),z.shape)
        res.append("%.2f:%.3f@(%.2f,%.2f)"%(d,z.min(),u[k],w[k]))
    print(v,*res)
E
python3 -I out/src/edge_scan.py
````

### TOOL RESULT  2026-12-23T00:30:38

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
0.5 0.20:-5.683@(2.10,1.27) 0.15:-5.089@(2.21,1.38) 0.10:-4.429@(2.35,1.52) 0.07:-3.949@(2.46,1.63) 0.05:-3.551@(2.56,1.73) 0.03:-3.015@(2.70,1.87) 0.01:-2.141@(2.15,2.15)
0.505 0.20:-6.006@(2.11,1.27) 0.15:-5.388@(2.22,1.38) 0.10:-4.715@(2.36,1.52) 0.07:-4.233@(2.48,1.63) 0.05:-3.836@(2.58,1.73) 0.03:-3.316@(2.72,1.87) 0.01:-2.357@(3.00,2.15)
0.51 0.20:-6.322@(2.12,1.27) 0.15:-5.706@(2.24,1.38) 0.10:-5.016@(2.38,1.52) 0.07:-4.545@(2.50,1.63) 0.05:-4.147@(1.73,2.60) 0.03:-3.632@(2.74,1.87) 0.01:-2.698@(2.15,3.02)
0.52 0.20:-7.066@(2.15,1.27) 0.15:-6.381@(2.26,1.38) 0.10:-5.671@(2.41,1.52) 0.07:-5.187@(2.53,1.63) 0.05:-4.803@(1.73,2.63) 0.03:-4.295@(2.78,1.87) 0.01:-3.408@(3.06,2.15)
0.53 0.20:-7.963@(2.17,1.27) 0.15:-7.199@(2.29,1.38) 0.10:-6.409@(2.44,1.52) 0.07:-5.926@(2.56,1.63) 0.05:-5.531@(2.67,1.73) 0.03:-5.024@(2.82,1.88) 0.01:-4.197@(3.11,2.15)
````

### TOOL CALL Bash  2026-12-23T00:30:53

````
command:
cd /WORK/PC-8718; 
cat > out/src/edge_scan2.py <<'E'
import numpy as np
L=np.sqrt(np.log(2))
for v in (.5,.51,.52):
    g=1/(1-v*v)
    z=np.concatenate([np.linspace(L,5,130),np.linspace(5.1,12,40)])
    comp=np.sqrt(-np.log1p(-np.exp(-z*z)))
    for d in (.05,.02,.01,.003,.001,1e-4):
        u0=np.sqrt(np.log(1/d));best=9;bb=None
        for u in np.linspace(u0,u0+6,61):
            for w in np.linspace(u0,u0+6,61):
                if w<u: continue
                la=np.maximum(-g*(comp+v*u)**2,np.log(np.maximum(-np.expm1(-g*np.maximum(z-v*u,0)**2),1e-300)))-u*u
                lb=np.maximum(-g*(comp+v*w)**2,np.log(np.maximum(-np.expm1(-g*np.maximum(z-v*w,0)**2),1e-300)))-w*w
                p00=-max(u*u+g*max(w-v*u,0)**2, w*w+g*max(u-v*w,0)**2)
                A,B=z[:,None],z[None,:]
                p11=-g*(A*A+B*B+2*v*A*B)
                r=np.exp(np.minimum(la-p00,50))[None,:]+np.exp(np.minimum(lb-p00,50))[:,None]+np.exp(np.minimum(p11-p00,50))
                if r.min()<best: best=r.min();k=np.unravel_index(r.argmin(),r.shape);bb=(u,w,z[k[0]],z[k[1]])
        print(v,d,"min ratio %.4f at u,w,A1,B1="%best,np.round(bb,2),flush=True)
E
OMP_NUM_THREADS=1 timeout 600 python3 -I out/src/edge_scan2.py
````

### TOOL RESULT  2026-12-23T00:31:00

````
0.5 0.05 min ratio 0.8096 at u,w,A1,B1= [1.73 1.73 1.12 1.12]
0.5 0.02 min ratio 0.9844 at u,w,A1,B1= [1.98 1.98 1.22 1.22]
0.5 0.01 min ratio 1.1566 at u,w,A1,B1= [2.15 2.15 1.28 1.32]
0.5 0.003 min ratio 1.5559 at u,w,A1,B1= [2.41 2.41 1.41 1.45]
0.5 0.001 min ratio 2.0680 at u,w,A1,B1= [2.63 2.63 1.51 1.54]
0.5 0.0001 min ratio 3.8704 at u,w,A1,B1= [3.03 3.03 1.7  1.74]
0.51 0.05 min ratio 0.7044 at u,w,A1,B1= [1.73 1.73 1.12 1.12]
0.51 0.02 min ratio 0.8259 at u,w,A1,B1= [1.98 1.98 1.22 1.22]
0.51 0.01 min ratio 0.9472 at u,w,A1,B1= [2.15 2.15 1.28 1.32]
0.51 0.003 min ratio 1.2213 at u,w,A1,B1= [2.41 2.41 1.41 1.41]
0.51 0.001 min ratio 1.5626 at u,w,A1,B1= [2.63 2.63 1.51 1.54]
0.51 0.0001 min ratio 2.7019 at u,w,A1,B1= [3.03 3.03 1.7  1.7 ]
0.52 0.05 min ratio 0.6073 at u,w,A1,B1= [1.73 1.73 1.09 1.12]
0.52 0.02 min ratio 0.6857 at u,w,A1,B1= [1.98 1.98 1.22 1.22]
0.52 0.01 min ratio 0.7658 at u,w,A1,B1= [2.15 2.15 1.28 1.32]
0.52 0.003 min ratio 0.9384 at u,w,A1,B1= [2.41 2.41 1.41 1.41]
0.52 0.001 min ratio 1.1531 at u,w,A1,B1= [2.63 2.63 1.51 1.51]
0.52 0.0001 min ratio 1.8066 at u,w,A1,B1= [3.03 3.03 1.7  1.7 ]
````

### TOOL CALL Bash  2026-12-23T00:31:10

````
command:
cd /WORK/PC-8718; 
cat > out/src/edge_scan.py <<'E'
import numpy as np
# crude two-variable reduction: if L01<P00 and L10<P00 then B1<be, A1<al, and we want P11(al,be)>=P00
for v in (.5,.505,.51):
    g=1/(1-v*v);res=[]
    for d in (1e-3,3e-4,1e-4,1e-5,1e-6,1e-8):
        u0=np.sqrt(np.log(1/d));x=np.linspace(u0,u0+10,2001);u,w=np.meshgrid(x,x)
        ea=np.exp(-g*np.maximum(w-v*u,0)**2);eb=np.exp(-g*np.maximum(u-v*w,0)**2)
        with np.errstate(all='ignore'):
            be=v*u+np.sqrt(-np.log(1-ea)/g);al=v*w+np.sqrt(-np.log(1-eb)/g)
        # complement: C(be) upper bound of C given B1<be is sqrt(ln2) ; keep
        L=np.sqrt(np.log(2));ok=(w<2*v*u+L)&(u<2*v*w+L)
        z=(u*u+w*w-2*v*u*w)-(al*al+be*be+2*v*al*be)
        z=np.where(ok,np.nan_to_num(z,nan=-9,neginf=-9),9);k=np.unravel_index(z.argmin(),z.shape)
        res.append("%.0e:%.3f@(%.2f,%.2f)"%(d,z.min(),u[k],w[k]))
    print(v,*res)
E
python3 -I out/src/edge_scan.py
````

### TOOL RESULT  2026-12-23T00:31:13

````
0.5 1e-03:-0.727@(2.63,2.63) 3e-04:-0.076@(2.85,2.85) 1e-04:0.477@(3.03,3.03) 1e-05:1.528@(3.39,3.39) 1e-06:2.463@(3.72,3.72) 1e-08:4.082@(4.29,4.29)
0.505 1e-03:-0.983@(2.63,2.63) 3e-04:-0.362@(2.85,2.85) 1e-04:0.164@(3.03,3.03) 1e-05:1.160@(3.39,3.39) 1e-06:2.040@(3.72,3.72) 1e-08:3.546@(4.29,4.29)
0.51 1e-03:-1.242@(2.63,2.63) 3e-04:-0.651@(2.85,2.85) 1e-04:-0.152@(3.03,3.03) 1e-05:0.788@(3.39,3.39) 1e-06:1.612@(3.72,3.72) 1e-08:3.004@(4.29,4.29)
````

### TOOL CALL Bash  2026-12-23T00:31:55

````
command:
cd /WORK/PC-8718; 
cat >> out/src/edge_scan.py <<'E'
print("region max(u,w)>=W")
for v in (.5,.505,.51):
    g=1/(1-v*v);res=[];L=np.sqrt(np.log(2))
    x=np.linspace(L,14,3001);u,w=np.meshgrid(x,x)
    ea=np.exp(-g*np.maximum(w-v*u,0)**2);eb=np.exp(-g*np.maximum(u-v*w,0)**2)
    with np.errstate(all='ignore'):
        be=v*u+np.sqrt(-np.log(1-ea)/g);al=v*w+np.sqrt(-np.log(1-eb)/g)
    ok=(w<2*v*u+L)&(u<2*v*w+L)
    z0=(u*u+w*w-2*v*u*w)-(al*al+be*be+2*v*al*be)
    z0=np.where(ok,np.nan_to_num(z0,nan=-9,neginf=-9),9)
    for W in (3,3.2,3.4,3.7,4,4.3,4.6,5):
        z=np.where(np.maximum(u,w)>=W,z0,9);k=np.unravel_index(z.argmin(),z.shape)
        res.append("%.1f(%.0e):%.3f@(%.2f,%.2f)"%(W,np.exp(-W*W),z.min(),u[k],w[k]))
    print(v,*res)
E
python3 -I out/src/edge_scan.py | tail -3
````

### TOOL RESULT  2026-12-23T00:32:01

````
0.5 3.0(1e-04):-1.949@(3.00,2.17) 3.2(4e-05):-1.254@(3.20,2.37) 3.4(1e-05):-0.583@(3.40,2.57) 3.7(1e-06):0.436@(3.70,2.87) 4.0(1e-07):1.435@(4.00,3.17) 4.3(9e-09):2.444@(4.30,3.47) 4.6(6e-10):3.430@(4.60,3.77) 5.0(1e-11):4.737@(5.00,4.17)
0.505 3.0(1e-04):-2.348@(3.00,2.15) 3.2(4e-05):-1.689@(2.35,3.20) 3.4(1e-05):-1.038@(2.54,3.40) 3.7(1e-06):-0.070@(3.70,2.84) 4.0(1e-07):0.891@(3.14,4.00) 4.3(9e-09):1.843@(4.30,3.44) 4.6(6e-10):2.774@(3.73,4.60) 5.0(1e-11):4.006@(5.00,4.13)
0.51 3.0(1e-04):-2.757@(3.00,2.13) 3.2(4e-05):-2.115@(3.20,2.32) 3.4(1e-05):-1.503@(3.40,2.52) 3.7(1e-06):-0.570@(3.70,2.82) 4.0(1e-07):0.337@(4.00,3.11) 4.3(9e-09):1.232@(3.40,4.30) 4.6(6e-10):2.118@(4.60,3.70) 5.0(1e-11):3.275@(5.00,4.09)
````

## ASSISTANT  2026-12-23T00:33:06

The edge lemma holds with explicit constants. Before building the certificate I'm checking the published forward monotonicity theorem and searching for prior use of the reverse version.

### TOOL CALL Bash  2026-12-23T00:33:07

````
command:
cd /WORK/; F=/PAPERS/1409.3665.txt; sed -n '284,300p;600,800p' $F | cut -c1-900
````

### TOOL RESULT  2026-12-23T00:33:07

````
We gave a different definition for the hypercontractivity ribbon in the introduction. Later we will comment on the equivalence of these two definitions. the hypercontractivity ribbon (hereafter, HC ribbon) associated to $p_{AB}$.

###### Definition 1 .

The hypercontractivity ribbon of $p_{AB}$ denoted by
$\mathfrak{R}(A,B)$
is the set of pairs of non-negative numbers $(\lambda_{1},\lambda_{2})$ such that for every conditional distribution $p_{U|AB}$
we have

$\displaystyle\lambda_{1}I(U;A)+\lambda_{2}I(U;B)\leq I(U;AB).$

(12)

Letting $U=A$ we observe that if $(\lambda_{1},\lambda_{2})\in\mathfrak{R}(A,B)$ then $\lambda_{1}\leq 1$. We similarly have $\lambda_{2}\leq 1$.
Therefore

$\mathfrak{R}(A,B)\subseteq[0,1]^{2}.$

$A_{i}$
Alice’s output of the $i$-th box
$B_{i}$

Alice’s input in her $i$-th action:

$\widetilde{X}_{i}$
$~\widetilde{X}_{i}=X_{\widetilde{\Pi}_{i}}$
$\widetilde{Y}_{i}$

Alice’s output in her $i$-th action:

$\widetilde{A}_{i}$
$~\widetilde{A}_{i}=A_{\widetilde{\Pi}_{i}}$
$\widetilde{B}_{i}$

$T_{i}$
Alice’s transcript before using the $i$-th box
$S_{i}$

Alice’s transcript before her $i$-th action:

$\widetilde{T}_{i}$
$~\widetilde{T}_{i}=T_{\widetilde{\Pi}_{i}}$
$\widetilde{S}_{i}$

$T_{i}^{e}$
$T_{i}X_{i}\Pi_{i}$
$S_{i}^{e}$

Table 1: Alice and Bob use the $n$ no-signaling boxes in different (probably random) orders. This table is a summary of notations used to describe the random variables associated with these orders as well as the inputs and the outputs of the boxes. Here by Alice’s transcript we mean whatever Alice has observed up to a certain point.

###### Lemma 2 .

For any given $x^{\prime},y^{\prime}$ the followings hold.

(i)

$I\big(A_{i}B_{i};T_{i}S_{i}\Pi_{i}\Omega_{i}\big|X_{i}Y_{i},x^{\prime}y^{\prime}\big)=0$ .

(ii)

$I\big(A_{i};S_{i}Y_{i}\Omega_{i}\big|\,T_{i}X_{i}\Pi_{i},x^{\prime}y^{\prime}\big)=0$ and $I\big(B_{i};T_{i}X_{i}\Pi_{i}\big|\,S_{i}Y_{i}\Omega_{i},x^{\prime}y^{\prime}\big)=0$ .

(iii)

$I\big(A_{i};B_{[n]}Y_{[n]}\Omega_{[n]}\big|\,T_{i}X_{i}\Pi_{i}B_{i}Y_{i}\Omega_{i},x^{\prime}y^{\prime}\big)=0$ and $I\big(B_{i};A_{[n]}X_{[n]}\Pi_{[n]}\big|\,T_{i}A_{i}X_{i}\Pi_{i}S_{i}Y_{i}\Omega_{i},x^{\prime}y^{\prime}\big)=0.$

(iv)

$I\big(\widetilde{X}_{i}\widetilde{\Pi}_{i};B_{[n]}Y_{[n]}\Omega_{[n]}\big|\,\widetilde{T}_{i},x^{\prime}y^{\prime}\big)=0$ and $I\big(\widetilde{Y}_{i}\widetilde{\Omega}_{i};A_{[n]}X_{[n]}\Pi_{[n]}\big|\,\widetilde{S}_{i},x^{\prime}y^{\prime}\big)=0$ .

Here we give an informal intuitive proof of this lemma. For a full detailed proof see Appendix C .

###### Informal proof.

(i) holds simply because given the inputs of the $i$-th box, its outputs are independent of the transcripts of Alice and Bob when they reach this box.
(ii) is a consequence of (i) and the no-signaling condition.
(iii) holds because when (say) Alice uses the $i$-th box, her output, if not conditioned on her future observations, depends only on the inputs of the $i$-th box and Bob’s output of this box.
(iv) is a simple consequence of the fact that $\widetilde{X}_{i}\widetilde{\Pi}_{i}$ and $\widetilde{Y}_{i}\widetilde{\Omega}_{i}$ are generated locally without using the boxes.

∎

We will frequently use the following lemma.

###### Lemma 3 .

For auxiliary random variables $U$ and $V$ we have

$\displaystyle I\big(U;A_{[n]}X_{[n]}\Pi_{[n]}|V,x^{\prime}y^{\prime}\big)=\sum_{i=1}^{n}\bigg[I\big(U;\widetilde{X}_{i}\widetilde{\Pi}_{i}|\widetilde{T}_{i}V,x^{\prime}y^{\prime}\big)+I\big(U;A_{i}|T^{e}_{i}V,x^{\prime}y^{\prime}\big)\bigg],$

(25)

$\displaystyle H\big(A_{[n]}X_{[n]}\Pi_{[n]}|V,x^{\prime}y^{\prime}\big)=\sum_{i=1}^{n}\bigg[H\big(\widetilde{X}_{i}\widetilde{\Pi}_{i}|\widetilde{T}_{i}V,x^{\prime}y^{\prime}\big)+H\big(A_{i}|T^{e}_{i}V,x^{\prime}y^{\prime}\big)\bigg],$

(26)

where $T_{i}^{e}:=T_{i}X_{i}\Pi_{i}.$ Similar equations hold for Bob’s random variables too.

This lemma follows from repeated use of the chain rule for conditional mutual information and its proof is given i
[... 7067 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-23T00:33:07

````
query:
reverse hypercontractivity region no-signaling boxes wirings nonlocality distillation isotropic boxes monotone

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T00:33:07

````
query:
Kamath "reverse hypercontractivity using information measures" Allerton 2015 relative entropy characterization coupling

mode:
standard
````

### TOOL RESULT  2026-12-23T00:33:12

````
Web search results for query: "reverse hypercontractivity region no-signaling boxes wirings nonlocality distillation isotropic boxes monotone"

Links: [{"title":"ITW2015 Brassard Salwey Wolf","url":"https://cqi.inf.usi.ch/publications/ITW2015-Brassard-Salwey-Wolf.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/0908.1496"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/0901.4070v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/0901.4070"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1801.04413v1"},{"title":"Isotropic non-locality cannot be distilled","url":"https://arxiv.org/pdf/1108.0537"},{"title":"Bound non-locality and activation","url":"https://arxiv.org/pdf/1009.4207"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1301.5875"},{"title":"An entropic approach to local realism and noncontextuality","url":"https://arxiv.org/pdf/1201.3340"},{"title":"A Limit on Non-Locality Distillation","url":"https://arxiv.org/pdf/0808.3317"}]

The search didn't turn up any source that connects reverse hypercontractivity to no-signaling boxes, wirings, or distillation. The results cover the distillation literature, so I can only report on that part.

- **Wirings as the operations:** A wiring is a classical circuit that locally connects several no-signaling boxes to produce a new box. A set of boxes is closed under wirings if every box obtainable from it stays in the set. (The natural set of operations we consider correspond to wirings, which can be thought of as classical circuitry used to locally connect several non-signaling boxes in order to obtain a new box.)
- **Isotropic boxes:** Brassard, Broadbent and Tapp's result on isotropic boxes was later extended, but a gap subsisted, in the sense that their proof applied only to isotropic boxes violating locality. A separate paper (arXiv:0808.3317) shows that there are infinitely many q in [3/4, (2+√2)/4] where non-locality distillation is impossible at all.
- **Full impossibility:** One later result (ITW 2015, Brassard, Salwey and Wolf) reports that these authors prove the complete impossibility of non-locality distillation by general protocols when the resources PRε are applied to any non-locality distillation protocol.
- **Correlated boxes:** Brunner and Skrzypczyk (arXiv:0901.4070) give a protocol for which in the asymptotic limit, all correlated non-local boxes are distilled to the PR box, the maximally non-local box.

Given the search results, I couldn't confirm whether reverse hypercontractivity has been applied to these questions. A more targeted search, such as "reverse hypercontractivity non-local boxes" or "hypercontractivity nonlocality," would be the next step.


````

### TOOL RESULT  2026-12-23T00:33:13

````
Web search results for query: "Kamath "reverse hypercontractivity using information measures" Allerton 2015 relative entropy characterization coupling"

Links: [{"title":"researchr.org","url":"https://researchr.org/publication/Kamath15-0/bibtex"},{"title":"Published October 2015 | Version Published + Submitted","url":"https://authors.library.caltech.edu/62489"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1505.00769v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1505.00769"},{"title":"Published October 2015 | Version Published + Submitted","url":"https://authors.library.caltech.edu/records/1pncc-zhm42"},{"title":"Published October 2015","url":"https://resolver.caltech.edu/CaltechAUTHORS:20151201-094310055"},{"title":"A weak Hellinger inequality for noisy Boolean channels","url":"https://arxiv.org/pdf/2609.28534"},{"title":"On reverse hypercontractivity","url":"https://arxiv.org/pdf/1108.1210"},{"title":"Second-Order Converses via Reverse Hypercontractivity","url":"https://arxiv.org/pdf/1812.10129"},{"title":"R\\'enyi Resolvability, Noise Stability, and Anti-contractivity","url":"https://arxiv.org/pdf/2402.07660"}]

The search confirmed the bibliographic details of the paper but did not return its abstract, so I could not verify the relative entropy or coupling characterization.

- **Citation details:** Sudeep Kamath's "Reverse hypercontractivity using information measures" appeared at the 53rd Allerton Conference, held September 29 to October 2, 2015, with pages 627–633 in the IEEE proceedings. Sudeep Kamath. Reverse hypercontractivity using information measures. In 53rd Annual Allerton Conference on Communication, Control, and Computing, Allerton 2015 is the source. The DOI is 10.1109/ALLERTON.2015.7447063.
- **Later citations:** Other papers cite it as a reference for information-measure formulations of reverse hypercontractivity, for example in a 2024 Rényi resolvability paper's bibliography (index 10-6 to 10-8) and a 2026 Boolean-channel paper's bibliography (index 7-28 to 7-33).
- **Possible confusion:** The Caltech and Quantum reverse hypercontractivity results (index 2-3, 5-1) concern quantum channels and a different paper. Don't conflate them with Kamath's 2015 work.
- **Coupling link:** Kamath's other work with Anantharam on non-interactive simulation of joint distributions (index 3-1 to 3-4) uses hypercontractivity for coupling-type problems. It is a separate paper, so it doesn't confirm the coupling characterization in the 2015 Allerton paper.

To check the relative entropy characterization and coupling content, the next step would be to fetch the IEEE DOI page or an author-hosted copy of the Allerton paper.


````

### TOOL CALL Bash  2026-12-23T00:33:18

````
command:
cd /WORK/PC-8718; mkdir -p dl/itw; cd dl/itw; curl -sL -m 60 -A "Mozilla/5.0 (compatible; generic-research-client)" -o a.pdf https://cqi.inf.usi.ch/publications/ITW2015-Brassard-Salwey-Wolf.pdf; file a.pdf; pdftotext -layout a.pdf a.txt && wc a.txt; pdftotext a.pdf b.txt; grep -v '^$' b.txt | head -60; grep -n -i "theorem\|imposs\|isotropic\|conjectur\|open\|gap" b.txt | head -50
````

### TOOL RESULT  2026-12-23T00:33:20

````
a.pdf: PDF document, version 1.5
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdftotext: command not found
grep: b.txt: No such file or directory
grep: b.txt: No such file or directory
````

### TOOL CALL Bash  2026-12-23T00:33:23

````
command:
cd /WORK/PC-8718; ls -la dl/itw; (which mutool qpdf gs pdf2txt.py; /TOOLS/python3 -I -c "import fitz" ; python3 -I -c "import pypdf"; python3 -I -c "import fitz"; python3 -I -c "import PyPDF2"; python3 -I -c "import pdfminer") 2>&1 | grep -v Trace
````

### TOOL RESULT  2026-12-23T00:33:23

````
total 448
drwxrwxr-x 2 user user   4096 Dec 23 00:33 .
drwxrwxr-x 6 user user   4096 Dec 23 00:33 ..
-rw-rw-r-- 1 user user 445095 Dec 23 00:33 a.pdf
/usr/bin/gs
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'fitz'
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'pypdf'
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'fitz'
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'PyPDF2'
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'pdfminer'
````

### TOOL CALL WebSearch  2026-12-23T00:33:24

````
query:
Brassard Salwey Wolf "Non-locality distillation as cryptographic game" ITW 2015 abstract isotropic impossibility PR epsilon

mode:
standard
````

### TOOL RESULT  2026-12-23T00:33:30

````
Web search results for query: "Brassard Salwey Wolf "Non-locality distillation as cryptographic game" ITW 2015 abstract isotropic impossibility PR epsilon"

Links: [{"title":"ITW2015 Brassard Salwey Wolf","url":"https://cqi.inf.usi.ch/publications/ITW2015-Brassard-Salwey-Wolf.pdf"},{"title":"salwey thesis","url":"https://cqi.inf.usi.ch/publications/salwey_thesis.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1301.5875"},{"title":"A Limit on Non-Locality Distillation","url":"https://arxiv.org/pdf/0808.3317"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0808.3317"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1009.1668"},{"title":"Optimal Protocols for Nonlocality Distillation","url":"https://ar5iv.labs.arxiv.org/html/1009.1668"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1307.7927"},{"title":"Optimal Protocols for Nonlocality Distillation","url":"https://ar5iv.arxiv.org/html/1009.1668"},{"title":"A Limit on Non-Locality Distillation","url":"https://ar5iv.labs.arxiv.org/html/0808.3317"}]

The search turned up the ITW 2015 paper itself, plus related work by the same group.

- **The ITW 2015 paper** ("Non-Locality Distillation as Cryptographic Game," Brassard, Salwey, Wolf) studies distillation of non-locality and constructs an eavesdropping third party who gains knowledge about the outputs of distillation protocols.
- **The PR_ε bounds:** The paper builds on a result from other authors, described as the complete impossibility of non-locality distillation by general protocols when the resources PRε are applied. From this it derives a CHSH upper bound of 1 − ε/(3n) for protocols using n PR_ε resources (Theorem I.1), and 1 − ε/4 for non-adaptive protocols (Theorem I.2).
- **Isotropic background:** Dukaric and Wolf (2008) showed that there exists no non-locality distillation protocol which uses isotropic q-approximations of PR-boxes that reaches a p-approximation with p > q + g(q), for 3/4 ≤ q ≤ (2+√2)/4, where g(q) is the distillability gap.
- **Thesis:** Salwey's May 2015 PhD dissertation, supervised by Wolf and Brassard, has a chapter titled "Distillation as a cryptographic game," so it is a useful companion source for the full treatment.

I did not get the full text of the ITW abstract or the exact definitions of the isotropic and PR_ε notation from these results, so check the PDF at cqi.inf.usi.ch for those details.


````

### TOOL CALL Bash  2026-12-23T00:33:34

````
command:
cd /WORK/PC-8718; gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/itw/a.txt dl/itw/a.pdf; wc dl/itw/a.txt; grep -n -i "impossib\|isotropic\|\[1[0-9]\]\|Beigi\|Gohari" dl/itw/a.txt | cut -c1-260 | head -30; sed -n '1,75p' dl/itw/a.txt | cut -c1-200
````

### TOOL RESULT  2026-12-23T00:33:35

````
429  5120 60389 dl/itw/a.txt
21:             and address the very foundations of information theory: the         ε . 0.09. In [15], it was shown that non-locality can be
25:             with no need for a long secret shared key [9], [10], [23]. The      without communicating. Then, in [7], a protocol was presented
40:             Distributions violating (1) have consequently been coined to        shown that distillation is impossible by protocols using only
43:             secrecy of the outputs a and b, which is at least proportional      extended to protocols using up to nine PRε as resource [14].
44:             to the violation of (1).                                            Using an unbounded number of resources, the impossibility
46:             non-locality also plays a role in better understanding the          distillation protocols [17], where the inputs to the resources are
49:             is so special concerning the distributions P(ab|xy) entailed by     quantum, i.e., ε ≥ εq, distillation is strongly limited [11]. For
54:             Popescu and Rohrlich [19]. They introduced distributions, now       can be derived by considering the so-called Elitzur-Popescu-
55:             called non-local boxes and denoted PR in their honour, where        Rohrlich decomposition [12] of the resource. The idea is
64:                  the order of θ(ε−n/2) [13]. Only recently, a breakthrough                                                          2       2        past            2       2
66:                  these authors prove the complete impossibility of non-locality                                                     3       3                        3       3
69:                  super-quantum, i.e., ε < ε . A complementary impossibility                                                                         events
109:                  decomposition [12]. Furthermore, we show that the less                                                    X                      X
110:                  restricted no-signalling adversary considered in [16] can be                                                                                     ′                  ′
120:                  virtually impossible for inﬁnitely many values of ε: for any                                                                            ≤n ≤n ≤n ≤n
199:               to generate a single box P(ab|xy) such that CHSH(P) >                       example being the ﬁrst distillation protocol presented in [15].
259:               Lemma IV.2. [16] For any no-signalling attack P(abe|xy)                         a (m). The code C and the bits a (1),...,a (k) are chosen
365:              Theorem V.3. [16] Let R = PRε. For any 0 ≤ ε ≤ 1/4 and                     [1] Jonathan Allcock, Nicolas Brunner, Noah Linden, Sandu Popescu, Paul
373:                                                                                         [3] Salman Beigi and Amin Gohari. A monotone measure for non-local
387:              Note that the proof of impossibility of distillation for non-                  postquantum theories with trivial communication complexity. Phys. Rev.
388:              adaptive protocols in [17] is restricted to protocols with                     Lett., 102:160403, Apr 2009.
394:              For a given ε, deﬁne 1 − ε ≤ 1 − ε/4 as the supremum                      [10] Roger Colbeck and Renato Renner. Free randomness can be ampliﬁed.
397:                                     ′                                                  [11] Dejan Dukaric and Stefan Wolf. A limit on non-locality distillation.
399:              protocol [18], and potentially some noise, it is possible to              [12] Avshalom C. Elitzur, Sandu Popescu, and Daniel Rohrlich. Quantum
403:                               ′                                      ˆ                 [13] Matthias Fitzi, Esther Hanggi, Valerio Scarani, and Stefan Wolf.
406:                   
[... 10911 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:34:58

````
command:
cd /WORK/PC-8718; cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: route for the full statement
- Read G. Brassard, B. Salwey, S. Wolf (ITW 2015). It states that an impossibility theorem for the quantum region "is still due".
- Monotonicity of reverse hypercontractivity under wirings follows from a coupling argument, also when the two parties use the boxes in different orders.
- Plan: per input pair, HC tests bound the correlation by a function of the two biases. Then a maximum over a 4-cycle. Three regions: near isotropic (series), near the local edges (lemma), and the middle (grid with witnesses).
E
cat > out/src/core.py <<'E'
import numpy as np
ZL=6.0
def nodes(kind):
    if kind=='edge':
        d=1e-8; k=46; a=list(d*(0.25/d)**(np.arange(k+1)/k))
    else:
        d=2e-3; k=16; a=list(d*(0.25/d)**(np.arange(k+1)/k))
    mid=[0.48,0.46,0.44,0.42,0.40,0.38,0.36,0.34,0.32,0.30,0.28,0.26,0.24,0.22,0.20,0.18,0.16,0.14,0.12,0.10,0.08,0.06,0.04,0.02,0.0]
    aa=[0.0]+a+[(1-x)/2 for x in mid]          # P(-1) on the positive side, m from 1 down to 0
    aa=np.array(aa); return aa
def grid(kind):
    a=nodes(kind); n=len(a)-1                   # index n is m=0
    lo=np.concatenate([a,1-a[:-1][::-1]])       # P(-1), m decreasing from 1 to -1
    hi=np.concatenate([1-a,a[:-1][::-1]])       # P(+1)
    return lo,hi,n
def decode(v,ty,kz,ks,kt):
    """ty 0 forward, 1 reverse. returns p,q,s,t"""
    lz=np.where(ty==0,ZL*(kz-127.5)/127.5,-np.log(v)*(kz-127.5)/128.0)
    z=np.exp(lz); sg=np.where(ty==0,1.0,-1.0)
    p=1+sg*v*z; q=1+sg*v/z
    s=np.where(ks%128==127,1.0,np.exp(-4.5*(127-ks%128)/127.0))*np.where(ks>=128,-1.0,1.0)
    t=np.exp(-4.5*(127-kt)/127.0)*np.sign(s)*sg
    return p,q,s,t
def tang(r,s,pm,pp,h):
    """tangent line at the cell centre of ||1+s a||_r, at the ends m_c+h and m_c-h"""
    u=(1+s)**r; w=(1-s)**r
    X=pp*u+pm*w; A=X**(1/r); sl=A/(r*X)*(u-w)/2*h
    return A+sl,A-sl
class Cells:
    def __init__(self,kind):
        lo,hi,n=grid(kind); self.lo,self.hi,self.n=lo,hi,n; N=len(lo); self.N=N; M=N-1
        self.m=hi-lo
        pos=np.arange(M)<n
        d=np.where(pos,lo[1:]-lo[:-1],hi[:-1]-hi[1:])   # half width in m of cell i = [node i+1, node i]
        self.h=d; self.cm=(lo[1:]+lo[:-1])/2; self.cp=(hi[1:]+hi[:-1])/2
        I,J=np.meshgrid(np.arange(M),np.arange(M),indexing='ij')
        k=(I<=J)&(I+J<=M-1); self.I,self.J=I[k],J[k]
    def corners(self,v,ty,kz,ks,kt,idx=None):
        I,J=(self.I,self.J) if idx is None else (self.I[idx],self.J[idx])
        m,lo,hi=self.m,self.lo,self.hi
        m0,m1,n0,n1=m[I],m[I+1],m[J],m[J+1]
        p,q,s,t=decode(v,np.minimum(ty,1),kz,ks,kt)
        with np.errstate(all='ignore'):
            A0,A1=tang(p,s,self.cm[I],self.cp[I],self.h[I]); B0,B1=tang(q,t,self.cm[J],self.cp[J],self.h[J])
            st=s*t; err=2e-15*(1+A0+A1)*(1+B0+B1)/abs(st)
            c=np.stack([(A*B-1-mm*s-nn*t)/st+err for A,mm in((A0,m0),(A1,m1)) for B,nn in((B0,n0),(B1,n1))])
            bad=(ty==1)&((A0<0)|(A1<0)|(B0<0)|(B1<0)|(p<=0)|(q<=0))
        c=np.where(bad|~np.isfinite(c),9.0,c)
        # positivity: E<=1-m+n (ty 2) and E<=1+m-n (ty 3), written through the P(-1) or P(+1) differences
        def dif(i,j): return np.where(hi[i]>=lo[i],2*(lo[j]-lo[i]),2*(hi[i]-hi[j]))  # m_i-m_j
        D=np.stack([dif(a,b) for a in(I,I+1) for b in(J,J+1)])
        c=np.where(ty==2,1-D,c); c=np.where(ty==3,1+D,c)
        return np.minimum(c,1.0) if False else c
    def assemble(self,c):
        N=self.N; U=np.full((N,N),-9.0); I,J=self.I,self.J
        for k,(a,b) in enumerate(((0,0),(0,1),(1,0),(1,1))): np.maximum.at(U,(I+a,J+b),c[k])
        U=np.maximum(U,U.T); U=np.maximum(U,U[::-1,::-1]); return U
def classes(N,n,mode,m,r0=0.1):
    """cell classes 0 end+,1 outer+,2 inner+,3 inner-,4 outer-,5 end-; node class = set of adjacent cell classes"""
    cc=[]
    for i in range(N-1):
        mid=(m[i]+m[i+1])/2
        if i==0: c=0
        elif i==N-2: c=5
        elif abs(mid)<r0: c=2 if mid>0 else 3
        else: c=1 if mid>0 else 4
        cc.append(c)
    nc=[]
    for i in range(N): nc.append(tuple(sorted({cc[k] for k in(i-1,i) if 0<=k<N-1})))
    return nc
def excluded_box(c,mode):
    """c=(m0,m1,n0,n1) cell classes. inner box, or a box covered by the edge lemma"""
    if all(x in(2,3) for x in c): return True
    if mode!='edge': return False
    sg=[1 if x<3 else -1 for x in c]
    for xs in(0,1):
        for ys in(0,1):
            H=lambda x,y:-1 if x&y else 1
            sm,sn=sg[xs],sg[2+ys]
            if H(xs,ys)*sm*sn==1 and H(xs,1-ys)*sm*sg[2+1-ys]==1 and H(1-xs,ys)*sg[1-xs]*sn==1 and (c[xs] in(0,5) or c[2+ys] in(0,5)): return True
    return False
import itertools
def allowed_table(ncl,mode):
    """for node classes A,B,C,D: is some adjacent box not excluded"""
    L=sorted(set(ncl)); tab={}
    ex={c:excluded_box(c,mode) for c in itertools.product(range(6),repeat=4)}
    for q in itertools.product(range(len(L)),repeat=4):
        tab[q]=any(not ex[c] for c in itertools.product(*[L[i] for i in q]))
    return L,tab
class Cycle:
    def __init__(self,cells,mode):
        ncl=classes(cells.N,cells.n,mode,cells.m); self.L,self.tab=allowed_table(ncl,mode)
        self.idx=[np.array([i for i in range(cells.N) if ncl[i]==l]) for l in self.L]
    def run(self,U,where=False):
        R=U[:,::-1]                       # U(m1,-n1)
        K=len(self.L); best=-9; bw=None
        M0=[(U[ix][:,:,None]+U[ix][:,None,:]).max(0) for ix in self.idx]
        M1=[(U[ix][:,:,None]+R[ix][:,None,:]).max(0) for ix in self.idx]
        for c in range(K):
            for d in range(K):
                s=np.ix_(self.idx[c],self.idx[d])
                a0=[M[s] for M in M0]; a1=[M[s] for M in M1]
                for a in range(K):
                    bs=[b for b in range(K) if self.tab[(a,b,c,d)]]
                    if not bs: continue
                    for b in bs:
                        x=(a0[a]+a1[b]).max()
                        if x>best: best=x; bw=(a,b,c,d)
        if not where: return best
        a,b,c,d=bw; s=np.ix_(self.idx[c],self.idx[d]); W=M0[a][s]+M1[b][s]; k=np.unravel_index(W.argmax(),W.shape)
        j,l=self.idx[c][k[0]],self.idx[d][k[1]]
        i=self.idx[a][(U[self.idx[a],j]+U[self.idx[a],l]).argmax()]; i2=self.idx[b][(U[self.idx[b],j]+R[self.idx[b],l]).argmax()]
        return best,(i,i2,j,l)
E
cat > out/src/search.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from core import *
def search(C,v,init=None,iters=60,seed=0):
    n=len(C.I); rng=np.random.default_rng(seed); best=np.full(n,1e9); W=np.zeros((4,n),dtype=np.int64)
    def tryit(w):
        nonlocal best
        c=C.corners(v,*w); o=c.sum(0); k=o<best; best=np.where(k,o,best); W[:,k]=w[:,k]
    full=lambda a:np.repeat(np.array(a)[:,None],n,1)
    tryit(full([2,0,0,0])); tryit(full([3,0,0,0]))
    pos=W.copy(); pb=best.copy(); best=np.full(n,1e9)
    if init is not None: tryit(init)
    else:
        for ty in(0,1):
            for kz in range(8,256,20):
                for ks in(20,60,90,110,127,148,188,218,238,255):
                    for kt in(20,60,90,110,127): tryit(full([ty,kz,ks,kt]))
    step=24
    for it in range(iters):
        sc=max(1,int(step*0.92**it))
        for r in range(4):
            w=W.copy()
            for q in range(1,4):
                if r<3 and q-1!=r: continue
                w[q]+=rng.integers(-sc,sc+1,n)
            w[1]=np.clip(w[1],0,255); w[3]=np.clip(w[3],0,127); side=W[2]>=128; w[2]=np.where(side,np.clip(w[2],128,255),np.clip(w[2],0,127)); tryit(w)
    k=pb<best; out=np.where(k,pos,W); return out,W
if __name__=='__main__':
    kind,v2,v1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
    C=Cells(kind); cy=Cycle(C,kind); t=time.time(); W,_=search(C,v2); t1=time.time()
    c=C.corners(v2,*W); U=C.assemble(c); b,w=cy.run(U,True)
    a=np.minimum(C.lo,C.hi)[list(w)]; print(kind,v2,'cells',len(C.I),'N',C.N,'S-4v2 %.3e  S-2 %.3e'%(b-4*v2,b-2),'m',np.round(C.m[list(w)],4),'a',a,'t',round(t1-t,1),round(time.time()-t1,2))
E
for x in "edge .5" "edge .502" "edge .51" "bulk .51" "bulk .6"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1'
````

### TOOL RESULT  2026-12-23T00:35:01

````
bulk 0.51 cells 1806 N 85 S-4v2 1.233e-02  S-2 5.233e-02 m [0.6302 0.     0.5    0.5   ] a [0.18487711 0.5        0.25       0.25      ] t 0.7 0.04
bulk 0.6 cells 1806 N 85 S-4v2 -1.397e-03  S-2 3.986e-01 m [0.08 0.04 0.1  0.04] a [0.46 0.48 0.45 0.48] t 0.7 0.04
edge 0.5 cells 5256 N 145 S-4v2 3.234e-02  S-2 3.234e-02 m [0.6547 0.     0.5    0.5   ] a [0.17262958 0.5        0.25       0.25      ] t 2.3 0.04
edge 0.502 cells 5256 N 145 S-4v2 3.082e-02  S-2 3.882e-02 m [0.6547 0.     0.5    0.5   ] a [0.17262958 0.5        0.25       0.25      ] t 2.4 0.04
edge 0.51 cells 5256 N 145 S-4v2 2.037e-02  S-2 6.037e-02 m [0.6547 0.     0.5    0.5   ] a [0.17262958 0.5        0.25       0.25      ] t 2.6 0.05
````

### TOOL CALL Bash  2026-12-23T00:35:08

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/core.py';s=open(p).read()
i=s.index("def nodes(kind):");j=s.index("def grid(kind):")
s=s[:i]+'''H0=0.01; RATIO=1.35
def nodes(kind):
    """P(-1) on the positive side: 0, a geometric part, then steps of H0 up to 1/2"""
    d=1e-8 if kind=='edge' else 2e-3
    k=int(np.ceil(np.log(0.03/d)/np.log(RATIO)))
    a=[0.0]+list(d*(0.03/d)**(np.arange(k+1)/k))
    m=int(round(0.47/H0)); a+=[0.5-H0*i for i in range(m-1,-1,-1)]
    return np.array(a)
'''+s[j:]
open(p,'w').write(s)
E
for x in "edge .5" "edge .502" "edge .51" "bulk .51" "bulk .6" "bulk .7072"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1'
````

### TOOL RESULT  2026-12-23T00:35:13

````
bulk 0.6 cells 3422 N 117 S-4v2 -1.519e-03  S-2 3.985e-01 m [0.08 0.08 0.1  0.  ] a [0.46 0.46 0.45 0.5 ] t 1.8 0.04
bulk 0.51 cells 3422 N 117 S-4v2 2.791e-03  S-2 4.279e-02 m [0.1  0.1  0.16 0.  ] a [0.45 0.45 0.42 0.5 ] t 1.9 0.05
bulk 0.7072 cells 3422 N 117 S-4v2 -4.850e-03  S-2 8.240e-01 m [0.06 0.06 0.1  0.  ] a [0.47 0.47 0.45 0.5 ] t 1.6 0.04
edge 0.502 cells 9702 N 197 S-4v2 1.643e-02  S-2 2.443e-02 m [0.86 0.02 0.7  0.7 ] a [0.07 0.49 0.15 0.15] t 4.3 0.06
edge 0.5 cells 9702 N 197 S-4v2 2.157e-02  S-2 2.157e-02 m [0.86 0.02 0.7  0.7 ] a [0.07 0.49 0.15 0.15] t 4.4 0.06
edge 0.51 cells 9702 N 197 S-4v2 2.775e-03  S-2 4.278e-02 m [0.1  0.1  0.16 0.  ] a [0.45 0.45 0.42 0.5 ] t 4.6 0.07
````

### TOOL CALL Bash  2026-12-23T00:35:23

````
command:
cd /WORK/PC-8718; cat > out/src/diag.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; import search as S
from scipy.optimize import minimize
v=.5; C=Cells('edge')
def point(m,n):
    best=(9,)
    for ty in(0,1):
        for z0 in(-1.5,-.6,0,.6,1.5):
            for s0 in(-2,-.5,.5,2):
                for t0 in(.5,2):
                    def f(x):
                        sg=1-2*ty; z=np.exp(x[0]) if ty==0 else np.exp(np.log(1/v)*np.tanh(x[0])*.9999)
                        p,q=1+sg*v*z,1+sg*v/z; s=np.tanh(x[1]); t=abs(np.tanh(x[2]))*np.sign(s)*sg
                        if abs(s*t)<1e-5: return 9
                        with np.errstate(all='ignore'):
                            r=lambda e,s,m:((1+m)/2*(1+s)**e+(1-m)/2*(1-s)**e)**(1/e)
                            y=(r(p,s,m)*r(q,t,n)-1-m*s-n*t)/(s*t)
                        return y if np.isfinite(y) else 9
                    o=minimize(f,[z0,s0,t0],method='Nelder-Mead',options=dict(maxiter=400))
                    if o.fun<best[0]: best=(o.fun,ty,np.round(o.x,3))
    return best
for it in(60,250):
    W,_=S.search(C,v,iters=it); c=C.corners(v,*W); U=C.assemble(c); cy=Cycle(C,'edge'); b,w=cy.run(U,True); print(it,b-2,np.round(C.m[list(w)],3))
i0,i1,j0,j1=w;N=C.N
for a,b in((i0,j0),(i1,j0),(i1,N-1-j1)): print(np.round((C.m[a],C.m[b]),3),'U',U[a,b],'point',point(C.m[a],C.m[b]))
E
OMP_NUM_THREADS=1 python3 -I out/src/diag.py
````

### TOOL RESULT  2026-12-23T00:35:34

````
60 0.02157474696445494 [0.86 0.02 0.7  0.7 ]
250 0.0208955428746882 [0.88 0.   0.74 0.74]
[0.88 0.74] U 0.7734737495649506 point (np.float64(0.7659350445647671), 0, array([-0.927, -2.289,  0.811]))
[0.   0.74] U 0.23697402187239347 point (np.float64(0.22101783142701048), 1, array([1.465, 1.199, 2.485]))
[ 0.   -0.74] U 0.23697402187239347 point (np.float64(0.22101783142701048), 1, array([ 1.465, -1.199,  2.485]))
````

### TOOL CALL Bash  2026-12-23T00:35:40

````
command:
cd /WORK/PC-8718; cat >> out/src/diag.py <<'E'
print('cells around (0,.74)')
i=i1;j=j0
for k in np.where(((C.J==i)|(C.J==i-1))&((C.I==j)|(C.I==j-1)))[0]:
    w=W[:,k]; print((C.I[k],C.J[k]),w,[float(np.round(x,4)) for x in decode(v,*w)],'corners',np.round(c[:,k],4), 'm',np.round((C.m[C.I[k]],C.m[C.J[k]]),3))
E
OMP_NUM_THREADS=1 python3 -I out/src/diag.py | tail -5
````

### TOOL RESULT  2026-12-23T00:35:50

````
cells around (0,.74)
(np.int64(60), np.int64(97)) [  1  53 254 123] [0.666, 0.2515, -0.9652, 0.8679] corners [0.2258 0.2079 0.2399 0.2223] m [0.76 0.02]
(np.int64(60), np.int64(98)) [  1  68 254 124] [0.6377, 0.3099, -0.9652, 0.8992] corners [0.2082 0.1901 0.2226 0.2048] m [0.76 0.  ]
(np.int64(61), np.int64(97)) [  0  10 255   2] [1.002, 126.9978, -1.0, -0.0119] corners [0.2538 0.237  0.2683 0.2517] m [0.74 0.02]
(np.int64(61), np.int64(98)) [  1  68 254 124] [0.6377, 0.3099, -0.9652, 0.8992] corners [0.2226 0.2048 0.2369 0.2193] m [0.74 0.  ]
````

### TOOL CALL Bash  2026-12-23T00:35:58

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/search.py';s=open(p).read()
s=s.replace("    step=24\n    for it in range(iters):","    mp=np.full((C.N+1,C.N+1),-1); mp[C.I,C.J]=np.arange(n)\n    step=24\n    for it in range(iters):\n        if it%6==5:\n            for di,dj in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)):\n                nb=mp[C.I+di,C.J+dj]; nb=np.where(nb<0,np.arange(n),nb); tryit(W[:,nb].copy())")
s=s.replace("iters=60","iters=90")
open(p,'w').write(s)
E
for x in "edge .5" "edge .502" "edge .505" "edge .51" "bulk .51" "bulk .53" "bulk .6" "bulk .7072"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1'
````

### TOOL RESULT  2026-12-23T00:36:05

````
bulk 0.51 cells 3422 N 117 S-4v2 4.084e-04  S-2 4.041e-02 m [0.1  0.04 0.1  0.04] a [0.45 0.48 0.45 0.48] t 1.8 0.04
bulk 0.53 cells 3422 N 117 S-4v2 -1.958e-04  S-2 1.198e-01 m [0.06 0.06 0.1  0.  ] a [0.47 0.47 0.45 0.5 ] t 2.0 0.04
edge 0.505 cells 9702 N 197 S-4v2 8.701e-04  S-2 2.087e-02 m [0.1  0.04 0.1  0.04] a [0.45 0.48 0.45 0.48] t 5.0 0.06
edge 0.5 cells 9702 N 197 S-4v2 9.647e-04  S-2 9.647e-04 m [0.1  0.04 0.1  0.04] a [0.45 0.48 0.45 0.48] t 5.0 0.06
edge 0.502 cells 9702 N 197 S-4v2 5.307e-04  S-2 8.531e-03 m [0.1  0.04 0.1  0.04] a [0.45 0.48 0.45 0.48] t 5.1 0.07
edge 0.51 cells 9702 N 197 S-4v2 6.559e-04  S-2 4.066e-02 m [0.1  0.04 0.1  0.04] a [0.45 0.48 0.45 0.48] t 5.1 0.06
bulk 0.6 cells 3422 N 117 S-4v2 -2.244e-03  S-2 3.978e-01 m [0.06 0.06 0.1  0.  ] a [0.47 0.47 0.45 0.5 ] t 1.9 0.04
bulk 0.7072 cells 3422 N 117 S-4v2 -5.941e-03  S-2 8.229e-01 m [0.06 0.06 0.1  0.  ] a [0.47 0.47 0.45 0.5 ] t 1.8 0.04
````

## ASSISTANT  2026-12-23T00:36:08

The edges and the middle now close on the grid. The only remaining excess is just outside the inner region, so I'm refining the grid there.

### TOOL CALL Bash  2026-12-23T00:36:10

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/core.py';s=open(p).read()
s=s.replace("m=int(round(0.47/H0)); a+=[0.5-H0*i for i in range(m-1,-1,-1)]","m=int(round(0.47/H0)); a+=[0.5-H0*i for i in range(m-1,12,-1)]; a+=[0.5-H0*i/2 for i in range(24,-1,-1)]")
s=s.replace("r0=0.1)","r0=0.12)")
open(p,'w').write(s)
E
for x in "edge .5" "edge .502" "edge .505" "edge .51" "bulk .51" "bulk .53" "bulk .6" "bulk .7072"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1'
````

### TOOL RESULT  2026-12-23T00:36:20

````
bulk 0.51 cells 4970 N 141 S-4v2 -7.732e-04  S-2 3.923e-02 m [0.11 0.04 0.12 0.04] a [0.445 0.48  0.44  0.48 ] t 2.6 0.05
bulk 0.53 cells 4970 N 141 S-4v2 -1.816e-03  S-2 1.182e-01 m [0.09 0.06 0.12 0.02] a [0.455 0.47  0.44  0.49 ] t 2.6 0.05
edge 0.502 cells 12210 N 221 S-4v2 -4.734e-04  S-2 7.527e-03 m [0.1  0.06 0.12 0.03] a [0.45  0.47  0.44  0.485] t 6.3 0.08
edge 0.505 cells 12210 N 221 S-4v2 -5.980e-04  S-2 1.940e-02 m [0.12 0.03 0.1  0.05] a [0.44  0.485 0.45  0.475] t 6.5 0.1
edge 0.5 cells 12210 N 221 S-4v2 4.330e-07  S-2 4.330e-07 m [0.9999 0.9996 1.     0.84  ] a [4.23826300e-05 1.88321554e-04 1.00000000e-08 8.00000000e-02] t 6.5 0.08
edge 0.51 cells 12210 N 221 S-4v2 -8.763e-04  S-2 3.912e-02 m [0.1  0.06 0.12 0.03] a [0.45  0.47  0.44  0.485] t 6.6 0.09
bulk 0.6 cells 4970 N 141 S-4v2 -5.110e-03  S-2 3.949e-01 m [0.08 0.06 0.12 0.01] a [0.46  0.47  0.44  0.495] t 2.5 0.05
bulk 0.7072 cells 4970 N 141 S-4v2 -1.064e-02  S-2 8.182e-01 m [0.06 0.06 0.12 0.  ] a [0.47 0.47 0.44 0.5 ] t 2.5 0.04
````

### TOOL CALL Bash  2026-12-23T00:36:33

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/search.py';s=open(p).read()
s=s.replace("c=C.corners(v,*w); o=c.sum(0);","c=C.corners(v,*w); o=c.sum(0)+LAM*np.maximum(0,c-cap-1e-14).sum(0);")
s=s.replace("    full=lambda","    cap=np.minimum(C.corners(v,*np.repeat([[2],[0],[0],[0]],n,1)),C.corners(v,*np.repeat([[3],[0],[0],[0]],n,1)))\n    full=lambda",1)
s=s.replace("    def tryit(w):","    LAM=30.\n    def tryit(w):",1)
open(p,'w').write(s)
E
for x in "edge .5" "edge .5001" "edge .502" "edge .505" "edge .51"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1'
````

### TOOL RESULT  2026-12-23T00:36:40

````
edge 0.51 cells 12210 N 221 S-4v2 -8.763e-04  S-2 3.912e-02 m [0.1  0.06 0.12 0.03] a [0.45  0.47  0.44  0.485] t 6.3 0.08
edge 0.505 cells 12210 N 221 S-4v2 -5.980e-04  S-2 1.940e-02 m [0.12 0.03 0.1  0.05] a [0.44  0.485 0.45  0.475] t 6.4 0.09
edge 0.5 cells 12210 N 221 S-4v2 4.370e-09  S-2 4.370e-09 m [1.     0.9996 1.     0.94  ] a [8.77276259e-07 1.88321554e-04 1.00000000e-08 3.00000000e-02] t 6.6 0.08
edge 0.502 cells 12210 N 221 S-4v2 -4.734e-04  S-2 7.527e-03 m [0.1  0.06 0.12 0.03] a [0.45  0.47  0.44  0.485] t 6.6 0.08
edge 0.5001 cells 12210 N 221 S-4v2 -4.000e-04  S-2 3.007e-09 m [1.     0.9996 1.     0.9   ] a [7.07837150e-06 1.88321554e-04 1.00000000e-08 5.00000000e-02] t 6.6 0.11
````

### TOOL CALL Bash  2026-12-23T00:36:50

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/core.py';s=open(p).read()
s=s.replace("a=[0.0]+list(","a=[0.0,d]+list(")
s=s.replace("k=(I<=J)&(I+J<=M-1);","k=(I<=J)&(I+J<=M-1)&(self.h[I]>0)&(self.h[J]>0);")
s=s.replace("        if i==0: c=0","        if m[i]==m[i+1] or i in(1,N-3): c=None\n        elif i==0: c=0")
s=s.replace("if 0<=k<N-1}","if 0<=k<N-1 and cc[k] is not None}")
open(p,'w').write(s)
E
grep -n "None" out/src/core.py
for x in "edge .5" "edge .5001" "edge .502" "bulk .51" "bulk .6"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1'
````

### TOOL RESULT  2026-12-23T00:36:57

````
38:    def corners(self,v,ty,kz,ks,kt,idx=None):
39:        I,J=(self.I,self.J) if idx is None else (self.I[idx],self.J[idx])
63:        if m[i]==m[i+1] or i in(1,N-3): c=None
70:    for i in range(N): nc.append(tuple(sorted({cc[k] for k in(i-1,i) if 0<=k<N-1 and cc[k] is not None})))
97:        K=len(self.L); best=-9; bw=None
98:        M0=[(U[ix][:,:,None]+U[ix][:,None,:]).max(0) for ix in self.idx]
99:        M1=[(U[ix][:,:,None]+R[ix][:,None,:]).max(0) for ix in self.idx]
bulk 0.51 cells 4970 N 143 S-4v2 -7.732e-04  S-2 3.923e-02 m [0.11 0.04 0.12 0.04] a [0.445 0.48  0.44  0.48 ] t 2.2 0.03
bulk 0.6 cells 4970 N 143 S-4v2 -5.110e-03  S-2 3.949e-01 m [0.08 0.06 0.12 0.01] a [0.46  0.47  0.44  0.495] t 2.3 0.03
edge 0.502 cells 12210 N 223 S-4v2 -4.734e-04  S-2 7.527e-03 m [0.1  0.06 0.12 0.03] a [0.45  0.47  0.44  0.485] t 6.4 0.07
edge 0.5 cells 12210 N 223 S-4v2 -8.203e-09  S-2 -8.203e-09 m [1.     0.9818 1.     0.9945] a [1.00000000e-08 9.09811777e-03 1.00000000e-08 2.75919157e-03] t 6.5 0.07
edge 0.5001 cells 12210 N 223 S-4v2 -4.000e-04  S-2 -8.191e-09 m [1.     0.9818 1.     0.9945] a [1.00000000e-08 9.09811777e-03 1.00000000e-08 2.75919157e-03] t 6.7 0.06
````

## ASSISTANT  2026-12-23T00:37:14

The middle region closes for every v I tested, including v = 0.5, so a full "no" looks provable. Next is the near-isotropic region, using interval power series.

### TOOL CALL Bash  2026-12-23T00:37:37

````
command:
cd /WORK/PC-8718; cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: middle region closes numerically
- Grid bound with tangent lines (bilinear on each cell) closes at every tested v in [0.5, 0.7072]. Smallest slack is about 8e-9 at the edge of the lemma region for v = 0.5.
- Next: interval series near the isotropic point, interval check of the edge lemma, then the full certificate.
E
cat > out/src/ivl.py <<'E'
import numpy as np
class I:
    """vectorised interval, every operation widened by a few units in the last place"""
    __slots__=('l','h')
    def __init__(s,l,h=None): s.l=np.asarray(l,float); s.h=s.l if h is None else np.asarray(h,float)
def W(l,h):
    e=8.9e-16; return I(l-e*np.abs(l)-1e-300,h+e*np.abs(h)+1e-300)
def J(x): return x if isinstance(x,I) else I(x)
def _add(a,b): a,b=J(a),J(b); return W(a.l+b.l,a.h+b.h)
def _sub(a,b): a,b=J(a),J(b); return W(a.l-b.h,a.h-b.l)
def _mul(a,b):
    a,b=J(a),J(b); x,y,z,w=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
    return W(np.minimum(np.minimum(x,y),np.minimum(z,w)),np.maximum(np.maximum(x,y),np.maximum(z,w)))
def _div(a,b):
    b=J(b); assert np.all((b.l>0)|(b.h<0)); return _mul(a,W(1/b.h,1/b.l))
I.__add__=I.__radd__=_add; I.__sub__=_sub; I.__rsub__=lambda a,b:_sub(b,a); I.__mul__=I.__rmul__=_mul; I.__truediv__=_div; I.__rtruediv__=lambda a,b:_div(b,a)
I.__neg__=lambda a:I(-a.h,-a.l); I.__array_ufunc__=None
def iexp(a): a=J(a); x,y=np.exp(a.l),np.exp(a.h); return I(x*(1-1e-15),y*(1+1e-15))
def ilog(a): a=J(a); assert np.all(a.l>0); x,y=np.log(a.l),np.log(a.h); return I(x-1e-15*(1+abs(x)),y+1e-15*(1+abs(y)))
def ipow(a,b): return iexp(J(b)*ilog(a))
def isqrt(a): a=J(a); assert np.all(a.l>=0); return I(np.sqrt(a.l)*(1-1e-15),np.sqrt(a.h)*(1+1e-15))
E
cat > out/src/near.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ivl import *
def powser(X,e):
    """coefficients of X(r)^e, X list of 9 intervals, X[0]>0"""
    X0=X[0]; A=[ipow(X0,e)]; inv=1/J(X0)
    for k in range(1,len(X)):
        s=0*J(X[1])
        for j in range(1,k+1): s=s+(e*j-(k-j))*X[j]*A[k-j]
        A.append(s*inv/float(k))
    return A
def norm_series(p,s,mu,xi,K=8):
    """Taylor coefficients in r at the point r=xi of ||1+r s a||_p with mean r mu"""
    X=[]; cp=[];cm=[]; b=I(np.ones_like(J(s).l))
    up=1+J(xi)*s; um=1-J(xi)*s; lu,lm=ilog(up),ilog(um); sk=I(np.ones_like(J(s).l))
    for k in range(K+1):
        cp.append(b*sk*iexp((p-k)*lu)); cm.append(b*sk*iexp((p-k)*lm)*(1.0 if k%2==0 else -1.0))
        b=b*(p-k)/float(k+1); sk=sk*s
    for k in range(K+1):
        x=(1+J(xi)*mu)*cp[k]+(1-J(xi)*mu)*cm[k]
        if k: x=x+mu*(cp[k-1]-cm[k-1])
        X.append(0.5*x)
    return powser(X,1/J(p))
def series0(p,s,mu,K=6):
    """same at r=0, even coefficients only are nonzero"""
    X=[I(np.ones_like(J(s).l))]; b=X[0]; sk=X[0]; B=[b]; S=[sk]
    for k in range(K): b=b*(p-k)/float(k+1); sk=sk*s; B.append(b); S.append(sk)
    Z=I(np.zeros_like(J(s).l))
    for k in range(1,K+1): X.append(B[k]*S[k]+mu*B[k-1]*S[k-1] if k%2==0 else Z)
    return powser(X,1/J(p))
def excess(v,mu,nu,ty,z,sig,rho,rmax):
    """upper bound of (E-bound - v)/r^2 for r^2 in rho"""
    sg=np.where(ty==0,1.0,-1.0); sq=isqrt(I(z)); s=I(sig)/sq; t=I(sig*sg)*sq
    p=1+I(sg*z)*v; q=1+I(sg)*v/I(z)
    A=series0(p,s,mu); B=series0(q,t,nu)
    n4=A[4]+B[4]+A[2]*B[2]; n6=A[6]+B[6]+A[4]*B[2]+A[2]*B[4]
    xi=I(np.zeros_like(sig),np.full_like(sig,rmax)); a=norm_series(p,s,mu,xi); b=norm_series(q,t,nu,xi)
    r8=0*a[0]
    for k in range(9): r8=r8+a[k]*b[8-k]
    st=I(sig*sg)*I(sig)
    return n4/st+rho*(n6/st)+rho*rho*(r8/st), n4/st, n6/st, r8/st
E
cat > out/src/near_search.py <<'E'
from near import *
import time
S2=np.sqrt(2)
def target(v,mu,nu): return (3+v*v)/(3*(1-v*v))*(mu*nu-1/(2*S2))
R=0.12*S2*1.0001
def opt(v,phi):
    """grid search of (type,z,sigma) at points"""
    best=np.full(len(v),9.);w=np.zeros((3,len(v)))
    for ty in(0,1):
        for a in np.linspace(-1,1,33):
            for sig in list(np.linspace(.1,2.4,24))+list(-np.linspace(.1,2.4,24)):
                z=np.exp(2.5*a) if ty==0 else np.exp(-np.log(v+1e-3)*a*.995)
                z=np.broadcast_to(z,v.shape).copy()
                with np.errstate(all='ignore'):
                    val=-9*np.ones(len(v))
                    sg=1-2*ty; s=sig/np.sqrt(z); t=sg*sig*np.sqrt(z); p=1+sg*z*v;q=1+sg*v/z; mu,nu=np.cos(phi),np.sin(phi)
                    for r in(.03,.12,R):
                        nm=lambda e,s,m:((1+m)/2*(1+s)**e+(1-m)/2*(1-s)**e)**(1/e)
                        x=((nm(p,r*s,r*mu)*nm(q,r*t,r*nu)-1-r*r*(mu*s+nu*t))/(r*r*s*t)-v)/r**2
                        val=np.maximum(val,x)
                val=np.where(np.isfinite(val),val,9); k=val<best; best=np.where(k,val,best); w[:,k]=np.array([np.full(k.sum(),ty),z[k],np.full(k.sum(),sig)])
    return best,w
if __name__=='__main__':
    v=np.repeat([.5,.51,.55,.6,.7071],41); phi=np.tile(np.linspace(-np.pi/4,np.pi/4,41),5)
    t=time.time(); b,w=opt(v,phi); m=b-target(v,np.cos(phi),np.sin(phi)); print('t',time.time()-t)
    for i in range(5): j=m[41*i:41*i+41]; print(v[41*i],'max',j.max(),'at',phi[j.argmax()],'mean',j.mean())
    print(np.round(w[:,:41:4],3)); print(np.round(m[:41:2],4))
    hv,hp=1e-4,1e-3
    V=I(v-hv,v+hv); ph=I(phi-hp,phi+hp); mu=I(np.minimum(np.cos(phi-hp),np.cos(phi+hp)),np.minimum(1,np.maximum(np.cos(phi-hp),np.cos(phi+hp))+hp*hp)); nu=I(np.sin(phi-hp),np.sin(phi+hp))
    F,n4,n6,r8=excess(V,mu,nu,w[0],w[1],w[2],I(np.zeros_like(v),np.full_like(v,R*R)),R)
    for i in range(5): sl=slice(41*i,41*i+41); print(v[41*i],'interval F-target max',(F.h-target(v,np.cos(phi),np.sin(phi)))[sl].max(),'w4',(n4.h-n4.l)[sl].max(),'n6',n6.h[sl].max(),n6.l[sl].min(),'r8',r8.h[sl].max(),r8.l[sl].min())
E
OMP_NUM_THREADS=1 python3 -I out/src/near_search.py
````

### TOOL RESULT  2026-12-23T00:37:37

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-8718/out/src/near_search.py", line 1, in <module>
    from near import *
ModuleNotFoundError: No module named 'near'
````

### TOOL CALL Bash  2026-12-23T00:37:40

````
command:
cd /WORK/PC-8718; sed -i '1i import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))' out/src/near_search.py
OMP_NUM_THREADS=1 python3 -I out/src/near_search.py
````

### TOOL RESULT  2026-12-23T00:37:41

````
t 0.46845412254333496
0.5 max 0.0019898563080125165 at -0.7853981633974483 mean -0.005990123225307598
0.51 max -0.0029153726782269462 at -0.7853981633974483 mean -0.013187889513178523
0.55 max -0.017223756292807035 at -0.7853981633974483 mean -0.041277341593345694
0.6 max -0.017778506297886354 at -0.7853981633974483 mean -0.07336818975348787
0.7071 max 0.11586600738959119 at -0.7853981633974483 mean -0.10566064853275464
[[ 1.     1.     1.     1.     1.     1.     1.     1.     0.     0.
   0.   ]
 [ 1.     0.958  0.879  0.842  0.773  0.651  0.525  0.503  0.096  0.392
   1.   ]
 [-2.4   -2.4   -2.4   -2.4   -2.1   -1.8   -1.5   -1.2   -0.5   -0.8
  -0.9  ]]
[ 0.002   0.0017  0.0007 -0.0008 -0.0023 -0.0036 -0.0038 -0.004  -0.0044
 -0.0048 -0.0051 -0.0056 -0.0064 -0.0061 -0.0043 -0.0062 -0.0117 -0.0139
 -0.0154 -0.0163 -0.0166]
0.5 interval F-target max 3.0550478488623583 w4 0.12240037702644976 n6 0.2854585466888302 0.01339235167423345 r8 3631.3123837622234 -3183.281954152171
0.51 interval F-target max 3.7448343168636486 w4 0.1411764250117839 n6 0.2743755748205535 0.013284908878957346 r8 4464.485589215266 -3870.6084501006576
0.55 interval F-target max 10.886255113717906 w4 0.15360156341345133 n6 0.2587256846755824 0.012764340496354758 r8 13104.088806213853 -11836.930545340014
0.6 interval F-target max 51.89469851197565 w4 0.21648611420645567 n6 0.37218231134164276 -0.012390785194637604 r8 62579.53452249356 -59861.31518947765
0.7071 interval F-target max 17598.736976510274 w4 0.35277481085236667 n6 0.5379599438609398 -0.22450782227950464 r8 21209256.491716158 -20769800.635008026
````

## ASSISTANT  2026-12-23T00:38:13

The n4 term has a simple closed form, which I derived by hand. I'll use it, shrink the inner region, and test both parts again.

### TOOL CALL Bash  2026-12-23T00:38:25

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/near.py';s=open(p).read()
i=s.index("def excess(")
s=s[:i]+'''def n4_closed(v,mu,nu,sg,z,sig):
    """coefficient of r^2 in E-bound - v, (z,sig) floats, v,mu,nu intervals"""
    w=isqrt(I(z)); iw=1/w
    lin=mu*(sg*v*w-iw)+nu*(v*iw-I(sg)*w)
    return mu*nu-0.5*v*(mu*mu+nu*nu)+v*(1-v*v)*(I(z)+1/I(z))*(I(sig)*I(sig))/12.0-v*I(sig)*lin/3.0
def n6(v,mu,nu,sg,z,sig):
    w=isqrt(I(z)); s=I(sig)/w; t=I(sig*sg)*w; p=1+I(sg*z)*v; q=1+I(sg)*v/I(z)
    A=series0(p,s,mu); B=series0(q,t,nu)
    return (A[6]+B[6]+A[4]*B[2]+A[2]*B[4])/(I(sig*sg)*I(sig)), (A[4]+B[4]+A[2]*B[2])/(I(sig*sg)*I(sig))
def r8(v,mu,nu,sg,z,sig,R,M=24):
    """enclosure of the order-8 Taylor coefficient over xi in [0,R], hull of M pieces"""
    w=isqrt(I(z)); s=I(sig)/w; t=I(sig*sg)*w; p=1+I(sg*z)*v; q=1+I(sg)*v/I(z); hi=np.full(len(sig),-np.inf)
    for i in range(M):
        xi=I(np.full_like(sig,R*i/M*(1-1e-15)),np.full_like(sig,R*(i+1)/M*(1+1e-15))); a=norm_series(p,s,mu,xi); b=norm_series(q,t,nu,xi)
        x=0*a[0]
        for k in range(9): x=x+a[k]*b[8-k]
        hi=np.maximum(hi,(x/(I(sig*sg)*I(sig))).h)
    return hi
'''
open(p,'w').write(s)
p='out/src/near_search.py';s=open(p).read()
s=s.replace("R=0.12*S2*1.0001","R=0.08*S2*1.0001").replace("np.linspace(.1,2.4,24)","np.linspace(.1,3.6,36)").replace("for r in(.03,.12,R)","for r in(.02,.07,R)")
i=s.index("if __name__")
s=s[:i]+'''if __name__=='__main__':
    vs=[.5,.505,.51,.53,.55,.6,.65,.7072]; n=61
    v=np.repeat(vs,n); phi=np.tile(np.linspace(-np.pi/4,np.pi/4,n),len(vs))
    b,w=opt(v,phi)
    for i in range(len(vs)):
        sl=slice(n*i,n*i+n); vv=vs[i]; K=(3+vv*vv)/(3*(1-vv*vv)); g=np.cos(phi[:n])*np.sin(phi[:n])-1/(2*S2)
        L=[((b[sl]-k*g).max(),k-K) for k in K+np.linspace(-.15,.15,61)]; print(vv,'best kappa-K %.4f margin %.5f'%(min(L)[1],min(L)[0]),'at K %.5f'%(b[sl]-K*g).max(),end=' ')
        hv,hp=1e-6,1e-6; lo,hi=phi[sl]-hp,phi[sl]+hp; V=I(v[sl]-hv,v[sl]+hv); mu=I(np.minimum(np.cos(lo),np.cos(hi)),np.maximum(np.cos(lo),np.cos(hi))+1e-12); nu=I(np.sin(lo),np.sin(hi)); sg=1-2*w[0][sl]
        c=n4_closed(V,mu,nu,sg,w[1][sl],w[2][sl]); d,e=n6(V,mu,nu,sg,w[1][sl],w[2][sl]); r=r8(V,mu,nu,sg,w[1][sl],w[2][sl],R)
        print('n4 closed-series',abs(c.l-e.l).max().round(6),'n6 max',d.h.max().round(3),'r8 max',r.max().round(2),'|sig|max',abs(w[2][sl]).max())
'''
open(p,'w').write(s)
p='out/src/core.py';s=open(p).read(); s=s.replace("r0=0.12)","r0=0.08)"); open(p,'w').write(s)
E
OMP_NUM_THREADS=1 python3 -I out/src/near_search.py
for x in "edge .5" "edge .5001" "edge .505" "bulk .51" "bulk .53" "bulk .6"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1' | cut -c1-150
````

### TOOL RESULT  2026-12-23T00:38:34

````
0.5 best kappa-K -0.0650 margin -0.00702 at K -0.00449 n4 closed-series 0.000745 n6 max 0.43 r8 max 76.05 |sig|max 2.7
0.505 best kappa-K -0.0650 margin -0.01100 at K -0.00847 n4 closed-series 0.000757 n6 max 0.479 r8 max 101.01 |sig|max 2.8000000000000003
0.51 best kappa-K -0.0650 margin -0.01480 at K -0.01256 n4 closed-series 0.000847 n6 max 0.473 r8 max 102.68 |sig|max 2.8000000000000003
0.53 best kappa-K -0.0800 margin -0.02934 at K -0.02782 n4 closed-series 0.000893 n6 max 0.561 r8 max 168.4 |sig|max 2.9000000000000004
0.55 best kappa-K -0.0150 margin -0.04566 at K -0.04544 n4 closed-series 0.001036 n6 max 0.621 r8 max 252.85 |sig|max 3.0000000000000004
0.6 best kappa-K 0.0000 margin -0.08976 at K -0.08976 n4 closed-series 0.001298 n6 max 0.914 r8 max 1077.85 |sig|max 3.4000000000000004
0.65 best kappa-K -0.0100 margin -0.14270 at K -0.13509 n4 closed-series 0.001788 n6 max 0.979 r8 max 2564.58 |sig|max 3.6
0.7072 best kappa-K -0.0850 margin -0.21181 at K -0.14116 n4 closed-series 0.002485 n6 max 0.777 r8 max 3331.48 |sig|max 3.6
bulk 0.53 cells 4970 N 143 S-4v2 -6.149e-04  S-2 1.194e-01 m [0.07 0.04 0.08 0.02] a [0.465 0.48  0.46  0.49 ] t 2.1 0.03
bulk 0.51 cells 4970 N 143 S-4v2 -1.752e-04  S-2 3.982e-02 m [0.08 0.03 0.08 0.03] a [0.46  0.485 0.46  0.485] t 2.2 0.03
bulk 0.6 cells 4970 N 143 S-4v2 -1.903e-03  S-2 3.981e-01 m [0.06 0.03 0.08 0.02] a [0.47  0.485 0.46  0.49 ] t 2.1 0.03
edge 0.505 cells 12210 N 223 S-4v2 2.764e-05  S-2 2.003e-02 m [0.08 0.03 0.07 0.03] a [0.46  0.485 0.465 0.485] t 6.4 0.07
edge 0.5001 cells 12210 N 223 S-4v2 1.445e-04  S-2 5.445e-04 m [0.08 0.03 0.08 0.03] a [0.46  0.485 0.46  0.485] t 6.6 0.07
edge 0.5 cells 12210 N 223 S-4v2 1.469e-04  S-2 1.469e-04 m [0.08 0.03 0.08 0.03] a [0.46  0.485 0.46  0.485] t 6.6 0.09
````

### TOOL CALL Bash  2026-12-23T00:38:46

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/src/near_search.py';s=open(p).read()
s=s.replace("def opt(v,phi):","SMAX=float(sys.argv[1]) if len(sys.argv)>1 else .3\nMM=int(sys.argv[2]) if len(sys.argv)>2 else 24\ndef opt(v,phi):")
s=s.replace("val=np.where(np.isfinite(val),val,9);","val=np.where(np.isfinite(val)&(R*abs(s)<=SMAX)&(R*abs(t)<=SMAX),val,9);")
s=s.replace("w[2][sl],R)\n","w[2][sl],R,MM)\n").replace("r.max().round(2),","r.max().round(2),'*R^4',round(r.max()*R**4,5),'mid diff',abs(c.l+c.h-e.l-e.h).max(),")
open(p,'w').write(s)
p='out/src/core.py';s=open(p).read()
s=s.replace("range(m-1,12,-1)]; a+=[0.5-H0*i/2 for i in range(24,-1,-1)]","range(m-1,12,-1)]; a+=[0.5-H0*i/2 for i in range(24,12,-1)]; a+=[0.5-H0*i/4 for i in range(24,-1,-1)]")
open(p,'w').write(s)
E
for x in ".3 24" ".25 24" ".2 24" ".2 96"; do echo "== $x"; OMP_NUM_THREADS=1 python3 -I out/src/near_search.py $x|cut -c1-200; done
for x in "edge .5" "edge .505" "bulk .51" "bulk .53" "bulk .6"; do echo $x; done | OMP_NUM_THREADS=1 xargs -P5 -L1 sh -c 'python3 -I out/src/search.py $0 $1 $1' | cut -c1-150
````

### TOOL RESULT  2026-12-23T00:39:10

````
== .3 24
0.5 best kappa-K -0.0650 margin -0.00702 at K -0.00449 n4 closed-series 0.000745 n6 max 0.386 r8 max 45.68 *R^4 0.00749 mid diff 4.5946431082022343e-07 |sig|max 2.6
0.505 best kappa-K -0.0650 margin -0.01100 at K -0.00847 n4 closed-series 0.000757 n6 max 0.402 r8 max 46.35 *R^4 0.0076 mid diff 4.6689728799842456e-07 |sig|max 2.6
0.51 best kappa-K -0.0650 margin -0.01480 at K -0.01256 n4 closed-series 0.000847 n6 max 0.391 r8 max 47.04 *R^4 0.00771 mid diff 5.213754944444204e-07 |sig|max 2.6
0.53 best kappa-K -0.0800 margin -0.02934 at K -0.02716 n4 closed-series 0.000893 n6 max 0.425 r8 max 49.86 *R^4 0.00817 mid diff 5.520640466438742e-07 |sig|max 2.6
0.55 best kappa-K -0.0150 margin -0.04566 at K -0.03657 n4 closed-series 0.001036 n6 max 0.42 r8 max 54.52 *R^4 0.00894 mid diff 6.423139770617148e-07 |sig|max 2.6
0.6 best kappa-K -0.0500 margin -0.08885 at K -0.04702 n4 closed-series 0.001298 n6 max 0.466 r8 max 62.32 *R^4 0.01021 mid diff 8.213940451140544e-07 |sig|max 2.6
0.65 best kappa-K -0.1300 margin -0.13659 at K -0.02798 n4 closed-series 0.001788 n6 max 0.46 r8 max 72.23 *R^4 0.01184 mid diff 1.1645858197240067e-06 |sig|max 2.6
0.7072 best kappa-K -0.1500 margin -0.06940 at K 0.05864 n4 closed-series 0.002303 n6 max 0.376 r8 max 87.91 *R^4 0.01441 mid diff 1.577495385096661e-06 |sig|max 2.6
== .25 24
0.5 best kappa-K -0.0650 margin -0.00702 at K 0.00995 n4 closed-series 0.000665 n6 max 0.25 r8 max 9.24 *R^4 0.00151 mid diff 4.1133298150919373e-07 |sig|max 2.2
0.505 best kappa-K -0.0650 margin -0.01100 at K 0.00826 n4 closed-series 0.000675 n6 max 0.241 r8 max 9.38 *R^4 0.00154 mid diff 4.178637971197219e-07 |sig|max 2.2
0.51 best kappa-K -0.0650 margin -0.01480 at K 0.00671 n4 closed-series 0.000678 n6 max 0.237 r8 max 9.52 *R^4 0.00156 mid diff 4.194417743130785e-07 |sig|max 2.2
0.53 best kappa-K -0.0800 margin -0.02934 at K 0.00190 n4 closed-series 0.000807 n6 max 0.258 r8 max 10.09 *R^4 0.00165 mid diff 5.015757507664809e-07 |sig|max 2.2
0.55 best kappa-K -0.0900 margin -0.04566 at K -0.00023 n4 closed-series 0.000841 n6 max 0.227 r8 max 10.71 *R^4 0.00176 mid diff 5.247452797285668e-07 |sig|max 2.2
0.6 best kappa-K -0.1150 margin -0.08768 at K 0.01013 n4 closed-series 0.001078 n6 max 0.243 r8 max 12.45 *R^4 0.00204 mid diff 6.88366008916308e-07 |sig|max 2.2
0.65 best kappa-K -0.1500 margin -0.07410 at K 0.05394 n4 closed-series 0.001201 n6 max 0.271 r8 max 14.63 *R^4 0.0024 mid diff 7.876304889409269e-07 |sig|max 2.2
0.7072 best kappa-K -0.1500 margin 0.04599 at K 0.17402 n4 closed-series 0.001569 n6 max 0.308 r8 max 18.11 *R^4 0.00297 mid diff 1.0810122874627126e-06 |sig|max 2.2
== .2 24
0.5 best kappa-K -0.0850 margin -0.00435 at K 0.06413 n4 closed-series 0.00046 n6 max 0.195 r8 max 1.11 *R^4 0.00018 mid diff 2.882520062919003e-07 |sig|max 1.7000000000000002
0.505 best kappa-K -0.0850 margin -0.00811 at K 0.06444 n4 closed-series 0.000466 n6 max 0.197 r8 max 1.1 *R^4 0.00018 mid diff 2.9255011069206915e-07 |sig|max 1.7000000000000002
0.51 best kappa-K -0.0900 margin -0.01181 at K 0.06492 n4 closed-series 0.000466 n6 max 0.199 r8 max 1.08 *R^4 0.00018 mid diff 2.9230930387313947e-07 |sig|max 1.7000000000000002
0.53 best kappa-K -0.1100 margin -0.02525 at K 0.06864 n4 closed-series 0.000478 n6 max 0.208 r8 max 1.17 *R^4 0.00019 mid diff 3.0040997388292023e-07 |sig|max 1.7000000000000002
0.55 best kappa-K -0.1350 margin -0.03941 at K 0.07564 n4 closed-series 0.000609 n6 max 0.217 r8 max 1.53 *R^4 0.00025 mid diff 3.871429424817663e-07 |sig|max 1.7000000000000002
0.6 best kappa-K -0.1500 margin -0.01642 at K 0.11161 n4 closed-series 0.00065 n6 max 0.243 r8 max 1.39 *R^4 0.00023 mid diff 4.187295657709367e-07 |sig|max 1.7000000000000002
0.65 best kappa-K -0.1500 margin 0.05716 at K 0.18519 n4 closed-series 0.000866 n6 max 0.271 r8 max 2.0 *R^4 0.00033 mid diff 5.770109092750886e-07 |sig|max 1.7000000000000002
0.7072 best kappa-K -0.1500 margin 0.21664 at K 0.34467 n4 closed-series 0.000956 n6 max 0.308 r8 ma
[... 2168 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:40:27

````
command:
cd /WORK/PC-8718; python3 - <<'E'
core=open('out/src/core.py').read().replace("import numpy as np\n","",1)
ivl=open('out/src/ivl.py').read().replace("import numpy as np\n","",1)
near=open('out/src/near.py').read(); near=near[near.index("def powser"):]
core=core.replace("import itertools\n","")
head='''"""Checks for: isotropic nonlocal boxes cannot be distilled in the quantum range, for any number of copies.
Run as  python3 -I verify.py  from this folder. Needs numpy and the file certificate.npz.
No search is run here. The certificate lists test functions, every bound is re-evaluated from them."""
import sys,os,time,itertools
import numpy as np
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); S2=np.sqrt(2.0); VMAX=0.7072; VE=0.51; R0=0.08
'''
rest='''
# ---------------------------------------------------------------- near region
RN=R0*S2*(1+1e-9)
def trig(lo,hi):
    """enclosures of cos and sin on [lo,hi] inside [-pi/4-0.01,pi/4+0.01]"""
    c0,c1=np.cos(lo),np.cos(hi); top=np.where((lo<=0)&(hi>=0),1.0,np.maximum(c0,c1))
    return I(np.minimum(c0,c1)-1e-15,top+1e-15),I(np.sin(lo)-1e-15,np.sin(hi)+1e-15)
def near_block(b):
    """b: v0,v1,kappa, arrays ty,z,sig on equal phi blocks. returns the largest upper bound (must be <0)"""
    v0,v1,kap,ty,z,sig=b; n=len(ty); sg=np.where(ty==0,1.0,-1.0)
    if np.any(z<=0) or np.any(sig==0) or np.any((ty==1)&((z*v1>=1)|(v1/z>=1))): return 9.0
    if np.any(RN*abs(sig)*np.maximum(np.sqrt(z),1/np.sqrt(z))>=0.9): return 9.0
    ed=np.linspace(-np.pi/4-1e-9,np.pi/4+1e-9,n+1)
    V=I(np.full(n,v0),np.full(n,v1)); mu,nu=trig(ed[:-1],ed[1:])
    a6=n6(V,mu,nu,sg,z,sig)[0].h; a8=r8(V,mu,nu,sg,z,sig,RN)
    rho=RN*RN*(1+1e-9); add=np.maximum(0,rho*np.maximum(a6,0)+rho*rho*np.maximum(a8,0))
    # sharper: maximum over rho in [0,rho] of a6*x+a8*x^2 is at most max(0,(a6+a8*rho))*rho for a8>=0
    add=np.where(a8>=0,np.maximum(0,a6+a8*rho)*rho,add)*(1+1e-12)
    mp=20; mv=max(1,int(np.ceil((v1-v0)/2e-4))); worst=-9.0
    P=np.linspace(ed[:-1],ed[1:],mp+1); mu,nu=trig(P[:-1].ravel(),P[1:].ravel()); r=lambda x:np.tile(x,mp)
    ve=np.linspace(v0,v1,mv+1)
    for i in range(mv):
        V=I(np.full(n*mp,ve[i]),np.full(n*mp,ve[i+1])); f=n4_closed(V,mu,nu,r(sg),r(z),r(sig))-kap*(mu*nu-W(1/(2*S2),1/(2*S2)))
        worst=max(worst,(f.h+r(add)).max())
    return worst
# ---------------------------------------------------------------- edge lemma
WE=4.29; UT=9.0
def edge_check(v0,v1,h=0.01,W0=WE):
    """smallest lower bound of z(u,w)=u^2+w^2-2vuw-(al^2+be^2+2v al be), and of u/v-be, w/v-al"""
    L=np.sqrt(np.log(2.0))*(1+1e-15); k=int(np.ceil((UT-W0)/h)); w=np.linspace(W0,UT,k+1); u=np.arange(0.0,UT+h,h)
    U0,W1=np.meshgrid(u[:-1],w[:-1]); U1,W2=np.meshgrid(u[1:],w[1:])
    keep=(U0<=W2)&(W1<2*v1*U1+L+1e-12); u=I(U0[keep],U1[keep]); w=I(W1[keep],W2[keep]); V=I(np.full(u.l.shape,v0),np.full(u.l.shape,v1))
    g=1/(1-V*V)
    def ext(x,y):                       # beta from (u,w): v*u + sqrt(-ln(1-exp(-g (w-vu)^2))/g)
        d=y-V*x; assert np.all(d.l>0); e=iexp(-(g*(d*d))); assert np.all(e.h<1); return V*x+isqrt(I(0*e.l,(-ilog(1-e)/g).h))
    be=ext(u,w); al=ext(w,u)
    # monotone form: use upper ends of alpha, beta
    be=I(0*be.h,be.h); al=I(0*al.h,al.h)
    q=(1-V*V)*(w*w)+(u-V*w)*(u-V*w) if False else (w-V*u)*(w-V*u)+(1-V*V)*(u*u)
    z=q-(al*al+be*be+2*V*al*be)
    return z.l.min(),(u/V-be).l.min(),(w/V-al).l.min(),len(u.l)
# ---------------------------------------------------------------- middle region
_C={}
def middle_part(a):
    kind,cuts,Wt=a
    if kind not in _C: C=Cells(kind); _C[kind]=(C,Cycle(C,kind))
    C,cy=_C[kind]; worst=9.0; Wt=[x.astype(np.int64) for x in Wt]
    for v1,v2 in zip(cuts[:-1],cuts[1:]):
        U=C.assemble(C.corners(v2,*Wt)); worst=min(worst,4*v1-cy.run(U))
    return worst
'''
open('out/verify.py','w').write(head+"# ---------------------------------------------------------------- grid and tangent bounds\n"+core+"# ---------------------------------------------------------------- intervals\n"+ivl+"# ---------------------------------------------------------------- series at the isotropic point\n"+near+rest)
s=open('out/src/search.py').read()
s=s.replace("import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))","import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))").replace("from core import *","from verify import *")
open('out/src/search.py','w').write(s)
s=open('out/src/near_search.py').read()
i=s.index("def opt("); j=s.index("if __name__")
o=s[i:j].replace("def opt(v,phi):","def opt(v,phi,SMAX):").replace("(-np.log(v+1e-3)*a*.995)","(-np.log(v+1.5e-2)*a*.995)")
o=o.replace("for r in(.02,.07,R)","for r in(.02,.07,RN)").replace("R*abs","RN*abs")
open('out/src/near_search.py','w').write('''import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from verify import *
'''+o+'''
def build(v0,v1,n=158):
    e=np.linspace(-np.pi/4,np.pi/4,n+1); ph=(e[1:]+e[:-1])/2; vm=(v0+v1)/2
    b,w=opt(np.full(n,vm),ph,.25 if vm<.52 else .3)
    g=np.cos(ph)*np.sin(ph)-1/(2*S2); K=(3+vm*vm)/(3*(1-vm*vm)); kap=min(((b-k*g).max(),k) for k in K+np.linspace(-.5,.1,121))[1]
    return (v0,v1,kap,w[0].astype(int),w[1],w[2])
if __name__=='__main__':
    ed=[.5+.001*i for i in range(21)]+[.525+.005*i for i in range(37)]; ed[-1]=VMAX
    def one(i): B=build(ed[i],ed[i+1]); return B,near_block(B)
    with Pool(5) as p: r=p.map(one,range(len(ed)-1))
    print('blocks',len(r),'worst',max(x[1] for x in r)); print([round(x[1],4) for x in r])
    np.savez_compressed(sys.argv[1],nv=np.array([(b[0],b[1],b[2]) for b,_ in r]),nw=np.array([[b[3],b[4],b[5]] for b,_ in r]))
''')
E
rm out/src/near.py out/src/ivl.py out/src/core.py
export OMP_NUM_THREADS=1
(time timeout 300 python3 -I out/src/near_search.py out/runs/near.npz) 2>&1 | tail -8 &
python3 -I - <<'E'
import sys; sys.path.insert(0,'out')
from verify import *
t=time.time()
for a,b in ((.5,.502),(.502,.504),(.504,.506),(.506,.508),(.508,.51)): print(a,edge_check(a,b))
print('control W=3.2',edge_check(.5,.502,W0=3.2),time.time()-t)
E
wait
````

### TOOL RESULT  2026-12-23T00:40:38

````
0.5 (np.float64(2.020707174555982), np.float64(5.109651340623786), np.float64(6.088750409618293), 41427)
0.502 (np.float64(1.791660185225677), np.float64(5.060830607810849), np.float64(6.037396702136743), 42517)
0.504 (np.float64(1.529417721678112), np.float64(4.997908068127258), np.float64(5.980441360544795), 43572)
0.506 (np.float64(1.2970650348573745), np.float64(4.950008066694195), np.float64(5.929123035690484), 44638)
0.508 (np.float64(1.030240909780729), np.float64(4.888188459105274), np.float64(5.871882827591386), 45701)
control W=3.2 (np.float64(-1.5991703674454274), np.float64(3.4387276858244333), np.float64(4.0594713012656936), 50942) 0.15931367874145508
blocks 57 worst -0.004904178330150881
[np.float64(-0.0049), np.float64(-0.0052), np.float64(-0.006), np.float64(-0.0068), np.float64(-0.0076), np.float64(-0.0084), np.float64(-0.0088), np.float64(-0.0097), np.float64(-0.0105), np.float64(-0.0115), np.float64(-0.0123), np.float64(-0.0132), np.float64(-0.0139), np.float64(-0.0146), np.float64(-0.0153), np.float64(-0.0153), np.float64(-0.0161), np.float64(-0.017), np.float64(-0.0178), np.float64(-0.0187), np.float64(-0.0178), np.float64(-0.0208), np.float64(-0.0251), np.float64(-0.0295), np.float64(-0.0326), np.float64(-0.037), np.float64(-0.0402), np.float64(-0.0447), np.float64(-0.049), np.float64(-0.0526), np.float64(-0.0349), np.float64(-0.0398), np.float64(-0.0443), np.float64(-0.0487), np.float64(-0.0527), np.float64(-0.0565), np.float64(-0.06), np.float64(-0.0632), np.float64(-0.0661), np.float64(-0.0686), np.float64(-0.075), np.float64(-0.0768), np.float64(-0.0824), np.float64(-0.0876), np.float64(-0.0923), np.float64(-0.0966), np.float64(-0.1002), np.float64(-0.1034), np.float64(-0.1061), np.float64(-0.1124), np.float64(-0.1138), np.float64(-0.1188), np.float64(-0.1231), np.float64(-0.1266), np.float64(-0.1336), np.float64(-0.1355), np.float64(-0.1237)]

real	0m11.652s
user	0m52.523s
sys	0m0.218s
[1]+  Done                    ( time timeout 300 python3 -I out/src/near_search.py out/runs/near.npz ) 2>&1 | tail -8
````

## ASSISTANT  2026-12-23T00:40:44

Near-isotropic and edge checks both pass with room to spare. Building the certificate for the middle region across the full range of v.

### TOOL CALL Bash  2026-12-23T00:40:51

````
command:
cd /WORK/PC-8718; cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: two of three regions certified
- Near the isotropic point: 57 blocks of v in [0.5, 0.7072], every interval bound is negative (worst -0.0049).
- Edge lemma: interval check passes on v in [0.5, 0.51]. A control with a larger region fails as it should.
- Next: witnesses for the middle region.
E
cat > out/src/build_middle.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from verify import *
import search as S
def job(a):
    kind,v0,v1,seed=a; C=Cells(kind); cy=Cycle(C,kind); Wt,_=S.search(C,v1,seed=seed,iters=100)
    cuts=[v0]; d=5e-5; mn=9
    f=lambda v:cy.run(C.assemble(C.corners(v,*Wt)))
    n=0
    while cuts[-1]<v1:
        a=cuts[-1]; d*=1.25; 
        while True:
            b=min(v1,a+d); n+=1; sl=4*a-f(b)
            if sl>2e-9: break
            d*=.75
            if d<2e-7: return (kind,v0,v1,None,a,sl)
        d=b-a if b<v1 else d; cuts.append(b); mn=min(mn,sl)
    print(kind,v0,v1,'cells',len(cuts)-1,'evals',n,'min slack %.2e'%mn,flush=True)
    return (kind,v0,v1,cuts,Wt.astype(np.uint8),mn)
if __name__=='__main__':
    e=[.5,.501,.5025,.505,.5075,VE]; b=[VE,.515,.52,.525,.53,.535,.54,.55,.56,.57,.58,.59,.6,.61,.62,.64,.66,.68,.70,VMAX]
    jobs=[('edge',e[i],e[i+1],1) for i in range(len(e)-1)]+[('bulk',b[i],b[i+1],1) for i in range(len(b)-1)]
    with Pool(5) as p: r=p.map(job,jobs,chunksize=1)
    bad=[x for x in r if x[3] is None]; print('failed',bad)
    if not bad:
        d={}
        for i,x in enumerate(r): d['c%d'%i]=np.array(x[3]); d['w%d'%i]=x[4]; 
        z=np.load(sys.argv[1]); np.savez_compressed(sys.argv[2],nv=z['nv'],nw=z['nw'],edge=np.array([x[0]=='edge' for x in r]),**d)
E
(time timeout 580 python3 -I out/src/build_middle.py out/runs/near.npz out/certificate.npz) > out/runs/middle.log 2>&1; tail -32 out/runs/middle.log | cut -c1-200; ls -la out/certificate.npz
````

### TOOL RESULT  2026-12-23T00:41:22

````
edge 0.5075 0.51 cells 32 evals 54 min slack 1.99e-06
edge 0.5 0.501 cells 35 evals 63 min slack 8.16e-09
edge 0.505 0.5075 cells 42 evals 73 min slack 1.65e-06
edge 0.501 0.5025 cells 45 evals 80 min slack 6.97e-07
edge 0.5025 0.505 cells 59 evals 104 min slack 5.89e-07
bulk 0.515 0.52 cells 53 evals 91 min slack 1.35e-06
bulk 0.51 0.515 cells 73 evals 127 min slack 1.20e-06
bulk 0.52 0.525 cells 44 evals 74 min slack 1.73e-06
bulk 0.525 0.53 cells 37 evals 61 min slack 5.79e-06
bulk 0.53 0.535 cells 34 evals 55 min slack 2.66e-06
bulk 0.535 0.54 cells 28 evals 44 min slack 8.01e-06
bulk 0.55 0.56 cells 41 evals 66 min slack 2.11e-06
bulk 0.54 0.55 cells 51 evals 84 min slack 3.17e-06
bulk 0.56 0.57 cells 36 evals 56 min slack 1.26e-06
bulk 0.57 0.58 cells 32 evals 49 min slack 5.58e-05
bulk 0.58 0.59 cells 30 evals 45 min slack 4.89e-06
bulk 0.59 0.6 cells 28 evals 41 min slack 8.50e-05
bulk 0.61 0.62 cells 25 evals 35 min slack 1.32e-04
bulk 0.6 0.61 cells 26 evals 37 min slack 3.86e-05
bulk 0.62 0.64 cells 39 evals 59 min slack 6.05e-05
bulk 0.64 0.66 cells 37 evals 56 min slack 1.63e-04
bulk 0.7 0.7072 cells 16 evals 17 min slack 1.32e-06
bulk 0.66 0.68 cells 33 evals 48 min slack 5.99e-05
bulk 0.68 0.7 cells 31 evals 44 min slack 1.97e-04
failed []

real	0m30.931s
user	1m59.451s
sys	0m29.160s
-rw-rw-r-- 1 user user 192561 Dec 23 00:41 out/certificate.npz
````

### TOOL CALL Bash  2026-12-23T00:42:24

````
command:
cd /WORK/PC-8718; cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: all regions close
- Middle region certified in floating point on [0.5, 0.7072] (about 980 cells in v, smallest slack 8e-9).
- Found a short entropy proof that forward hypercontractivity is preserved by wirings with different local orders.
- Next: replace the floating point bounds by intervals, add random wiring tests and controls.
E
python3 - <<'E'
p='out/verify.py';s=open(p).read()
# interval corners
i=s.index("    def corners(self");j=s.index("    def assemble(self")
new='''    def corners(self,v,ty,kz,ks,kt):
        """upper bounds at the four corners of the bilinear majorant of E on each cell (interval arithmetic)"""
        IA,JA=self.I,self.J; lo,hi=self.lo,self.hi
        sg,p,q,s,t=decode(v,np.minimum(ty,1),kz,ks,kt)
        hc=ty<2; out=np.full((4,len(IA)),9.0); a,b=IA[hc],JA[hc]
        def side(i,r,x):
            r,x=I(r),I(x); pm=0.5*(I(lo[i])+I(lo[i+1])); pp=0.5*(I(hi[i])+I(hi[i+1]))
            h=I(np.where(self.pos[i],1.0,0.0))*(I(lo[i+1])-I(lo[i]))+I(np.where(self.pos[i],0.0,1.0))*(I(hi[i])-I(hi[i+1]))
            one=x.l==1.0; mone=x.l==-1.0           # (1-1)^r=0
            f=lambda y,z:I(np.where(z,0.0,y.l),np.where(z,0.0,y.h))
            u=f(ipow(I(np.where(mone,1.0,1.0))+I(np.where(mone,0.0,x.l)),r),mone); w=f(ipow(I(np.ones_like(x.l))-I(np.where(one,0.0,x.l)),r),one)
            X=pp*u+pm*w; A=ipow(X,1/r); sl=A*(u-w)*h*0.5/(r*X); return A+sl,A-sl
        A,B=side(a,p[hc],s[hc]),side(b,q[hc],t[hc]); st=I(s[hc])*I(t[hc])
        M=lambda i:I(hi[i])-I(lo[i])
        bad=(ty[hc]==1)&((A[0].l<0)|(A[1].l<0)|(B[0].l<0)|(B[1].l<0)|(p[hc]<=0)|(q[hc]<=0))
        for k,(x,y) in enumerate(((0,0),(0,1),(1,0),(1,1))):
            c=((A[x]*B[y]-1.0-M(a+x)*I(s[hc])-M(b+y)*I(t[hc]))/st).h
            out[k,hc]=np.where(bad|~np.isfinite(c),9.0,c)
            i,j=IA+x,JA+y; D=np.where(hi[i]>=lo[i],2*(lo[j]-lo[i]),2*(hi[i]-hi[j])); D=np.abs(D)*4e-16*np.array([-1,1])[:,None]+D
            out[k]=np.where(ty==2,1-D[0]+2.3e-16,np.where(ty==3,1+D[1]+2.3e-16,out[k]))
        return out
'''
s=s[:i]+new+s[j:]
s=s.replace("        self.h=d;","        self.h=d; self.pos=pos;")
i=s.index("def decode(");j=s.index("class Cells:")
s=s[:i]+'''def decode(v,ty,kz,ks,kt):
    """ty 0 forward, 1 reverse. returns sign,p,q,s,t with (p-1)(q-1)>=v^2 after rounding"""
    lz=np.where(ty==0,ZL*(kz-127.5)/127.5,-np.log(v)*(kz-127.5)/128.0)
    z=np.exp(lz); sg=np.where(ty==0,1.0,-1.0); pad=1+4e-15
    e=v*z*pad; f=v/z*pad
    p=1+sg*(e+4e-16*(1+e)); q=1+sg*(f+4e-16*(1+f))
    s=np.where(ks%128==127,1.0,np.exp(-4.5*(127-ks%128)/127.0))*np.where(ks>=128,-1.0,1.0)
    t=np.where(kt==127,1.0,np.exp(-4.5*(127-kt)/127.0))*np.sign(s)*sg
    return sg,p,q,s,t
'''+s[j:]
s=s.replace("x*(1-1e-15),y*(1+1e-15)","x*(1-2e-15),y*(1+2e-15)").replace("x-1e-15*(1+abs(x)),y+1e-15*(1+abs(y))","x-2e-15*(1+abs(x)),y+2e-15*(1+abs(y))")
s=s.replace("(w-V*u)*(w-V*u)+(1-V*V)*(u*u)","QQ").replace("q=(1-V*V)*(w*w)+(u-V*w)*(u-V*w) if False else QQ","q=(w-V*u)*(w-V*u)+(1-V*V)*(u*u)")
open(p,'w').write(s)
E
cat > out/src/time_mid.py <<'E'
import sys,os; sys.path.insert(0,'out')
from verify import *
z=np.load('out/certificate.npz'); 
def f(i): t=time.time(); r=middle_part(('edge' if z['edge'][i] else 'bulk',z['c%d'%i],z['w%d'%i])); return i,r,round(time.time()-t,1)
with Pool(5) as p: r=p.map(f,range(len(z['edge'])),chunksize=1)
print(min(x[1] for x in r),sum(x[2] for x in r)); print([(x[0],float('%.2e'%x[1]),x[2]) for x in r])
E
time python3 -I out/src/time_mid.py
````

### TOOL RESULT  2026-12-23T00:42:33

````
Exit code 1
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
           ^^^^^^^^^^^^^^^^
  File "/WORK/PC-8718/out/src/time_mid.py", line 4, in f
    def f(i): t=time.time(); r=middle_part(('edge' if z['edge'][i] else 'bulk',z['c%d'%i],z['w%d'%i])); return i,r,round(time.time()-t,1)
                                                      ~^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 245, in __getitem__
    with self.zip.open(key) as bytes:
         ^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/zipfile/__init__.py", line 1630, in open
    raise BadZipFile("Bad magic number for file header")
zipfile.BadZipFile: Bad magic number for file header
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/WORK/PC-8718/out/src/time_mid.py", line 5, in <module>
    with Pool(5) as p: r=p.map(f,range(len(z['edge'])),chunksize=1)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 367, in map
    return self._map_async(func, iterable, mapstar, chunksize).get()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 774, in get
    raise self._value
zipfile.BadZipFile: Bad magic number for file header

real	0m8.405s
user	0m33.114s
sys	0m5.978s
````

### TOOL CALL Bash  2026-12-23T00:42:37

````
command:
cd /WORK/PC-8718; sed -i "s/z=np.load('out\/certificate.npz'); /z=dict(np.load('out\/certificate.npz'))/" out/src/time_mid.py; time python3 -I out/src/time_mid.py
````

### TOOL CALL Bash  2026-12-23T00:42:39

````
command:
cd /WORK/; P=/TOOLS/read_paper.py; python3 -I $P 1108.1210 | head -40 | cut -c1-600; python3 -I $P 1108.1210 --grep "Borell" | head -20 | cut -c1-700; grep -n -i "bonami\|uniform.*bits\|1409\|Beckner" /PAPERS/1409.3665.txt | cut -c1-300 | head; sed -n '1186,1276p' /PAPERS/1409.3665.txt | grep -v '^$' | cut -c1-500 | head -50
````

### TOOL RESULT  2026-12-23T00:42:48

````
8.161821440921813e-09 48.3
[(0, 8.16e-09, 4.3), (1, 6.97e-07, 5.3), (2, 5.89e-07, 5.9), (3, 1.65e-06, 5.4), (4, 1.99e-06, 4.2), (5, 1.2e-06, 2.4), (6, 1.35e-06, 1.8), (7, 1.73e-06, 1.5), (8, 5.79e-06, 1.2), (9, 2.66e-06, 1.2), (10, 8.01e-06, 0.9), (11, 3.17e-06, 1.7), (12, 2.11e-06, 1.4), (13, 1.26e-06, 1.2), (14, 5.58e-05, 1.1), (15, 4.89e-06, 1.0), (16, 8.5e-05, 0.9), (17, 3.86e-05, 0.9), (18, 0.000132, 0.8), (19, 6.05e-05, 1.3), (20, 0.000163, 1.3), (21, 5.99e-05, 1.1), (22, 0.000197, 1.0), (23, 1.32e-06, 0.5)]

real	0m10.154s
user	0m37.631s
sys	0m10.114s
````

### TOOL RESULT  2026-12-23T00:42:50

````
cache file: /PAPERS/1108.1210.txt (2393 lines)
# On reverse hypercontractivity

arXiv:1108.1210 (fetched 2026-12-23)

## Abstract

We study the notion of reverse hypercontractivity. We show that reverse hypercontractive inequalities are implied by standard hypercontractive inequalities as well as by the modified log-Sobolev inequality. Our proof is based on a new comparison lemma for Dirichlet forms and an extension of the Strook-Varapolos inequality.

A consequence of our analysis is that {\em all} simple operators $L=Id-\E$ as well as their tensors satisfy uniform reverse hypercontractive inequalities. That is, for all $q<p<1$ and every positive valued function $f$ for $t \geq \log \frac{1-q}{1-p}$ we have $\| e^{-tL}f\|_{q} \geq \| f\|_{p}$. This should be contrasted with the case of hypercontractive inequalities for simple operators where $t$ is known to depend not only on $p$ and $q$ but also on the underlying space.

The new reverse hypercontractive inequalities established here imply new mixing and isoperimetric results for short random walks in product spaces, for certain card-shufflings, for Glauber dynamics in high-temperatures spin systems as well as for queueing processes. The inequalities further imply a quantitative Arrow impossibility theorem for general product distributions and inverse polynomial bounds in the number of players for the non-interactive correlation distillation problem with $m$-sided dice.

Full text source: arxiv html

section headings:
   15: # On reverse hypercontractivity Thanks: The first author is supported by NSF DMS
   51: ###### Abstract.
   67: ###### 2010 Mathematics Subject Classification
   70: ## 1. Introduction
   72: ### 1.1. Background
  143: ### 1.2. General setup
  199: ###### Definition 1.1 .
  210: ###### Definition 1.2 .
  217: ### 1.3. Log-Sobolev inequalities
  221: ###### Definition 1.3 .
  240: ###### Remark 1.4 .
  245: ###### Remark 1.5 .
  249: ###### Remark 1.6 .
  257: ###### Theorem 1.7 .
  262: ###### Remark 1.8 .
  271: ###### Corollary 1.9 .
  276: ### 1.4. Reverse hypercontractive estimates
  280: ###### Theorem 1.10 .
  289: ###### Corollary 1.11 .
  297: ###### Theorem 1.12 .
  307: ###### Remark 1.13 .
  313: ### 1.5. Application 1: Mixing of large sets in Markov chains
  318: ###### Theorem 1.14 .
  392: ### 1.6. Application 2: A general quantitative Arrow theorem
  106: A ‘reverse’ hypercontractivity is shortly proved and discussed in a paper by Borell [ Bor82 ] in the 80’s.
  117: As far as we know, Borell’s result was first used in a paper published more than 20 years later [ MOR+06 ] , where it is used to analyze mixing of short random walks on the discrete cube $\{0,1\}^{n}$ as well as to provide tight bounds on the Non-Interactive Correlation Distillation (NICD) problem.
  119: Motivated by generalization of applications in [ MOR+06 ] as well as by other applications that will be discussed later, we wish to extend Borell’s results to other discrete probability spaces.
  208: Following Borell [ Bor82 ] we extend the definition of duality to $p\in{\mathbb{R}}$:
  310: operator and the space $\{-1,1\}$ with the uniform measure was derived prior to ours by Borell.
  899: We will need the following auxiliary result which was previously used by Borell [ Bor82 ] .
  932: We establish an analogue of Proposition 4.1 for $p$ and $q$ below $1$, extending results of Borell, [ Bor82 ] . Now we restrict our considerations to positive functions.
 1841: C. Borell and S. Janson, Converse hypercontractivity , Séminaire
 1859: C. Borell, Positivity improving operators and hypercontractivity , Math.
3:arXiv:1409.3665 (fetched 2026-12-23)
The advantage of this corollary comparing to Corollary 2 is that computing the maximal correlation of no-signaling boxes is a much easier problem than computing their HC ribbon.
## 7 Example: isotropic boxes
Isotropic boxes are defined by
$\displaystyle\text{\rm{PR}}_{\eta}(a,b|x,y):=\begin{cases}\frac{1+\eta}{4}\qquad\
[... 5276 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:42:58

````
command:
cd /WORK/; F=/PAPERS/1108.1210.txt; sed -n '100,116p;199,216p;257,312p' $F | grep -v '^$'| cut -c1-900
````

### TOOL RESULT  2026-12-23T00:42:58

````
$t\geq t_{0}\implies\forall f:\Omega\to{\mathbb{R}},\,\,\,\|T_{t}f\|_{p}\leq\|f\|_{q}\implies t\geq t_{0}-\varepsilon.$
Moreover, $\lim_{\alpha\to 0^{+}}t_{0}(p,q,\alpha)=\infty$. This dependency on the smallest atom in space is present in many applications of hypercontractivity starting with [ Tal94 ] . We note further that the same dependency is arrived at using the exact calculation of the log-Sobolev constant
of simple operators (that is, operators of the form $T_{t}=e^{-t(Id-{\mathbb{E}}_{\mu})}$ acting on the function defined on a probability space $(\Omega,\mu)$) by Diaconis and Saloff-Coste [ DSC96 ] .
A ‘reverse’ hypercontractivity is shortly proved and discussed in a paper by Borell [ Bor82 ] in the 80’s.
This result, proven for the measure $(\Omega,\mu)=(\{0,1\},\frac{1}{2}(\delta_{0}+\delta_{1}))$, states that
(1.2)
$\|T_{t}f\|_{q}\geq\|f\|_{p},\quad\forall f:\Omega\to{\mathbb{R}}_{+},\,1>p>q,\,t\geq\frac{1}{2}\log\frac{1-q}{1-p}.$
This inequality which also tensorizes is indeed ‘reverse’ in many ways. Not only the inequality goes ‘the other way’ and
the roles of $p$ and $q$ get reversed, it is also the case that $p$ and $q$ are less than $1$ (indeed they may be negative(!); note, however, that the function $f$ has to take
positive values).
###### Definition 1.1 .
For $f\in{\mathcal{H}}$ and $p>0$ we denote by $\|f\|_{p}$ the $p$- th norm of $f$: $({\mathbb{E}}|f|^{p})^{1/p}$.
We extend the definition to $p\in{\mathbb{R}}$ and $f\in{\mathcal{H}}_{(0,\infty)}$
by setting $\|f\|_{p}=({\mathbb{E}}f^{p})^{1/p}$ for $p\neq 0$, and $\|f\|_{0}=\exp({\mathbb{E}}\log f)$.
Recall that $\|\cdot\|_{p}$ is a true norm for $p\geq 1$ but it is only a pseudo-norm (triangle inequality fails) for $p<1$ (unless $|\Omega|=1$).
It is an easy and well-known fact that for any $f\in{\mathcal{H}}_{(0,\infty)}$ the map $p\mapsto\|f\|_{p}$ is continuous and non-decreasing.
Following Borell [ Bor82 ] we extend the definition of duality to $p\in{\mathbb{R}}$:
###### Definition 1.2 .
For a number $p\in{\mathbb{R}}\setminus\{0,1\}$ we define its (Hölder) conjugate $p^{\prime}=p/(p-1)$, so that $\frac{1}{p}+\frac{1}{p^{\prime}}=1$. We also set $0^{\prime}=0$.
Note that the map $p\mapsto p^{\prime}$ is a continuous order-reversing involution on $(-\infty,1)$ and $(1,\infty)$ with fixed points $0$ and $2$.
It is worth observing that $(2-p)^{\prime}=2-p^{\prime}$ for $p\neq 1$, even though we will not make use of this fact.
###### Theorem 1.7 .
Let $0\leq q\leq p\leq 2$. Assume that $p$-logSob holds with a constant $C>0$. Then also $q$-logSob holds true
with the same constant $C$.
###### Remark 1.8 .
It has been proved in [ Bak94 , Proposition 3.1] that if $2$-logSob holds with constant $C$,
then any $p$-logSob also holds with the same constant and for $p>0$ the converse is true in case of
diffusions with invariant measure $\mu$.
Using the fact that simple operators satisfy $1$-logSob with the constant $4$ (proved in [ BT06 ] ; the proof is reproduced in our Lemma 3.5 below)
we obtain the following corollary:
###### Corollary 1.9 .
Assume that the semigroup $(T_{t})_{t\geq 0}$ is generated by $L=Id-{\mathbb{E}}$ or by a tensor of simple operators.
Then it satisfies the $r$-logSob inequality with constant $4$ for all $r\in[0,1]$.
### 1.4. Reverse hypercontractive estimates
Using Theorem 1.7 we derive the following general reverse hypercontractive bounds:
###### Theorem 1.10 .
If a symmetric Markov semigroup $(T_{t})_{t\geq 0}$ satisfies $r$-logSob with constant $C$ and $r\geq 1$ then for all
$q<p<1$ and every $f\in{\mathcal{H}}_{(0,\infty)}$ for all
$t\geq\frac{C}{4}\log\frac{1-q}{1-p}$ we have
$\|T_{t}f\|_{q}\geq\|f\|_{p}$.
Using Corollary 1.9 this implies in turn that:
###### Corollary 1.11 .
If a symmetric Markov semigroup $(T_{t})_{t\geq 0}$ has a simple generator $L=Id-{\mathbb{E}}$ or it is a tensor product of such simple semigroups,
then for all $q<p<1$ and every $f\in{\mathcal{H}}_{(0,\infty)}$ for $t\geq\log\frac{1-q}{1-p}$ we have
$\|T_{t}f
[... 736 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-23T00:42:59

````
query:
O'Donnell Analysis of Boolean Functions "reverse hypercontractivity" two-function theorem E[f(x) g(y)] >= ||f||_p ||g||_q rho-correlated (1-p)(1-q) reverse small-set expansion

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T00:42:59

````
query:
isotropic nonlocal boxes cannot be distilled proof all copies quantum region hypercontractivity 2026

mode:
extended
````

### TOOL RESULT  2026-12-23T00:43:07

````
Web search results for query: "O'Donnell Analysis of Boolean Functions "reverse hypercontractivity" two-function theorem E[f(x) g(y)] >= ||f||_p ||g||_q rho-correlated (1-p)(1-q) reverse small-set expansion"

Links: [{"title":"Analysis of Boolean Functions by Ryan ODonnell","url":"https://www.cs.cmu.edu/%7Eodonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf"},{"title":"CMU CS 21 137","url":"https://www.csd.cs.cmu.edu/sites/default/files/phd-thesis/CMU-CS-21-137.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2105.10386"},{"title":"Analysis of Boolean functions","url":"https://en.wikipedia.org/wiki/Analysis_of_Boolean_functions"},{"title":"Chernoff Bounds and Reverse Hypercontractivity on HDX","url":"https://arxiv.org/pdf/2404.10961"},{"title":"Analysis of Boolean functions","url":"https://www.wikipedia.org/wiki/Analysis_of_Boolean_functions"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1504.01506"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0503503v1"},{"title":"A spectral correlation inequality for increasing Boolean functions","url":"https://arxiv.org/pdf/2606.08958"},{"title":"Approximability and proof complexity","url":"https://arxiv.org/pdf/1211.1958"}]

The search turned up the setup for the theorem you're asking about, but not the inequality itself. The snippet that would state it was cut off.

- **Statement and source:** A 2026 arXiv paper cites a reverse two-function hypercontractivity theorem, attributed to O'Donnell's book as Exercise 10.6. Its hypotheses are 0 < p, q < 1 and 0 ≤ ρ ≤ √((1−p)(1−q)), with f and g nonnegative on the cube ({0,1}^n) ([arxiv.org/pdf/2606.08958](https://arxiv.org/pdf/2606.08958), Theorem 5). The displayed inequality is missing from the snippet, so I can't confirm the exact form you wrote, including the E[f(x)g(y)] ≥ ‖f‖_p‖g‖_q direction.
- **Book location:** The arXiv edition of O'Donnell's *Analysis of Boolean Functions* has a two-function hypercontractivity section (§9.4) and an advanced hypercontractivity chapter (Chapter 10) ([cs.cmu.edu PDF](https://www.cs.cmu.edu/%7Eodonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf)). The table of contents I saw doesn't show reverse hypercontractivity or reverse small-set expansion by name, so I couldn't confirm that the book states the result there.
- **Reverse hypercontractivity in general:** A 2024 paper on HDX describes reverse hypercontractivity as a companion inequality whose direction and exponent relation are flipped relative to the standard two-function form ([arxiv.org/pdf/2404.10961](https://arxiv.org/pdf/2404.10961)). Wikipedia's Boolean-analysis article also notes a reverse result that is "similar" to standard hypercontractivity ([Wikipedia](https://en.wikipedia.org/wiki/Analysis_of_Boolean_functions)).
- **Reverse small-set expansion:** I found no source for this term in these results.

To pin down the exact statement, check Exercise 10.6 in the book (the arXiv PDF) or the 2026 paper's Theorem 5.


````

### TOOL RESULT  2026-12-23T00:43:08

````
Web search results for query: "isotropic nonlocal boxes cannot be distilled proof all copies quantum region hypercontractivity 2026"

Links: [{"title":"Non-locality distillation as cryptographic game","url":"https://www.researchgate.net/publication/283862417_Non-locality_distillation_as_cryptographic_game"},{"title":"Non-Locality Distillation is Impossible for Isotropic Quantum Systems","url":"https://arxiv.org/pdf/1105.2513"},{"title":"An entropic approach to local realism and noncontextuality","url":"https://arxiv.org/pdf/1201.3340"},{"title":"A Limit on Non-Locality Distillation","url":"https://arxiv.org/html/0808.3317"},{"title":"Non-locality distillation and post-quantum theories with trivial communication complexity","url":"https://arxiv.org/html/0901.4070v2"},{"title":"[PC-8718] Solution: No isotropic CHSH distillation through eleven boxes for the full nonlocal interval · Issue #4320 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/4320"},{"title":"Nonlocal Games Through Communication Complexity and Quantum Cryptography","url":"https://arxiv.org/pdf/2510.09457"},{"title":"Quantum Nonlocal Boxes Exhibit Stronger Distillability","url":"https://arxiv.org/pdf/1204.4622"},{"title":"Bound non-locality and activation","url":"https://arxiv.org/pdf/1009.4207"}]

The search turned up a substantial body of prior work, but nothing that cleanly settles the "all copies, quantum region" question.

- **Two-copy result:** Isotropic nonlocal boxes cannot be distilled with two copies, per a reference to Forster, Winkler and Wolf's work, which showed that isotropic non-local boxes cannot be distilled in the case of two copies.
- **Wirings and shared randomness:** Brunner and Gisin's result (cited as [BG15] in a 2025 review) shows that isotropic boxes cannot be distilled using wirings only, and this was extended to the case where shared randomness is also allowed, showing that post-quantum isotropic boxes cannot be distilled.
- **Hypercontractivity link:** A paper on non-locality distillation as a cryptographic game introduces a maximal correlation ribbon and provides a connection between it and a known object called hypercontractivity ribbon. This is the most direct link to your hypercontractivity angle, but the snippet does not show the full argument.
- **Finite-copy bounds:** Forster's 2008 paper shows that there exists no non-locality distillation protocol where the q-PR-boxes must be isotropic, for any q in a given range and p above a stated threshold. That is a bounded-range result, not a proof for all copy numbers.
- **Unverified 2026 claim:** A GitHub issue (PC-8718) claims that for every real v in [1/2,1] and every wiring of at most eleven isotropic PR boxes, the CHSH score is at most 4v. The same entry says there is no checking program for this problem and expert review has been requested, and it explicitly notes that a larger finite wiring is not excluded. Treat it as an unreviewed, finite-copy result, not an established proof.

Bottom line: the two-copy and wiring-only impossibility results are established. A general all-copies proof for the full quantum region was not found in these results, so the hypercontractivity ribbon paper and the 2026 GitHub claim are the leads to check further.


````

### TOOL CALL Bash  2026-12-23T00:43:41

````
command:
cd /WORK/PC-8718; cat >> out/verify.py <<'E'
# ---------------------------------------------------------------- random adaptive wirings
def random_side(n,rng):
    """one party, fixed input: list of transcripts, each a dict box -> (input, output). Order and inputs adapt to outputs"""
    out=[]
    def go(left,d):
        if not left: out.append(d); return
        b=left[rng.integers(len(left))]; x=int(rng.integers(2))
        for a in(0,1): go([c for c in left if c!=b],{**d,b:(x,a)})
    go(list(range(n)),{}); return out
def joint(U,Vv,v,n):
    P=np.ones((len(U),len(Vv)))
    for i,u in enumerate(U):
        for j,w in enumerate(Vv):
            for b in range(n): P[i,j]*=(1+v*(-1)**(u[b][1]^w[b][1]^(u[b][0]&w[b][0])))/4
    return P
def wiring_test(rng,trials):
    """returns worst relative violation of the two inequalities over random wirings and random functions, and output laws"""
    worst=-9.0; laws=[]; norm=0.0
    for _ in range(trials):
        n=int(rng.integers(1,5)); v=rng.uniform(.5,.7071); A=random_side(n,rng); B=random_side(n,rng); P=joint(A,B,v,n)
        norm=max(norm,abs(P.sum()-1)); pa,pb=P.sum(1),P.sum(0)
        for _ in range(6):
            f=np.exp(rng.normal(size=len(pa))*rng.uniform(0,3)); g=np.exp(rng.normal(size=len(pb))*rng.uniform(0,3))
            nm=lambda h,w,r:(w@h**r)**(1/r)
            e=v*np.exp(rng.uniform(-2,2)); w=nm(f,pa,1+e)*nm(g,pb,1+v*v/e); worst=max(worst,(f@P@g)/w-1)
            e=v**(1+rng.uniform(-.95,.95)); w=nm(f,pa,1-e)*nm(g,pb,1-v*v/e); worst=max(worst,1-(f@P@g)/w)
        a=rng.choice([1,-1],len(pa)); b=rng.choice([1,-1],len(pb)); laws.append((v,a@pa,b@pb,a@P@b))
    return worst,norm,laws
def interp(C,U,m,n):
    i=min(max(int(np.searchsorted(-C.m,-m,side='right'))-1,0),C.N-2); j=min(max(int(np.searchsorted(-C.m,-n,side='right'))-1,0),C.N-2)
    a=(C.m[i]-m)/(C.m[i]-C.m[i+1]); b=(C.m[j]-n)/(C.m[j]-C.m[j+1])
    return (1-a)*(1-b)*U[i,j]+(1-a)*b*U[i,j+1]+a*(1-b)*U[i+1,j]+a*b*U[i+1,j+1]
def contiguous(L,lo,hi): return L[0][0]<=lo and L[-1][1]>=hi and all(x[1]==y[0] and x[0]<x[1] for x,y in zip(L[:-1],L[1:]))
def main():
    procs=int(sys.argv[1]) if len(sys.argv)>1 else 1; t0=time.time(); ok={}
    Z=dict(np.load(os.path.join(HERE,'certificate.npz'))); pool=Pool(procs) if procs>1 else None; pm=pool.map if pool else lambda f,x:list(map(f,x))
    def say(k,good,msg): ok[k]=bool(good); print('CLAIM %d: %s %s'%(k,'PASS' if good else 'FAIL',msg),flush=True)
    rng=np.random.default_rng(8718)
    w,nrm,laws=wiring_test(rng,1500)
    say(1,w<1e-11 and nrm<1e-12,'both hypercontractive inequalities survive 1500 random adaptive wirings of 1 to 4 boxes with unequal local orders (worst relative violation %.1e). The proof is in proof.md'%w)
    ev=[(.5+.002*i,.5+.002*(i+1)) for i in range(5)]; ev[-1]=(ev[-1][0],VE); ev=[(a,b) for a,b in zip([.5]+[x[1] for x in ev[:-1]],[x[1] for x in ev])]
    E=[edge_check(*x) for x in ev]; d0=nodes('edge')[1]
    say(2,min(min(e[:3]) for e in E)>0 and contiguous(ev,.5,VE) and np.exp(-WE**2)>d0*(1+1e-9),'edge lemma on v in [0.5,0.51], events of probability at most %.0e: smallest margin %.3f over %d cells'%(d0,min(e[0] for e in E),sum(e[3] for e in E)))
    nb=[(a,b,k,w[0],w[1],w[2]) for (a,b,k),w in zip(Z['nv'],Z['nw'])]; r=pm(near_block,nb)
    say(3,max(r)<0 and contiguous([x[:2] for x in nb],.5,1/S2+1e-9),'near the isotropic point (all biases at most %.2f): %d blocks of v, largest upper bound of (E-bound - target)/r^2 is %.4f'%(R0,len(nb),max(r)))
    K=len(Z['edge']); jobs=[('edge' if Z['edge'][i] else 'bulk',Z['c%d'%i],Z['w%d'%i]) for i in range(K)]; mid=pm(middle_part,jobs)
    cells=[(a,b) for j in jobs for a,b in zip(j[1][:-1],j[1][1:])]
    grids=all((j[0]!='edge') or j[1][-1]<=VE for j in jobs)
    say(4,min(mid)>1e-12 and contiguous(cells,.5,1/S2+1e-9) and grids,'middle region: %d cells of v, S <= 4v with smallest slack %.2e'%(len(cells),min(mid)))
    # soundness of the majorant: real wirings and high precision values stay below it
    bad=0; gap=9.0; cache={}
    for v,m,n,e in laws:
        k=next(i for i,(a,b) in enumerate(cells) if a<=v<=b); 
        if k not in cache:
            q=0
            for j in jobs:
                if k<q+len(j[1])-1: break
                q+=len(j[1])-1
            C=Cells(j[0]); cache[k]=(C,C.assemble(C.corners(cells[k][1],*[x.astype(np.int64) for x in j[2]])))
        C,U=cache[k]; g=interp(C,U,m,n)-e; gap=min(gap,g); bad+=g<-1e-12; g=interp(C,U,m,-n)+e; gap=min(gap,g); bad+=g<-1e-12
    say(5,all(ok.values()) and bad==0,'S <= 4v on [1/2,1/sqrt2] for every number of boxes: the three regions cover all biases and all v. Majorant above all %d sampled wirings (smallest gap %.1e)'%(len(laws),gap))
    # negative controls
    c1=edge_check(.5,.502,W0=3.2)[0]<0
    j=jobs[1]; T=j[2].astype(np.int64).copy(); T[0]=np.where(T[0]==1,2,T[0]); c2=middle_part((j[0],j[1][:2],T))<0
    b=list(nb[0]); b[2]=0.0; c3=near_block(tuple(b))>0
    T=jobs[1][2]; c4=middle_part(('edge',np.array([.49,.5025]),T))<0
    print('CONTROL edge lemma with a region that is too large fails:',c1); print('CONTROL middle region without the reverse tests fails:',c2)
    print('CONTROL near region with a wrong coefficient fails:',c3); print('CONTROL one v cell that is too wide fails:',c4)
    good=all(ok.values()) and c1 and c2 and c3 and c4 and len(ok)==5
    print('ALL PASS' if good else 'NOT ALL PASS','time %.0f s, numpy %s'%(time.time()-t0,np.__version__)); sys.exit(0 if good else 1)
if __name__=='__main__': main()
E
cd out; time python3 -I verify.py 5; ls
````

### TOOL CALL Bash  2026-12-23T00:43:51

````
command:
cd /WORK/PC-8718; cat > out/src/independent_check.py <<'E'
"""Independent spot check with mpmath (40 digits), written from the formulas only: at random points inside random cells the
bilinear majorant must be at least the exact test value, and the maximum over 4-cycles is recomputed by brute force."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import mpmath as mp; from verify import *
mp.mp.dps=40; Z=dict(np.load(os.path.join(HERE,'certificate.npz'))); rng=np.random.default_rng(int(sys.argv[1])); worst=9; cnt=0; two=9
def nm(r,s,m): return (((1+m)*(1+s)**r+(1-m)*(1-s)**r)/2)**(1/r)
for i in rng.permutation(len(Z['edge'])):
    kind='edge' if Z['edge'][i] else 'bulk'; C=Cells(kind); T=Z['w%d'%i].astype(np.int64); cu=Z['c%d'%i]; v=float(cu[1+rng.integers(len(cu)-1)])
    c=C.corners(v,*T); sg,p,q,s,t=decode(v,np.minimum(T[0],1),*T[1:])
    for k in rng.integers(0,len(C.I),150):
        a,b=rng.random(2); I0,J0=C.I[k],C.J[k]; la=lambda I_,x:mp.mpf(float(C.lo[I_]))*(1-x)+mp.mpf(float(C.lo[I_+1]))*x
        # exact P(-1) from the accurate side
        def m_(I_,x):
            if C.pos[I_]: return 1-2*la(I_,mp.mpf(x))
            return -1+2*(mp.mpf(float(C.hi[I_]))*(1-mp.mpf(x))+mp.mpf(float(C.hi[I_+1]))*mp.mpf(x))
        m,n=m_(I0,a),m_(J0,b)
        bil=(1-a)*(1-b)*c[0,k]+(1-a)*b*c[1,k]+a*(1-b)*c[2,k]+a*b*c[3,k]
        if T[0,k]==2: val=1-m+n
        elif T[0,k]==3: val=1+m-n
        else:
            P,Q,s_,t_=[mp.mpf(float(z[k])) for z in(p,q,s,t)]
            assert (P-1)*(Q-1)>=mp.mpf(v)**2 and (P>1)==(Q>1) and ((s_*t_>0)==(P>1)) and P>0 and Q>0
            val=(nm(P,s_,m)*nm(Q,t_,n)-1-m*s_-n*t_)/(s_*t_)
        worst=min(worst,float(bil-val)); cnt+=1
    # brute force over random node quadruples outside the excluded set
    U=C.assemble(c); L,tab=allowed_table(classes(C.N,C.n,kind,C.m),kind); nc=[L.index(x) for x in classes(C.N,C.n,kind,C.m)]
    w=rng.integers(0,C.N,(200000,4)); cl=np.array(nc)[w]; TB=np.zeros((len(L),)*4,bool)
    for z,b_ in tab.items(): TB[z]=b_
    w=w[TB[tuple(cl.T)]]; S=U[w[:,0],w[:,2]]+U[w[:,0],w[:,3]]+U[w[:,1],w[:,2]]+U[w[:,1],C.N-1-w[:,3]]
    two=min(two,Cycle(C,kind).run(U)-S.max())
print('points',cnt,'min(majorant - exact) %.3e'%worst,' cycle maximum minus sampled maximum, smallest %.3e'%two)
E
for i in 1 2 3 4; do echo $i; done | OMP_NUM_THREADS=1 xargs -P4 -L1 python3 -I out/src/independent_check.py
````

### TOOL RESULT  2026-12-23T00:44:00

````
CLAIM 1: PASS both hypercontractive inequalities survive 1500 random adaptive wirings of 1 to 4 boxes with unequal local orders (worst relative violation -6.9e-07). The proof is in proof.md
CLAIM 2: PASS edge lemma on v in [0.5,0.51], events of probability at most 1e-08: smallest margin 1.030 over 217855 cells
CLAIM 3: PASS near the isotropic point (all biases at most 0.08): 57 blocks of v, largest upper bound of (E-bound - target)/r^2 is -0.0049
CLAIM 4: PASS middle region: 907 cells of v, S <= 4v with smallest slack 8.16e-09
CLAIM 5: PASS S <= 4v on [1/2,1/sqrt2] for every number of boxes: the three regions cover all biases and all v. Majorant above all 1500 sampled wirings (smallest gap 1.1e-16)
CONTROL edge lemma with a region that is too large fails: True
CONTROL middle region without the reverse tests fails: True
CONTROL near region with a wrong coefficient fails: True
CONTROL one v cell that is too wide fails: True
ALL PASS time 19 s, numpy 2.3.4

real	0m19.669s
user	0m56.802s
sys	0m11.716s
__pycache__
certificate.npz
log.md
runs
sources.md
src
verify.py
````

### TOOL RESULT  2026-12-23T00:44:03

````
points 3600 min(majorant - exact) 1.740e-16  cycle maximum minus sampled maximum, smallest 2.718e-05
points 3600 min(majorant - exact) 1.065e-16  cycle maximum minus sampled maximum, smallest 8.575e-05
points 3600 min(majorant - exact) 1.631e-16  cycle maximum minus sampled maximum, smallest 5.344e-05
points 3600 min(majorant - exact) 1.150e-16  cycle maximum minus sampled maximum, smallest 1.270e-04
````

### TOOL CALL Bash  2026-12-23T00:46:08

````
command:
cd /WORK/PC-8718; export OMP_NUM_THREADS=1
rm -rf out/__pycache__ out/src/__pycache__ out/src/diag.py out/src/time_mid.py out/runs/psi
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?") &
python3 -I /TOOLS/list_issues.py PC-8718 | cut -c1-200
for i in 11 12 13; do python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1 & done
cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: full check program passes
- verify.py uses interval arithmetic for the edge lemma, the near region and the middle region. All five claims pass and all four controls fail as intended.
- Independent check with mpmath at 40 digits (src/independent_check.py) finds the majorant above the exact test values at every sampled point.
- Halfway public issue search: only issue #4320 is listed on this problem.
E
cat > out/proof.md <<'E'
# Isotropic boxes cannot be distilled in the quantum range, for any number of copies

## 1. Statement

Inputs and outputs are bits, written as signs when convenient. The isotropic box is P_v(a,b|x,y) = (1 + v (-1)^(a+b+xy))/4. The CHSH score of a box q is S(q) = E_00 + E_01 + E_10 - E_11, where E_xy is the expectation of the product of the two output signs. So S(P_v) = 4v.

A wiring of n boxes lets each party use its n box ends in an order, and with inputs, that may depend on its own input and its own earlier outputs. No communication is allowed. Shared and local randomness are allowed, and an output is required on every run.

**Theorem.** Let 1/2 <= v <= 1/sqrt2 and let n be any finite number. Every two-input, two-output box obtained from n copies of P_v by a wiring with shared randomness has S <= 4v.

One copy attains 4v, so the bound is exact. With Theorem 10 of Beigi and Gohari (arXiv:1409.3665), which covers 1/sqrt2 <= v < 1 (and v = 1 is trivial), the bound S <= 4v holds for all v in [1/2,1]. The answer to the problem is no.

The proof has an analytic part (Sections 2 to 5) and three finite checks done by `verify.py` with interval arithmetic (Sections 5 to 7). The checks evaluate listed test functions. They do not search.

**Reduction.** S is linear in the box. A box made with randomness is a mixture of boxes made by deterministic wirings, so it is enough to bound deterministic wirings. We may assume each party uses each of its n box ends exactly once, by appending unused boxes with input 0 and ignoring the outputs.

## 2. Two inequalities for one box

Norms are ||f||_r = (E f^r)^(1/r) for nonnegative f and r > 0. Let (a,b) be uniform signs with E[ab] = v.

- (F) If p,q > 1 and (p-1)(q-1) >= v^2, then E[f(a)g(b)] <= ||f||_p ||g||_q for all f,g >= 0. This is the Bonami-Beckner inequality in two-function form.
- (R) If 0 < p,q < 1 and (1-p)(1-q) >= v^2, then E[f(a)g(b)] >= ||f||_p ||g||_q for all f,g >= 0. This is Borell's reverse inequality. In the form quoted as (1.2) in arXiv:1108.1210 it reads ||T g||_Q >= ||g||_q for Q < q < 1 when the noise operator T has correlation v with v^2 <= (1-q)/(1-Q). Take Q = p/(p-1), so 1-Q = 1/(1-p), and combine it with the reverse Hoelder inequality E[f Tg] >= ||f||_p ||Tg||_Q.

Flipping the sign of b gives the same statements for correlation -v. So (F) and (R) hold for the output pair of P_v at each of its four input pairs.

**Entropic forms.** D is relative entropy. Let P be one of the four output laws of P_v with v < 1, which has full support, and let u be the uniform law on a bit.

- (F') For every law r on pairs, D(r||P) >= D(r_A||u)/p + D(r_B||u)/q. Proof. Put f = (r_A/u)^(1/p) and g = (r_B/u)^(1/q). Then ||f||_p = ||g||_q = 1. By the Gibbs variational principle E_r[log f + log g] - D(r||P) <= log E_P[fg] <= 0, and E_r[log f + log g] is the right side of (F').
- (R') For all laws r_A, r_B on a bit there is a coupling C of them with D(C||P) <= D(r_A||u)/p + D(r_B||u)/q. Proof. The minimum of D(C||P) over couplings is a convex program with linear constraints and it is finite, since P has full support. By duality it equals the supremum over functions phi, psi of E_{r_A} phi + E_{r_B} psi - log E_P[exp(phi+psi)]. By (R) with f = exp(phi), g = exp(psi), log E_P[exp(phi+psi)] >= (1/p) log E_u[exp(p phi)] + (1/q) log E_u[exp(q psi)]. By the Gibbs principle this is at least E_{r_A} phi - D(r_A||u)/p + E_{r_B} psi - D(r_B||u)/q. So the supremum is at most the right side of (R').

## 3. Both inequalities survive every wiring

Fix a deterministic wiring and the outer inputs x,y. Let U be Alice's full transcript (all her outputs) and W Bob's. For a box i let T_i be Alice's history just before she uses box i, and S_i Bob's history just before he uses it. T_i determines her input x_i and the position of box i in her order. The orders of the two parties can be different and can depend on outputs. The law of the transcripts is p(u,w) = prod_i P(a_i,b_i | x_i(T_i), y_i(S_i)).

**Lemma 1.** For each i let C_i(a,b|t,s) be probability laws on pairs, defined for every history t at which Alice uses box i and every history s at which Bob uses it. Assume no signaling: the sum over b is alpha_i(a|t), independent of s, and the sum over a is beta_i(b|s), independent of t. Then r(u,w) = prod_i C_i(a_i,b_i|T_i,S_i) is a probability law. Its marginals are prod_i alpha_i(a_i|T_i) and prod_i beta_i(b_i|S_i). Given T_i = t and S_i = s (when this has positive probability), the pair (a_i,b_i) has law C_i(.|t,s).

*Proof.* For partial histories t of Alice and s of Bob, let A(t) and B(s) be the sets of boxes used. Let F(t,s) be the product of C_i over i in both sets, of alpha_i(a_i|T_i) over i in A(t) only, and of beta_i(b_i|S_i) over i in B(s) only. We claim that the sum of r over all completions of (t,s) is F(t,s). We use induction on the number of remaining steps of both parties. With no steps left it is the definition of r. If t is incomplete, let j be Alice's next box. The sum over completions is the sum over a_j of F(ta_j,s). If j is in B(s), the factor beta_j(b_j|S_j) of F(t,s) has been replaced by C_j(a_j,b_j|t,S_j), and the sum over a_j gives beta_j back. If j is not in B(s), the new factor alpha_j(a_j|t) sums to 1. If t is complete and s is not, the argument is the same with the parties exchanged. This proves the claim. Empty t and s give total mass 1. A complete t with empty s gives the marginal of U, and similarly for W. If t and s are histories just before box i, then F(ta_i,sb_i) = F(t,s) C_i(a_i,b_i|t,s), which is the last statement. QED

**Lemma 2 (forward).** Let p,q > 1 with v^2 <= (p-1)(q-1) <= 1. Then E[f(U)g(W)] <= ||f(U)||_p ||g(W)||_q for all f,g >= 0.

*Proof.* Put lam = 1/p and mu = 1/q. Then lam, mu are in (0,1), and lam + mu >= 1 because (p-1)(q-1) <= 1. We first show, for every law r of (U,W) that is absolutely continuous with respect to p,

D(r||p) >= lam D(r_U||p_U) + mu D(r_W||p_W).   (1)

All entropies below are taken under r. T_i determines the position of box i in Alice's order, so the chain rule along her order gives H(U) = sum_i H(A_i|T_i). In the same way H(W) = sum_i H(B_i|S_i) and H(W|U) = sum_i H(B_i|S_i,U). Let D_i, D_i^A, D_i^B be the averages over (T_i,S_i) of the relative entropies of the conditional laws of (A_i,B_i), A_i, B_i given (T_i,S_i) with respect to the laws of the box at inputs (x_i,y_i). Writing out the logarithms,

- D(r||p) = sum_i D_i + sum_i H(A_iB_i|T_iS_i) - H(UW),
- D(r_U||p_U) = sum_i D_i^A - sum_i I(A_i;S_i|T_i),
- D(r_W||p_W) = sum_i D_i^B - sum_i I(B_i;T_i|S_i).

By (F'), D_i >= lam D_i^A + mu D_i^B. So the left side of (1) minus the right side is at least

G(lam,mu) = sum_i H(A_iB_i|T_iS_i) - H(UW) + lam sum_i I(A_i;S_i|T_i) + mu sum_i I(B_i;T_i|S_i).

G is affine and nondecreasing in lam and mu, so for lam + mu >= 1 it is at least its minimum on the segment lam + mu = 1, hence at least min(G(1,0),G(0,1)). Now

G(1,0) = sum_i [H(A_i|T_i) + H(B_i|A_iT_iS_i)] - H(U) - H(W|U) = sum_i [H(B_i|A_iT_iS_i) - H(B_i|S_iU)] >= 0,

because U determines A_i and T_i. By symmetry G(0,1) >= 0. This proves (1).

Let f,g be positive and let r be the law with density f(U)g(W)/E[fg] with respect to p. Then log E[fg] = E_r log f + E_r log g - D(r||p) <= lam (E_r log f^p - D(r_U||p_U)) + mu (E_r log g^q - D(r_W||p_W)) <= lam log E[f^p] + mu log E[g^q]. The last step is the Gibbs principle. Nonnegative f,g follow by continuity. QED

(Lemma 2 is the case of isotropic boxes of Theorem 3 of arXiv:1409.3665. The proof above is included so that the argument is complete.)

**Lemma 3 (reverse).** Let 0 < p,q < 1 with (1-p)(1-q) >= v^2. Then E[f(U)g(W)] >= ||f(U)||_p ||g(W)||_q for all f,g >= 0.

*Proof.* By continuity let f,g > 0. Let r_U have density f^p/E[f^p] with respect to p_U and let r_W have density g^q/E[g^q] with respect to p_W. For histories t and s at which box i is used, let C_i(.|t,s) be the coupling from (R') of the conditional laws r_U(a_i|T_i=t) and r_W(b_i|S_i=s), for the box law at inputs x_i(t), y_i(s). Its marginals are r_U(a_i|t) and r_W(b_i|s), so the family is no-signaling. By Lemma 1 the product r is a coupling of r_U and r_W, and (a_i,b_i) has law C_i(.|t,s) given (T_i,S_i) = (t,s). So D(r||p) is the sum over i of the averages of D(C_i(.|T_i,S_i)||P(.|x_i,y_i)). By (R') and the chain rule along each party's own order, D(r||p) <= D(r_U||p_U)/p + D(r_W||p_W)/q. The Gibbs principle gives

log E[fg] >= E_r log f + E_r log g - D(r||p) >= (1/p)(E_{r_U} log f^p - D(r_U||p_U)) + (1/q)(E_{r_W} log g^q - D(r_W||p_W)) = (1/p) log E[f^p] + (1/q) log E[g^q]. QED

The final outputs are functions of U and of W, so the output pair of the wiring at each x,y satisfies the same two inequalities.

## 4. Four numbers and a cycle

Let q be the output box of a deterministic wiring. By no signaling, m_x = E[a|x] and n_y = E[b|y] are well defined. For a pair of signs with means m,n and E[ab] = E, take f = 1+sa and g = 1+tb with s,t in [-1,1]. Then E[fg] = 1 + ms + nt + E st. Put N_r(s;m) = ((1+m)/2 (1+s)^r + (1-m)/2 (1-s)^r)^(1/r). Lemmas 2 and 3 give

E <= B(m,n) := (N_p(s;m) N_q(t;n) - 1 - ms - nt)/(st)   (2)

in the forward case (p,q > 1, (p-1)(q-1) >= v^2, st > 0) and in the reverse case (0 < p,q < 1, (1-p)(1-q) >= v^2, st < 0). In (F) the condition (p-1)(q-1) <= 1 can be dropped. If it fails, lower p to the value with (p-1)(q-1) = 1 and use that ||f||_p increases with p. Positivity of the probabilities gives

E <= 1 - |m - n|.   (3)

Let Psi_v(m,n) be the infimum of all these upper bounds. Then Psi_v(m,n) = Psi_v(n,m) = Psi_v(-m,-n), and Psi_v is nondecreasing in v. Apply this to the three pairs (x,y) != (1,1), and to the pair (1,1) after flipping Bob's sign. This gives

S <= Psi_v(m_0,n_0) + Psi_v(m_0,n_1) + Psi_v(m_1,n_0) + Psi_v(m_1,-n_1).   (4)

It remains to bound a function of four real numbers. The number of boxes n no longer appears. The set [-1,1]^4 is covered by three regions.

## 5. Region near the local edges (v in [1/2, 0.51])

**Symmetry.** Four choices of a pair (x*,y*) and two choices of sign give eight charts. In a chart, after relabeling, the scores are written with a_x = P(A_x=-1), b_y = P(B_y=-1), P_xy = P(A_x=-1,B_y=-1), where the first three terms of S have sign + and the (1,1) term has sign -. Then S - 2 = 4(P_00 + P_01 + P_10 - P_11 - a_0 - b_0). The relabelings flip outputs and exchange inputs, and they keep S and all inequalities above.

**Lemma 4 (edge lemma).** Let v be in [1/2,0.51]. Let a_0,a_1,b_0,b_1 be in [0,1/2] and min(a_0,b_0) <= 1e-8. If the four pairs satisfy the inequalities of Lemmas 2 and 3, then S <= 2.

*Proof.* If a_0 = 0 then P_00 = P_01 = 0 and P_10 <= b_0. If b_0 = 0 the argument is the same. If a_1 = 0 or b_1 = 0 then P_11 = 0, one of P_10, P_01 is 0, and the other two terms are bounded by a_0 and b_0. So let all four be positive. Put g = 1/(1-v^2), u = sqrt(ln 1/a_0), w = sqrt(ln 1/b_0), A = sqrt(ln 1/a_1), B = sqrt(ln 1/b_1), C = sqrt(ln 1/(1-b_1)), D = sqrt(ln 1/(1-a_1)) and L = sqrt(ln 2). Then u,w,A,B >= L and 0 < C,D <= L. Also max(u,w) >= 4.29, since exp(-4.29^2) > 1e-8.

*Set bounds.* Let two events have probabilities exp(-X^2), exp(-Y^2) with X,Y > 0, and let Q be the probability of both.

- (i) If Y > vX and X > vY then Q <= exp(-g(X^2+Y^2-2vXY)). Use (F) with indicators and p-1 = v(Y-vX)/(X-vY), q-1 = v^2/(p-1). Then X^2/p = gX(X-vY) and Y^2/q = gY(Y-vX). The exponent equals X^2 + g(Y-vX)^2 and also Y^2 + g(X-vY)^2.
- (ii) Always Q <= min(exp(-X^2),exp(-Y^2)).
- (iii) Q >= exp(-g(X^2+Y^2+2vXY)). Use (R) with 1-p = v(Y+vX)/(X+vY) and 1-q = v^2/(1-p). Then X^2/p = gX(X+vY) and Y^2/q = gY(Y+vX). The exponent equals X^2 + g(Y+vX)^2.

(For (F), the remark after (2) covers all p,q used.)

Put L_01 = a_0 - P_01 = P(A_0=-1,B_1=+1) and L_10 = b_0 - P_10. We must show P_00 <= L_01 + L_10 + P_11. Assume the contrary. Then P_00 > L_01, P_00 > L_10 and P_00 > P_11. By symmetry let w >= u, so w >= 4.29.

*Step 1: w < 2vu + C and u < 2vw + D.* The second holds because 2v >= 1, D > 0 and w >= u. Suppose w >= 2vu + C. By (iii), L_01 >= a_0 exp(-g(C+vu)^2). If u > vw, then w - vu >= C + vu > 0 and (i) gives P_00 <= a_0 exp(-g(w-vu)^2) <= L_01, a contradiction. If u <= vw, then P_00 <= exp(-w^2), and it is enough that w^2 - u^2 >= g(C+vu)^2. For u >= 0.9 we have u(1/v - 2v) >= 0.9 x 0.9407 > L >= C, so w_0 = u/v satisfies w_0 - vu >= vu + C. Since w >= w_0, w^2 - u^2 >= u^2/v^2 - u^2 = g(w_0-vu)^2 >= g(C+vu)^2. For u < 0.9 the left side is at least 18.4 - 0.81 and the right side is at most 1.352 x (0.833+0.459)^2 < 2.3. Both cases give a contradiction.

*Step 2: bounds on A and B.* Now w < 2vu + L, so u > (w-L)/(2v). This is larger than vw, because w(1-2v^2) >= 4.29 x 0.4798 > L. Also w >= u > vu. So (i) applies to P_00. Put e_a = exp(-g(w-vu)^2) and e_b = exp(-g(u-vw)^2), so P_00 <= a_0 e_a and P_00 <= b_0 e_b. Put

beta = vu + sqrt(-ln(1-e_a)/g),  alpha = vw + sqrt(-ln(1-e_b)/g).

The check below shows beta <= u/v and alpha <= w/v. Suppose B >= beta. If B < u/v, (i) gives P_01 <= a_0 exp(-g(B-vu)^2) <= a_0 exp(-g(beta-vu)^2) = a_0(1-e_a). If B >= u/v, then P_01 <= exp(-B^2) <= a_0 exp(u^2-u^2/v^2) = a_0 exp(-g(u/v-vu)^2) <= a_0(1-e_a). In both cases L_01 >= a_0 e_a >= P_00, a contradiction. So B < beta, and in the same way A < alpha.

*Step 3.* By (iii), P_11 >= exp(-g(alpha^2+beta^2+2v alpha beta)). So P_11 >= P_00, the final contradiction, if

z := u^2 + w^2 - 2vuw - (alpha^2 + beta^2 + 2v alpha beta) >= 0.   (5)

*Check of (5) and of beta <= u/v, alpha <= w/v, for 4.29 <= w <= 9, u <= w, w < 2vu + L.* `verify.py` covers this set by cells of side 0.01 in (u,w) and five intervals of v, and evaluates everything in interval arithmetic. The smallest lower bound of z is above 1.03.

*Proof for w >= 9.* Here u > (9-0.8326)/1.02 > 8. First w - vu >= 0.49w > 4.4. Next u - vw > u(1-2v^2) - vL > 0.4798 x 8 - 0.425 > 3.41. So e_a and e_b are at most exp(-(4/3) x 3.41^2) < 2e-7. The two square roots in alpha and beta are therefore at most eta = 6e-4, by -ln(1-x) <= 2x and 1/g <= 3/4. Hence beta < u/v and alpha < w/v. Expanding, z >= (1-v^2)(u^2+w^2) - 2v(1+v^2)uw - 2 eta v(1+v)(u+w) - 2(1+v) eta^2. Since 2uw <= u^2+w^2 and 1-v-v^2-v^3 > 0.097 on [1/2,0.51], z >= 0.097(u^2+w^2) - 0.001(u+w) - 2e-6 > 0. QED

## 6. Region near the isotropic point (all biases at most 0.08)

**Lemma 5.** Let v be in [1/2,0.7072]. There is a number k = k(v) with

Psi_v(m,n) <= v + k (mn - (m^2+n^2)/(2 sqrt2)) for |m|,|n| <= 0.08.   (6)

*Consequence.* Sum (6) over the four terms of (4). The products give k(m_0n_0+m_0n_1+m_1n_0-m_1n_1) <= k sqrt2 |m||n| <= (k/sqrt2)(|m|^2+|n|^2), where |m|, |n| are the lengths of (m_0,m_1), (n_0,n_1), since the matrix with rows (1,1), (1,-1) has norm sqrt2. Every k used is positive. Each square occurs twice, so the squares give -(k/sqrt2)(|m|^2+|n|^2). So S <= 4v when all four biases are at most 0.08.

*Proof of (6).* By symmetry write m = r cos(phi), n = r sin(phi) with |phi| <= pi/4 and 0 <= r <= 0.08 sqrt2. Let sg = +1 (forward) or -1 (reverse), z > 0, sigma != 0, and take p = 1 + sg v z, q = 1 + sg v/z, s = r sigma/sqrt(z), t = sg r sigma sqrt(z). Then (p-1)(q-1) = v^2 and st = sg r^2 sigma^2, and the constraints of (2) hold as soon as vz < 1 and v/z < 1 in the reverse case. The numerator N(r) of (2) is analytic in r. It is even, because N_r(-s;-m) = N_r(s;m). Its r^2 coefficient is sg v sigma^2. So for r > 0

(B(m,n) - v)/r^2 = c_4 + c_6 r^2 + c_8(xi) r^4, for some xi in [0,r],

where c_4, c_6 are the Taylor coefficients of N at 0 and c_8(xi) is the order 8 Taylor coefficient at xi, all divided by sg sigma^2. A direct expansion gives, with mu = cos(phi) and nu = sin(phi),

c_4 = mu nu - v/2 + v(1-v^2)(z+1/z) sigma^2/12 - (v sigma/3) [ mu (sg v sqrt(z) - 1/sqrt(z)) + nu (v/sqrt(z) - sg sqrt(z)) ].

The certificate lists 57 blocks of v that cover [1/2,0.7072], a value k for each block, and (sg,z,sigma) for each of 158 blocks of phi. `verify.py` bounds c_4 on subcells and c_6, c_8 on blocks. The power series are computed in interval arithmetic, with xi in 24 pieces of [0,0.08 sqrt2]. It confirms that c_4 + c_6 r^2 + c_8 r^4 - k(mu nu - 1/(2 sqrt2)) < 0 in every cell. The largest upper bound is below -0.0048. For r = 0 use the same tests with r replaced by a small number and m = n = 0. They give E <= v in the limit. QED

## 7. The remaining region

**Lemma 6 (bilinear majorant).** Fix a test (p,q,s,t) and a cell [m',m''] x [n',n'']. Let l_A and l_B be the tangent lines of N_p(s;.) and N_q(t;.) at the cell midpoints. In the reverse case assume that l_A and l_B are nonnegative on the cell. Then the bilinear function M(m,n) = (l_A(m) l_B(n) - 1 - ms - nt)/(st) is at least B(m,n) on the cell.

*Proof.* N_r(s;m) is the power 1/r of a nonnegative affine function of m. It is concave for r > 1 and convex for 0 < r < 1. In the forward case 0 <= N <= l for both factors and st > 0. In the reverse case 0 <= l <= N for both factors and st < 0. QED

The two bounds 1-m+n and 1+m-n from (3) are also bilinear.

**Lemma 7 (the maximum is at nodes).** Take a grid on [-1,1], symmetric about 0, and one bilinear majorant on each cell, chosen symmetrically under (m,n) -> (n,m) and (m,n) -> (-m,-n). Let U(i,j) be the largest value at node (i,j) of the majorants of the cells that contain it. On a product of four grid intervals, the right side of (4) is at most the maximum over its 16 corners of U(m_0,n_0) + U(m_0,n_1) + U(m_1,n_0) + U(m_1,-n_1).

*Proof.* On the product the sum of the four bilinear majorants is affine in each of m_0, m_1, n_0, n_1 separately. So its maximum is at a corner, where each term is at most U. QED

**The check.** The grid is geometric near m = +-1 and has steps between 0.005 and 0.02 inside. For v <= 0.51 the first interval is P(-1) in [0,1e-8]. The node at its inner end is stored twice, once for each neighbouring interval, so that values from the end cells do not leak into boxes that do not contain them. A product of four intervals is skipped only in two cases: all four intervals lie in [-0.08,0.08] (Section 6), or v <= 0.51 and in one of the eight charts all four intervals lie in the halves required by Lemma 4 with one of the two intervals for x*, y* equal to the end interval (Section 5). The interval [1/2,0.7072] is divided into 907 cells [v_1,v_2]. On each cell the tests satisfy (p-1)(q-1) >= v_2^2, so they are valid for every v <= v_2. `verify.py` evaluates the majorants at the listed tests in interval arithmetic and finds the maximum over all remaining corners exactly, by maximizing over m_0 and m_1 separately for each (n_0,n_1). In every cell the maximum is at most 4v_1, with slack at least 8e-9. So S <= 4v there.

## 8. Conclusion

For v in [1/2,1/sqrt2] every point (m_0,m_1,n_0,n_1) of [-1,1]^4 lies in one of the three regions, and S <= 4v in each of them. This proves the theorem. QED

## 9. Remarks

- **Arithmetic.** Interval bounds are double precision numbers widened after each operation. The program assumes that the numpy functions exp and log have relative error below 2e-15 (for log, absolute error below 2e-15(1+|log|)), and sin and cos have error below 1e-15. The accuracy of these library functions is an assumption, not part of the proof. A separate program (`src/independent_check.py`) compares the majorants with 40-digit values at random points.
- **Why the reverse inequality is needed.** Forward tests alone do not close the middle region near v = 1/2. The control in `verify.py` shows this for the listed tests, and a grid scan (`src/psi_scan.cpp`) suggests it for all forward tests. This is a numerical observation.
- **What is not covered.** The theorem is about isotropic boxes, wirings, and CHSH. It says nothing about distillation of other boxes, or about protocols with communication.
E
wait; cat out/check_output.txt; tail -qn1 out/runs/independent_1*.log; python3 - <<'E'
import numpy as np
z=np.load('/WORK/PC-8718/out/certificate.npz'); print('kappa min',z['nv'][:,2].min(), z['nv'].shape,z['nw'].shape)
import numpy as np
v=np.linspace(.5,.51,101); print((1-v-v**2-v**3).min(), (1/v-2*v).min(), np.exp(-4.29**2))
E
````

### TOOL RESULT  2026-12-23T00:47:09

````
#4320 by QingyunQian, 2026-12-20T16:48:14Z, labels type:solution,no-checker,accepted
  [PC-8718] Solution: No isotropic CHSH distillation through eleven boxes for the full nonlocal interval
  Result: For every real $v\in[1/2,1]$ and every wiring of at most eleven isotropic PR boxes, including adaptive local orders and shared randomness, the CHSH score is at most $4v$. Using one box attai

1 issue(s) name PC-8718
exit 0
[1]   Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" )
[2]   Done                    python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1
[3]-  Done                    python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1
[4]+  Done                    python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1
CLAIM 1: PASS both hypercontractive inequalities survive 1500 random adaptive wirings of 1 to 4 boxes with unequal local orders (worst relative violation -6.9e-07). The proof is in proof.md
CLAIM 2: PASS edge lemma on v in [0.5,0.51], events of probability at most 1e-08: smallest margin 1.030 over 217855 cells
CLAIM 3: PASS near the isotropic point (all biases at most 0.08): 57 blocks of v, largest upper bound of (E-bound - target)/r^2 is -0.0049
CLAIM 4: PASS middle region: 907 cells of v, S <= 4v with smallest slack 8.16e-09
CLAIM 5: PASS S <= 4v on [1/2,1/sqrt2] for every number of boxes: the three regions cover all biases and all v. Majorant above all 1500 sampled wirings (smallest gap 1.1e-16)
CONTROL edge lemma with a region that is too large fails: True
CONTROL middle region without the reverse tests fails: True
CONTROL near region with a wrong coefficient fails: True
CONTROL one v cell that is too wide fails: True
ALL PASS time 60 s, numpy 2.3.4
points 3600 min(majorant - exact) 1.599e-16  cycle maximum minus sampled maximum, smallest 1.315e-04
points 3600 min(majorant - exact) 1.338e-16  cycle maximum minus sampled maximum, smallest 8.069e-05
points 3600 min(majorant - exact) 1.566e-16  cycle maximum minus sampled maximum, smallest 3.758e-05
kappa min 1.3756310136638914 (57, 3) (57, 3, 158)
0.09724899999999997 0.9407843137254901 1.016718967379723e-08
````

### TOOL CALL Bash  2026-12-23T00:47:41

````
command:
cd /WORK/PC-8718; export OMP_NUM_THREADS=1
python3 - <<'E'
import json
p='out/verify.py';s=open(p).read()
a="say(3,max(r)<0 and "; assert a in s
s=s.replace(a,"say(3,max(r)<0 and min(x[2] for x in nb)>0 and "); open(p,'w').write(s)
p='out/proof.md';s=open(p).read()
a="in the forward case (p,q > 1, (p-1)(q-1) >= v^2, st > 0)"; assert a in s
s=s.replace(a,"in the forward case (p,q > 1, v^2 <= (p-1)(q-1) <= 1, st > 0)")
a=" In (F) the condition (p-1)(q-1) <= 1 can be dropped. If it fails, lower p to the value with (p-1)(q-1) = 1 and use that ||f||_p increases with p."; assert a in s
s=s.replace(a,"")
a="(For (F), the remark after (2) covers all p,q used.)\n\n"; assert a in s
s=s.replace(a,"(In (i) and (iii) the product (p-1)(q-1) equals v^2, which is below 1.)\n\n")
s=s.replace("Every k used is positive.","Every k used is positive, which `verify.py` checks.")
open(p,'w').write(s)
open('out/README.md','w').write('''# PC-8718: isotropic boxes cannot be distilled in the quantum range

**Result.** For every v in [1/2, 1/sqrt2], every finite number n of copies of the isotropic box P_v, and every adaptive wiring with shared randomness, the output box has CHSH score S <= 4v. One copy attains 4v. So the answer to the question is no. With Theorem 10 of Beigi and Gohari (arXiv:1409.3665) for v >= 1/sqrt2, the bound holds on all of [1/2,1].

**Idea.** Hypercontractivity (Bonami, Beckner) and reverse hypercontractivity (Borell) both survive every wiring of any number of boxes, also when the two parties use the boxes in different orders. They bound each output correlation by a function of the two output biases. The number of copies drops out, and a maximum over four real numbers remains. That maximum is 4v.

## Claims

1. Both inequalities are preserved by every deterministic wiring of n copies of P_v (proof.md, Lemmas 1 to 3). `verify.py` tests this on random wirings with unequal orders.
2. Edge lemma: for v in [0.5,0.51] a box near a local edge that satisfies the inequalities has S <= 2 (Lemma 4, interval check plus a proof for the tail).
3. If all four output biases are at most 0.08, then S <= 4v for v in [0.5,0.7072] (Lemma 5, interval power series).
4. In the remaining region S <= 4v, on 907 cells that cover v in [0.5,0.7072] (Lemmas 6 and 7, interval arithmetic with listed test functions).
5. Theorem: S <= 4v for all v in [1/2,1/sqrt2] and all n. The regions of claims 2 to 4 cover everything.

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy and `certificate.npz`, runs in about one minute on one core, and exits 0 only if all claims pass and all four negative controls fail as they should. `python3 -I verify.py 5` uses five processes. The output is in `check_output.txt`.

The certificate lists test functions only. The check evaluates them and does not repeat the search. To rebuild it: `python3 -I src/near_search.py runs/near.npz`, then `python3 -I src/build_middle.py runs/near.npz certificate.npz`. `src/independent_check.py SEED` compares the bounds with 40-digit arithmetic at random points.

## Closest earlier results

- Beigi and Gohari, arXiv:1409.3665, Theorem 10: all n with shared randomness, only for v >= 1/sqrt2. Section 8 leaves [1/2,1/sqrt2] for future work. New here: the whole range below 1/sqrt2, and the use of the reverse inequality.
- Issue #4320: S <= 4v for all v in [1/2,1], but only for n <= 11. New here: every n.
- Dukaric and Wolf, arXiv:0808.3317, Theorem 2: a cap for all n in the quantum range that is strictly above 4v inside the interval.
- arXiv:1108.0537 claimed the statement and was withdrawn by its author. Nothing here relies on it.

## Limits and what stays open

- The proof is computer assisted. It assumes that the numpy functions exp, log, sin and cos have the accuracy stated in proof.md, Section 9.
- The two-point inequalities of Bonami-Beckner and Borell are cited, not proved here.
- Distillation of boxes that are not isotropic is not addressed. A short proof without a computer is open.
''')
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -1 check_output.txt) &
python3 -I /TOOLS/list_issues.py PC-8718 | cut -c1-150
wait; rm -rf out/__pycache__ out/src/__pycache__; gcc --version | head -1; ls -la out out/src out/runs | awk '{print $5,$9}'; cat out/sources.md | cut -c1-160
````

### TOOL CALL WebSearch  2026-12-23T00:47:41

````
query:
"reverse hypercontractivity" nonlocal boxes wirings CHSH isotropic "distillation" impossibility below Tsirelson bound arbitrary number of copies

mode:
extended
````

### TOOL RESULT  2026-12-23T00:48:45

````
#4320 by QingyunQian, 2026-12-20T16:48:14Z, labels type:solution,no-checker,accepted
  [PC-8718] Solution: No isotropic CHSH distillation through eleven boxes for the full nonlocal interval
  Result: For every real $v\in[1/2,1]$ and every wiring of at most eleven isotropic PR boxes, including adaptive local orders and shared randomness, t

1 issue(s) name PC-8718
exit 0
ALL PASS time 63 s, numpy 2.3.4
[1]+  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -1 check_output.txt )
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
 
 
4096 .
4096 ..
3074 README.md
192561 certificate.npz
968 check_output.txt
3635 log.md
19682 proof.md
4096 runs
2303 sources.md
4096 src
18980 verify.py
 
 
 
4096 .
4096 ..
101 independent_11.log
101 independent_12.log
101 independent_13.log
1320 middle.log
7093 near.npz
 
 
 
4096 .
4096 ..
1417 build_middle.py
1558 edge_scan.py
1101 edge_scan2.py
2259 independent_check.py
1977 near_search.py
2177 psi_scan.cpp
2106 search.py
# Sources opened

- https://arxiv.org/abs/1409.3665 (Beigi, Gohari): abstract, introduction, Definitions 1 and 2, Theorems 1, 3, 9 and 10, Lemma 5, Corollary 5, Section 8. Gives 
- https://arxiv.org/abs/1105.1357 (Forster): abstract, headings and the start of Section IV. Gives the finite-copy bound method.
- https://arxiv.org/abs/1303.2849 (Bell nonlocality review): Section V.2, distillation paragraph. States that a full proof is still missing.
- https://arxivlens.com/PaperView/Details/isotropic-non-locality-cannot-be-distilled-5535-286782 (mirror page of arXiv:1108.0537): withdrawal notice and abstrac
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4320: text of the earlier accepted result through eleven copies, read from a local copy.

## Added by the prior-work search

- https://arxiv.org/abs/0808.3317 (Dukaric, Wolf): Theorem 2 and Corollary 1. All-copies cap on distillation in the quantum range, and existence of infinitely m
- https://arxiv.org/abs/1402.2850 (closed sets of correlations): Conjecture 1 and the discussion after it. States the conjecture and notes that no undistillable
- https://arxiv.org/abs/2310.16386: Theorem 3 and the paragraph before it. Some isotropic quantum boxes cannot reach the Tsirelson point.
- https://arxiv.org/abs/2503.03754v1: Section 4, Theorem 5. Phi-ribbons are monotone under wirings.
- https://arxiv.org/abs/2611.02392: Theorem 2.1 and conclusion. Sharp mutual information bound in terms of s* for binary pairs.
- https://arxiv.org/abs/1505.00769: abstract and introduction. Hypercontractivity against maximal correlation in non-interactive simulation.
- https://arxiv.org/abs/1903.09289: passages on isotropic lines. Distillation in quantum voids.
- https://arxiv.org/abs/2510.09457: passage on isotropic boxes. Cites only the post-quantum result with shared randomness.
- https://arxiv.org/abs/1108.0537 and https://arxiv.org/abs/1105.2513: abstract pages. Both withdrawn by the author.
- https://people.eecs.berkeley.edu/~ananth/2011+/Anantharam_Gohari_Kamath_Nair_HCBoolean_Allerton2013.pdf: Conjecture 4, skimmed.
- https://zenodo.org/records/24425650: description only. Two copies, restricted wirings.
````

### TOOL RESULT  2026-12-23T00:48:53

````
Web search results for query: ""reverse hypercontractivity" nonlocal boxes wirings CHSH isotropic "distillation" impossibility below Tsirelson bound arbitrary number of copies"

Links: [{"title":"ETH Library Distillation and units of nonlocality Doctoral Thesis Author(s):","url":"https://www.research-collection.ethz.ch/server/api/core/bitstreams/[id]/content"},{"title":"Distilling Nonlocality in Quantum Correlations","url":"https://arxiv.org/html/2208.13976"},{"title":"Closed sets of nonlocal correlations","url":"https://static1.squarespace.com/static/54563869e4b07b34ee649b68/t/54cfcd8ae4b04d4fe176108b/1422904714172/100.+PhysRevA.80.062107.pdf"},{"title":"[0901.4070] Non-locality distillation and post-quantum theories with trivial communication complexity","url":"https://arxiv-vanity.com/papers/0901.4070"},{"title":"arXiv:1009.4207v1 [quant-ph] 21 Sep 2010 Bound non-locality and activation","url":"https://arxiv.org/pdf/1009.4207"},{"title":"Bound non-locality and activation","url":"https://arxiv.org/html/1009.4207"},{"title":"Nonlocality Distillation for High-Dimensional System","url":"https://arxiv.org/pdf/1202.4054"},{"title":"Closed sets of non-local correlations","url":"https://arxiv.org/pdf/0908.1496"},{"title":"Nonlocal Boxes and Communication Complexity","url":"https://pierre-botteron.github.io/Articles/2022-06-MSc-Thesis.pdf"}]

I ran one search. None of the results mention reverse hypercontractivity, and none contain an impossibility result for distilling isotropic CHSH boxes below the Tsirelson bound across arbitrarily many copies. The closest material covers related distillation and bound-nonlocality questions.

- **Isotropic boxes and bound nonlocality:** A 2010 paper on bound non-locality reports that some boxes cannot be distilled, although N copies of P contain a strictly larger amount of non-locality than a single copy. It also treats isotropic boxes at the Tsirelson value and asks whether bound non-locality can survive in the limit N→∞. The paper says that for one such box, it is actually bound non-local in the asymptotic limit.
- **Distillation limits:** Earlier protocols can distil non-locality only up to CHSH=3, and therefore do not allow one to reach the bound B_(cc). A two-copy protocol is described as optimal for two-copy distillation, and the same paper says the protocol is optimal for deterministic two copy distillation (with classical wirings).
- **Asymptotic distillation to PR:** For a class of correlated nonlocal boxes, in the asymptotic limit, all boxes are distilled to the maximally non-local PR box. This is a different setting from the isotropic-box question.
- **Tsirelson gain:** One paper reports that starting with a quantum correlation with arbitrarily small CHSH nonlocality OR-AND wiring can yield Tsirelson gain up to (≈)39.75%.

For the reverse hypercontractivity angle, a more specialized search, such as "reverse hypercontractivity Bell nonlocality", would be needed.


````

## ASSISTANT  2026-12-23T00:48:56

The ETH thesis in those results wasn't read in the earlier search, and it could contain an all-copies claim. I'll check it before finalising.

### TOOL CALL Bash  2026-12-23T00:48:58

````
command:
cd /WORK/PC-8718; mkdir -p dl/eth; curl -sL -m 60 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/eth/a.pdf "https://www.research-collection.ethz.ch/server/api/core/bitstreams/[id]/content"; file dl/eth/a.pdf | cut -c1-80; timeout 100 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/eth/a.txt dl/eth/a.pdf 2>/dev/null; wc dl/eth/a.txt; grep -v '^ *$' dl/eth/a.txt | head -20 | cut -c1-120; grep -n -i "isotropic\|conjectur\|arbitrar.*number of\|any number of\|impossib" dl/eth/a.txt | sed 's/  */ /g' | cut -c1-190 | head -60
````

### TOOL RESULT  2026-12-23T00:49:03

````
dl/eth/a.pdf: PDF document, version 1.6
  4717  31952 339251 dl/eth/a.txt
                                                           ETH Library
    Distillation and units of nonlocality
       Doctoral Thesis
       Author(s):
       Forster, Manuel
       Publication date:
       2012
       Permanent link:
       https://doi.org/https://doi.org/10.3929/ethz-a-007139871
       Rights / license:
       In Copyright - Non-Commercial Use Permitted
       This page was generated automatically upon download from the ETH Zurich Research Collection.
       For more information, please consult the Terms of use.
      Diss. ETH No. 20152
             Distillation and Units
                  of Nonlocality
                 Adissertation submitted to
                     ETHZURICH
                     for the degree of
                    Doctor of Sciences
grep: dl/eth/a.txt: binary file matches
89: eral (multipartite) case. This extension is shown to be impossible when
152: 2.5.4 Isotropic Systems . . . . . . . . . . . . . . . . . . . . 24
171: 4.2.1 Isotropic Case . . . . . . . . . . . . . . . . . . . . . . 47
249: the impossibility to be used for transmitting a signal faster than with the
311: by the impossibility of instantaneous signal transmission alone [PR94].
318: tion of information causality – a generalized form of the impossibility
330: such super-strong correlations remain impossible in any future physical
346: ﬁeld. As another example consider the belief of a few cryptologists in the impossibility of
433: of isotropic systems (see Corollary 4.1). Its value can be computed ex-
438: exemplary isotropic instances and hints on possible applications of the
467: to use nonadaptive protocols then such an extension is impossible (see
738: an arbitrary number of independent rounds, the simulated system S is as
1092: 2.5.4 Isotropic Systems
1093: Aparticularly interesting class of systems in N are called isotropic5. To
1122: of isotropic systems.
1123: 5Isotropic, from the Greek iso (equal) and tropos (direction), means uniform in all ori-
1127: Deﬁnition 2.31. A system is called isotropic if can be decomposed into a
1129: Anisotropic system is, for example, obtained by any superposition of
1139: Example1. As an example, we can deﬁne a family of isotropic systems
1148: Obviously, isotropic systems need not be nonlocal. For the family de-
1151: to see that the local isotropic systems of this family are within the bound-
1163: Figure 2.6: An isotropic system P in matrix form. As its name suggests
1167: Nonlocal isotropic systems are interesting because for any system in
1168: thebinarynonsignalingpolytope,thereisaconversiontoanisotropicsys-
1171: specialpropertyofisotropicsystemswillbeimportantinPartIwherewe
1205: There are several known impossibility results on nonlocality distillation.
1213: an isotropic system cannot be distilled [Sho09]. Fifth, Dukaric and Wolf
1214: prove that there exist inﬁnitely many isotropic quantum systems which
1216: tillability of all isotropic systems, which are theoretically measurable on
1288: Hence, P is an isotropic system (see Deﬁnition 2.31). Furthermore, we
````

### TOOL CALL Bash  2026-12-23T00:49:06

````
command:
cd /WORK/PC-8718; sed -n '1203,1232p' dl/eth/a.txt | sed 's/  */ /g'; grep -a -n -i "isotropic" dl/eth/a.txt | awk -F: '$1>1290' | sed 's/  */ /g' | cut -c1-170 | head -60
````

### TOOL RESULT  2026-12-23T00:49:06

````
30 Chapter 3. Distilling CHSH Nonlocality
 Related Work
 There are several known impossibility results on nonlocality distillation.
 First, it is not possible to create nonlocality from locality, that is, to pass
 one of Bell’s linear bounds [Bel64]. Second, there exists no nonlocality
 distillation which can pass Tsirelson’s bound [Tsi80] if the nonlocal sys-
 temscantheoretically be simulated in quantum mechanics. Third, a sim-
 ple inductive argument demonstrates that a system which exhibits the
 maximalpossible CHSHviolation cannot be obtained from weaker ones.
 Fourth, it has been shown recently that the CHSH value of two copies of
 an isotropic system cannot be distilled [Sho09]. Fifth, Dukaric and Wolf
 prove that there exist inﬁnitely many isotropic quantum systems which
 are not distillable [DW08]. In the same work it is shown that the dis-
 tillability of all isotropic systems, which are theoretically measurable on
 quantumstates, is at most very limited.
 OurContribution
 We explicitly construct the ﬁrst simulation protocol that increases the
 CHSH value of shared copies of a weakly nonlocal system (see Theo-
 rem 3.1). Our distillation protocol is deterministic, that is, it requires
 no shared random variable, and it is nonadaptive. As a resource, we
 introduce a class of two-parameter systems of which some members can
 be distilled using our protocol. We show that the distillable region in-
 cludes systems which are theoretically obtainable by measurements on
 quantum states (see Theorem 3.2). Furthermore, we analyze and illus-
 trate our distillation protocol based on the ﬁxed points of its parameter
 mapping and their stability properties. Motivated by the possibility of
 distilling the CHSHvalueweproposeanalternativenonlocalitymeasure
 that is meaningful when more than one copy of a nonlocal correlation
 is available as a resource. These positive results on nonlocality distilla-
 tion havebeenpublishedinajointworkwithSeverinWinklerandStefan
1795: of any nonlocal isotropic system [Sho09] and that distilling isotropic sys-
1798: cannot be a conversion from inﬁnitely many isotropic quantum systems
1805: isotropicsystems. Isotropicsystemsareanimportantspecialcasebecause
1838: boundsonthedistillable CHSH nonlocality of isotropic systems deﬁned
1870: isotropic system (see Corollary 4.1). It relies on a recursive optimization
1873: tocols for distilling the nonlocality of isotropic systems. Solved with a
1879: isotropic systems and found that, for these instances, our bounds rule
1881: howtoextendisotropicboundstothegeneralcase(seeCorollary4.2and
1981: isotropic system (see Deﬁnition 2.31) and generalize this result to arbi-
1983: 4.2.1 Isotropic Case
2082: Theorem4.1. Let P ∈ N be any isotropic system and suppose integers n > 0
2123: input into the ﬁrst system. h always exists since isotropic systems have
2267: of an isotropic system and output functions f;g : {0;1}n−1 → {0;1} we
2294: of an isotropic system and output functions f;g : {0;1}n−1 → {0;1} we
2319: tillable nonlocality of isotropic systems:
2320: Corollary 4.1. Let P be an isotropic system; then we have
2341: BoundingD(n;P)foranisotropicsystemP byCorollary4.1yieldsan
2347: Fromtheboundtodistillablenonlocalityofisotropicresourcesystemswe
2353: where P ∈ N shall be isotropic and minimize NL(P) under the constraint
2370: protocol on n isotropic systems P that achieves the same.
2373: ﬁndingtheleastnonlocalisotropicsystemP,suchthatP canbeobtained
2395: thenonlocalisotropicsystemsP := P withtheCHSHvalueNL(P )=
2401: AreIsotropic SystemsDistillable?
2402: Isotropic systems are special when it comes to distillation because any
2403: system can be turned into an isotropic system while preserving nonlocal-
2405: of isotropic systems cannot be distilled.
2407: Conjecture1. For all isotropic P ∈ N , we have D(∞;P) = NL(P).
2410: Wolf[DW08],showingthatinﬁnitelymanyexamplesofisotropicsystems
2412: tocol. In gen
[... 2203 more characters cut ...]
````

## ASSISTANT  2026-12-23T00:49:09

Forster's thesis only states the claim as an open conjecture (Conjecture 1), so the new result settles that conjecture. Writing the final result file, sources and log.

### TOOL CALL Bash  2026-12-23T00:49:28

````
command:
cd /WORK/PC-8718; cat >> out/sources.md <<'E'

## Added while proving the theorem

- https://arxiv.org/abs/1108.1210 (Mossel, Oleszkiewicz, Sen, On reverse hypercontractivity): equation (1.2), Definitions 1.1 and 1.2, Remark 1.13. Gives Borell's sharp reverse inequality for uniform bits, for nonnegative functions.
- https://arxiv.org/abs/1409.3665 (Beigi, Gohari), read again: Lemmas 2 and 3, Theorem 3 and its proof, Section 7 with Theorem 10, Section 8. Forward monotonicity under wirings, and the range left for future work.
- https://cqi.inf.usi.ch/publications/ITW2015-Brassard-Salwey-Wolf.pdf (Brassard, Salwey, Wolf, Non-Locality Distillation as Cryptographic Game): introduction. States that a complementary impossibility theorem for the quantum region "is still due".
- https://doi.org/10.3929/ethz-a-007139871 (Forster, Distillation and units of nonlocality, ETH thesis 2012): Sections 3 and 4.2. Conjecture 1 states that isotropic boxes cannot be distilled for any number of copies. Only partial results are given there.
E
cat >> out/README.md <<'E'

The statement is Conjecture 1 of M. Forster's thesis (ETH Zurich, 2012). Brassard, Salwey and Wolf (ITW 2015) write that an impossibility theorem for the quantum region "is still due".
E
cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: final checks
- Added the check that k is positive. verify.py passes on one core in about one minute.
- Public issue search repeated: only issue #4320 (n <= 11) is listed. Fresh web searches found no proof for all n in the quantum range and no use of reverse hypercontractivity for wirings.
- Read the related parts of Forster's thesis (2012). It states the claim as Conjecture 1.
- Result: full solution.
E
python3 - <<'E'
import json,re
r={[setup field],"claim":"full solution",
"title":"Isotropic boxes cannot be distilled: S <= 4v for all v in [1/2,1/sqrt2] and any number of copies",
"open_part":"The whole question: whether finitely many copies of P_v with 1/2 < v < 1/sqrt2 can be wired, with shared randomness, into a box with S > 4v. The answer is no for every v and every finite number of copies.",
"builds_on":"None. Issue #4320 proves the case of at most eleven copies by a different method and is not used.",
"result":"For every $v$ in $[1/2,1/\\sqrt{2}]$, every finite $n$ and every adaptive wiring of $n$ copies of $P_v$ with shared randomness, the output box satisfies $S \\le 4v$. One copy attains $4v$, so the answer to the question is no. The proof shows that both hypercontractivity and Borell's reverse hypercontractivity for the box survive every wiring, also when the two parties use the boxes in different orders. These inequalities bound each output correlation by a function of the two output biases, so the number of copies drops out and a maximum over four real numbers remains. That maximum is $4v$. It is certified in three regions: an edge lemma for $v \\le 0.51$, an interval power series for biases at most 0.08, and a grid of 907 cells in $v$ with listed test functions and interval arithmetic. The smallest slack on the grid is above $8 \\times 10^{-9}$. Together with Theorem 10 of Beigi and Gohari for $v \\ge 1/\\sqrt{2}$, the bound holds on all of $[1/2,1]$.",
"checker_note":"verify.py (numpy, about one minute on one core) re-evaluates the listed test functions in interval arithmetic without any search, tests the wiring lemmas on 1500 random wirings, and runs four negative controls. A separate 40-digit check at random points agrees.",
"sources":["Beigi, Gohari, arXiv:1409.3665, https://arxiv.org/abs/1409.3665, Theorems 3 and 10, Section 8 (range left open)",
"Mossel, Oleszkiewicz, Sen, arXiv:1108.1210, https://arxiv.org/abs/1108.1210, equation (1.2), Borell's reverse inequality for uniform bits",
"Dukaric, Wolf, arXiv:0808.3317, https://arxiv.org/abs/0808.3317, Theorem 2, cap for all n in the quantum range",
"Forster, arXiv:1105.1357, https://arxiv.org/abs/1105.1357, finite-copy bounds",
"Forster, Distillation and units of nonlocality, ETH thesis 2012, https://doi.org/10.3929/ethz-a-007139871, Conjecture 1",
"Brassard, Salwey, Wolf, Non-Locality Distillation as Cryptographic Game, ITW 2015, https://cqi.inf.usi.ch/publications/ITW2015-Brassard-Salwey-Wolf.pdf, statement that the quantum region is open",
"Brunner et al., Bell nonlocality, arXiv:1303.2849, https://arxiv.org/abs/1303.2849, Section V.2",
"Dukaric, arXiv:1108.0537, https://arxiv.org/abs/1108.0537, withdrawn claim, not used",
"Issue #4320, https://github.com/OpenRSI-Foundation/physics-commons/issues/4320, bound for at most eleven copies"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1 (exploration and spot checks), gcc 11.4.0 (exploration)",
"notes":["Method: forward and reverse hypercontractivity are preserved by wirings, then a certified maximum over four output biases.",
"Hypotheses: identical isotropic boxes, any finite number, deterministic or random adaptive wirings, shared randomness, no communication.",
"Closest earlier result: arXiv:1409.3665, Theorem 10, all n but only v >= 1/sqrt2. New: the whole range below 1/sqrt2.",
"Issue #4320 covers all v but only n <= 11. New: every finite n.",
"Computer assisted: the interval check assumes the stated accuracy of the numpy functions exp, log, sin and cos. The Bonami-Beckner and Borell inequalities are cited.",
"Open: boxes that are not isotropic, and a short proof without a computer."],[setup field]}
json.dump(r,open('out/summary.json','w'),indent=1); print(len(r['title']))
for f in('README.md','proof.md','log.md','sources.md','summary.json'):
    s=open('out/'+f).read(); print(f,'semicolons',[s[max(0,m.start()-25):m.end()+5] for m in re.finditer(';',s)][:12], re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]',s))
E
grep -n "/DISK\|[account name]" -r out --include=* -I | head; sed -i 's/ (`N_r(s;m)`)//' out/proof.md; head -12 out/log.md
````

### TOOL RESULT  2026-12-23T00:49:28

````
96
README.md semicolons [] []
proof.md semicolons ['sum_i D_i^A - sum_i I(A_i;S_i|T', 'sum_i D_i^B - sum_i I(B_i;T_i|S', '- H(UW) + lam sum_i I(A_i;S_i|T', 'S_i|T_i) + mu sum_i I(B_i;T_i|S', 'ms + nt + E st. Put N_r(s;m) = ', 've\n\nE <= B(m,n) := (N_p(s;m) N_', 'B(m,n) := (N_p(s;m) N_q(t;n) - ', 't is even, because N_r(-s;-m) =', 'ecause N_r(-s;-m) = N_r(s;m). I', 'he tangent lines of N_p(s;.) an', 'nes of N_p(s;.) and N_q(t;.) at', 'the cell.\n\n*Proof.* N_r(s;m) is'] []
log.md semicolons [] []
sources.md semicolons [] []
summary.json semicolons [] []
# Log

## 2026-12-23 00:19:54 UTC: preparation
- Read the problem entry, the earlier accepted issue #4320 and the key passages of the sources.
- Found that arXiv:1108.0537, which claimed the full result, is withdrawn.
- Tested numerically whether the parameter s* excludes distillation below 1/sqrt2. It appears to for v at or above about 0.514. It fails close to v = 1/2. The search is heuristic and proves nothing yet.
- Adding the symmetric point of the hypercontractivity ribbon helps at v = 0.508 but still fails at 0.503 and 0.5001.
- Decision: attempt a proof by the hypercontractivity ribbon.

## 2026-12-23 00:23:14 UTC: prior-work search
- Searched the physics and information theory literature, the works citing arXiv:1409.3665 and the public issues. Found no proof of the full statement or of any named v below 1/sqrt2 for all n with shared randomness.
- Found an all-copies cap in arXiv:0808.3317 (Theorem 2) that must be cited. It is weaker than no gain.
````

### TOOL CALL Bash  2026-12-23T00:49:32

````
command:
cd /WORK/PC-8718; python3 - <<'E'
import re
p='out/proof.md';s=open(p).read()
s=re.sub(r'I\((A_i|B_i);',r'I(\1:',s); s=re.sub(r'(N_[rpq]\((?:-?[st]));',r'\1,',s)
open(p,'w').write(s); print(s.count(';'))
E
tail -1 out/check_output.txt; ls out; find out -name __pycache__
````

### TOOL RESULT  2026-12-23T00:49:32

````
0
ALL PASS time 63 s, numpy 2.3.4
README.md
certificate.npz
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-23T00:49:34

Done.

## USER  2026-12-23T00:58:53

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T00:58:56

````
command:
cd /WORK/PC-8718; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la --time-sort=yes . out 2>/dev/null | head -40
````

### TOOL RESULT  2026-12-23T00:58:56

````
Wed Dec 23 00:58:56 UTC 2026
  39 1163 6664 notes_review.md
[setup line removed]
Closest earlier result: Beigi and Gohari, arXiv:1409.3665, Theorem 10 (all n, shared randomness, only v >= 1/sqrt2) and Section 8 (range [1/2, 1/sqrt2] left for future work). Below 1/sqrt2 for all n only the weaker cap of Dukaric and Wolf, arXiv:0808.3317, Theorem 2. Issue #4320 covers n <= 11 only.
[setup line removed]

## Summary

The submission claims S <= 4v for every wiring of any number of isotropic boxes with 1/2 <= v <= 1/sqrt2. This answers the stated question (answer no) in the stated model: adaptive local inputs and orders, shared randomness, an output on every run. The claim type "full solution" is right. I found no fatal problem. The checker passes when I run it. My own code reproduces each lemma on small cases. I found no public proof. The proof is computer assisted and I did not audit every line of the interval code, so some risk remains (see "Not checked").

## What I checked, with my own numbers

1. Statement. Same box, same CHSH expression, same range of v. Shared randomness is handled by linearity of S (a mixture of deterministic wirings). This is sound for a bound on S. It also explains why the remark in arXiv:1409.3665, Section 8, that the ribbon alone fails with common randomness, is not an obstacle here.
2. Lemmas 2 and 3 (forward and reverse inequality survive wirings). Read line by line. The entropic forms (F') and (R') and the coupling argument are correct as far as I can see. Own test (`ref/t1.py`): 120 random adaptive wirings of 1 to 3 boxes with different local orders, v in [0.5, 0.71], extremal f, g found by alternating optimisation on the sharp ribbon. Largest forward ratio 0.999999967 (needs <= 1). Smallest reverse ratio 1.000000021 (needs >= 1). Control with the ribbon shrunk by a factor 0.9: forward 1.0427, reverse 0.9382, so the test detects a wrong ribbon.
3. Formula (2) and the reverse sign convention. Rederived by hand. Correct.
4. Lemma 4 (edge). Bounds (i) and (iii) rederived by hand (exponents and the conditions p,q > 1 or < 1). Own grid for z in (5) at v = 0.5, 0.505, 0.51, step 0.01: minimum 1.1876 (the checker's interval lower bound is 1.030). No cell violates beta <= u/v or alpha <= w/v. Direct sampling of the conclusion from (i) to (iii) alone: 399998 points with min(a_0,b_0) <= 1e-8 down to 1e-60, worst log of (upper bound of P_00) over (lower bound of L_01 + L_10 + P_11) is -2.28 (needs <= 0).
5. Lemma 5. The c_4 formula agrees with a 40-digit numerical extrapolation at 40 random tests, largest difference 7.8e-16. The step from (6) to S <= 4v (norm sqrt2 of the CHSH matrix) is correct. The symmetry reduction to |phi| <= pi/4 is correct.
6. Lemmas 6 and 7. Concavity and convexity signs are right. The sum is affine in each of the four biases, so the corner argument holds.
7. Middle region, independent recomputation (`ref/t2.py`, `ref/t3.py`). I computed Psi_v by my own minimisation over all tests (grid plus Nelder-Mead, final value in 40 digits), not from the certificate. On a 47 x 47 grid of biases the maximum of the right side of (4) is 4v, attained at zero biases, for v = 0.5, 0.505, 0.52, 0.6, 0.7071. With some bias at least 0.25 the maxima are 2.000000, 2.014790, 2.071634, 2.375352, 2.776426 (the value 2 at v = 0.5 is at the deterministic corners). On a finer grid of step 0.02 in [-0.2, 0.2]^4 the largest value of the sum minus 4v away from the origin is -1.1e-4, -2.2e-4, -3.4e-4, -6.8e-4 for v = 0.5, 0.55, 0.6, 0.7071. These are pointwise numbers, not a proof, and they agree with the claim.
8. Checker. Ran `python3 -I verify.py` in a copy: all five claims PASS, four controls True, 63 s. The output equals `check_output.txt` line by line (same margins 1.030, -0.0049, 8.16e-09). The code evaluates listed tests and does no search. The exclusion logic for the edge charts matches Lemma 4 (three plus signs force the fourth sign, and one of the two starred intervals must be the end interval). The node at bias 
[... 2717 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:59:08

````
command:
cd /WORK/PC-8718; export OMP_NUM_THREADS=1
cat > code/gap.py <<'E'
import sys; sys.path.insert(0,'out')
from verify import *
from collections import Counter
Z=dict(np.load('out/certificate.npz')); rng=np.random.default_rng(8718); _,_,laws=wiring_test(rng,1500)
jobs=[('edge' if Z['edge'][i] else 'bulk',Z['c%d'%i],Z['w%d'%i]) for i in range(len(Z['edge']))]
cache={}; R=[]
for v,m,n,e in laws:
    ji=next(i for i,j in enumerate(jobs) if j[1][0]<=v<=j[1][-1]); j=jobs[ji]; k=next(i for i in range(len(j[1])-1) if j[1][i]<=v<=j[1][i+1])
    if (ji,k) not in cache: C=Cells(j[0]); cache[ji,k]=(C,C.assemble(C.corners(j[1][k+1],*[x.astype(np.int64) for x in j[2]])))
    C,U=cache[ji,k]
    for s in(1,-1): R.append((interp(C,U,m,s*n)-s*e,m,s*n,s*e,v))
R.sort(); print(len(R)); 
for r in R[:6]: print(['%.4g'%x for x in r])
con=lambda r:abs(abs(r[1])-1)<1e-12 or abs(abs(r[2])-1)<1e-12
zero=lambda r:abs(r[1])<1e-12 and abs(r[2])<1e-12
print('tight<1e-12:',Counter(('const' if con(r) else 'zero' if zero(r) else 'other') for r in R if r[0]<1e-12))
for nm,f in(('constant output',con),('zero bias',lambda r:zero(r) and not con(r)),('other',lambda r:not con(r) and not zero(r))): x=[r for r in R if f(r)]; print(nm,len(x),x[0] if x else None)
E
python3 -I code/gap.py; rm -rf out/__pycache__
P=/TOOLS/read_paper.py
python3 -I $P 2310.16386 --lines 196-206 | cut -c1-1500
grep -n -A12 "To prove Conjecture 1 for other values" /PAPERS/1409.3665.txt | cut -c1-900
grep -n -A8 "Following Borell" /PAPERS/1108.1210.txt | cut -c1-400; sed -n '893,960p' /PAPERS/1108.1210.txt | grep -v '^$' | cut -c1-500
````

### TOOL CALL WebSearch  2026-12-23T00:59:09

````
query:
Beigi Nair "reverse hypercontractivity" equivalent characterization relative entropy information measures Phi-entropic Brascamp-Lieb arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T00:59:09

````
query:
reverse Brascamp-Lieb inequality entropic duality coupling relative entropy "reverse hypercontractivity" Liu Courtade Cuff Verdu forward-reverse arXiv

mode:
standard
````

### TOOL RESULT  2026-12-23T00:59:14

````
3000
['1.11e-16', '-0.5', '-1', '0.5', '0.6164']
['2.22e-16', '-1', '-0.25', '0.25', '0.6496']
['2.22e-16', '-0.5', '-1', '0.5', '0.589']
['4.441e-16', '-1', '-0.5', '0.5', '0.6141']
['4.441e-16', '-1', '-0.5', '0.5', '0.641']
['4.441e-16', '-1', '-0.5', '0.5', '0.6994']
tight<1e-12: Counter({'const': 675})
constant output 782 (np.float64(1.1102230246251565e-16), np.float64(-0.5), np.float64(-1.0000000000000002), np.float64(0.5000000000000001), 0.6163764872233156)
zero bias 346 (np.float64(2.225289450263901e-05), np.float64(0.0), np.float64(0.0), np.float64(0.6368123153287983), 0.6368123153287983)
other 1872 (np.float64(0.013519372021571108), np.float64(0.75), np.float64(-0.5), np.float64(-0.26363740259884566), 0.669698288241243)
  196: $\displaystyle PR_{\eta}(ab|xy):=\begin{cases}(1+\eta)/4,~~~\mbox{if}~a\oplus b=xy\\
  197: (1-\eta)/4,~~~~~~~~~\mbox{otherwise}.\end{cases}$
  198: 
  199: For $0\leq\eta\leq 1$ the correlations belong to the set $\mathcal{N}$, for $0\leq\eta\leq 1/\sqrt{2}$ they belong to $\mathcal{Q}$, and for $0\leq\eta\leq 1/2$ they belong to $\mathcal{L}$. Furthermore, $PR_{1/\sqrt{2}}$ corresponds to the Tsirelson’s $P_{T}$. A well-known conjecture, regarding distillability of isotropic correlations is that from arbitrary many copies of $PR_{\eta_{1}}$ it is not possible to distill $PR_{\eta_{2}}$, where $1/2<\eta_{1}<\eta_{2}<1$ [ 52 ] . While some partial results are known with finite copy manipulation [ 61 , 62 ] , recently the authors in [ 33 ] have proved the conjecture for correlations with $1/\sqrt{2}<\eta_{1}<\eta_{2}<1$. Our next theorem establishes a nontrivial result to this direction with isotropic quantum nonlocal correlations.
  200: 
  201: ###### Theorem 3 .
  202: 
  203: There exist isotropic quantum correlations $PR_{\eta}$, with $\eta\in(1/2,1/\sqrt{2})$, that cannot be distilled up to $P_{T}$, even asymptotically.
  204: 
  205: Proof of the Theorem just follows from Corollary 1 and the geometry of correlation space (see Fig. 3 ).
  206: 
1273:To prove Conjecture 1 for other values of $\eta_{1},\eta_{2}\in[1/2,1/\sqrt{2}]$, one approach is to, instead of maximal correlation, use
1274-the monotonicity of either the MC ribbon or HC ribbon under wirings. Another strategy is to use the parameter $s^{*}$ defined in Corollary 5 . We leave the study of this conjecture for the range of parameters $\eta_{1},\eta_{2}\in[1/2,1/\sqrt{2}]$, and investigating the success of the above approaches for future works.
1275-
1276-In general HC ribbon cannot be used alone to study wirings of no-signaling boxes when common randomness is available. We leave a more systematic study of common randomness in wirings for future works too.
1277-
1278-In this paper we studied wirings of bipartite boxes only. We however may consider wirings of multipartite boxes. We have defined the HC ribbon and MC ribbon in the multipartite case too [ 38 ] (multipartite HC ribbon is also defined independently in [ 39 ] ). With this definition, the work of [ 33 ] extends to the multipartite case as well. We however do not know whether Theorem 3 and Theorem 8 (on the HC and MC ribbons under wiring of no-signaling boxes) can be extended to the multipartite case or not.
1279-
1280-Acknowledgements.
1281-The authors are thankful to T. Vértesi, M. Navascués, O. Etesami and O. Ahmadi for their comments on the early drafts of this paper, and to the anonymous reviewers for their helpful comments.
1282-
1283-## Appendix A Maximal correlation under wiring of two boxes
1284-
1285-Here we present a proof of equation ( 4 ).
208:Following Borell [ Bor82 ] we extend the definition of duality to $p\in{\mathbb{R}}$:
209-
210-###### Definition 1.2 .
211-
212-For a number $p\in{\mathbb{R}}\setminus\{0,1\}$ we define its (Hölder) conjugate $p^{\prime}=p/(p-1)$, so that $\frac{1}{p}+\frac{1}{p^{\prime}}=1$. We also set $0^{\prime}=0$.
213-
214-Note that the map $p\mapsto p^{\prime}$ is a continuous order-reversing involution on $(-\infty,1)$ and $(1,\
[... 3377 more characters cut ...]
````

### TOOL RESULT  2026-12-23T00:59:20

````
Web search results for query: "reverse Brascamp-Lieb inequality entropic duality coupling relative entropy "reverse hypercontractivity" Liu Courtade Cuff Verdu forward-reverse arXiv"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1702.06260v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1702.06260v1"},{"title":"a forward reverse brascamp lieb inequality entropic duality and g","url":"https://collaborate.princeton.edu/en/publications/a-forward-reverse-brascamp-lieb-inequality-entropic-duality-and-g/"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1702.06260v2"},{"title":"12220 2020 398 ReferencePDF","url":"https://dspace.mit.edu/bitstream/1721.1/132089/1/12220_2020_398_ReferencePDF.pdf"},{"title":"Next Article in Journal","url":"https://www.mdpi.com/1099-4300/20/6/418/xml"},{"title":"brascamp lieb inequality and its reverse an information theoretic","url":"https://collaborate.princeton.edu/en/publications/brascamp-lieb-inequality-and-its-reverse-an-information-theoretic/"},{"title":"Brascamp-Lieb Inequality and Its Reverse:","url":"https://ar5iv.arxiv.org/html/1605.02818"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/201804.0005/v1/download"},{"title":"Next Article in Journal","url":"https://mdpi.com/1099-4300/20/6/418"}]

The search turned up the Liu, Courtade, Cuff, and Verdú papers on this topic, though not anything specifically on reverse hypercontractivity or relative entropy coupling.

- **The main paper:** arXiv 1702.06260 (titled "Information-Theoretic Perspectives on Brascamp-Lieb Inequality and Its Reverse") introduces an inequality that generalizes both the Brascamp-Lieb inequality and its reverse, and proves its entropic formulation. The published version is titled "A Forward-Reverse Brascamp-Lieb Inequality: Entropic Duality and Gaussian Optimality." For Polish spaces, it proves the equivalent entropic formulation using the Legendre-Fenchel duality theory.
- **Earlier version:** An ISIT 2016 precursor (arXiv 1605.02818) generalizes Carlen and Cordero-Erausquin's result on the equivalence between Brascamp-Lieb and relative entropy, allowing random transformations (a broadcast channel). It also gives an information-theoretic form of Barthe's reverse inequality.
- **Relation to relative entropy:** The forward case is equivalent to superadditivity of relative entropy. The reverse part makes the equivalence harder to prove, and certain machinery from min-max theory appears necessary.
- **Follow-up work:** Courtade and Liu's "Euclidean Forward–Reverse Brascamp–Lieb Inequalities: Finiteness, Structure, and Extremals" develops a duality principle for best constants and extends Bennett–Carbery–Christ–Tao results to the forward-reverse setting.

For the reverse hypercontractivity and relative-entropy-coupling angle you asked about, I'd need a further search.


````

### TOOL RESULT  2026-12-23T00:59:20

````
Web search results for query: "Beigi Nair "reverse hypercontractivity" equivalent characterization relative entropy information measures Phi-entropic Brascamp-Lieb arXiv"

Links: [{"title":"Common Information, Noise Stability, and Their Extensions","url":"https://arxiv.org/pdf/2211.01788"},{"title":"Brascamp-Lieb Inequality and Its Reverse:","url":"https://ar5iv.arxiv.org/html/1605.02818"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1804.10100"},{"title":"Around the entropic Talagrand inequality","url":"https://arxiv.org/pdf/1809.02062"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1804.10100v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1702.06260v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1702.06260v3"},{"title":"On reverse hypercontractivity","url":"https://ar5iv.arxiv.org/html/1108.1210"},{"title":"On reverse hypercontractivity","url":"https://arxiv.org/pdf/1108.1210"},{"title":"Information-Theoretic Perspectives on Brascamp-Lieb Inequality and Its Reverse","url":"https://arxiv.org/pdf/1702.06260"}]

The search didn't return the Beigi–Nair paper itself, so what follows comes from secondary sources that cite it.

- **Survey citation:** A survey on common information and noise stability says the entire reverse hypercontractivity region for finite alphabets was later given an information-theoretic characterization by Beigi and Nair. It also notes that Liu extended these characterizations to Polish spaces using Fenchel-Rockafellar duality. (Subsequently, an information-theoretic characterization of the entire reverse hypercontractivity region for finite alphabets was shown by Beigi and Nair [16]. Extensions of these characterizations to Polish spaces were studied by Liu [112] using a minimax theorem known as the *Fenchel-Rockafellar duality*.)
- **Earlier work:** Kamath first characterized the positive-parameter part of the reverse region for finite alphabets. (An information-theoretic characterization of the positive-parameter reverse hypercontractivity region for finite alphabets was provided by Kamath [92].)
- **Brascamp-Lieb link:** A paper on Brascamp-Lieb and its reverse extends Carlen and Cordero-Erausquin's equivalence between Brascamp-Lieb and subadditivity of relative entropy to random transformations, and it notes that Beigi and Nair handled a case with negative coefficients. (We generalize a result by Carlen and Cordero-Erausquin on the equivalence between the Brascamp-Lieb inequality and the subadditivity of relative entropy by allowing for random transformations (a broadcast channel).; Another direction of generalizing the reverse hypercontractivity, where the stochastic map is still a bijective mapping but the coefficients are allowed to be negative, has been recently considered by Beigi and Nair.)
- **Negative-parameter entropic form:** A separate Brascamp-Lieb perspective paper reports an entropic form of reverse hypercontractivity with one negative parameter, established for finite alphabets via the method of types. (Inequality (117) is called reverse hypercontractivity with a negative parameter in [12], where the entropic version (118) is established for finite alphabets using the method of types.)

I did not find the Beigi–Nair arXiv listing or the exact Phi-entropic formulation, so verify the precise statement against the paper itself.


````

### TOOL CALL Bash  2026-12-23T00:59:38

````
command:
cd /WORK/PC-8718; P=/TOOLS/read_paper.py
for a in 1702.06260 2211.01788; do echo "=== $a"; python3 -I $P $a | head -4 | cut -c1-200; python3 -I $P $a --grep "everse hypercontractiv" | cut -c1-420 | head -24; done
cat > out/src/library_accuracy.py <<'E'
"""Sampled test of the accuracy assumed for numpy exp, log, sin, cos (proof.md, Section 9), against mpmath with 40 digits."""
import numpy as np, mpmath as mp
mp.mp.dps=40; rng=np.random.default_rng(1); n=20000
def worst(f,g,x,scale): y=f(x); return max(float(abs(mp.mpf(float(b))-g(mp.mpf(float(a))))/scale(mp.mpf(float(b)))) for a,b in zip(x,y))
one=lambda y:mp.mpf(1)
x=np.concatenate([rng.uniform(-1,1,n),rng.uniform(-600,600,n)]); print('exp  relative error  %.2e (assumed 2e-15)'%worst(np.exp,mp.exp,x,abs))
x=np.concatenate([rng.uniform(.3,2.5,n),np.exp(rng.uniform(-600,600,n)),1-np.exp(rng.uniform(-35,-1,n))]); print('log  error/(1+|log|) %.2e (assumed 2e-15)'%worst(np.log,mp.log,x,lambda y:1+abs(y)))
x=rng.uniform(-.8,.8,n); print('sin  absolute error  %.2e (assumed 1e-15)'%worst(np.sin,mp.sin,x,one)); print('cos  absolute error  %.2e (assumed 1e-15)'%worst(np.cos,mp.cos,x,one))
E
python3 -I out/src/library_accuracy.py | tee out/runs/library_accuracy.log
grep -n "exp(\|log(\|\*\*\|np.sqrt" out/verify.py | sed -n '1,45p' | cut -c1-150; python3 -I /TOOLS/list_issues.py PC-8718 | grep '^#' | cut -c1-150
````

### TOOL RESULT  2026-12-23T00:59:49

````
=== 1702.06260
cache file: /PAPERS/1702.06260.txt (3830 lines)
# Information-Theoretic Perspectives on Brascamp-Lieb Inequality and Its Reverse

arXiv:1702.06260 (fetched 2026-12-23)
  237: Forward-reverse Brascamp-Lieb ( 45 ) Forward Brascamp-Lieb ( 13 ) Strong data processing inequality ( 98 ) Reverse hypercontractivity with one negative parameter ( 123 ) Reverse Brascamp-Lieb ( 80 ) Hypercontractivity ( 116 ) Reverse hypercontractivity with positive parameters ( 119 )
 1304: ### IV-E Reverse Hypercontractivity (Positive Parameters 24 24
 1337: The equivalent formulations of reverse hypercontractivity were observed in [ 50 ] , where the proof is based on the method of types argument.
 1339: ### IV-F Reverse Hypercontractivity (One Negative Parameter 26 26
 1384: Inequality ( 123 ) is called reverse hypercontractivity with a negative parameter in [ 12 ] , where the entropic version
 3592: S. Kamath, “Reverse hypercontractivity using information measures,” in
=== 2211.01788
cache file: /PAPERS/2211.01788.txt (12457 lines)
# Common Information, Noise Stability, and Their Extensions

arXiv:2211.01788 (fetched 2026-12-23)
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 84, in main
    print("%5d: %s" % (i, l))
BrokenPipeError: [Errno 32] Broken pipe
 6530: These regions are respectively called the forward and reverse hypercontractivity regions for the DSBS and are illustrated in Fig. 8.7 .
 9059: termed the forward and reverse hypercontractivity
 9070: The forward and reverse hypercontractivity regions [ 15 , 112 ]
 9085: sets of parameters $(p,q)$ for which the forward or reverse hypercontractivity
 9121: of the reverse hypercontractivity region in ( 10.18 ), ( 10.19 ), and ( 10.20 )
 9170: an information-theoretic characterization of the entire reverse hypercontractivity
 9983: we use $q^{\prime}(t)$ to denote the derivative of $q$ evaluated at $t$. $(p,q(t)^{\prime})$ belongs to the forward and reverse hypercontractivity
11640: “Reverse hypercontractivity using information measures”
11871: “On reverse hypercontractivity”
11894: “Reverse hypercontractivity region for the binary erasure channel”
exp  relative error  1.28e-16 (assumed 2e-15)
log  error/(1+|log|) 5.51e-17 (assumed 2e-15)
sin  absolute error  5.58e-17 (assumed 1e-15)
cos  absolute error  5.57e-17 (assumed 1e-15)
7:HERE=os.path.dirname(os.path.abspath(__file__)); S2=np.sqrt(2.0); VMAX=0.7072; VE=0.51; R0=0.08
14:    k=int(np.ceil(np.log(0.03/d)/np.log(RATIO)))
15:    a=[0.0,d]+list(d*(0.03/d)**(np.arange(k+1)/k))
25:    lz=np.where(ty==0,ZL*(kz-127.5)/127.5,-np.log(v)*(kz-127.5)/128.0)
26:    z=np.exp(lz); sg=np.where(ty==0,1.0,-1.0); pad=1+4e-15
29:    s=np.where(ks%128==127,1.0,np.exp(-4.5*(127-ks%128)/127.0))*np.where(ks>=128,-1.0,1.0)
30:    t=np.where(kt==127,1.0,np.exp(-4.5*(127-kt)/127.0))*np.sign(s)*sg
139:def iexp(a): a=J(a); x,y=np.exp(a.l),np.exp(a.h); return I(x*(1-2e-15),y*(1+2e-15))
140:def ilog(a): a=J(a); assert np.all(a.l>0); x,y=np.log(a.l),np.log(a.h); return I(x-2e-15*(1+abs(x)),y+2e-15*(1+abs(y)))
141:def ipow(a,b): return iexp(J(b)*ilog(a))
142:def isqrt(a): a=J(a); assert np.all(a.l>=0); return I(np.sqrt(a.l)*(1-1e-15),np.sqrt(a.h)*(1+1e-15))
155:    up=1+J(xi)*s; um=1-J(xi)*s; lu,lm=ilog(up),ilog(um); sk=I(np.ones_like(J(s).l))
157:        cp.append(b*sk*iexp((p-k)*lu)); cm.append(b*sk*iexp((p-k)*lm)*(1.0 if k%2==0 else -1.0))
200:    if np.any(RN*abs(sig)*np.maximum(np.sqrt(z),1/np.sqrt(z))>=0.9): return 9.0
218:    L=np.sqrt(np.log(2.0))*(1+1e-15); k=int(np.ceil((UT-W0)/h)); w=np.linspace(W0,UT,k+1); u=np.arange(0.0,UT+h,h)
222:    def ext(x,y):                       # beta from (u,w): v*u + sqrt(-ln(1-exp(-g (w-vu)^2))/g)
223:        d=y-V*x; assert np.all(d.l>0); e=iexp(-(g*(d*d))); assert np.all(e.h<1); return V*x+isqrt(I(0*e.l,(-ilog(1-e)/g).h))
246:        for a in(0,1): go([c for c in left if 
[... 737 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T01:00:01

````
command:
cd /PAPERS; sed -n '1304,1340p' 1702.06260.txt | grep -v '^$' | cut -c1-500; echo =====; sed -n '9059,9185p' 2211.01788.txt | grep -v '^$' | cut -c1-420; echo ====; sed -n '6505,6532p' 2211.01788.txt | grep -v '^$' | cut -c1-400
````

### TOOL RESULT  2026-12-23T01:00:01

````
### IV-E Reverse Hypercontractivity (Positive Parameters 24 24
24
By “positive parameters” we mean the $b_{1}$ and $b_{2}$ in ( 120 ) are positive. )
$\mathcal{P}(\mathcal{Z}_{1}\times\mathcal{Z}_{2})$ $\mathcal{P}(\mathcal{Z}_{1})$ $\mathcal{P}(\mathcal{Z}_{2})$ $\mathcal{P}(\mathcal{Y}_{1})$ $S_{1}^{*}$ $S_{2}^{*}$ $\cong$
Figure 4: Diagram for reverse HC
Let $Q_{Z_{1}Z_{2}}$ be a given joint probability distribution, and let $G_{1}$ and $G_{2}$ be nonnegative functions on $\mathcal{Z}_{1}$ and $\mathcal{Z}_{2}$, respectively, both bounded away from 0.
In Theorem 4 , take $l\leftarrow 2$, $m\leftarrow 1$, $c_{1}\leftarrow 1$, $d\leftarrow 0$, $g_{1}\leftarrow G_{1}^{\frac{1}{b_{1}}}$, $g_{2}\leftarrow G_{2}^{\frac{1}{b_{2}}}$, $\mu_{1}\leftarrow Q_{Z_{1}Z_{2}}$, $\nu_{1}\leftarrow Q_{Z_{1}}$, $\nu_{2}\leftarrow Q_{Z_{2}}$.
Also, put $Y_{1}=X=(Z_{1},Z_{2})$, and let $S_{1}$ and $S_{2}$ be the canonical maps (Definition 2 ).
Note that the constraint
( 44 )
translates to
$\displaystyle f_{1}(z_{1},z_{2})\geq G_{1}(z_{1})G_{2}(z_{2}),\quad\forall z_{1},z_{2}.$
(118)
and the equality case yields the optimal choice of $f_{1}$ for ( 45 ).
By Theorem 4 we thus obtain the equivalence between
$\displaystyle\|G_{1}\|_{\frac{1}{b_{1}}}\|G_{2}\|_{\frac{1}{b_{2}}}\leq\mathbb{E}[G_{1}(Z_{1})G_{2}(Z_{2})],\quad\forall G_{1},G_{2}$
(119)
and
$\displaystyle\forall P_{Z_{1}},P_{Z_{2}},\,\exists P_{Z_{1}Z_{2}},\quad D(P_{Z_{1}Z_{2}}\|Q_{Z_{1}Z_{2}})\leq b_{1}D(P_{Z_{1}}\|Q_{Z_{1}})+b_{2}D(P_{Z_{2}}\|Q_{Z_{2}}).$
(120)
Note that in this set-up, if $\mathcal{Z}_{1}$ and $\mathcal{Z}_{2}$ are finite, then the condition in the last bullet in Theorem 4 is equivalent to $Q_{Z_{1}Z_{2}}\ll Q_{Z_{1}}\times Q_{Z_{2}}$.
The equivalent formulations of reverse hypercontractivity were observed in [ 50 ] , where the proof is based on the method of types argument.
### IV-F Reverse Hypercontractivity (One Negative Parameter 26 26
26
=====
termed the forward and reverse hypercontractivity
inequalities , since the forward and reverse Hölder inequalities
in ( 10.12 ) and ( 10.13 ) respectively are
regarded as the (usual) contractivity inequalities, and inequalities
( 10.14 ) and ( 10.15 ) with improved $(p,q)$ are
strengthenings of the forward and reverse Hölder inequalities.
Inequalities ( 10.14 ) and ( 10.15 ) motivate the following definitions.
###### Definition 10.2.1 .
The forward and reverse hypercontractivity regions [ 15 , 112 ]
are respectively defined as
$\displaystyle\mathcal{R}_{\mathrm{FH}}(\pi_{XY})$
$\displaystyle:=\big\{(p,q)\in[1,\infty)^{2}:\langle f,g\rangle\leq\|f\|_{p}\|g\|_{q},~\forall\,f,g\geq 0\big\}$
(10.16)
and
$\displaystyle\mathcal{R}_{\mathrm{RH}}(\pi_{XY}):=\big\{(p,q)\in(-\infty,1]^{2}:\langle f,g\rangle\geq\|f\|_{p}\|g\|_{q},~\forall\,f,g\geq 0\big\}.$
(10.17)
By definition, these two regions correspond to the
sets of parameters $(p,q)$ for which the forward or reverse hypercontractivity
inequalities in ( 10.14 ) and ( 10.15 ) hold. We
remark that the notion of hypercontractivity ribbons was
introduced in [ 5 , Eqn. (6.117)]
and [ 92 ] , prior to the hypercontractivity regions
being introduced in
[ 15 ] and [ 112 ] . The hypercontractivity
ribbons correspond to the hypercontractivity regions apart from the exclusions of
the Hölder regions $\{(p,q)\in[1,\infty)^{2}:q\geq p^{\prime}\}$
and $\{(p,q)\in(-\infty,1]^{2}:q\leq p^{\prime}\}$, and that the Hölder
conjugate of $q$ is taken.
We can write $\mathcal{R}_{\mathrm{RH}}(\pi_{XY})$ as the disjoint
union of four sets
$\displaystyle\mathcal{R}_{\mathrm{RH}}^{++}(\pi_{XY})$
$\displaystyle:=(0,1]^{2}\cap\mathcal{R}_{\mathrm{RH}}(\pi_{XY}),$
(10.18)
$\displaystyle\mathcal{R}_{\mathrm{RH}}^{+-}(\pi_{XY})$
$\displaystyle:=\big((0,1]\times(-\infty,0)\big)\cap\mathcal{R}_{\mathrm{RH}}(\pi_{XY}),$
(10.19)
$\displaystyle\mathcal{R}_{\mathrm{RH}}^{-+}(\pi_{XY})$
$\displaystyle:=\big((-\infty,0)\times(0,1]\big)\cap\mathcal{R}_{\mathrm{RH}}(\pi_{XY}),\quad\mbox{and}$
(10.20)
$\displaystyle\mathca
[... 4134 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T01:00:07

````
command:
cd /WORK/PC-8718; python3 - <<'E'
p='out/verify.py';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("            r,x=I(r),I(x); pm=0.5*(I(lo[i])+I(lo[i+1])); pp=0.5*(I(hi[i])+I(hi[i+1]))","            r,x=I(r),I(x); pm=0.5*(PR(lo,i)+PR(lo,i+1)); pp=0.5*(PR(hi,i)+PR(hi,i+1))")
rep("        def side(i,r,x):","        def PR(z,i):      # node probabilities: the one at most 1/2 is exact, the other is 1 minus it, rounded\n            w=np.where(z[i]>0.5,1.2e-16,0.0); return I(z[i]-w,z[i]+w)\n        def side(i,r,x):")
rep("M=lambda i:I(hi[i])-I(lo[i])","M=lambda i:PR(hi,i)-PR(lo,i)")
rep("1-D[0]+2.3e-16","1-D[0]+8e-16"); rep("1+D[1]+2.3e-16","1+D[1]+8e-16")
rep("bad=0; gap=9.0; cache={}","bad=0; gap=[9.0,9.0]; tight=0; cache={}")
i=s.index("        C,U=cache[k]; g=interp("); j=s.index("    say(5,")
s=s[:i]+'''        C,U=cache[k]; const=max(abs(m),abs(n))>1-1e-12       # one output is constant: then E=mn attains 1-|m-n| or 1-|m+n|
        for sn in(1,-1): g=interp(C,U,m,sn*n)-sn*e; bad+=g<-1e-12; gap[const]=min(gap[const],g); tight+=const and g<1e-12
'''+s[j:]
rep("(smallest gap %.1e)'%(len(laws),gap))","(tolerance 1e-12). Smallest gap %.1e when neither output is constant. With a constant output the positivity bound is attained, so the gap is 0 up to rounding (smallest %.1e, %d such cases)'%(len(laws),gap[0],gap[1],tight))")
open(p,'w').write(s)
E
cd out; export OMP_NUM_THREADS=1; python3 -I verify.py 5; echo exit $?
````

### TOOL RESULT  2026-12-23T01:00:22

````
CLAIM 1: PASS both hypercontractive inequalities survive 1500 random adaptive wirings of 1 to 4 boxes with unequal local orders (worst relative violation -6.9e-07). The proof is in proof.md
CLAIM 2: PASS edge lemma on v in [0.5,0.51], events of probability at most 1e-08: smallest margin 1.030 over 217855 cells
CLAIM 3: PASS near the isotropic point (all biases at most 0.08): 57 blocks of v, largest upper bound of (E-bound - target)/r^2 is -0.0049
CLAIM 4: PASS middle region: 907 cells of v, S <= 4v with smallest slack 8.16e-09
Traceback (most recent call last):
  File "/WORK/PC-8718/out/verify.py", line 312, in <module>
    if __name__=='__main__': main()
                             ^^^^^^
  File "/WORK/PC-8718/out/verify.py", line 301, in main
    for sn in(1,-1): g=interp(C,U,m,sn*n)-sn*e; bad+=g<-1e-12; gap[const]=min(gap[const],g); tight+=const and g<1e-12
                                                                              ~~~^^^^^^^
TypeError: list indices must be integers or slices, not numpy.bool
exit 1
````

### TOOL CALL Bash  2026-12-23T01:00:53

````
command:
cd /WORK/PC-8718; export OMP_NUM_THREADS=1
sed -n '6530,6575p' /PAPERS/2211.01788.txt | grep -v '^$' | cut -c1-350 | head -16
sed -i 's/const=max(abs(m),abs(n))>1-1e-12 /const=int(max(abs(m),abs(n))>1-1e-12) /; s/tight+=const and g<1e-12/tight+=const*int(g<1e-12)/' out/verify.py
python3 - <<'E'
import json
def edit(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
("This is Borell's reverse inequality. In the form quoted as (1.2) in arXiv:1108.1210 it reads ||T g||_Q >= ||g||_q for Q < q < 1 when the noise operator T has correlation v with v^2 <= (1-q)/(1-Q). Take Q = p/(p-1), so 1-Q = 1/(1-p), and combine it with the reverse Hoelder inequality E[f Tg] >= ||f||_p ||Tg||_Q.",
"This is Borell's reverse inequality in two-function form. Both (F) and (R) are stated in this form, for this pair of bits, in Theorem 8.3.3 of the survey arXiv:2211.01788, with the parameter regions (8.87) and (8.88).\n\n*Link to the one-function form of (R).* Equation (1.2) of arXiv:1108.1210 states Borell's result as ||T g||_Q >= ||g||_q for g > 0, Q < q < 1 and v^2 <= (1-q)/(1-Q), where T is the noise operator with correlation v. We need it with the negative exponent Q = p/(p-1). This case is included: the range there is every Q < q < 1, and the text after (1.2) says that p and q \"may be negative\", with g positive. Here 1-Q = 1/(1-p), so the condition is v^2 <= (1-p)(1-q). The reverse Hoelder inequality E[f Tg] >= ||f||_p ||Tg||_Q for positive functions then gives (R) for f,g > 0. Nonnegative f,g follow by continuity, since p,q > 0."),
("**Entropic forms.** D is relative entropy.",
"**Entropic forms.** Statements of this type are known and are not claimed as new. For finite alphabets they are Theorem 10.2.2 of arXiv:2211.01788, which credits Kamath for the reverse case with positive parameters and Beigi and Nair for the whole reverse region. The equivalence of (R) and (R') is also (119) and (120) of arXiv:1702.06260. Short proofs are included for completeness. The new step is in Section 3: Lemma 1 and Lemma 3 carry the reverse inequality through adaptive wirings with different local orders. D is relative entropy."),
("- **Arithmetic.** Interval bounds are double precision numbers widened after each operation. The program assumes",
"- **Arithmetic.** The three checks are not done with directed rounding or in a proof assistant. Interval bounds are double precision numbers, and after each sum, product or quotient they are moved outward by about four units in the last place. This is more than the rounding error of these operations in IEEE arithmetic. Grid probabilities above 1/2 are enclosed, since they are stored as rounded values of 1 minus a small number. For the elementary functions there is no such guarantee. The program assumes"),
("is an assumption, not part of the proof. A separate","is an assumption, not part of the proof. A sampled comparison with 40-digit values (`src/library_accuracy.py`) finds errors at least 15 times smaller than assumed. The smallest slack, 8e-9, is far above all these widths. A separate"),
])
edit('out/README.md',[
("## Closest earlier results\n","""## The question is stated as open in the literature

- Beigi and Gohari, arXiv:1409.3665, Section 8 (their eta is our v, formulas in plain text): "We leave the study of this conjecture for the range of parameters eta_1, eta_2 in [1/2, 1/sqrt2], and investigating the success of the above approaches for future works."
- arXiv:2310.16386, before Theorem 3: "A well-known conjecture, regarding distillability of isotropic correlations is that from arbitrary many copies of PR_eta1 it is not possible to distill PR_eta2, where 1/2 < eta1 < eta2 < 1". It adds that the conjecture has been proved for 1/sqrt2 < eta1 < eta2 < 1.
- Brassard, Salwey and Wolf (ITW 2015): "A complementary impossibility theorem for the quantum region is still due."
- The statement is Conjecture 1 of M. Forster's thesis (ETH Zurich, 2012).

## What is known and what is new in the method

The two inequalities for a single box are known (arXiv:1108.1210, equation (1.2), and arXiv:2211.01788, Theorem 8.3.3). Their relative entropy forms are of a known type too (arXiv:2211.01788, Theorem 10.2.2, which credits Kamath and Beigi with Nair for the reverse case). Forward monotonicity under wirings is Theorem 3 of arXiv:1409.3665. New here are the monotonicity of the reverse inequality under adaptive wirings (Lemmas 1 and 3), the reduction to four biases, and the certified bound 4v.

## Closest earlier results
"""),
("- The proof is computer assisted. It assumes that the numpy functions exp, log, sin and cos have the accuracy stated in proof.md, Section 9.",
"- The proof is computer assisted. The interval bounds are double precision numbers widened after each operation, not directed rounding. They assume that the numpy functions exp, log, sin and cos have the accuracy stated in proof.md, Section 9. `src/library_accuracy.py` tests this on samples."),
("""
The statement is Conjecture 1 of M. Forster's thesis (ETH Zurich, 2012). Brassard, Salwey and Wolf (ITW 2015) write that an impossibility theorem for the quantum region "is still due".
""",""),
("The output is in `check_output.txt`.","The output is in `check_output.txt`. In the line for claim 5, the gap that is 0 up to rounding comes from sampled wirings with one constant output. There the bound 1-|m-n| from positivity is attained, so no positive gap is possible. The line also gives the smallest gap over all other samples."),
])
r=json.load(open('out/summary.json'))
r['open_part']+=" Beigi and Gohari (arXiv:1409.3665, Section 8) leave this range for future work, and arXiv:2310.16386 calls the statement a well-known conjecture."
x=r['result']
a=x.index("It is certified in three"); b=x.index("Together with Theorem 10")
x=x[:a]+"It is certified in three regions (an edge lemma for $v \\le 0.51$, an interval power series for biases at most 0.08, and a grid of 907 cells in $v$ with smallest slack above $8 \\times 10^{-9}$). The proof is computer assisted: the interval bounds are double precision numbers widened after each operation, not directed rounding, and they assume a stated accuracy of the numpy functions exp, log, sin and cos. "+x[b:]
r['result']=x
r['sources'][1:2]=["Mossel, Oleszkiewicz, Sen, arXiv:1108.1210, https://arxiv.org/abs/1108.1210, equation (1.2), Borell's reverse inequality for uniform bits, negative exponents included",
"Common Information, Noise Stability, and Their Extensions, arXiv:2211.01788, https://arxiv.org/abs/2211.01788, Theorem 8.3.3 (two-function forms for correlated bits) and Theorem 10.2.2 (entropic forms)",
"Information-Theoretic Perspectives on Brascamp-Lieb Inequality and Its Reverse, arXiv:1702.06260, https://arxiv.org/abs/1702.06260, Section IV-E, (119) and (120)",
"arXiv:2310.16386, https://arxiv.org/abs/2310.16386, text before Theorem 3, the conjecture stated as open below 1/sqrt2"]
r['notes'].insert(1,"Known ingredients: the one-box inequalities and their entropic forms. New: the reverse inequality survives adaptive wirings, the reduction to four biases, and the certified bound.")
r['notes']=[n.replace("Computer assisted: the interval check assumes","Computer assisted: widened double precision intervals, not directed rounding. The check assumes") for n in r['notes']]
json.dump(r,open('out/summary.json','w'),indent=1)
open('out/sources.md','a').write('''
## Added in the revision

- https://arxiv.org/abs/2211.01788 (Common Information, Noise Stability, and Their Extensions): (8.87), (8.88), Theorem 8.3.3, Section 10.2 with Theorem 10.2.2 and the attributions after it. Two-function forward and reverse inequalities for correlated bits, and their relative entropy forms. The papers of Kamath and of Beigi and Nair were not opened. They are credited through this survey.
- https://arxiv.org/abs/1702.06260 (Information-Theoretic Perspectives on Brascamp-Lieb Inequality and Its Reverse): Section IV-E, (119) and (120). Equivalence of the reverse inequality and its coupling form.
- https://arxiv.org/abs/2310.16386, read again: the paragraph before Theorem 3, quoted in README.md.
- https://arxiv.org/abs/1108.1210, read again: text after (1.2), Definition 1.2 and Proposition 5.3. Negative exponents are included.
''')
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" ) & 
for i in 11 12 13; do python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1 & done; wait
tail -7 out/check_output.txt; cat out/runs/independent_1*.log
grep -n "A complementary\|theorem for the quantum" dl/itw/a.txt | cut -c1-110
rm -rf out/__pycache__ out/src/__pycache__
````

### TOOL RESULT  2026-12-23T01:01:57

````
These regions are respectively called the forward and reverse hypercontractivity regions for the DSBS and are illustrated in Fig. 8.7 .
###### Theorem 8.3.3 (Hypercontractivity: DSBS and Two-Function Version) .
Let $(X^{n},Y^{n})\sim\pi_{XY}^{n}$ be a source sequence generated by a DSBS with correlation coefficient $\rho$.
1.
The inequality
$\displaystyle\langle f,g\rangle$
$\displaystyle\leq\|f\|_{p}\|g\|_{q}$
(8.89)
holds for all $f:\{0,1\}^{n}\to[0,\infty)$ and $g:\{0,1\}^{n}\to[0,\infty)$ , if and only if $(p,q)\in\mathcal{R}_{\mathrm{FH}}(\rho)$ .
2.
The inequality
$\displaystyle\langle f,g\rangle$
$\displaystyle\geq\|f\|_{p}\|g\|_{q}$
(8.90)
holds for all $f:\{0,1\}^{n}\to[0,\infty)$ and $g:\{0,1\}^{n}\to[0,\infty)$ , if and only if $(p,q)\in\mathcal{R}_{\mathrm{RH}}(\rho)$ .
These two inequalities (due to [ 69 , 27 , 131 ] ) are known as the two-function versions
exit 0
[1]   Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" )
[2]   Done                    python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1
[3]-  Done                    python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1
[4]+  Done                    python3 -I out/src/independent_check.py $i > out/runs/independent_$i.log 2>&1
CLAIM 4: PASS middle region: 907 cells of v, S <= 4v with smallest slack 8.16e-09
CLAIM 5: PASS S <= 4v on [1/2,1/sqrt2] for every number of boxes: the three regions cover all biases and all v. Majorant above all 1500 sampled wirings (tolerance 1e-12). Smallest gap 2.2e-05 when neither output is constant. With a constant output the positivity bound is attained, so the gap is 0 up to rounding (smallest 6.7e-16, 675 such cases)
CONTROL edge lemma with a region that is too large fails: True
CONTROL middle region without the reverse tests fails: True
CONTROL near region with a wrong coefficient fails: True
CONTROL one v cell that is too wide fails: True
ALL PASS time 64 s, numpy 2.3.4
points 3600 min(majorant - exact) 7.150e-16  cycle maximum minus sampled maximum, smallest 1.315e-04
points 3600 min(majorant - exact) 6.231e-16  cycle maximum minus sampled maximum, smallest 8.069e-05
points 3600 min(majorant - exact) 7.117e-16  cycle maximum minus sampled maximum, smallest 3.758e-05
69:                  super-quantum, i.e., ε < ε . A complementary impossibility                             
71:                  theorem for the quantum region is still due.
````

## ASSISTANT  2026-12-23T01:02:02

All checks pass after the edits. Last step: log entry, consistency checks and a final look at the text.

### TOOL CALL Bash  2026-12-23T01:02:07

````
command:
cd /WORK/PC-8718
sed -i 's/moved outward by about four units/moved outward by at least four units/' out/proof.md
cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M:%S') UTC: revision after the report
- Arithmetic: the result text, README.md and proof.md now say that the intervals are widened double precision, not directed rounding. Added src/library_accuracy.py, a sampled test of numpy exp, log, sin and cos. Errors are at least 15 times below the assumed bounds.
- While checking this, found that grid probabilities stored as rounded 1-a were treated as exact. They are now enclosed. The smallest slack stays 8.16e-09.
- Entropic forms: now described as known, with arXiv:2211.01788 (Theorem 10.2.2) and arXiv:1702.06260. The new step is named as Lemmas 1 and 3.
- Reverse inequality: the two-function form is cited directly (arXiv:2211.01788, Theorem 8.3.3). The use of a negative exponent in (1.2) of arXiv:1108.1210 is explained.
- README.md now quotes the statements of the open question in arXiv:1409.3665 and arXiv:2310.16386.
- Gap of 1.1e-16 in the line for claim 5: the report attributed it to a box at zero bias. A check of all samples shows another cause. All 675 tight cases have a constant output, where the positivity bound is attained. The smallest gap over all other samples is 2.2e-05. The program now prints both numbers.
- verify.py rerun on one core: all five claims pass, all four controls behave as intended. The 40-digit spot checks were rerun and pass.
- Public issue search repeated: only issue #4320 is listed. Verdict unchanged: candidate, full solution.
E
python3 - <<'E'
import json,re
r=json.load(open('out/summary.json')); print(len(r['title']),len(re.findall(r'\.(?:\s|$)',r['result'])),r['setup field'],r['claim']); print(r['result'])
for f in('README.md','proof.md','log.md','sources.md','summary.json','check_output.txt'):
    s=open('out/'+f).read(); print(f,s.count(';'),re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|[account name]',s))
E
ls out out/src out/runs | tr '\n' ' '
````

### TOOL RESULT  2026-12-23T01:02:07

````
96 8 [setup value] full solution
For every $v$ in $[1/2,1/\sqrt{2}]$, every finite $n$ and every adaptive wiring of $n$ copies of $P_v$ with shared randomness, the output box satisfies $S \le 4v$. One copy attains $4v$, so the answer to the question is no. The proof shows that both hypercontractivity and Borell's reverse hypercontractivity for the box survive every wiring, also when the two parties use the boxes in different orders. These inequalities bound each output correlation by a function of the two output biases, so the number of copies drops out and a maximum over four real numbers remains. That maximum is $4v$. It is certified in three regions (an edge lemma for $v \le 0.51$, an interval power series for biases at most 0.08, and a grid of 907 cells in $v$ with smallest slack above $8 \times 10^{-9}$). The proof is computer assisted: the interval bounds are double precision numbers widened after each operation, not directed rounding, and they assume a stated accuracy of the numpy functions exp, log, sin and cos. Together with Theorem 10 of Beigi and Gohari for $v \ge 1/\sqrt{2}$, the bound holds on all of $[1/2,1]$.
README.md 0 []
proof.md 0 []
log.md 0 []
sources.md 0 []
summary.json 0 []
check_output.txt 0 []
out: README.md certificate.npz check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/runs: independent_11.log independent_12.log independent_13.log library_accuracy.log middle.log near.npz  out/src: build_middle.py edge_scan.py edge_scan2.py independent_check.py library_accuracy.py near_search.py psi_scan.cpp search.py
````

## ASSISTANT  2026-12-23T01:02:13

I've fixed all five problems from the review, and the result is unchanged. The rerun of `verify.py` passes all five claims, and all four negative controls fail as they should (64 s on one core). The 40-digit spot checks were rerun and pass too.

1. **Arithmetic:** `summary.json`, the README and the proof now say the interval bounds are widened double precision, not directed rounding. I also added a sampled test of the numpy functions, whose errors are at least 15 times below what the proof assumes.
2. **Entropic forms:** the proof now describes these as known and cites arXiv:2211.01788 and arXiv:1702.06260. It names Lemmas 1 and 3 as the new step. I credit Kamath, and Beigi with Nair, through the survey because I did not open their papers.
3. **Reverse inequality:** the two-function form is now cited directly (arXiv:2211.01788, Theorem 8.3.3), and the use of a negative exponent is explained.
4. **Open question:** the README now quotes arXiv:1409.3665 and arXiv:2310.16386.
5. **The 1.1e-16 gap:** the reviewer's explanation, a box at zero bias, is not correct, so I did not copy it. All 675 tight cases come from wirings where one output is constant, so the positivity bound is reached exactly. The smallest gap among all other samples is 2.2e-5, and the checker now prints both numbers.

While working on the first item I found a small flaw the review had not listed. Some grid values carried a rounding of about 1e-16 that was treated as exact. They are now properly enclosed, and the smallest slack is still 8.16e-9.

Done.
