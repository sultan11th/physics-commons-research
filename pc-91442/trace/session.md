# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91442. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T23:01:40 to 2026-12-29T23:45:22.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T23:01:40

[Instruction text removed. It starts the work on PC-91442 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T23:01:43

````
command:
cd /WORK/PC-9014207; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9014207 | head -30
````

### TOOL CALL Bash  2026-12-29T23:01:43

````
command:
cd /WORK/PC-9014207; head -c 14000 notes_statement.md; echo; echo ======; head -c 10000 notes_literature.md
````

### TOOL RESULT  2026-12-29T23:01:44

````
Tue Dec 29 23:01:43 UTC 2026
.:
total 160
drwxrwxr-x    7 user user  4096 Dec 29 23:01 .
drwxrwxr-x 1442 user user 69632 Dec 29 23:00 ..
-rw-rw-r--    1 user user  5944 Dec 29 22:08 notes_statement.md
-rw-rw-r--    1 user user 10421 Dec 29 22:56 code_search.md
drwxrwxr-x    4 user user  4096 Dec 29 22:58 dl
drwxrwxr-x    2 user user  4096 Dec 29 22:00 input
drwxrwxr-x    2 user user  4096 Dec 29 22:08 out
-rw-rw-r--    1 user user  3584 Dec 29 22:08 notes_plan.md
-rw-rw-r--    1 user user  6537 Dec 29 23:01 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 23:01 runs
drwxrwxr-x    2 user user  4096 Dec 29 22:05 scripts

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 29 22:00 .
drwxrwxr-x 7 user user 4096 Dec 29 23:01 ..
-rw-rw-r-- 1 user user    2 Dec 29 22:00 accepted_results.json
-rw-rw-r-- 1 user user 6527 Dec 29 22:00 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 22:00 proposal_comments.md
-rw-rw-r-- 1 user user 9095 Dec 29 22:00 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 22:00 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 22:00 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 22:08 .
drwxrwxr-x 7 user user 4096 Dec 29 23:01 ..
-rw-rw-r-- 1 user user  868 Dec 29 23:01 log.md
-rw-rw-r-- 1 user user 1737 Dec 29 23:01 sources.md
   50   630  3584 notes_plan.md
   64  1070  5944 notes_statement.md
   45  1030  6537 notes_literature.md
  159  2730 16065 total
[setup line removed]

# Main target
Theorem. d_n <= n^2/2 for every n >= 1. With the lower bound n^2/2 - O(n^{3/2}) this gives lim d_n/n^2 = 1/2, so the statement is TRUE.

# What counts as settled
- A complete proof of d_n <= (1/2+o(1)) n^2 for ALL admissible data (the proposal says this suffices given the lower bound).
- A self-contained proof of the lower bound too. It is only "for review" in the proposers' note, not published. Credit it to them.

# Routes
Route A (best, all steps worked out in this preparation, full text in notes_statement.md):
1. Fix A. Contract (B,C) -> (s^2 B, s C), s -> 0. Upper semicontinuity of fibre dimension (Chevalley, known) bounds every fibre by the zero fibre
   S = {(B,c_a): B + sum c_a c_a^T/(x-a) nilpotent for all x}. d_n <= dim S - n(n-1)/2. Routine.
2. Stratify S by generic Jordan type and degrees of the weight filtration over C(x) (Jacobson-Morozov, known).
3. Bound each stratum by the Euler characteristic of a two-term complex on P^1. H^2 vanishes since the map is generically onto. Routine.
4. Degree estimates (W_+ in a trivial bundle has degree <= 0, determinant of ad(phi) on weight -1 to weight 1). Gives excess <= n(r_+ + r_0/2) = n^2/2. Done here, to be re-derived with care.
No open step known.

Route B: local. Bound self-dual lattices stable under a symmetric matrix over C((t)) by delta/2 at each singular point of the curve, then sum with
total delta <= n(n-1). Would give n(n-1)/2. The local delta/2 bound is OPEN for general (ramified) points. No source found. Only a possible sharpening.

Route C: p-adic. Boundedness of |D|^{1/2} times orbital integrals for (GL_n,O_n), then uniformity in q. Uniform constants are OPEN. Not needed.

# Probe
- scripts/count.c counts S over F_p. n=2: p=5,7,13. n=3: p=5,7. The counts equal the prediction of the stratification EXACTLY:
  n=2: 2(p^3-1)+1 if p=1 mod 4, else 1. n=3: (p+1)(p^5-1)+1. So dim S = 3 (n=2) and 6 (n=3), as Route A says. (runs/count.log, runs/check.log)
- Strata with con
[... 1582 more characters cut ...]
````

### TOOL RESULT  2026-12-29T23:01:44

````
# Brief for PC-9014207 (pending proposal 14207)

## Exact statement
H = [[A,C],[C^T,B]] real symmetric positive definite, size 2n, distinct eigenvalues. A, B diagonal, each strictly increasing (simple spectrum).
D_H(x,y) = det(diag(x I_n, y I_n) - H). The data (initial frequencies and all p_kl at energies k + sqrt2 l) fix D_H up to finitely many choices, and D_H fixes the data.
d_n = max over admissible D_H of the real semialgebraic dimension of {(A,B,C) with that D_H}. Prove or disprove lim d_n/n^2 = 1/2.
Success: proof of d_n <= (1/2+o(1))n^2 for all data plus the lower bound, or an unbounded sequence beating 1/2 by a fixed fraction.
Full text: input/proposal_issue.md. Reduction to D_H: dl/note/proof.md Section 3 (lines 51-79).

## Bar
- Lower bound n^2/2 - O(n^{3/2}): dl/note/proof.md Sections 5, 7-10 (lines 105-258).
- Upper bound (n-1)^2: Section 4 (lines 80-104). Paired data only: n(n-1)/2, Sections 11-13.

## Upper bound proof found in preparation (reviewer it, then write it out)
Notation: a_1..a_n distinct eigenvalues of A, c_a in C^n the row of C at a, phi(x) = B + sum_a c_a c_a^T/(x-a).
Schur: D_H(x,y) = det(x-A) det(y - phi(x)). The coefficient of y^n fixes A.

Step 1 (to the zero fibre). Fix A. Let pi_A: (B,C) -> D_H on Sym_n(C) x Mat_n(C). O_n(C) acts by B->gBg^T, C->Cg^T and preserves D_H. Where B has
simple spectrum, the full fibre has dimension d + n(n-1)/2, d = dimension with B diagonal. Real dimension <= complex dimension.
Scaling (B,C)->(s^2 B, s C) sends phi->s^2 phi and carries fibres to fibres. dim_p pi^{-1}(pi(p)) is upper semicontinuous in p (Chevalley), so letting s->0 it is
<= the value at (0,0). Zero fibre S = {phi(x) nilpotent for all x}. Hence d_n <= dim S - n(n-1)/2.
Taking the trace of phi^2, the double pole gives c_a.c_a = 0.

Step 2 (filtration). Take phi generic in a component of a stratum, e = phi over K=C(x), nilpotent, symmetric for the dot product. W = its weight filtration, e W_j in W_{j+2},
W_j^perp = W_{1-j}. Saturate to subbundles of E = O^n on P^1. E_w = gr_w, r_w = rank, E_{-w} = dual of E_w. W_+ = W_{>=1} isotropic, r_+ = its rank, r_0 = rank E_0, 2r_+ + r_0 = n.
Let N <= n be the number of a with c_a != 0 (strata with other c_a = 0 have fewer poles and are treated alone). k = skew, p = symmetric endomorphisms of E. F^i = those raising weight by i. k_i, p_i = graded parts.
Claim: c_a in W_+(a). Reason: (x-a)phi is a regular section of the subbundle F^2 p, so v->(c,v)c maps W_j(a) to W_{j+2}(a). If w is maximal with c in W_w, take j=-w:
W_{-w} is not in c^perp, so c in W_{2-w}, so w >= 2-w, so w >= 1.

Step 3 (dimension). Complex K: F^0 k -> Q, X -> [X,phi]. Q = sections of F^2 p with simple poles at the N points and residues in c_a (sym) W_+(a).
Q contains F^2 p with skyscraper quotient of length N r_+ (u -> c(sym)u is injective for c != 0, and W_+ (sym) W_+ lies in F^2 p).
At a general point of a stratum with constant type and degrees (finitely many strata), first-order deformations of (W,phi,c) modulo so_n inject into H^1(K).
The so_n directions have rank n(n-1)/2 - h^0(K). So dim(stratum) - n(n-1)/2 <= h^1 - h^0.
ad e: g_{>=0} -> g_{>=2} is onto (sl2), it respects the two types, so the cokernel of K is torsion and H^2(K) = 0. Hence the excess is <= chi(Q) - chi(F^0 k)
= deg p_{>=2} - deg k_{>=0} + rk p_{>=2} - rk k_{>=0} + N r_+, and rk p_{>=2} - rk k_{>=0} = -dim(k^e) <= 0.

Step 4 (degrees).
- deg k_0 = 0 (End(E_w) for w>0, plus Lambda^2 E_0, all degree 0).
- For i>=2, p_i and k_i agree except on Hom(E_{-b},E_b), i=2b, b>=1: Sym^2 E_b against Lambda^2 E_b. Difference of degrees 2 deg E_b. Sum = 2 deg W_+ <= 0 (subbundle of a trivial bundle).
- i=1: g_1 = two copies of k_1. ad(gr phi): g_{-1}->g_1 is generically an isomorphism, g_{-1} = dual of g_1. The residue of gr phi at a is nonzero only E_{-1}->E_1, rank <= 1.
  So the residue of ad on g_{-1} has rank <= 2 r_0 (Hom(E_0,E_{-1}) and Hom(E_1,E_0)). The determinant has pole order <= 2 r_0 at each of N points.
  So 2 deg g_1 >= -2 r_0
[... 8488 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T23:01:47

````
command:
cd /WORK/PC-9014207; cat input/proposal_issue.md | cut -c1-3000; cat input/proposal_comments.md | head -20; cat out/log.md out/sources.md; ls -R dl | head -40; ls scripts runs
````

### TOOL RESULT  2026-12-29T23:01:47

````
# [Newly posed problem] Is the maximum hidden dimension in two-band Franck–Condon spectra asymptotic to n²/2?

### Origin

Newly posed from my own research

### Field

Molecular spectroscopy — harmonic Franck–Condon intensities and Duschinsky mode mixing.

### Statement

How much mode mixing can remain undetermined by an exact cold spectrum if two groups of modes are internally degenerate?

Take $n\ge1$ modes per group. In mass-weighted final coordinates, with $\hbar=1$, use

$$
\mathcal H_i=\tfrac12(p^Tp+q^TH^2q),\qquad
\mathcal H_f=\tfrac12(p^Tp+q^T\Omega^2q),\qquad
\Omega=\operatorname{diag}(I_n,\sqrt2 I_n).
$$

Here $q\in\mathbb R^{2n}$, $p=-i\nabla_q$. There is no displacement. The electronic transition moment is constant. The real symmetric positive definite initial frequency matrix $H$ has known distinct eigenvalues. Its eigenvectors describe the mixing. Assume **each of its two diagonal blocks also has simple spectrum**. Choose the two final bases so that

$$
H=\begin{pmatrix}A&C\\ C^T&B\end{pmatrix}
$$

with $A,B$ diagonal, each strictly increasing. Only row and column signs of $C$ remain as basis freedom. These finite choices do not affect dimension.

Starting in the initial ground state, measure every normalized line strength at excitation energy $k+\sqrt2\,l$ above the final zero point:

$$
p_{kl}=\sum_{|\alpha|=k,\ |\beta|=l}
|\langle \alpha,\beta;\Omega\mid 0;H\rangle|^2,\qquad k,l\ge0.
$$

The final occupations $\alpha,\beta$ are $n$-tuples of nonnegative integers and the bars sum occupations. Let $d_n$ be the maximum over attainable data (initial frequencies and all line strengths) of the real semialgebraic dimension of the set of admissible triples $(A,B,C)$ giving those same data.

**Prove or disprove**

$$
\lim_{n\to\infty} d_n/n^2=1/2.
$$

Equivalently for computing this maximum, fix the polynomial

$$
D_H(x,y)=\det\left(\operatorname{diag}(xI_n,yI_n)-H\right)
$$

and maximize the dimension of its fiber over all admissible $D_H$. Indeed Mehler summation determines the product $D_H(-u,-v)u^nv^nD_H(-1/u,-2/v)$ as a polynomial in $u,v$ from the data. Polynomial factorization leaves only finitely many choices for $D_H$, whose top coefficient is one. Conversely $D_H$ fixes the data. See Section 3 of the note.

### Best known result

We obtain for review

$$
\frac{n^2}{2}-O(n^{3/2})\le d_n\le(n-1)^2.
$$

The lower bound uses spectra also produced by independent pairs, one mode per group in each pair. For the particular sequence of data used in that construction we prove an upper bound $n(n-1)/2$ against **all** competitors. For one eight-mode data set the dimension is exactly two: both independent pairs and a dense cross block of rank two give the same lines.

For generic parameters there are only finitely many models with the same data. The question concerns the worst case.

### What has been tried

The trace of a Schur complement fixes the squared row and column norms of $C$ by residues, giving the general upper bound. A squared-minor expansion gives a generically invertible Jacobian. At the two eight-mode examples that Jacobian instead has nullities 12 and 4, both too large to count actual parameters.

For the lower bound, after a common frequency shift the paired models give

$$
D_{H-cI}(x,y)=\prod_{j=1}^n[xy-1-a_j(x+y)]
$$

for distinct real $a_j$. The matrix in the Schur complement has known eigenvalue branches $(a_jx+1)/(x-a_j)$ that all meet at $x=\pm i$. We build real orthogonal changes depending rationally on $x$ and count the allowed local Taylor coefficients after removing poles. A double cover handles unit eigenvectors that need square roots in the upper bound. This count uses the special collision pattern; the general determinant need not even have rational branches.

### Why it matters

The cold Franck–Condon profile sums transitions at the same energy [1]. Even a noiseless spectrum of independent vibrational pairs can conceal extensive mixing between pairs. The question asks whether any other spec
[... 9476 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T23:01:47

````
command:
cd /WORK/PC-9014207; sed -n '1,262p' dl/note/proof.md | cut -c1-2500
````

### TOOL RESULT  2026-12-29T23:01:47

````
# 1. How much mixing can a spectrum hide?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers, including equal supervision and computing resources.

Consider a harmonic Franck–Condon experiment with no displacement and a constant electronic transition moment. The initial state is the ground state. All initial frequencies are known and distinct. The final vibrations fall into two exactly degenerate groups with an irrational frequency ratio. Every line strength is given exactly, with no linewidth or truncation. The degeneracy inside each group is the only loss of resolution in the excitation energies.

**Question.** With $n$ modes per final group, is the largest real dimension $d_n$ of an indistinguishable family of mode mixings asymptotic to $n^2/2$? Section 2 gives precise conventions. In particular rotations of either degenerate group do not count.

## Results offered for review

We obtain
$$
 \tfrac12 n^2-O(n^{3/2})\ \le\ d_n\ \le\ (n-1)^2 .
$$
At generic parameter values even a one-dimensional family is impossible. The lower bound comes from exceptional spectra which can also be produced by **independent pairs**, one mode from each group per pair. For the particular sequence of spectra used in the lower bound, we prove the matching leading upper bound $n(n-1)/2$, allowing competitors that mix all the modes. The open part concerns arbitrary data.

Sections 5–6 give a small example without local algebra. A connected pattern and four independent pairs give identical spectra; a two-real-parameter family passes through the connected example. Sections 7–13 count dimensions by keeping track of the behavior at two complex frequencies of an auxiliary matrix. Section 14 proves the exact dimension for eight specific modes. Section 15 discusses finite tests.

The matrices studied here are allowed to be arbitrary within the stated harmonic model. Large exact degeneracies are an idealization. Neither typical molecules nor approximate data are claimed to behave like these worst cases.

\newpage

# 2. Physical model and dimension

In mass-weighted final normal coordinates, with $\hbar=1$, take
$$
 \mathcal H_i=\tfrac12(p^Tp+q^TH^2q),\qquad
 \mathcal H_f=\tfrac12(p^Tp+q^T\Omega^2q),\qquad
 \Omega=\operatorname{diag}(I_n,\sqrt2 I_n).
$$
Here $p=-i\nabla_q$, $q\in\mathbb R^{2n}$, and $H$ is real symmetric positive definite with simple spectrum. Thus $H=U\operatorname{diag}(\nu_j)U^T$, with the known initial frequencies $\nu_j$ in increasing order. The orthogonal matrix $U$ mixes the modes. The signs of its columns are immaterial. Requiring determinant $+1$ would give the same $H$.

Given are the total line strengths at excitation energies $k+\sqrt2\,l$ above the final zero point, for all integers $k,l\ge0$:
$$
 p_{kl}=\sum_{|\alpha|=k,\ |\beta|=l}
 |\langle \alpha,\beta;\Omega\mid 0;H\rangle|^2 .
$$
Here $|\alpha|$ sums the $n$ nonnegative occupations, and likewise for $\beta$. Normalize the total to one. These are norms of spectral projections and are unchanged under separate orthogonal changes of the two final bases.

## Removing that freedom

Require **both diagonal blocks of $H$ to have simple spectra**. This is an extra restriction on the model, not a consequence of simple initial frequencies. Choose the two final bases so that
$$
 H=\begin{pmatrix}A&C\\C^T&B\end{pmatrix}
$$
with $A,B$ diagonal, each strictly increasing. Only row and column signs of $C$ remain free; a finite quotient preserves dimension. Define $d_n$ to be the **maximum**, over attainable data $(\nu,p)$, of the real semialgebraic dimension of the set of such triples $(A,B,C)$ producing those data. Equivalently take the largest dimension of smooth semialgebraic pieces. The finite description below justifies the use of this dimension.

\newpage

# 3. Replacing the infinite line list

Put $D_H(x,y)=\det(\operatorname{diag}(xI_n,yI_n)-H)$, and set
$$
 Z=\operatorname{diag}(z I_n,w I_n),\qquad
 R=\Omega(I-Z)(I+Z)^{-1},\qquad S=\Omega^2 R^
[... 14319 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T23:05:33

````
command:
cd /WORK/PC-9014207; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (session start 2026-12-29 23:01 UTC)
- Upper bound (Route A) refereed by hand: OK. Work at general point of a COMPONENT Z of S (no finiteness of strata needed). Skew X_U from averaging Y and -Y^T.
- Lower bound simplified: curve is xy-1=a_j(x+y); p=x+y,q=xy-1 are local coords at (i,-i) => n lines q=a_j p. Work with C[[s]] lattices stable under s*diag(a).
  Existence: persymmetric Hessenberg TOEPLITZ matrix with any prescribed char poly (triangular in c_k, factor n-k). Dimension: Krull lower bound, no independence lemma needed.
  weights s_j=2k+1-2j, s_0=n-2k^2, k=floor(sqrt((n-1)/2)): d_n >= n^2/2-(2sqrt2/3)n^1.5-10n.
- Residue criterion: phi nilpotent for all x iff B nilpotent and c_a^T phi_a^k c_a=0, k<n, phi_a=B+sum_{b!=a}c_b c_b^T/(a-b).
- Expect |S(F_p)| ~ 2p^14 for n=4.
E
cat > out/src/count4.c <<'E'
// Exact number of points over F_p of the zero fibre S for n=4.
// phi nilpotent for all x  <=>  B nilpotent and c_a^T phi_a^k c_a = 0 for k=0..3 and all a.
// usage: count4 p part nparts   (nodes a = 0,1,2,3)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 4
typedef long long ll; static int p; static int inv[64];
static ll key(int B[N][N]){ll k=0;for(int i=0;i<N;i++)for(int j=i;j<N;j++)k=k*p+B[i][j];return k;}
static void unkey(ll k,int B[N][N]){for(int i=N-1;i>=0;i--)for(int j=N-1;j>=i;j--){B[i][j]=B[j][i]=k%p;k/=p;}}
static int nil(int B[N][N]){int C[N][N],D[N][N];
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){int s=0;for(int k=0;k<N;k++)s+=B[i][k]*B[k][j];C[i][j]=s%p;}
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){int s=0;for(int k=0;k<N;k++)s+=C[i][k]*C[k][j];D[i][j]=s%p;if(D[i][j])return 0;}
 return 1;}
static int V[4000][N],w[4000],nv; static int nzv[4000][N],nz;
static int cond(int B[N][N],int*c[N],int a){ // c_a^T phi_a^k c_a, k=1..3
 int *v=c[a],u[N],t[N];memcpy(u,v,sizeof u);
 for(int k=1;k<N;k++){
  for(int i=0;i<N;i++){int s=0;for(int j=0;j<N;j++)s+=B[i][j]*u[j];t[i]=s;}
  for(int b=0;b<N;b++)if(b!=a&&c[b]){int d=0;for(int j=0;j<N;j++)d+=c[b][j]*u[j];d=(d%p)*inv[((a-b)%p+p)%p]%p;for(int i=0;i<N;i++)t[i]+=d*c[b][i];}
  int s=0;for(int i=0;i<N;i++){u[i]=t[i]%p;s+=u[i]*v[i];}
  if(s%p)return 0;}
 return 1;}
int main(int ac,char**av){p=atoi(av[1]);int part=atoi(av[2]),np=atoi(av[3]);
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
 // isotropic vectors up to sign
 ll tot=1;for(int i=0;i<N;i++)tot*=p;
 for(ll m=0;m<tot;m++){int v[N];ll q=m;int s=0;for(int i=0;i<N;i++){v[i]=q%p;q/=p;s+=v[i]*v[i];}if(s%p)continue;
  if(m){memcpy(nzv[nz++],v,sizeof v);}
  int f=0;for(int i=0;i<N&&!f;i++)f=v[i]; if(m&&f>p/2)continue; memcpy(V[nv],v,sizeof v);w[nv++]=m?2:1;}
 // nilpotent symmetric B and their orbits under reflections
 ll M=1;for(int i=0;i<10;i++)M*=p; char*st=calloc(M,1);ll nn=0;
 for(ll k=0;k<M;k++){int B[N][N];unkey(k,B);if((B[0][0]+B[1][1]+B[2][2]+B[3][3])%p)continue;if(nil(B)){st[k]=1;nn++;}}
 ll*q=malloc(sizeof(ll)*nn);ll total=0;int orb=0;
 for(ll k0=0;k0<M;k0++)if(st[k0]==1){ll h=0,t=0;q[t++]=k0;st[k0]=2;
  while(h<t){int B[N][N];unkey(q[h++],B);
   for(ll m=1;m<tot;m++){int v[N];ll z=m;int s=0;for(int i=0;i<N;i++){v[i]=z%p;z/=p;s+=v[i]*v[i];}s%=p;if(!s)continue;
    int f=0;for(int i=0;i<N&&!f;i++)f=v[i];if(f!=1)continue;
    int c=2*inv[s]%p,R[N][N],T[N][N],D[N][N];
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)R[i][j]=(((i==j)-c*v[i]*v[j])%p+p)%p;
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){int e=0;for(int k=0;k<N;k++)e+=R[i][k]*B[k][j];T[i][j]=e%p;}
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){int e=0;for(int k=0;k<N;k++)e+=T[i][k]*R[k][j];D[i][j]=e%p;}
    ll kk=key(D);if(st[kk]==1){st[kk]=2;q[t++]=kk;}}}
  int B[N][N];unkey(k0,B);ll cnt=0;
  for(int i0=part;i0<nv;i0+=np)for(int i1=0;i1<nv;i1++)for(int i2=0;i2<nv;i2++){
   int*c[N]={V[i0],V[i1],V[i2],0};ll w3=(ll)w[i0]*w[i1]*w[i2];
   int G=0; (void)G;
   for(int i3=0;i3<nv;i3++){c[3]=V[i3];
     if(cond(B,c,3)&&cond(B,c,0)&&cond(B,c,1)&&cond(B,c,2))cnt+=w3*w[i3];}}
  orb++;total+=cnt*t;
  printf("p=%d part=%d orbit=%d size=%lld count=%lld\n",p,part,orb,t,cnt);fflush(stdout);}
 printf("TOTAL p=%d part=%d/%d nilpotent=%lld orbits=%d isotropic=%d sum=%lld\n",p,part,np,nn,orb,nz+1,total);}
E
gcc -O3 -march=native -o runs/count4 out/src/count4.c && time ./runs/count4 5 0 1 | tail -12
(for i in $(seq 0 11); do ./runs/count4 7 $i 12 > runs/c4_7_$i.log & done; wait; echo done > runs/c4_7.done) > /dev/null 2>&1 &
sleep 1; grep -v "^$" runs/count.log | tail -8
````

### TOOL RESULT  2026-12-29T23:05:44

````
p=5 part=0 orbit=1 size=1 count=4665025
p=5 part=0 orbit=2 size=72 count=780625
p=5 part=0 orbit=3 size=72 count=780625
p=5 part=0 orbit=4 size=1440 count=781585
p=5 part=0 orbit=5 size=14400 count=391073
p=5 part=0 orbit=6 size=14400 count=391073
p=5 part=0 orbit=7 size=1440 count=781585
p=5 part=0 orbit=8 size=720 count=1173185
p=5 part=0 orbit=9 size=480 count=391585
TOTAL p=5 part=0/1 nilpotent=33025 orbits=9 isotropic=145 sum=14663596225

real	0m9.764s
user	0m9.756s
sys	0m0.007s
n=2 p=5 count=249  /p^2=9.960  /p^3=1.992  /p^4=0.398  /p^5=0.080  /p^6=0.016  /p^7=0.003
n=2 p=7 count=1  /p^2=0.020  /p^3=0.003  /p^4=0.000  /p^5=0.000  /p^6=0.000  /p^7=0.000
n=2 p=13 count=4393  /p^2=25.994  /p^3=2.000  /p^4=0.154  /p^5=0.012  /p^6=0.001  /p^7=0.000
n=3 p=5 count=18745  /p^2=749.800  /p^3=149.960  /p^4=29.992  /p^5=5.998  /p^6=1.200  /p^7=0.240
n=3 p=7 count=134449  /p^2=2743.857  /p^3=391.980  /p^4=55.997  /p^5=8.000  /p^6=1.143  /p^7=0.163
````

### TOOL CALL Bash  2026-12-29T23:07:44

````
command:
cd /WORK/PC-9014207; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: d_n <= n^2/2 and d_n >= n^2/2 - (2 sqrt2/3) n^(3/2) - 10 n, hence d_n/n^2 -> 1/2.
Run:  python3 -I verify.py     (numpy only, one core)
A PASS line covers only what is computed here. The general theorems are proved in proof.md."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import itertools, random, sys, time
from fractions import Fraction as Fr
from math import comb, isqrt
import numpy as np

T0 = time.time()
OK = {}
def report(k, ok, text):
    OK[k] = bool(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)

def rank_mod(rows, p):
    """rank over F_p of a list of integer rows (exact)"""
    M = np.array(rows, dtype=np.int64) % p
    if M.size == 0: return 0
    r = 0
    for c in range(M.shape[1]):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        i = r + piv[0]
        if i != r: M[[r, i]] = M[[i, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, p) % p
        idx = np.nonzero(M[:, c])[0]; idx = idx[idx != r]
        M[idx] = (M[idx] - M[idx, c][:, None] * M[r][None, :]) % p
        r += 1
        if r == M.shape[0]: break
    return r

# ---------------------------------------------------------------- zero fibre
def nilpotent_symmetric(n, p):
    pos = [(i, j) for i in range(n) for j in range(i, n)]
    out = []
    size = p ** len(pos)
    for lo in range(0, size, 2_000_000):
        k = np.arange(lo, min(size, lo + 2_000_000), dtype=np.int64)
        B = np.zeros((len(k), n, n), dtype=np.int64); z = k.copy()
        for (i, j) in pos:
            B[:, i, j] = B[:, j, i] = z % p; z //= p
        B = B[np.trace(B, axis1=1, axis2=2) % p == 0]
        P = B
        for _ in range(n - 1): P = np.einsum('aij,ajk->aik', P, B) % p
        out.append(B[~P.any(axis=(1, 2))])
    return np.concatenate(out)

def isotropic(n, p, half):
    """isotropic vectors, optionally one of each pair +-v, with multiplicity"""
    V, w = [], []
    for v in itertools.product(range(p), repeat=n):
        if sum(x * x for x in v) % p: continue
        f = next((x for x in v if x), 0)
        if half and f > p // 2: continue
        V.append(v); w.append(2 if (f and half) else 1)
    return np.array(V, dtype=np.int64), np.array(w, dtype=np.int64)

def count_fixed_B(B, V, w, nodes, p):
    """number of (c_a), c_a isotropic, with c_a^T phi_a^k c_a = 0 for 1<=k<n and all a"""
    n = B.shape[0]; m = len(V); N = len(nodes)
    BV = np.einsum('ai,ij,aj->a', V, B, V) % p
    G2 = (V @ V.T % p) ** 2 % p
    inv = {d: pow(d, -1, p) for d in range(1, p)}
    h = lambda a, b: inv[(nodes[a] - nodes[b]) % p]
    total = 0
    for first in itertools.product(range(m), repeat=N - 2):
        # k=1 conditions as tables over the last two indices (r, s)
        idx = list(first)
        ok = np.ones((m, m), dtype=bool)
        r, s = N - 2, N - 1
        for a in range(N - 2):
            base = BV[idx[a]] + sum(h(a, b) * G2[idx[a], idx[b]] for b in range(N - 2) if b != a)
            ok &= (base + h(a, r) * G2[idx[a]][:, None] + h(a, s) * G2[idx[a]][None, :]) % p == 0
        br = BV + sum(h(r, b) * G2[idx[b]] for b in range(N - 2))
        bs = BV + sum(h(s, b) * G2[idx[b]] for b in range(N - 2))
        ok &= (br[:, None] + h(r, s) * G2) % p == 0
        ok &= (bs[None, :] + h(s, r) * G2) % p == 0
        R, S = np.nonzero(ok)
        if len(R) == 0: continue
        C = np.empty((len(R), N, n), dtype=np.int64)
        for a in range(N - 2): C[:, a] = V[idx[a]]
        C[:, r] = V[R]; C[:, s] = V[S]
        good = np.ones(len(R), dtype=bool)
        for a in range(N):
            u = C[:, a]
            for k in range(1, n):
                t = u @ B
                for b in range(N):
                    if b != a:
                        t = t + (h(a, b) * (np.einsum('xi,xi->x', C[:, b], u) % p) % p)[:, None] * C[:, b]
                u = t % p
                good &= np.einsum('xi,xi->x', u, C[:, a]) % p == 0
        mult = w[R] * w[S]
        for a in idx: mult = mult * w[a]
        total += int(mult[good].sum())
    return total

def orbits(Bs, n, p):
    """orbits of nilpotent symmetric matrices under the group generated by reflections"""
    pw = p ** np.arange(n * n, dtype=np.int64).reshape(n, n)
    keys = {int((B * pw).sum()): i for i, B in enumerate(Bs)}
    refl = []
    for v in itertools.product(range(p), repeat=n):
        q = sum(x * x for x in v) % p; f = next((x for x in v if x), 0)
        if q == 0 or f != 1: continue
        v = np.array(v, dtype=np.int64)
        refl.append((np.eye(n, dtype=np.int64) - 2 * pow(q, -1, p) * np.outer(v, v)) % p)
    refl = np.array(refl); seen = np.zeros(len(Bs), dtype=bool); out = []
    for i in range(len(Bs)):
        if seen[i]: continue
        seen[i] = True; todo = [i]; size = 0
        while todo:
            j = todo.pop(); size += 1
            D = refl @ Bs[j] % p @ refl % p
            for k in np.unique((D * pw).sum(axis=(1, 2))):
                t = keys[int(k)]
                if not seen[t]: seen[t] = True; todo.append(t)
        out.append((Bs[i], size))
    return out

def count_S(n, p):
    V, w = isotropic(n, p, True)
    return sum(size * count_fixed_B(B, V, w, list(range(n)), p)
               for B, size in orbits(nilpotent_symmetric(n, p), n, p))

def brute_S2(p):
    """n=2 straight from the definition: det(y-phi(x)) = y^2 as an identity in x"""
    cnt = 0
    for b1, b2, b3, c1, c2, e1, e2 in itertools.product(range(p), repeat=7):
        # nodes 0 and 1, multiply by x(x-1): trace and determinant are polynomials in x of degree <= 4
        if (b1 + b3) % p: continue
        ok = True
        for (x0, x1, l) in ((1, 0, 0),):   # value at infinity
            if (b1 * b3 - b2 * b2) % p: ok = False
        if not ok or (c1*c1+c2*c2) % p or (e1*e1+e2*e2) % p: continue
        # phi^2 = 0 checked by coefficients: [B,cc]_+ residue conditions and no double poles
        P = lambda x: [[b1*x*(x-1)+c1*c1*(x-1)+e1*e1*x, b2*x*(x-1)+c1*c2*(x-1)+e1*e2*x],
                       [0, b3*x*(x-1)+c2*c2*(x-1)+e2*e2*x]]
        for x in range(5):                  # degree <= 4 polynomial, 5 points (p >= 5)
            m = P(x)
            if (m[0][0]*m[1][1]-m[0][1]**2) % p: ok = False; break
        cnt += ok
    return cnt

def claim1():
    r = []
    c25 = count_S(2, 5); c213 = count_S(2, 13); b = brute_S2(5)
    r.append(c25 == b == 2 * (5**3 - 1) + 1 and c213 == 2 * (13**3 - 1) + 1)
    c3 = count_S(3, 5); r.append(c3 == 6 * (5**5 - 1) + 1)
    c4 = count_S(4, 5); r.append(c4 == 14663596225)
    # growth: compatible with dim S = n(n-1)/2 + floor(n^2/2) = 3, 14 for n = 2, 4 and 6 for n = 3
    r.append(1 < c4 / 5**14 < 5 and 1 < c25 / 5**3 < 5)
    neg = c4 / 5**15 < 1 and c3 != 6 * (5**6 - 1) + 1     # wrong dimensions must not fit
    r.append(neg)
    report(1, all(r), f"exact point counts of the zero fibre: n=2: {c25} (p=5), {c213} (p=13), n=3: {c3}, n=4: {c4} = "
           f"{c4/5**14:.3f}*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.5, 14) itself is Theorem 1")

# ---------------------------------------------------------------- Euler characteristic
def partitions(n, m=None):
    if n == 0: yield []; return
    for k in range(min(n, m or n), 0, -1):
        for q in partitions(n - k, k): yield [k] + q

def euler_excess(E, N):
    """chi(Q)-chi(F^0 k) computed summand by summand.
    E: dict weight -> list of line bundle degrees with E[-w] = -E[w]. Symmetric (skew) elements of E tensor E."""
    L = [(w, d) for w in E for d in E[w]]
    chi = 0; degk1 = 0
    for i in range(len(L)):
        for j in range(i, len(L)):
            wt, dg = L[i][0] + L[j][0], L[i][1] + L[j][1]
            if wt >= 2: chi += dg + 1                 # e_i e_j in p_{>=2}
            if i < j and wt >= 0: chi -= dg + 1       # e_i ^ e_j in k_{>=0}
            if i < j and wt == 1: degk1 += dg
    rp = sum(len(E[w]) for w in E if w > 0)
    return chi + N * rp, degk1, rp, len(E.get(0, []))

def claim2(rng):
    ok = True; tested = 0; best = {}
    for n in range(1, 13):
        for lam in partitions(n):
            ws = {}
            for k in lam:
                for w in range(-k + 1, k, 2): ws[w] = ws.get(w, 0) + 1
            ck = sum(((2*i+1)*k) for i, k in enumerate(lam))            # dim of centralizer in gl_n
            # dim k^e = (dim gl^e - n)/2
            ke = (ck - n) // 2
            for trial in range(4):
                E = {}
                for w in ws:
                    if w > 0:
                        E[w] = [0 if trial == 0 else rng.randint(-3, 3) for _ in range(ws[w])]
                        E[-w] = [-d for d in E[w]]
                if 0 in ws:
                    z = [0 if trial == 0 else rng.randint(-2, 2) for _ in range(ws[0] // 2)]
                    E[0] = z + [-d for d in z] + [0] * (ws[0] % 2)
                N = rng.randint(0, n) if trial else n
                chi, degk1, rp, r0 = euler_excess(E, N)
                degW = sum(sum(E[w]) for w in E if w > 0)
                ok &= chi == N * rp + 2 * degW - degk1 - ke             # formula (8) of proof.md
                ok &= 2 * rp + r0 == n
                if degW <= 0 and 2 * degk1 >= -r0 * N: ok &= 2 * chi <= N * n <= n * n
                if trial == 0: best[n] = max(best.get(n, -10**9), chi)
                tested += 1
    ok &= all(best[n] == n * n // 2 for n in range(2, 13, 2))
    # a stratum with nonconstant filtration, W_+ = span of an isotropic polynomial vector v of degree d:
    # phi = f v v^T / prod(x-a). Its dimension is computed as a rank mod p, and compared with the formula.
    p = 1000033 if pow(1000033 // 2, 1, 2) == 0 else 1000033
    fam = []
    for n, N, d in ((4, 4, 1), (5, 5, 1), (5, 5, 2), (6, 6, 2), (6, 6, 3)):
        dim = vv_dimension(n, N, d)
        E = {1: [-d], -1: [d], 0: [0] * (n - 2)}
        chi = euler_excess(E, N)[0]
        fam.append(dim - n * (n - 1) // 2 == chi and 2 * chi <= n * n)
    ok &= all(fam)
    # negative control: dropping the degree inequality for W_+ breaks the bound
    neg = 2 * euler_excess({1: [3, 3], -1: [-3, -3]}, 4)[0] > 16
    report(2, ok and neg, f"Euler characteristic formula on {tested} graded types n<=12, value n^2/2 reached for even n, "
           "ranks of 5 strata with nonconstant filtration agree")

def vv_dimension(n, N, d):
    """dimension of {f v v^T/prod(x-a): v isotropic of degree d, deg f <= N-2d}: tangent rank mod p at a random point"""
    p = 1000033; rng = random.Random(n * 100 + N * 10 + d)
    # p = 1 mod 4 is needed for i
    p = 1000033
    while p % 4 != 1 or any(p % q == 0 for q in range(2, isqrt(p) + 1)): p += 2
    i_ = next(pow(g, (p - 1) // 4, p) for g in range(2, 99) if pow(g, (p - 1) // 2, p) == p - 1)
    def mul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for s, x in enumerate(a):
            for t, y in enumerate(b): r[s + t] = (r[s + t] + x * y) % p
        return r
    # isotropic polynomial vector: pairs (g+h, (g-h)/i) give 4gh. Choose 4(g1 h1 + g2 h2) + (rest)^2 = 0
    if n >= 4:
        al = [[rng.randrange(1, p) for _ in range(2)] for _ in range(2 * d)]
        def prod(fs):
            r = [1]
            for f in fs: r = mul(r, f)
            return r
        g1, h1 = prod(al[:d]), prod(al[d:]); g2 = prod(al[:d-1] + al[d:d+1]); h2 = [(-x) % p for x in prod(al[d-1:d] + al[d+1:])]
        half = lambda g, h: ([(x + y) % p for x, y in zip(g, h)], [(x - y) * pow(i_, -1, p) % p for x, y in zip(g, h)])
        v = list(half(g1, h1)) + list(half(g2, h2)) + [[0] * (d + 1) for _ in range(n - 4)]
    assert not any(sum(c) % p for c in zip(*[mul(x, x) for x in v]))
    # move the vector by random reflections so that no coordinate is special
    for _ in range(3):
        u = [rng.randrange(p) for _ in range(n)]; q = pow(sum(x * x for x in u) % p, -1, p)
        dot = [sum(u[r] * v[r][k] for r in range(n)) % p for k in range(d + 1)]
        v = [[(v[r][k] - 2 * q * dot[k] * u[r]) % p for k in range(d + 1)] for r in range(n)]
    f = [rng.randrange(1, p) for _ in range(N - 2 * d + 1)]
    # tangent of isotropic cone: kernel of v' -> v.v'
    var = [(r, k) for r in range(n) for k in range(d + 1)]
    eq = [[0] * len(var) for _ in range(2 * d + 1)]
    for c, (r, k) in enumerate(var):
        for t in range(d + 1): eq[k + t][c] = v[r][t]
    kerdim = len(var) - rank_mod(eq, p)
    # image rank of (v',f') -> f'vv^T + f(v'v^T+vv'^T) on the kernel = rank[full;eq] - rank[eq]
    pairs = [(r, s) for r in range(n) for s in range(r, n)]
    cols = []
    for (r0, k0) in var:
        e = [0] * (d + 1); e[k0] = 1; col = []
        for (r, s) in pairs:
            z = [0] * (2 * d + 1)
            if r == r0: z = [(x + y) % p for x, y in zip(z, mul(e, v[s]))]
            if s == r0: z = [(x + y) % p for x, y in zip(z, mul(v[r], e))]
            col += mul(z, f)
        cols.append(col)
    for k in range(len(f)):
        e = [0] * len(f); e[k] = 1; col = []
        for (r, s) in pairs: col += mul(mul(v[r], v[s]), e)
        cols.append(col)
    A = np.array(cols, dtype=np.int64).T
    EQ = np.array([row + [0] * len(f) for row in eq], dtype=np.int64)
    assert kerdim == len(var) - (2 * d + 1)
    return rank_mod(np.vstack([A, EQ]).tolist(), p) - rank_mod(EQ.tolist(), p)

# ---------------------------------------------------------------- lower bound
def charpoly_frac(M):
    n = len(M); c = [Fr(1)]; A = [[Fr(0)] * n for _ in range(n)]
    I = lambda t: [[t if i == j else Fr(0) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        A = [[A[i][j] + (c[-1] if i == j else 0) for j in range(n)] for i in range(n)]
        A = [[sum(M[i][l] * A[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        c.append(-sum(A[i][i] for i in range(n)) / k)
    return c                                                   # x^n + c1 x^(n-1) + ...

def toeplitz(a):
    """Hessenberg Toeplitz matrix with 1 below the diagonal and characteristic polynomial prod(x-a_j)"""
    n = len(a); target = [Fr(1)]
    for r in a: target = [x - Fr(r) * y for x, y in zip(target + [Fr(0)], [Fr(0)] + target)]
    c = [Fr(0)] * n
    mat = lambda: [[c[j - i] if j >= i else Fr(int(j == i - 1)) for j in range(n)] for i in range(n)]
    for k in range(n):
        cur = charpoly_frac(mat())
        c[k] = (cur[k + 1] - target[k + 1]) / (n - k)          # coefficient depends on c_k with slope -(n-k)
    return mat(), target

def weights(s):
    """s = [s_0, s_1, ..., s_h] -> increasing list of weights"""
    w = [0] * s[0]
    for j in range(1, len(s)): w += [j] * s[j] + [-j] * s[j]
    return sorted(w)

def N1_direct(m):
    n = len(m); k = {}; h = {}
    for p in range(n):
        for q in range(p, n):
            d = m[p] + m[q]; h[d] = h.get(d, 0) + 1
            if q > p: k[d] = k.get(d, 0) + 1
    return sum(d * k.get(d, 0) - (d - 1) * h[d] for d in h if d > 0)

def twoN1(s):
    n = s[0] + 2 * sum(s[1:])
    return comb(n, 2) - comb(s[0], 2) - sum(x * x for x in s[1:]) - 2 * sum((2*j-1) * s[j] for j in range(1, len(s)))

def skew_basis(n):
    """J-skew matrices, J the reversal: X = K J with K skew"""
    for i in range(n):
        for j in range(i + 1, n): yield (i, n - 1 - j, 1), (j, n - 1 - i, -1)

def tangent(m, Y, order_shift=2):
    """per order j: basis of J-skew X with weights > j, and rows of the equations [Y,X]_(d >= j+2) = 0"""
    n = len(m); H = 2 * max(m); out = []
    for j in range(H):
        B = [b for b in skew_basis(n) if m[b[0][0]] - m[b[0][1]] > j]
        cols = []
        for b in B:
            X = np.zeros((n, n), dtype=Y.dtype)
            for (r, c, v) in b: X[r, c] = v
            Z = Y @ X - X @ Y
            cols.append([Z[r, c] for r in range(n) for c in range(n) if m[r] - m[c] >= j + order_shift])
        out.append((j, B, cols))
    return out

def claim3(rng):
    ok = True; cnt = 0; full = True
    P = 2147483629 if False else 1000003
    for s in ([2, 1], [3, 1], [2, 2], [4, 1], [2, 1, 1], [3, 2], [3, 3], [2, 3, 1], [4, 3, 1], [3, 5, 3, 1]):
        m = weights(s); n = len(m)
        a = rng.sample(range(-n, n + 1), n)
        X, target = toeplitz(a)
        ok &= charpoly_frac(X) == target
        ok &= all(X[i][j] == X[n-1-j][n-1-i] for i in range(n) for j in range(n))           # J-self-adjoint
        ok &= all(X[i][j] == 0 or m[i] - m[j] <= 1 for i in range(n) for j in range(n))     # weights <= 1
        ok &= 2 * N1_direct(m) == twoN1(s)
        Y = np.array([[x.numerator * pow(x.denominator, -1, P) % P for x in row] for row in X], dtype=np.int64)
        dim = 0
        for j, B, cols in tangent(m, Y):
            if B: dim += len(B) - (rank_mod(cols, P) if cols[0] else 0)
        full &= dim == N1_direct(m); cnt += 1
    # negative control: with a gap in the weights the same matrix violates the stability condition
    m = [-1, -1, 1, 1]; X, _ = toeplitz([0, 1, 2, 3])
    neg = any(X[i][j] != 0 and m[i] - m[j] > 1 for i in range(4) for j in range(4))
    report(3, ok and full and neg, f"Toeplitz point exact, dimension formula exact, tangent dimension equals N_1 (rank mod {P}) for {cnt} weight types")

# power series helpers (last axis = order)
def smul(a, b, K):
    r = np.zeros(K, dtype=complex)
    for i in range(min(K, len(a))): r[i:] += a[i] * b[:K - i]
    return r
def sinv(a, K):
    r = np.zeros(K, dtype=complex); r[0] = 1 / a[0]
    for k in range(1, K): r[k] = -sum(a[i] * r[k - i] for i in range(1, k + 1)) / a[0]
    return r
def ssqrt(a, K):
    r = np.zeros(K, dtype=complex); r[0] = np.sqrt(a[0])
    for k in range(1, K): r[k] = (a[k] - sum(r[i] * r[k - i] for i in range(1, k))) / (2 * r[0])
    return r

def realize(a, m, g_series):
    """real C from the lattice g(s) diag(s^m), g_series[k] = coefficient of s^k. Returns C and the residual of the linear system"""
    n = len(a); h = max(m); K = 3 * h + 2; I = 1j
    G = np.zeros((n, n, K), dtype=complex)                        # t^h * G
    for j in range(n):
        q = smul(np.array([2 * I, 1] + [0] * K, dtype=complex)[:K+1], sinv(np.array([I - a[j], 1] + [0] * K, dtype=complex)[:K+1], K+1), K+1)
        dp = np.array([(k + 1) * q[k] for k in range(K)])         # p = t q(t), p' = sum (k+1) q_k t^k
        w = ssqrt(dp, K); q = q[:K]; qi = sinv(q, K)
        pp = {0: np.eye(1, K, dtype=complex)[0]}
        for k in range(1, K): pp[k] = smul(pp[k-1], q, K); pp[-k] = smul(pp[-k+1], qi, K)
        for c in range(n):
            tot = np.zeros(K, dtype=complex)
            for k in range(len(g_series)):                        # coefficient * p^(m_c + k)
                e = m[c] + k + h
                if e < K: tot[e:] += g_series[k][j, c] * pp[m[c] + k][:K - e]
            G[j, c] = smul(tot, w, K)
    # f = e_l + sum_k u_k t^-k + conj(u_k)(t+2i)^-k, need orders < 0 of f^T G to vanish
    conj = []
    r1 = sinv(np.array([2 * I, 1] + [0] * K, dtype=complex)[:K], K); cur = np.eye(1, K, dtype=complex)[0]
    for k in range(h): cur = smul(cur, r1, K); conj.append(cur)
    rows = lambda ser, shift: ser[:max(0, 2 * h - shift)]
    A = np.zeros((2 * h * n, 2 * n * h), dtype=complex); rhs = np.zeros((2 * h * n, n), dtype=complex)
    # orders of t^(2h) f^T G from 0 to 2h-1 must vanish, t^h G = stored series
    for c in range(n):
        for j in range(n):
            base = np.zeros(2 * h, dtype=complex); base[h:] = G[j, c][:h]
            rhs[c * 2 * h:(c + 1) * 2 * h, j] = -base
            for k in range(1, h + 1):
                s1 = np.zeros(2 * h, dtype=complex); s1[h - k:] = G[j, c][:h + k]
                s2 = np.zeros(2 * h, dtype=complex); s2[h:] = smul(G[j, c], conj[k-1], K)[:h]
                col = 2 * (n * (k - 1) + j)
                A[c * 2 * h:(c + 1) * 2 * h, col] = s1 + s2
                A[c * 2 * h:(c + 1) * 2 * h, col + 1] = 1j * (s1 - s2)
    AR = np.vstack([A.real, A.imag]); BR = np.vstack([rhs.real, rhs.imag])
    sol, *_ = np.linalg.lstsq(AR, BR, rcond=None)
    res = np.abs(AR @ sol - BR).max()
    C = np.zeros((n, n))
    for i in range(n):
        x = a[i]
        for l in range(n):
            val = 1.0 if i == l else 0.0
            for k in range(1, h + 1):
                u = sol[2 * (n * (k - 1) + i), l] + 1j * sol[2 * (n * (k - 1) + i) + 1, l]
                val += 2 * (u / (x - 1j) ** k).real
            C[i, l] = np.sqrt(1 + x * x) * val
    return C, res

def det_error(a, C):
    n = len(a); D = np.diag(a); H = np.block([[D, C], [C.T, D]]); err = 0
    for x in np.linspace(-2.1, 2.3, n + 2):
        for y in np.linspace(-1.9, 2.2, n + 2):
            v = np.linalg.det(np.diag([x] * n + [y] * n) - H); t = np.prod([x * y - 1 - aj * (x + y) for aj in a])
            err = max(err, abs(v - t))
    return err

def claim4():
    ok = True; txt = []
    for a, s in (([-1.3, -0.4, 0.5, 1.2], [2, 1]), ([-1.4, -0.7, 0.1, 0.6, 1.3], [3, 1]),
                 ([-1.5, -0.8, -0.3, 0.35, 0.9, 1.6], [2, 2]), ([-1.5, -0.8, -0.3, 0.35, 0.9, 1.6], [2, 1, 1])):
        a = np.array(a); m = weights(s); n = len(a); J = np.eye(n)[::-1]
        X = np.array([[float(x) for x in r] for r in toeplitz([Fr(x).limit_denominator(100) for x in a])[0]])
        ev, Ve = np.linalg.eig(X); o = np.argsort(ev.real); Ve = Ve[:, o].astype(complex)
        Ve = Ve / np.sqrt(np.einsum('ia,ij,ja->a', Ve, J.astype(complex), Ve))
        g = Ve.T @ J
        ok &= np.abs(g.T @ g - J).max() < 1e-9 and np.abs(g @ X - np.diag(a) @ g).max() < 1e-9
        C0, res = realize(a, m, [g]); e0 = det_error(a, C0); ok &= res < 1e-8 and e0 < 1e-7
        off = np.abs(C0 - np.diag(np.diag(C0))).max(); ok &= off > 1e-2        # really mixed
        dirs = []; quad = 0; eps = 1e-5
        for j, B, cols in tangent(m, X):
            if not B: continue
            A = np.array(cols).T.reshape(-1, len(B)); u, sv, vt = np.linalg.svd(A, full_matrices=True)
            rk = int((sv > 1e-9).sum())
            for vec in vt[rk:]:
                Xj = np.zeros((n, n))
                for co, b in zip(vec, B):
                    for (r, c, v) in b: Xj[r, c] += co * v
                for z in (1, 1j):
                    Cs = []
                    for sg in (1, -1):
                        E = sg * eps * z * Xj
                        ser = [g @ (np.eye(n) + E + E @ E / 2)] if j == 0 else [g] + [np.zeros((n, n))] * (j - 1) + [g @ E]
                        Cp, res = realize(a, m, ser); Cs.append(Cp)
                        quad = max(quad, det_error(a, Cp))
                    dirs.append(((Cs[0] - Cs[1]) / (2 * eps)).ravel())
        sv = np.linalg.svd(np.array(dirs), compute_uv=False)
        rk = int((sv > 1e-4 * sv[0]).sum()); ok &= rk == twoN1(s) == len(dirs) and quad < 1e-5
        txt.append(f"n={n},s={s}: rank {rk}")
    # negative control: a wrong lattice (non-stable frame) must not reproduce the determinant
    rngn = np.random.default_rng(1); K = rngn.normal(size=(4, 4)); K = K - K.T
    a = np.array([-1.3, -0.4, 0.5, 1.2]); J = np.eye(4)[::-1]
    from numpy.linalg import inv
    X = np.array([[float(x) for x in r] for r in toeplitz([Fr(x).limit_denominator(100) for x in a])[0]])
    ev, Ve = np.linalg.eig(X); Ve = Ve[:, np.argsort(ev.real)].astype(complex)
    Ve = Ve / np.sqrt(np.einsum('ia,ij,ja->a', Ve, J.astype(complex), Ve)); g = Ve.T @ J
    Q = inv(np.eye(4) - 0.3 * K @ J) @ (np.eye(4) + 0.3 * K @ J)
    Cbad, _ = realize(a, weights([2, 1]), [g @ Q]); neg = det_error(a, Cbad) > 1e-3
    report(4, ok and neg, "real models built from lattices have the prescribed determinant (floating point), " + ", ".join(txt))

def sqrt_up(num, den=1, scale=10**20):
    """rational upper bound of sqrt(num/den)"""
    return Fr(isqrt(num * scale * scale // den) + 1, scale)

def claim5():
    ok = True; worst = None
    for n in range(1, 3001):
        k = isqrt((n - 1) // 2); s = [n - 2 * k * k] + [2 * k + 1 - 2 * j for j in range(1, k + 1)]
        ok &= 1 <= s[0] <= 4 * k + 2 and all(x >= 1 for x in s)
        low = twoN1(s)
        # stated lower bound rounded UP (upper bound of n^2/2 - (2 sqrt2/3) n^1.5 - 10n needs a LOWER bound of the root)
        root_low = sqrt_up(8 * n**3, 9) - Fr(2, 10**20)
        stated = Fr(n * n, 2) - root_low - 10 * n
        ok &= low >= stated and 2 * low <= n * n
        if n >= 100:
            r = float((Fr(n * n, 2) - low)) / n**1.5; worst = max(worst or 0, r)
    neg = not all(twoN1([n]) >= n * n / 2 - 0.95 * n**1.5 - 10 * n for n in (500, 1000))   # all weights zero gives 0
    n = 10**8; k = isqrt((n - 1) // 2)
    report(5, ok and neg, f"n^2/2-(2sqrt2/3)n^1.5-10n <= 2N_1 <= n^2/2 for all n<=3000, max of (n^2/2-2N_1)/n^1.5 over 100<=n<=3000 is {worst:.4f}")

if __name__ == "__main__":
    rng = random.Random(20261229)
    claim2(rng); claim3(rng); claim4(); claim5(); claim1()
    good = len(OK) == 5 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
E
python3 -c "import numpy,sys;print(numpy.__version__,sys.version)" || true
time python3 -I out/verify.py 2>&1 | tail -30; tail -qn1 runs/c4_7_*.log | head -12; ls runs/c4_7.done
````

### TOOL RESULT  2026-12-29T23:08:14

````
2.3.4 3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
CLAIM 2: PASS  Euler characteristic formula on 1084 graded types n<=12, value n^2/2 reached for even n, ranks of 5 strata with nonconstant filtration agree  [0s]
CLAIM 3: PASS  Toeplitz point exact, dimension formula exact, tangent dimension equals N_1 (rank mod 1000003) for 10 weight types  [6s]
CLAIM 4: PASS  real models built from lattices have the prescribed determinant (floating point), n=4,s=[2, 1]: rank 2, n=5,s=[3, 1]: rank 4, n=6,s=[2, 2]: rank 6, n=6,s=[2, 1, 1]: rank 4  [6s]
CLAIM 5: PASS  n^2/2-(2sqrt2/3)n^1.5-10n <= 2N_1 <= n^2/2 for all n<=3000, max of (n^2/2-2N_1)/n^1.5 over 100<=n<=3000 is 0.9778  [6s]
CLAIM 1: PASS  exact point counts of the zero fibre: n=2: 249 (p=5), 4393 (p=13), n=3: 18745, n=4: 14663596225 = 2.402*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.5, 14) itself is Theorem 1  [30s]
ALL CLAIMS PASS

real	0m29.667s
user	0m29.399s
sys	0m0.248s
TOTAL p=7 part=0/12 nilpotent=247009 orbits=9 isotropic=385 sum=99581399169
TOTAL p=7 part=1/12 nilpotent=247009 orbits=9 isotropic=385 sum=125809521824
TOTAL p=7 part=10/12 nilpotent=247009 orbits=9 isotropic=385 sum=128260709024
TOTAL p=7 part=11/12 nilpotent=247009 orbits=9 isotropic=385 sum=129751418720
TOTAL p=7 part=2/12 nilpotent=247009 orbits=9 isotropic=385 sum=100825077920
TOTAL p=7 part=3/12 nilpotent=247009 orbits=9 isotropic=385 sum=98134649312
TOTAL p=7 part=4/12 nilpotent=247009 orbits=9 isotropic=385 sum=124850994464
TOTAL p=7 part=5/12 nilpotent=247009 orbits=9 isotropic=385 sum=156165648800
TOTAL p=7 part=6/12 nilpotent=247009 orbits=9 isotropic=385 sum=150665085536
TOTAL p=7 part=7/12 nilpotent=247009 orbits=9 isotropic=385 sum=151874594144
TOTAL p=7 part=8/12 nilpotent=247009 orbits=9 isotropic=385 sum=186989174624
TOTAL p=7 part=9/12 nilpotent=247009 orbits=9 isotropic=385 sum=97805087072
runs/c4_7.done
````

### TOOL CALL Bash  2026-12-29T23:08:33

````
command:
cd /WORK/PC-9014207; date -u
python3 -I - <<'E'
import glob,re
s=0
L=[]
for f in sorted(glob.glob('runs/c4_7_*.log')):
    t=open(f).read().strip().split('\n')[-1]; L.append(t); s+=int(re.search(r'sum=(\d+)',t)[1])
print(s,s/7**14)
open('out/runs/count_n4_p7.log','w').write('\n'.join(L)+f'\nSUM {s} ratio to 7^14 {s/7**14:.4f}\n')
p='out/verify.py'; t=open(p).read()
a=t.index('def brute_S2(p):'); b=t.index('def claim1():')
t=t[:a]+'''def brute_S2(p):
    """n=2 straight from the definition: trace and determinant of phi(x) vanish identically in x (nodes 0 and 1)"""
    cnt = 0
    for b1, b2, b3, c1, c2, e1, e2 in itertools.product(range(p), repeat=7):
        # trace: value at infinity and residues at 0 and 1
        if (b1 + b3) % p or (c1*c1 + c2*c2) % p or (e1*e1 + e2*e2) % p: continue
        if (b1*b3 - b2*b2) % p: continue            # determinant at infinity
        ok = True
        for x in range(5):                          # det(x(x-1) phi) has degree <= 4, five points suffice (p >= 5)
            u, f, g = x*(x-1), x-1, x
            if ((b1*u + c1*c1*f + e1*e1*g) * (b3*u + c2*c2*f + e2*e2*g) - (b2*u + c1*c2*f + e1*e2*g)**2) % p:
                ok = False; break
        cnt += ok
    return cnt

'''+t[b:]
t=t.replace("    P = 2147483629 if False else 1000003\n","    P = 1000003\n")
t=t.replace("    p = 1000033 if pow(1000033 // 2, 1, 2) == 0 else 1000033\n","")
t=t.replace("    p = 1000033; rng = random.Random(n * 100 + N * 10 + d)\n","    rng = random.Random(n * 100 + N * 10 + d)\n")
open(p,'w').write(t)
E
cp runs/count.log out/runs/count_n2_n3.log; cp scripts/count.c out/src/count.c; ./runs/count4 5 0 1 > out/runs/count_n4_p5.log &
T=/TOOLS
python3 -I $T/list_issues.py PC-9014207 | tail -3 &
python3 -I $T/list_issues.py PC-9014207 --comments 14207 2>&1 | cut -c1-300 | tail -8 &
python3 -I $T/list_citing.py 1906.04475 --grep symmetric,nilpotent,orthogonal,cone 2>&1 | cut -c1-200 | tail -15 &
python3 -I $T/list_citing.py 2407.00961 --grep nilpotent,cone,symmetric 2>&1 | cut -c1-200 | tail -12 &
python3 -I $T/read_paper.py 1906.04475 --lines 1100-1206 | cut -c1-600 | head -75 &
wait
grep -n "count.log" scripts/count.c | head -3; grep -nE "plan|brief|prior|preparation" out/src/*.c out/runs/* | head
````

### TOOL CALL WebSearch  2026-12-29T23:08:33

````
query:
dimension of global nilpotent cone symmetric pair GL_n O_n Higgs bundles nilpotent symmetric matrices rational functions simple poles bound fibre dimension

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T23:08:34

````
query:
dimension of families of symmetric determinantal representations of singular plane curves theta characteristics self-dual torsion-free sheaves maximal dimension thesis

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T23:08:35

````
query:
Franck-Condon spectrum Duschinsky matrix non-uniqueness degenerate final frequencies ambiguity dimension n^2/2 github.io OR Zenodo 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T23:08:36

````
query:
Hitchin fibration symmetric pairs (GL_n, O_n) nilpotent cone not equidimensional dimension upper bound real forms Laumon Ginzburg Lagrangian

mode:
standard
````

### TOOL RESULT  2026-12-29T23:08:59

````
Tue Dec 29 23:08:33 UTC 2026
1550713360609 2.2864355736158384
 1100: 
 1101: $\{({\mathcal{E}},K^{\scriptscriptstyle\bullet})|_{U_{i}}\oplus({\mathcal{E}},K^{\scriptscriptstyle\bullet})|_{U_{i}}\}$
 1102: 
 1103: with the local Higgs field $\begin{bmatrix}\theta&\psi_{i}\\
 1104: 0&\theta\end{bmatrix}$. One can check that the gluing condition of the local Higgs fields:
 1105: 
 1106: $\begin{bmatrix}\theta&\psi_{i}\\
 1107: 0&\theta\end{bmatrix}\begin{bmatrix}I&\varphi_{ij}\\
 1108: 0&I\end{bmatrix}=\begin{bmatrix}I&\varphi_{ij}\\
 1109: 0&I\end{bmatrix}\begin{bmatrix}\theta&\psi_{j}\\
 1110: 0&\theta\end{bmatrix}$
 1111: 
 1112: is equivalent to the cocycle condition
 1113: 
 1114: $\delta(\psi_{i})_{ab}=ad(\theta)(\varphi_{ab}).$
 1115: 
 1116: If $((\varphi_{ij}),(\psi_{i}))$ is a coboundary, i.e.,
 1117: 
 1118: $((\varphi_{ij}),(\psi_{i}))=\left((\varphi_{i}^{\prime}-\varphi_{j}^{\prime}),(ad(\theta)(\varphi_{i}^{\prime}))\right).$
 1119: 
 1120: One can check :
 1121: 
 1122: $\begin{bmatrix}-\varphi^{\prime}_{i}\\
 1123: I\end{bmatrix}:({\mathcal{E}},K^{\scriptscriptstyle\bullet})|_{U_{i}}\to({\mathcal{E}},K^{\scriptscriptstyle\bullet})|_{U_{i}}\oplus({\mathcal{E}},K^{\scriptscriptstyle\bullet})|_{U_{i}}$
 1124: 
 1125: can be glued to a global splitting of filtered Higgs bundles.∎∎
 1126: 
 1127: The filtration $K^{\scriptscriptstyle\bullet}$ of bundles on $E$ is equivalent as a ${\mathcal{P}}$ reduction of $E$, where ${\mathcal{P}}\subset\operatorname{GL}_{r}$ is the corresponding parabolic subgroup. We denote the principal ${\mathcal{P}}$-bundle by ${}^{\mathcal{P}}E$, and let $U\subset{\mathcal{P}}$ be the unipotent radical. We denote their Lie algebras by $\mathfrak{n}$, $\mathfrak{p}$. Thus ${\mathcal{E}}nd^{\text{fil}}(E)\cong ad_{{}^{\mathcal{P}}E}$, ${\mathcal{E}}nd^{\text{s-fil}}({\mathcal{E}})\cong ad_{{}^{\mathcal{P}}E}(\mathfrak{n})$.
 1128: 
 1129: By Lemma 6.3 , we have $P_{x}\subset{\mathcal{P}}$ for all $x\in D$. Denoting by $\mathfrak{p}_{x}$ the Lie algebra of $P_{x}$, we have
 1130: 
 1131: (6.4)
 1132: 
 1133: $0\to{\mathcal{P}}ar{\mathcal{E}}nd({\mathcal{E}})\cap{\mathcal{E}}nd^{\text{fil}}(E)\to{\mathcal{E}}nd^{\text{fil}}(E)\to\bigoplus_{x\in D}i_{x*}\text{ }\mathfrak{p}_{/\mathfrak{p}_{x}}\to 0.$
 1134: 
 1135: According to ( 6.4 ) we have
 1136: 
 1137: $0\to{\mathcal{A}}^{\scriptscriptstyle\bullet}\to{\mathcal{A}}^{\prime{\scriptscriptstyle\bullet}}\to\bigoplus_{x}i_{x*}\text{ }\mathfrak{p}_{/\mathfrak{p}_{x}}\to 0,$
 1138: 
 1139: where ${\mathcal{A}}^{\prime\bullet}$ is
 1140: 
 1141: $0\to{\mathcal{E}}nd^{\text{fil}}(E)\xrightarrow{ad(\theta)}{\mathcal{E}}nd^{\text{s-fil}}(E)\otimes\omega_{X}(D)\to 0.$
 1142: 
 1143: We also need the following Lemmas.
 1144: 
 1145: ###### Lemma 6.5 .
 1146: 
 1147: Let ${\mathcal{P}}$ be a parabolic subgroup of $\operatorname{GL}_{r}$ and $U$ be its unipotent radical. We denote by $\mathfrak{p}$, ${\mathfrak{g}}$ and $\mathfrak{n}$ their Lie algebras and ${\mathcal{P}}$ acts on them by conjugation. One has $\mathfrak{n}^{\vee}\cong\mathfrak{g}/\mathfrak{p}$ as a ${\mathcal{P}}$-linear representation.
 1148: 
 1149: ###### Proof.
 1150: 
 1151: For ${\mathfrak{g}}=\mathfrak{gl}_{r}$, the form $\beta:{\mathfrak{g}}\times{\mathfrak{g}}\to k\quad(A,B)\mapsto{\operatorname{tr}}(AB)$ is a non-degenerate $\operatorname{GL}_{r}$-equivariant bilinear form. Thus the isomorphism holds.∎∎
 1152: 
 1153: ###### Lemma 6.6 .
 1154: 
 1155: Let $E$ be a finite dimensional vector space over a field. $\theta:E\to E$ is a nilpotent endomorphism and $\mathfrak{p}$ is the parabolic algebra preserving the decreasing filtration given by $\{\operatorname{Ker}(\theta^{i})\}$. Let $\mathfrak{n}$ be the nilpotent radical. Then $ad(\theta):\mathfrak{p}\to\mathfrak{n}$ is surjective.
 1156: 
 1157: ###### Proof.
 1158: 
 1159: Make an induction on the number of Levi factors of $\mathfrak{p}$.∎∎
 1160: 
 1161: ###### Proposition 6.7 .
 1162: 
 1163: We get the dimension estimate
 1164:
[... 1470 more characters cut ...]
````

### TOOL RESULT  2026-12-29T23:09:04

````
Web search results for query: "Franck-Condon spectrum Duschinsky matrix non-uniqueness degenerate final frequencies ambiguity dimension n^2/2 github.io OR Zenodo 2026"

Links: [{"title":"Next Article in Journal","url":"https://mdpi.com/2673-9909/2/4/39/htm"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2011.05553"},{"title":"High-Order Response Functions with Duschinsky Coupling and Finite Temperature: Application to Two-Dimensional Resonance Raman Spectroscopy","url":"https://arxiv.org/pdf/2608.03879"},{"title":"1. Introduction","url":"https://mdpi.com/2673-9909/2/4/39"},{"title":"pgopher.chm.bris.ac.uk","url":"https://pgopher.chm.bris.ac.uk/Help/dushinskyform.htm"},{"title":"Vibrationally Resolved Attosecond Transient Absorption Spectroscopy of Polyatomic Molecules","url":"https://arxiv.org/pdf/2612.12305"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2507.19442"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1412.8427v1"},{"title":"Franck-Condon factors by counting perfect matchings of graphs with loops","url":"https://arxiv.org/pdf/1811.09597"},{"title":"Isotope effects in the electronic spectra of ammonia from ab initio semiclassical dynamics","url":"https://arxiv.org/pdf/2306.17633"}]

The search didn't turn up a source on the specific point you asked about: non-uniqueness of the Duschinsky matrix when final-state frequencies are degenerate, or an n²/2 ambiguity dimension. I also left out the "github.io OR Zenodo" operators, since the search tool doesn't support them.

What the results do cover:

- **Basic definition:** A Duschinsky matrix is the linear map between the normal-mode coordinates of two electronic states. One source describes it as the rotation matrix J is defined via a rotation angle θ, applied in a two-dimensional harmonic-oscillator model.
- **Mixing and frequency change:** One source notes that the matrix encodes both the frequency change and the mode mixing effects, and that the normal-mode relation is q′ = Uq + Δq.
- **Orthogonality:** Another gives the Duschinsky transformation as the orthogonal matrix O_D = O_final^T O_in, which maps the normal axes of vibration associated to the two electronic surfaces.
- **Computational difficulty:** One paper says that computing Franck–Condon factors with Duschinsky mode mixing represents a computationally difficult problem and various strategies have been developed to overcome the difficulties.

None of these addresses how degenerate final frequencies make the decomposition ambiguous. For that, a more specific search on degenerate-mode or Duschinsky-matrix uniqueness, or on the Zenodo or github.io sources directly, would be needed.


````

### TOOL RESULT  2026-12-29T23:09:05

````
Web search results for query: "dimension of families of symmetric determinantal representations of singular plane curves theta characteristics self-dual torsion-free sheaves maximal dimension thesis"

Links: [{"title":"On the symmetric determinantal representations of the Fermat curves of prime degree","url":"https://ar5iv.labs.arxiv.org/html/1412.8345"},{"title":"On intersections of symmetric determinantal varieties and theta characteristics of canonical curves","url":"https://ar5iv.labs.arxiv.org/html/2109.08740"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1412.8345"},{"title":"The local-global principle for symmetric determinantal representations of smooth plane curves","url":"https://ar5iv.labs.arxiv.org/html/1412.8336"},{"title":"The local-global principle for symmetric determinantal representations of smooth plane curves in characteristic two","url":"https://ar5iv.labs.arxiv.org/html/1412.8343"},{"title":"Determinantal representations of singular hypersurfaces in P^n","url":"https://arxiv.org/pdf/0906.3012"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1412.8343v2"},{"title":"s11139 016 9775 3","url":"https://link.springer.com/article/10.1007/s11139-016-9775-3"},{"title":"Elementary Transformations of Pfaffian Representations of Plane Curves","url":"https://arxiv.org/pdf/0908.3554"},{"title":"The local-global principle for symmetric determinantal representations of smooth plane curves","url":"https://arxiv.org/pdf/1412.8336"}]

I didn't find a source that states the dimension of these families or a thesis on maximal dimension. The results do cover the surrounding theory:

- **Smooth vs. singular curves:** Over an algebraically closed field of characteristic zero, every plane curve, singular ones included, admits a symmetric determinantal representation. When K is algebraically closed of characteristic zero, all plane curves (including singular ones) admit symmetric determinantal representations. Singular curves were treated earlier by Barth and Catanese, per For singular curves this was proved in [Barth1977, §2 and §7] and in [Catanese1981, prop. 2.28].
- **Theta characteristics:** For smooth plane curves, symmetric representations correspond to non-effective theta characteristics. One result states that a smooth plane curve over a field K admits a symmetric determinantal representation over K if and only if there is a non-effective theta characteristic L on C.
- **Classification:** Vinnikov classified determinantal representations of smooth plane curves, and Ball and Vinnikov extended the ordinary case to multiple nodal curves (For smooth (irreducible, reduced) plane curves the ordinary/symmetric/self-adjoint determinantal representations have been classified in [Vinnikov1989][Vinnikov1993]; In [Ball-Vinnikov1996, theorem 3.2] the classification of ordinary determinantal representations was extended to the case of multiple nodal curves).
- **Dimension-related work:** Kerner and Vinnikov's paper on singular hypersurfaces covers symmetric representations of singular curves, but the excerpt doesn't give a dimension count. Ishitsuka and Ito's papers focus on arithmetic (local-global principles over fields), not dimension.

For the specific dimension result, I'd suggest searching for Kerner–Vinnikov's "Determinantal representations of singular hypersurfaces" in full, Wall's "Nets of quadrics and theta-characteristics of singular curves," or theses on symmetric determinantal representations of singular plane curves.


````

### TOOL RESULT  2026-12-29T23:09:05

````
Web search results for query: "Hitchin fibration symmetric pairs (GL_n, O_n) nilpotent cone not equidimensional dimension upper bound real forms Laumon Ginzburg Lagrangian"

Links: [{"title":"MH Draft","url":"https://math.uchicago.edu/~hameist/MH_Draft.pdf"},{"title":"The Hitchin Fibration for Symmetric Pairs","url":"https://arxiv.org/html/2407.00961v3"},{"title":"The Hitchin Fibration for Symmetric Pairs","url":"https://arxiv.org/html/2407.00961v2"},{"title":"Hameister uchicago 0330D 17465","url":"https://knowledge.uchicago.edu/record/12414/files/Hameister_uchicago_0330D_17465.pdf"},{"title":"ox.ac.uk","url":"https://people.maths.ox.ac.uk/hitchin/files/StudentsTheses/branco.pdf"},{"title":"The Hitchin Fibration for Symmetric Pairs","url":"https://arxiv.org/pdf/2407.00961"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2604.01331v1"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2604.01331v2"},{"title":"Narasimhan–Ramanan branes and wobbly Higgs bundles","url":"https://ar5iv.labs.arxiv.org/html/2302.02736"},{"title":"A Non-Linear Deformation of the Hitchin Dynamical System","url":"https://arxiv.org/pdf/alg-geom/9504017"}]

The search didn't turn up a result that addresses your exact question: the dimension bound for the nilpotent cone in the (GL_n, O_n) case, or a Laumon/Ginzburg Lagrangian statement for that pair. The results are mostly about the general symmetric-pair Hitchin fibration.

- **Hameister–Morrissey, "The Hitchin Fibration for Symmetric Pairs" (arXiv 2407.00961):** This is the most relevant source. It introduces a "regular quotient" for the symmetric-pair Hitchin fibration. It also notes that the generic fibers of the Hitchin fibration for symmetric spaces involve two novel geometric behaviors: First, there may be unexpected components in fibers. Their theorem treats a symmetric pair with G simple and singles out the split case on SO_4n as an exception. The search showed only fragments of that theorem, so check the full statement before relying on it.
- **Hameister's dissertation (University of Chicago):** It has a section on the symmetric pair (GL_2n, GL_n × GL_n), which is a neighbouring case rather than (GL_n, O_n). It also says that Hitchin and Schaposnik give a symmetric pair for which the fibers are not abelian varieties in general. This is a warning that fibres can fail to be nice in the symmetric setting.
- **Laumon's Lagrangian result:** One source recalls that the main theorem of [L] states that the nilpotent cone is Lagrangian in the moduli stack of Higgs pairs. That is the classical untwisted, non-symmetric case, so it does not settle the symmetric-pair question directly.
- **Nilpotent cone components:** A 2026 preprint notes that an example of an irregular component is the inclusion of the moduli space of stable bundles in the nilpotent cone of the Hitchin fibration. This is useful background on why components can be non-equidimensional.

For the specific (GL_n, O_n) question, the next steps would be to read the full Hameister–Morrissey paper, particularly its section on the fibre structure and any dimension statements, and to search for work by Ngô and Morrissey on regular quotients or for Ginzburg's work on nilpotent cones of symmetric pairs.


````

### TOOL RESULT  2026-12-29T23:09:06

````
Web search results for query: "dimension of global nilpotent cone symmetric pair GL_n O_n Higgs bundles nilpotent symmetric matrices rational functions simple poles bound fibre dimension"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1712.07362"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1712.07362v3"},{"title":"Critical loci for Higgs bundles","url":"https://arxiv.org/pdf/1712.09928"},{"title":"Counting Irreducible Components of the Semistable Global Nilpotent Cone","url":"https://arxiv.org/pdf/2610.26085"},{"title":"Irreducibility of moduli of semistable Chains and applications to U(p,q)-Higgs bundles","url":"https://arxiv.org/pdf/1703.06168"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10185532"},{"title":"MH Draft","url":"https://math.uchicago.edu/~hameist/MH_Draft.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.01331.pdf"},{"title":"Moduli stacks of Higgs bundles on stable curves","url":"https://arxiv.org/pdf/2310.07778"},{"title":"Stratifications on the Nilpotent Cone of the moduli space of Hitchin pairs","url":"https://arxiv.org/pdf/2006.08837"}]

The search didn't find a source that addresses your specific question: the dimension of the global nilpotent cone for the GL_n/O_n symmetric pair, or a bound on fibre dimension via rational functions with simple poles. It returned general results on the global nilpotent cone for ordinary Higgs bundles, plus one pointer to the symmetric-pair setting.

- **Ordinary case:** By [12] and [7], the fibers of h when considered in Higgs_n^{d,ss} are of pure dimension n^2(g-1)+1, and this implies that the irreducible components in h^{-1}(0) cannot have larger dimension. This is for GL_n Higgs bundles, not the symmetric-pair version.
- **General reductive groups:** The global nilpotent cone is a Lagrangian in the moduli stack of G-Higgs bundles.
- **Symmetric pairs:** Essentially it corresponds to replacing the adjoint action of G on g by the action of H on p, where (p, H) is a symmetric pair. The same source notes that in the symmetric pair case the fibration has been studied via spectral covers, but the results it lists are not in the snippet.

I'd suggest a follow-up search on "symmetric pair Hitchin fibration nilpotent cone dimension" or on the Chuang–Diaconescu–Pan / Mochizuki-style treatments of GL_n/O_n Higgs bundles, which likely contain the rational-function argument you're describing.


````

## ASSISTANT  2026-12-29T23:09:09

Nothing public settles this, and the problem has no public issues. I'll take a quick look at the three closest hits (Hameister's thesis, that draft, and arXiv 2604.01331), then write everything up.

### TOOL CALL Bash  2026-12-29T23:09:13

````
command:
cd /WORK/PC-9014207; mkdir -p dl/s2; UA="Mozilla/5.0 (compatible; generic-research-client)"
(curl -sL -m 60 -A "$UA" -o dl/s2/thesis.pdf "https://knowledge.uchicago.edu/record/12414/files/Hameister_uchicago_0330D_17465.pdf") &
(curl -sL -m 60 -A "$UA" -o dl/s2/draft.pdf "https://math.uchicago.edu/~hameist/MH_Draft.pdf") &
(python3 -I /TOOLS/read_paper.py 2604.01331 | cut -c1-1500 | head -30) &
(python3 -I /TOOLS/read_paper.py 1212.3506 --grep "finitely many" | cut -c1-500 | head -12) &
(python3 -I /TOOLS/read_paper.py 2407.00961 --grep "nilpotent cone" | cut -c1-400 | head -12) &
wait; file dl/s2/*; for f in dl/s2/*.pdf; do pdftotext $f ${f%.pdf}.txt 2>/dev/null && { wc -l ${f%.pdf}.txt; grep -niE "nilpotent cone|equidimension|dimension of the (fib|nilp)" ${f%.pdf}.txt | head -25; }; done
````

### TOOL RESULT  2026-12-29T23:09:14

````
Exit code 127
  244: For $n=2$, any $p\in\mathcal{F}$ has only finitely many complex representations
  604: Recall that $K$ acts on the nilpotent cone $\mathcal{N}_{\mathfrak{p}}=\mathcal{N}\cap\mathfrak{p}$ of $\mathfrak{p}$. Kostant and Rallis in [ KR71 ] showed that in characteristic zero, although the nilpotent cone is not necessarily irreducible, it has finite many components, each of which contains 
  632: ( [ Lev07 ] , Proposition 6.21) Let $G$ be a simple group, and $\theta$ an involution on $G$. The number of regular nilpotent $K$ orbits (and hence the number of irreducible components of the nilpotent cone) is exactly two if and only if $(G,\theta,H=K)$ is isogenous to one on the following list (li
  652: In addition, the split symmetric pair $(\SO_{4n},\SO_{2n}\times\SO_{2n})$ has exactly 4 regular nilpotent orbits. All other symmetric pairs with $G$ simple and $H=K$ have irreducible nilpotent cone in $\mathfrak{p}$, and hence a single regular nilpotent orbit.
 1010: We recall the notation $\mathcal{I}$ for an indexing set of the $\pi_{0}(H)$-orbits of irreducible components in the nilpotent cone $\mathcal{N}_{\mathfrak{p}}$. For each $i\in\mathcal{I}$, we fix a Kostant-Rallis section $\kappa_{i}$ whose image over $0$ is contained in the $\pi_{0}(H)$ orbits of $
 1019: We continue the notation of the previous section: Namely, $\mathcal{I}$ will denote an indexing set for the $\pi_{0}(H)$ orbits of irreducible components of the nilpotent cone $\mathcal{N}_{\mathfrak{p}}$. Let $\widetilde{\mathfrak{p}{/\!\!/}H}$ be the union of $|\mathcal{I}|$ copies of $\mathfrak{p
 1069: Secondly, we reduce understanding the orbits above a point in $\mathfrak{a}{/\!\!/}W_{\mathfrak{a}}$ to the case of nilpotent cones of certain Levis, that we call descendants of the symmetric pair, in Proposition 3.34 and Proposition 3.36 . This is a Lie algebra version of the descendants described 
 1073: We use the immediately preceding point to describe the structure for simple, simply connected groups (and the diagonal case, Example 2.29 ). Except for the case of $SO(n)\times SO(n)\hookrightarrow SO(2n)$ (considered in Example 3.49 ) this is not complicated due to the fact that there are at most $
 1449: We conclude this section by giving a description of the regular quotient $\mathfrak{p}^{\mathrm{reg}}\mathbin{\mkern-6.0mu\fatslash}H$ for $G$ simple. Recall from Theorem 3.16 that it suffices to describe the explicit gluing on Kostant-Rallis sections. By Proposition 3.34 and Proposition 3.36 the nu
 1585: The nilpotent cone $\mathcal{N}_{\mathfrak{p}}$ of $(G_{x},\theta)$ has $2^{\ell}$ components;
 1593: where $n_{0}=n-s-\sum_{j}n_{j}$. Let $Q$ be the quotient of the component group $\pi_{0}(H_{x})$ through which the action on the irreducible components of the nilpotent cone $\mathcal{N}_{\mathfrak{p}}$ is faithful. Then it is straightforward to check
 1722: The Satake diagram for this symmetric pair can be read from the table in figure 3 ; in particular, this pair is not $\theta$-quasisplit and has compact (black shaded) nodes in the Satake diagram. For any $x\in\mathfrak{a}$, the descendant at $x$ must have Satake diagram given by a product of split S
[1]   Done                    ( curl -sL -m 60 -A "$UA" -o dl/s2/thesis.pdf "https://knowledge.uchicago.edu/record/12414/files/Hameister_uchicago_0330D_17465.pdf" )
[4]-  Done                    ( python3 -I /TOOLS/read_paper.py 1212.3506 --grep "finitely many" | cut -c1-500 | head -12 )
[5]+  Done                    ( python3 -I /TOOLS/read_paper.py 2407.00961 --grep "nilpotent cone" | cut -c1-400 | head -12 )
cache file: /PAPERS/2604.01331.txt (1522 lines)
# Non-reduced components of global nilpotent cones

arXiv:2604.01331 (fetched 2026-12-29)

## Abstract

We determine the non-reduced components of global nilpotent cones in various cases of interest. In particular, under the appropriate coprimality conditions, we show:

(1) the global nilpotent cone for an $L$-tw
[... 1450 more characters cut ...]
````

## ASSISTANT  2026-12-29T23:09:48

The checker passes and the search turned up nothing new. Hameister's thesis still can't be downloaded, and I'll say so in the write-up. Now I'm writing the full proof.

### TOOL CALL Bash  2026-12-29T23:11:46

````
command:
cd /WORK/PC-9014207; cat > out/proof.md <<'E'
# The largest hidden dimension is asymptotic to n²/2

## 0. Statement

$H=\begin{pmatrix}A&C\\C^T&B\end{pmatrix}$ is real symmetric positive definite of size $2n$ with distinct eigenvalues. $A,B$ are diagonal with strictly increasing entries.
$D_H(x,y)=\det(\mathrm{diag}(xI_n,yI_n)-H)$. $d_n$ is the largest real semialgebraic dimension of a set of admissible triples $(A,B,C)$ with the same data (initial frequencies and all $p_{kl}$).

**Theorem 1.** $d_n\le n^2/2$ for every $n\ge1$.

**Theorem 2.** $d_n\ge \frac{n^2}{2}-\frac{2\sqrt2}{3}n^{3/2}-10n$ for every $n\ge1$.

**Corollary.** $\lim d_n/n^2=1/2$. The statement in the problem is true.

**Reduction (from the problem statement and Section 3 of the proposers' note).** The data determine the polynomial $D_H(-u,-v)\,u^nv^n\,D_H(-1/u,-2/v)$ through Mehler summation. By unique factorization only finitely many monic $D_H$ are possible, and $D_H$ determines the data. A finite union has the dimension of its largest member. So $d_n$ is the largest dimension of a set $\{(A,B,C)\}$ with one fixed $D_H$. This is the form used below, and the problem states it as equivalent.

**Credit.** The problem, the reduction and a first proof of a lower bound $n^2/2-O(n^{3/2})$ by lattices at $x=\pm i$ are due to the proposers (X. Zhang and Z. Cui, note pinned in the proposal). Part II keeps their global construction, and replaces their local count by a shorter one with an explicit constant. The method of Part I (scaling to the nilpotent fibre, a filtration, a two-term deformation complex) is the standard one for global nilpotent cones, after Laumon and Ginzburg. We follow the form in Su, Wang and Wen, arXiv 1906.04475, Section 6, which treats $GL_r$. For symmetric matrices the two terms of the complex are not dual to each other. The degree estimates of Section 5 replace that duality, and they are the new point.

**Notation.** $u\cdot v=u^Tv$ is the bilinear dot product, also over $\mathbb C$ and over function fields. $\perp$ refers to it. $c\odot u=cu^T+uc^T$. If $c\ne0$, then $u\mapsto c\odot u$ is injective: choose $v$ with $c\cdot v=1$. Then $c\odot u=0$ applied to $v$ gives $u=-(u\cdot v)c$, so $-2(u\cdot v)cc^T=0$, so $u=0$.

---

# Part I. Upper bound

## 1. Reduction to the nilpotent fibre

Fix $D_H$. The coefficient of $y^n$ in $D_H$ is $\det(xI-A)$, so $A=\mathrm{diag}(a_1,\dots,a_n)$ is fixed, with distinct $a_j$. Let $c_a\in\mathbb C^n$ be the row of $C$ belonging to the eigenvalue $a$, as a column vector. Put
$$\phi(x)=B+C^T(xI-A)^{-1}C=B+\sum_a\frac{c_ac_a^T}{x-a},\qquad D_H(x,y)=\det(xI-A)\det(yI-\phi(x)). \tag{1}$$
Let $\pi:\mathrm{Sym}_n(\mathbb C)\times \mathrm{Mat}_n(\mathbb C)\to\mathbb C^M$ send $(B,C)$ to the coefficients of $D_H$. Let
$$S=\{(B,C):\ \phi(x)\ \text{is nilpotent for all }x\}=\pi^{-1}(\pi(0,0)).$$

**Lemma 1.** $d_n\le\dim_{\mathbb C}S-\frac{n(n-1)}2$.

*Proof.* Let $F$ be the complex fibre of $\pi$ over the given $D_H$, and $F_0$ the set of $(B,C)\in F$ with $B$ diagonal with distinct entries. The real admissible set lies in the real points of $F_0$, so its real dimension is at most $d:=\dim_{\mathbb C}F_0$ (a real algebraic set has real dimension at most the complex dimension of its Zariski closure). We may assume $F_0\neq\emptyset$. The group $O_n(\mathbb C)$ acts by $g(B,C)=(gBg^T,Cg^T)$. This replaces $\phi$ by $g\phi g^T$ and preserves $\pi$. The map $O_n(\mathbb C)\times F_0\to F$ has finite fibres: if $gBg^T=B'$ with $B,B'$ diagonal with distinct entries, then $g$ is a signed permutation matrix. Hence $F$ has dimension at least $d+\frac{n(n-1)}2$ at some point $p$.

By Chevalley's theorem the function $q\mapsto\dim_q\pi^{-1}(\pi(q))$ is upper semicontinuous. The scaling $(B,C)\mapsto(s^2B,sC)$, $s\neq0$, replaces $\phi$ by $s^2\phi$, so it permutes the fibres of $\pi$. The closed set $\{q:\dim_q\pi^{-1}(\pi(q))\ge d+\frac{n(n-1)}2\}$ contains $p$ and is stable under scaling. So it contains the limit $(0,0)$ for $s\to0$. Therefore $\dim S\ge d+\frac{n(n-1)}2$. ∎

It remains to prove the following.

**Theorem 3.** Let $a_1,\dots,a_n\in\mathbb C$ be distinct. Every irreducible component $Z$ of $S$ satisfies $\dim Z\le\frac{n(n-1)}2+\frac{n^2}2$.

Fix $Z$. Let $\mathcal D$ be the set of $a$ for which $c_a$ is not identically zero on $Z$, and $N=|\mathcal D|\le n$.

## 2. The weight filtration

Let $e$ be a nilpotent endomorphism of a finite dimensional vector space $V$ over a field of characteristic 0. It has a unique decreasing filtration $W_j$ ($j\in\mathbb Z$, $W_j=V$ for $j\ll0$, $W_j=0$ for $j\gg0$) with $eW_j\subset W_{j+2}$ and $e^j:\mathrm{gr}_{-j}\to\mathrm{gr}_j$ bijective for $j\ge0$. (This is the usual monodromy filtration, with indices reversed.) In a Jordan basis, give the vectors of a block of size $k$ the weights $-k+1,-k+3,\dots,k-1$, increasing under $e$. Then $W_j$ is the span of the vectors of weight at least $j$. Let $h$ be the diagonal matrix of weights. It belongs to an $\mathfrak{sl}_2$-triple containing $e$. Put $F^i=\{X\in\mathfrak{gl}(V):XW_j\subset W_{j+i}\ \forall j\}$, which is the sum of the $\mathrm{ad}\,h$ eigenspaces $\mathfrak g(i')$ with $i'\ge i$. By $\mathfrak{sl}_2$ theory $\mathrm{ad}\,e:\mathfrak g(i)\to\mathfrak g(i+2)$ is onto for $i\ge-1$ and injective for $i\le-1$. So
$$\mathrm{ad}\,e:F^0\to F^2\ \text{is onto},\qquad \mathrm{ad}(\mathrm{gr}\,e):\mathrm{gr}^{-1}\to\mathrm{gr}^{1}\ \text{is bijective}. \tag{2}$$

**Lemma 2.** Let $V=K^n$ with the dot product, and let $e$ be symmetric. (a) $W_j^\perp=W_{1-j}$. (b) $F^i$ is stable under transposition. With $\mathfrak k$ the skew and $\mathfrak p$ the symmetric matrices, $\mathrm{ad}\,e:F^0\mathfrak k\to F^2\mathfrak p$ is onto, where $F^i\mathfrak k=F^i\cap\mathfrak k$ and $F^i\mathfrak p=F^i\cap\mathfrak p$.

*Proof.* (a) Put $U_j=W_{1-j}^\perp$. If $u\in U_j$ and $v\in W_{-1-j}$, then $eu\cdot v=u\cdot ev=0$ because $ev\in W_{1-j}$. So $eU_j\subset U_{j+2}$. Also $U_j/U_{j+1}=W_{1-j}^\perp/W_{-j}^\perp$ is the dual of $W_{-j}/W_{1-j}$, and $e^j$ from $U_{-j}/U_{-j+1}$ to $U_j/U_{j+1}$ is the transpose of the bijection $e^j:\mathrm{gr}_{-j}W\to\mathrm{gr}_jW$. By uniqueness $U=W$.
(b) Let $X\in F^i$, $u\in W_j=W_{1-j}^\perp$, $v\in W_{1-j-i}$. Then $X^Tu\cdot v=u\cdot Xv=0$ since $Xv\in W_{1-j}$. So $X^Tu\in W_{1-j-i}^\perp=W_{j+i}$. Hence $F^i=F^i\mathfrak k\oplus F^i\mathfrak p$. Since $e$ is symmetric, $\mathrm{ad}\,e$ maps skew matrices to symmetric ones and symmetric ones to skew ones. So the surjection $F^0\to F^2$ splits into two surjections. ∎

**Spreading out.** Let $K_Z$ be the function field of $Z\times\mathbb P^1$. Over $K_Z$ the matrix $\phi$ is nilpotent and symmetric. Let $W_j\subset K_Z^n$ be its weight filtration. Let $Z^\circ\subset Z$ be a nonempty smooth open subset. Extend each $W_j$ to the saturated subsheaf $\mathcal W_j\subset\mathcal O^n$ on $Z^\circ\times\mathbb P^1$. The quotient $\mathcal O^n/\mathcal W_j$ is torsion free on a smooth variety, so it is locally free outside a closed subset of codimension at least 2. Such a subset has dimension less than $\dim Z$, so its image in $Z^\circ$ is not dense. After shrinking $Z^\circ$, every $\mathcal W_j$ is a subbundle of $\mathcal O^n$ on $Z^\circ\times\mathbb P^1$, and so is every sum needed below. The relations
$$\phi\mathcal W_j\subset\mathcal W_{j+2}\ \text{(away from the poles)},\qquad \mathcal W_j^\perp=\mathcal W_{1-j} \tag{3}$$
hold generically, so they hold everywhere, because both sides of the second are subbundles.

A Jordan basis of $\phi$ over $K_Z$ is regular and invertible on a nonempty open subset $\Omega\subset Z^\circ\times\mathbb P^1$. After shrinking $Z^\circ$, $\Omega$ meets $\{z\}\times\mathbb P^1$ for every $z\in Z^\circ$. Then the restriction of $\mathcal W_j$ to $\{z\}\times\mathbb P^1$ is generically the weight filtration of $\phi_z$ over $\mathbb C(x)$. Finally shrink $Z^\circ$ so that $c_a\ne0$ on $Z^\circ$ for all $a\in\mathcal D$.

Fix $z\in Z^\circ$. From now on $\phi=\phi_z$, $E=\mathcal O^n$ on $\mathbb P^1$, $W_j\subset E$ is the restricted subbundle, $E_w=W_w/W_{w+1}$, $r_w=\mathrm{rk}E_w$. By (3), $E_{-w}\cong E_w^\vee$. Put $r_+=\mathrm{rk}\,W_1=\sum_{w>0}r_w$. Then $2r_++r_0=n$. Also $W_1\subset W_0=W_1^\perp$, so $W_1$ is isotropic.

**Lemma 3.** $c_a\in W_1(a)$ for $a\in\mathcal D$, at every $z\in Z^\circ$.

*Proof.* $(x-a)\phi$ is regular at $a$ and maps $W_j$ to $W_{j+2}$. Its value at $a$ is $v\mapsto(c_a\cdot v)c_a$. Let $w$ be the largest index with $c_a\in W_w(a)$. Then $c_a\notin W_{w+1}(a)=W_{-w}(a)^\perp$. So some $v\in W_{-w}(a)$ has $c_a\cdot v\neq0$, and $c_a\in W_{2-w}(a)$. Thus $2-w\le w$, so $w\ge1$. ∎

## 3. The deformation complex

Let $F^i\mathfrak k,F^i\mathfrak p$ be the subbundles of skew and symmetric endomorphisms of $E$ that raise the filtration by $i$. (The filtration splits locally, so $F^i\mathrm{End}E$ is a subbundle. It is stable under transposition by the argument of Lemma 2(b), and $F^i\mathfrak k,F^i\mathfrak p$ are its two eigenbundles.)

For $c,u\in W_1(a)$ we have $c\odot u\in F^2\mathfrak p(a)$. Indeed it maps $v$ to $(u\cdot v)c+(c\cdot v)u$. This is $0$ for $v\in W_0(a)=W_1(a)^\perp$, and for $v\in W_j(a)$ with $j\le-1$ it lies in $W_1(a)\subset W_{j+2}(a)$.

Let $Q$ be the sheaf of sections of $F^2\mathfrak p$ with at most simple poles at the points $a\in\mathcal D$ and residue in $c_a\odot W_1(a)$. By injectivity of $u\mapsto c_a\odot u$,
$$0\to F^2\mathfrak p\to Q\to\bigoplus_{a\in\mathcal D}\mathbb C^{r_+}\to0 \tag{4}$$
is exact. If $X$ is a local section of $F^0\mathfrak k$, then $[X,\phi]$ is a section of $Q$: it raises the filtration by 2, and its residue at $a$ is $Xc_ac_a^T-c_ac_a^TX=(Xc_a)\odot c_a$ with $Xc_a\in W_1(a)$. Let $\mathcal K$ be the complex $F^0\mathfrak k\to Q$, $X\mapsto[X,\phi]$, in degrees 0 and 1. Write $h^i=\dim\mathbb H^i(\mathcal K)$.

**Lemma 4.** $h^2=0$.

*Proof.* By Lemma 2(b) over $\mathbb C(x)$, the cokernel of $F^0\mathfrak k\to Q$ is torsion. Let $I$ be the image. $H^1(F^0\mathfrak k)\to H^1(I)$ is onto since $H^2=0$ on a curve. $H^1(I)\to H^1(Q)$ is onto since $H^1(Q/I)=0$. So $H^1(F^0\mathfrak k)\to H^1(Q)$ is onto, and its cokernel is $\mathbb H^2(\mathcal K)$. ∎

**Lemma 5.** $\dim Z\le\frac{n(n-1)}2+h^1-h^0$.

*Proof.* $Z^\circ$ is smooth, so $\dim Z=\dim T$ with $T=T_zZ^\circ$. A tangent vector is a map $\mathrm{Spec}\,\mathbb C[\epsilon]\to Z^\circ$, $\epsilon^2=0$. By pulling back it gives $B+\epsilon B'$, $c_a+\epsilon c_a'$, $\phi+\epsilon\phi'$ and subbundles $W_{j,\epsilon}\subset E[\epsilon]$ that reduce to $W_j$ and satisfy (3), with $c_a+\epsilon c'_a\in W_{1,\epsilon}(a)$ for $a\in\mathcal D$. The last point holds since $c_a\in\mathcal W_1|_{Z^\circ\times a}$ at every point of the reduced variety $Z^\circ$, by Lemma 3. For $a\notin\mathcal D$ we have $c_a=c_a'=0$.

*Local isometries.* Let $U\subset\mathbb P^1$ be affine open. We claim that there is a skew $X_U\in\mathfrak k(U)$ with $(1+\epsilon X_U)W_j[\epsilon]=W_{j,\epsilon}$ on $U$ for all $j$. Over $U$ choose a splitting $E=\bigoplus_wE_w$ with $W_j=\bigoplus_{w\ge j}E_w$. The map $W_{w,\epsilon}\to W_w$ is onto and $E_w$ is projective, so $E_w\subset W_w$ lifts to a map $E_w\to W_{w,\epsilon}$, $v\mapsto v+\epsilon Yv$. Together these define $Y\in\mathrm{End}(E)(U)$ with $(1+\epsilon Y)W_j[\epsilon]\subset W_{j,\epsilon}$. This is an isomorphism modulo $\epsilon$ between bundles of equal rank, so it is an equality. Take orthogonal complements. $((1+\epsilon Y)W_j[\epsilon])^\perp=(1-\epsilon Y^T)W_j^\perp[\epsilon]$. With (3) this reads $W_{1-j,\epsilon}=(1-\epsilon Y^T)W_{1-j}[\epsilon]$. So $-Y^T$ has the same property as $Y$. The matrices with this property form an affine space over $F^0\mathrm{End}(E)(U)$. So $X_U=\frac12(Y-Y^T)$ has it too, and it is skew.

*The class.* Put $\psi_U=\phi'-[X_U,\phi]$. Then $(1+\epsilon X_U)^{-1}(\phi+\epsilon\phi')(1+\epsilon X_U)=\phi+\epsilon\psi_U$ raises $W_j[\epsilon]$ to $W_{j+2}[\epsilon]$, so $\psi_U$ is a section of $F^2\mathfrak p$ away from the poles. Near $a\in\mathcal D$ the vector $(1-\epsilon X_U)(c_a+\epsilon c_a')=c_a+\epsilon u$ lies in $W_1(a)[\epsilon]$, so $u\in W_1(a)$, and the residue of $\psi_U$ is $c_a\odot u$. So $\psi_U\in Q(U)$. Take an affine cover $U_0,U_1$ of $\mathbb P^1$. Then $X_{U_0}-X_{U_1}\in F^0\mathfrak k(U_0\cap U_1)$ and $\psi_{U_0}-\psi_{U_1}=-[X_{U_0}-X_{U_1},\phi]$. So $(X_{U_0}-X_{U_1},\psi_{U_0},\psi_{U_1})$ is a Čech 1-cocycle of $\mathcal K$ (with the sign convention that $(Y_0,Y_1)$ has coboundary $(Y_0-Y_1,-[Y_0,\phi],-[Y_1,\phi])$). Another choice of $X_{U_i}$ changes it by a coboundary. This gives a linear map $T\to\mathbb H^1(\mathcal K)$.

*The kernel.* If the class is zero, there are $Y_i\in F^0\mathfrak k(U_i)$ such that $X=X_{U_i}-Y_i$ is independent of $i$ and $\phi'=[X,\phi]$. $X$ is a global section of the trivial bundle $\mathfrak k(E)$, so it is a constant skew matrix. The value at $\infty$ gives $B'=[X,B]$. The residues give $c_a\odot c_a'=c_a\odot Xc_a$, so $c'_a=Xc_a$. So the kernel lies in the image of $\mathfrak{so}_n\to T_z(\mathrm{Sym}_n\times\mathrm{Mat}_n)$, $X\mapsto([X,B],(Xc_a)_a)$. The kernel of this last map contains $\mathbb H^0(\mathcal K)$: an element $X$ of $\mathbb H^0(\mathcal K)$ is a constant skew matrix with $[X,\phi]=0$, so $[X,B]=0$ and $c_a\odot Xc_a=0$, so $Xc_a=0$. Hence the kernel of $T\to\mathbb H^1(\mathcal K)$ has dimension at most $\frac{n(n-1)}2-h^0$. ∎

By Lemmas 4 and 5, $\dim Z-\frac{n(n-1)}2\le h^1-h^0-h^2=\chi(Q)-\chi(F^0\mathfrak k)$. Riemann–Roch on $\mathbb P^1$ ($\chi=\deg+\mathrm{rk}$) and (4) give
$$\dim Z-\tfrac{n(n-1)}2\le Nr_++\deg F^2\mathfrak p-\deg F^0\mathfrak k+\mathrm{rk}F^2\mathfrak p-\mathrm{rk}F^0\mathfrak k. \tag{5}$$

## 4. Ranks

By Lemma 2(b), $\mathrm{rk}F^0\mathfrak k-\mathrm{rk}F^2\mathfrak p=\kappa$, the dimension over $\mathbb C(x)$ of the kernel of $\mathrm{ad}\,\phi$ on $F^0\mathfrak k$. So $\kappa\ge0$. (The centralizer of $\phi$ lies in $F^0$, so $\kappa$ is the dimension of the skew centralizer of $\phi$.)

## 5. Degrees

Let $\mathrm{gr}^i=F^i/F^{i+1}=\bigoplus_w\mathrm{Hom}(E_w,E_{w+i})$, with skew and symmetric parts $\mathfrak k_i,\mathfrak p_i$. Transposition exchanges $\mathrm{Hom}(E_w,E_{w+i})$ and $\mathrm{Hom}(E_{-w-i},E_{-w})$. It preserves a summand only if $i=-2w$.

**(a) $i=0$.** The summands with $w\ne0$ are exchanged in pairs, so they contribute $\mathrm{End}(E_w)$, $w>0$, to $\mathfrak k_0$, of degree 0. The summand $w=0$ contributes $\Lambda^2E_0$, of degree $(r_0-1)\deg E_0=0$, because $E_0\cong E_0^\vee$. So $\deg\mathfrak k_0=0$.

**(b) $i\ge2$.** Summands exchanged in pairs contribute equally to $\mathfrak k_i$ and $\mathfrak p_i$. A preserved summand occurs for $i=2b$, $b\ge1$. It is $\mathrm{Hom}(E_{-b},E_b)\cong E_b\otimes E_b$, with symmetric part $\mathrm{Sym}^2E_b$ and skew part $\Lambda^2E_b$. Their degrees are $(r_b+1)\deg E_b$ and $(r_b-1)\deg E_b$. So
$$\sum_{i\ge2}(\deg\mathfrak p_i-\deg\mathfrak k_i)=2\sum_{b\ge1}\deg E_b=2\deg W_1\le0. \tag{6}$$
The inequality holds since $W_1$ is a subsheaf of a trivial bundle, and such a sheaf has degree at most 0 on $\mathbb P^1$ (each line bundle summand has a nonzero map to $\mathcal O$).

**(c) $i=1$.** No summand is preserved, so $\mathfrak k_1\cong\mathfrak p_1$ and $\deg\mathrm{gr}^1=2\deg\mathfrak k_1$. The trace pairing gives $\mathrm{gr}^{-1}\cong(\mathrm{gr}^1)^\vee$. Consider the meromorphic map
$$\alpha=\mathrm{ad}(\mathrm{gr}\,\phi):\mathrm{gr}^{-1}\to\mathrm{gr}^1.$$
By (2) it is generically bijective. It has at most simple poles, at $a\in\mathcal D$. The residue $R$ of $\mathrm{gr}\,\phi$ at $a$ is induced by $v\mapsto(c_a\cdot v)c_a$ from $E_w(a)$ to $E_{w+2}(a)$. For $w\ge0$ it is zero since $c_a\in W_1(a)=W_0(a)^\perp$. For $w\le-2$ it is zero since $c_a\in W_1(a)\subset W_{w+3}(a)$. So only $R:E_{-1}(a)\to E_1(a)$ can be nonzero, and its rank is at most 1. The residue of $\alpha$ is $X\mapsto RX-XR$ on $\bigoplus_w\mathrm{Hom}(E_w,E_{w-1})$. The term $RX$ only involves the component $X\in\mathrm{Hom}(E_0,E_{-1})$, and $X\mapsto RX$ has rank at most $r_0$. The term $XR$ only involves $X\in\mathrm{Hom}(E_1,E_0)$, and has rank at most $r_0$. So the residue of $\alpha$ has rank at most $2r_0$.

If $M(x)=M_{-1}/(x-a)+(\text{regular})$ is a square matrix and $\mathrm{rk}M_{-1}\le\rho$, then $\det M$ has a pole of order at most $\rho$: after constant row operations only $\rho$ rows have a pole. So $\det\alpha$ is a nonzero map $\det\mathrm{gr}^{-1}\to\det\mathrm{gr}^1\otimes\mathcal O(2r_0N)$. Hence $-\deg\mathrm{gr}^1\le\deg\mathrm{gr}^1+2r_0N$, that is $\deg\mathrm{gr}^1\ge-r_0N$, and
$$\deg\mathfrak k_1\ge-\tfrac12r_0N. \tag{7}$$

**Conclusion.** By (a) and (b), inequality (5) reads
$$\dim Z-\tfrac{n(n-1)}2\le Nr_++2\deg W_1-\deg\mathfrak k_1-\kappa. \tag{8}$$
With (6), (7) and $\kappa\ge0$ the right side is at most $N(r_++\frac{r_0}2)=\frac{Nn}2\le\frac{n^2}2$. This proves Theorem 3, and with Lemma 1 it proves Theorem 1. ∎

**Edge cases.** For $n=1$ the bound says $d_1\le1/2$, so $d_1=0$. If $\phi\equiv0$ on $Z$, then $W_0=E$, $W_1=0$, $N=0$ and the bound holds. Positivity of $H$ and distinctness of its eigenvalues are not used. Distinctness of the $a_j$ and of the $b_j$ is used.

**Remark (the nilpotent fibre gives no better constant).** For even $n$, $\dim S=\frac{n(n-1)}2+\frac{n^2}2$ exactly. Take a constant symmetric regular nilpotent matrix, which exists because every complex matrix is similar to a symmetric one. Let $W$ be its weight filtration. Its nonzero graded pieces have rank 1, $r_0=0$ and $r_+=n/2$. Consider all $\phi$ with $B\in F^2\mathfrak p$ and $c_a\in W_1$, for all filtrations in the $O_n$-orbit of $W$. They lie in $S$. For generic $B$ the matrix $\phi$ is regular nilpotent, so it determines the filtration. The dimension of the family is $(\frac{n(n-1)}2-\mathrm{rk}F^0\mathfrak k)+\mathrm{rk}F^2\mathfrak p+n\cdot\frac n2$. The skew centralizer of a regular symmetric nilpotent $e$ is zero, since the centralizer is spanned by the symmetric matrices $e^i$. So the ranks are equal by Section 4, and the dimension is as stated. This does not show that $d_n$ reaches $n^2/2$.

---

# Part II. Lower bound

Fix distinct real $a_1<\dots<a_n$, $\Delta=\mathrm{diag}(a_j)$, and consider $H=cI+H_0$ with both diagonal blocks of $H_0$ equal to $\Delta$ and
$$D_{H_0}(x,y)=\prod_j[xy-1-a_j(x+y)]. \tag{9}$$
On $y=x$ this is $\prod_j(x^2-2a_jx-1)$, with roots $a_j\pm\sqrt{1+a_j^2}$. Both functions are strictly increasing in $a_j$ and they have opposite signs, so all $2n$ eigenvalues are distinct. They are the same for all $H_0$ with (9). So one $c$ makes all these $H$ positive definite, and $D_H$ is then the same for all. Therefore $d_n$ is at least the dimension of the set $\mathcal C$ of real $C$ for which $H_0$ satisfies (9). By (1), $C\in\mathcal C$ if and only if $\Delta+C^T(xI-\Delta)^{-1}C$ has the eigenvalues
$$\ell_j(x)=\frac{a_jx+1}{x-a_j}=a_j+\frac{1+a_j^2}{x-a_j}. \tag{10}$$
Put $\Lambda(x)=\mathrm{diag}(\ell_j(x))$. Note $\ell_j(i)=-i$ for all $j$.

A *lattice* in $\mathbb C((t))^n$ is a $\mathbb C[[t]]$-submodule spanned by a basis. The dual of $\mathcal L$ is $\{f:f\cdot g\in\mathbb C[[t]]\ \forall g\in\mathcal L\}$.

## 6. From lattices to real matrices (after Section 7 of the proposers' note)

**Lemma 6.** Let $t=x-i$. Let $\mathcal L\subset\mathbb C((t))^n$ be a self-dual lattice with $\Lambda\mathcal L\subset\mathcal L$. There is a unique real rational $V(x)$ with poles only at $\pm i$, $V(\infty)=I$, $V^TV=I$ and $V\,\mathbb C[[t]]^n=\mathcal L$. The matrix $C$ with rows $\sqrt{1+a_j^2}\,(V(a_j)^Te_j)^T$ belongs to $\mathcal C$. Different lattices give different $C$ up to the signs of the rows of $C$. On the lattices between $t^h\mathbb C[[t]]^n$ and $t^{-h}\mathbb C[[t]]^n$ the map $\mathcal L\mapsto C$ is semialgebraic.

*Proof.* Choose $h$ with $t^h\mathbb C[[t]]^n\subset\mathcal L\subset t^{-h}\mathbb C[[t]]^n$. The residue of $f\cdot g$ is a perfect pairing on $t^{-h}\mathbb C[[t]]^n/t^h\mathbb C[[t]]^n$, of dimension $2nh$, and $\mathcal L$ is its own annihilator. So $\mathcal L$ has codimension $nh$ in $t^{-h}\mathbb C[[t]]^n$. Let $\Gamma$ be the real vector space of real rational column vectors with poles only at $\pm i$, of order at most $h$, bounded at $\infty$, whose expansion at $i$ lies in $\mathcal L$. Without the last condition the dimension is $n(2h+1)$. The condition costs at most $2nh$ real equations. So $\dim\Gamma\ge n$. For $f,g\in\Gamma$ the function $f\cdot g$ has no pole at $i$ by self-duality, none at $-i$ by conjugation, and is bounded at $\infty$. So it is constant. If $f(\infty)=0$, then $f\cdot f=0$, and $f(x)=0$ for real $x$. So evaluation at $\infty$ is injective, hence an isomorphism $\Gamma\to\mathbb R^n$. Let the columns of $V$ be the elements of $\Gamma$ with values $e_1,\dots,e_n$ at $\infty$. Then $V^TV$ is constant, equal to $I$. The lattice $V\mathbb C[[t]]^n$ is self-dual and lies in $\mathcal L$. Taking duals gives the other inclusion. Uniqueness holds since the columns of any such $V$ lie in $\Gamma$ (for a suitable $h$).

$L(x)=V^T\Lambda V=V^{-1}\Lambda V$ is regular at $i$ since $\Lambda\mathcal L\subset\mathcal L$, and at $-i$ by conjugation. $L(\infty)=\Delta$. The other poles are simple, at the $a_j$, with residue $(1+a_j^2)V(a_j)^Te_je_j^TV(a_j)=c_jc_j^T$, $c_j^T$ the $j$th row of $C$. So $L(x)=\Delta+C^T(xI-\Delta)^{-1}C$. It has the eigenvalues (10), so $C\in\mathcal C$.

If two lattices give the same $C$ up to signs of rows, they give the same $L$. Then $V'V^T$ commutes with $\Lambda$, whose entries are distinct, so it is diagonal. It is orthogonal and rational, so its entries are constants $\pm1$. At $\infty$ it is $I$. So $V=V'$ and $\mathcal L=\mathcal L'$. The columns of $V$ solve linear equations with a unique solution whose coefficients depend algebraically on $\mathcal L$. This gives the last claim. ∎

## 7. The local problem is homogeneous

Near $(x,y)=(i,-i)$ put $p=x+y$ and $q=xy-1$. Both vanish there. $x$ and $y$ are the roots of $z^2-pz+q+1=0$, with discriminant $-4$ at $p=q=0$. So $x=\frac12(p+\sqrt{p^2-4q-4})$ and $y=\frac12(p-\sqrt{p^2-4q-4})$ are convergent power series in $p,q$. By (9) the branch $y=\ell_j(x)$ is the line $q=a_jp$.

Let $p_j(t)=x+\ell_j(x)$ at $x=i+t$. From (10), $p_j=\frac{x^2+1}{x-a_j}=\frac{t(t+2i)}{i-a_j+t}$. So $p_j(0)=0$ and $p_j'(0)\neq0$. Choose $w_j(t)\in\mathbb C[[t]]$ with $w_j^2=p_j'$, a unit. Define
$$\theta:\mathbb C((s))^n\to\mathbb C((t))^n,\qquad (f_j(s))_j\mapsto(w_j(t)f_j(p_j(t)))_j .$$

**Lemma 7.** $\theta$ maps the self-dual $\mathbb C[[s]]$-lattices stable under $s\Delta$ injectively to self-dual $\mathbb C[[t]]$-lattices stable under $\Lambda$. It induces linear isomorphisms $s^{-h}\mathbb C[[s]]^n/s^h\mathbb C[[s]]^n\to t^{-h}\mathbb C[[t]]^n/t^h\mathbb C[[t]]^n$.

*Proof.* The last statement is clear since $p_j$ is a uniformizer and $w_j$ a unit. Let $\mathcal M$ be a self-dual $\mathbb C[[s]]$-lattice stable under $s\Delta$ and $\mathcal L=\theta(\mathcal M)$. $\mathcal L$ is stable under $p=\mathrm{diag}(p_j)$ and $q=\mathrm{diag}(a_jp_j)$. It is also stable under every power series in $p,q$, because monomials of degree at least $2h$ map $t^{-h}\mathbb C[[t]]^n$ into $t^h\mathbb C[[t]]^n\subset\mathcal L$. So it is stable under $x-i=t$ and under $y=\Lambda$. So $\mathcal L$ is a $\mathbb C[[t]]$-module between $t^{\pm h}\mathbb C[[t]]^n$, hence a lattice. For a lattice over $\mathbb C[[t]]$ the dual equals the annihilator for the pairing $\mathrm{Res}_t\,f\cdot g\,dt$, because the lattice is stable under $t$. The same holds for $s$. By change of variables $\mathrm{Res}_t\sum_jw_j^2f_j(p_j)g_j(p_j)dt=\mathrm{Res}_s\sum_jf_jg_jds$. So $\theta$ respects annihilators and $\mathcal L$ is self-dual. ∎

So it is enough to find a large family of self-dual lattices $\mathcal M\subset\mathbb C((s))^n$ with $s\Delta\mathcal M\subset\mathcal M$.

## 8. The count

Let $m_1\le\dots\le m_n$ be integers with $m_j=-m_{n+1-j}$ and $m_{j+1}-m_j\le1$. Put $U=\mathrm{diag}(s^{m_j})$, $h=\max m_j$, and let $J$ be the reversal matrix, $J^2=I$. Then $U^TJU=J$. The entry $(p,q)$ of a matrix has *weight* $m_p-m_q$. For $d\in\mathbb Z$ put
$$k_d=\#\{p<q:m_p+m_q=d\},\qquad h_d=\#\{p\le q:m_p+m_q=d\}.$$
If $JX$ is skew (symmetric), then $XJ=J(JX)J$ is skew (symmetric) too. The entry $(p,q)$ of $X$ is the entry $(p,n+1-q)$ of $XJ$, and its weight is $m_p+m_{n+1-q}$. So the matrices $X$ of pure weight $d$ with $JX$ skew form a space of dimension $k_d$, and those with $JX$ symmetric one of dimension $h_d$.

**Lemma 8.** The self-dual lattices stable under $s\Delta$ contain a constructible family of complex dimension at least
$$N_1(m)=\sum_{d>0}\big(d\,k_d-(d-1)h_d\big).$$

*Proof.* Consider $\mathcal M=gU\mathbb C[[s]]^n$ with $g\in GL_n(\mathbb C[[s]])$, $g^Tg=J$. Its dual is $(gU)^{-T}\mathbb C[[s]]^n=gJU^{-1}\mathbb C[[s]]^n=gUJ\mathbb C[[s]]^n=\mathcal M$. So it is self-dual. It contains $s^h\mathbb C[[s]]^n$ and depends only on $g$ modulo $s^{2h}$. Let $M_0\geq2h$, $M_0\ge1$, and $\mathcal G=\{g\in\mathrm{Mat}_n(\mathbb C[s]/s^{M_0}):g^Tg=J\}$. It is a torsor under $O_n(\mathbb C[s]/s^{M_0})$, so it is smooth of dimension $M_0\frac{n(n-1)}2$. Every element lifts: if $g^Tg=J(1+s^{M_0}\eta)$, then $J(1+s^{M_0}\eta)$ is symmetric, and $g(1+s^{M_0}\eta)^{-1/2}$ is a lift, by the binomial series.

*Equations.* Put $Y=g^{-1}\Delta g=Jg^T\Delta g$. Then $JY$ is symmetric. $s\Delta\mathcal M\subset\mathcal M$ means that $sU^{-1}YU$ is integral, that is, the part of $Y$ of weight $d$ vanishes at the orders $0,\dots,d-2$, for every $d\ge2$. These are $\sum_{d\ge2}(d-1)h_d$ equations on $\mathcal G$. Let $\mathcal Y$ be their zero set.

*A solution.* By Lemma 9 below there is a constant matrix $Y_0$ with $JY_0$ symmetric, with characteristic polynomial $\prod(z-a_j)$, and with $(Y_0)_{pq}=0$ for $p>q+1$. Let $v_j$ be an eigenvector for $a_j$. Then $v_j^TJv_k=0$ for $j\ne k$, since $JY_0$ is symmetric. So $v_j^TJv_j\ne0$, and we may scale to $v_j^TJv_j=1$. Let $P$ have the columns $v_j$. $P^TJP=I$ and $Y_0P=P\Delta$. Put $g_0=P^{-1}=P^TJ$. Then $g_0^{-1}\Delta g_0=Y_0$. From $P^{-1}=P^TJ$ we get $PP^TJ=I$, so $PP^T=J$, and $g_0^Tg_0=JPP^TJ=J$. The nonzero entries of $Y_0$ have $p\le q+1$ and weight $m_p-m_q\le m_{q+1}-m_q\le1$ (or at most 0 when $q=n$ or $p\le q$). So $g_0\in\mathcal Y$.

*Dimension.* By Krull's theorem every component of $\mathcal Y$ through $g_0$ has dimension at least $M_0\frac{n(n-1)}2-\sum_{d\ge2}(d-1)h_d$. Two elements $g,g'$ give the same lattice if and only if $g'=gR$ with $R^TJR=J$ and $U^{-1}RU$ integral, that is, the part of $R$ of weight $d$ is divisible by $s^d$ for all $d>0$. (The determinant of $R$ is $\pm1$, so $U^{-1}RU$ is then invertible over $\mathbb C[[s]]$.) Such $R$ modulo $s^{M_0}$ form an algebraic group. Its dimension is at most that of its tangent space at 1, which consists of $X$ with $JX$ skew and the same divisibility. As $d\le2h\le M_0$, this has dimension $M_0\frac{n(n-1)}2-\sum_{d>0}dk_d$. So the family of lattices has dimension at least the difference, which is $N_1(m)$. ∎

**Lemma 9.** For all complex $a_1,\dots,a_n$ there is exactly one Toeplitz matrix $Y_0$ with entries $1$ at $p=q+1$, $0$ for $p>q+1$ and $c_{q-p}$ for $q\ge p$, with characteristic polynomial $\prod(z-a_j)$. $JY_0$ is symmetric.

*Proof.* Conjugation by $\mathrm{diag}(\lambda^p)$ multiplies the entry $(p,q)$ by $\lambda^{p-q}$. So the characteristic polynomial does not change when $c_k$ is replaced by $\lambda^{k+1}c_k$ and $Y_0$ by $\lambda Y_0$ and the variable $z$ by $\lambda z$ up to the factor $\lambda^n$. So the sum $\sigma_{k+1}$ of the principal minors of size $k+1$ is weighted homogeneous of degree $k+1$, where $c_k$ has degree $k+1$. So $\sigma_{k+1}=\gamma_kc_k+(\text{polynomial in }c_0,\dots,c_{k-1})$. To find $\gamma_k$, set the other $c$ to zero. A product in a principal minor of size $k+1$ that is linear in $c_k$ uses one entry $(p,p+k)$ and $k$ entries $1$ below the diagonal, so it is the cycle on $p,\dots,p+k$ (for $k=0$ the single diagonal entry). There are $n-k$ such $p$, all with sign $(-1)^k$. So $\gamma_k=(-1)^k(n-k)\neq0$, and $c_0,c_1,\dots,c_{n-1}$ are determined one after the other. $(JY_0)_{pq}$ is the entry $(n+1-p,q)$ of $Y_0$, which depends only on $p+q$. So $JY_0$ is symmetric. ∎

**Proposition.** $d_n\ge2N_1(m)$.

*Proof.* By Lemmas 7 and 8 the self-dual $\Lambda$-stable lattices contain a constructible family of real dimension at least $2N_1(m)$. By Lemma 6 it maps to $\mathcal C$ by a semialgebraic map which is injective up to finitely many signs, so dimension is preserved. ∎

## 9. Choice of weights

Let $s_j$ be the number of weights equal to $j\ge0$. Then $\sum_{d>0}k_d=\frac12(\binom n2-k_0)$ by the symmetry $m\mapsto-m$. Also $k_0=\binom{s_0}2+\sum_{j>0}s_j^2$, and $h_d-k_d=s_{d/2}$ for even $d>0$ and $0$ for odd $d$. From $N_1=\sum_{d>0}k_d-\sum_{d>0}(d-1)(h_d-k_d)$ we get the formula of the note,
$$2N_1=\binom n2-\binom{s_0}2-\sum_{j>0}s_j^2-2\sum_{j>0}(2j-1)s_j. \tag{11}$$
Let $k=\lfloor\sqrt{(n-1)/2}\rfloor$, $s_j=2k+1-2j$ for $1\le j\le k$, and $s_0=n-2k^2$. Since $\sum_{j=1}^ks_j=k^2$, the total is $n$. From $2k^2\le n-1$ and $n\le2(k+1)^2$ we get $1\le s_0\le4k+2$. So all levels $-k,\dots,k$ occur, and the gap condition of Section 8 holds. With $u=s_j$, which runs over the odd numbers $1,3,\dots,2k-1$, and $2(2j-1)=4k-2u$,
$$\sum_{j=1}^k\big(s_j^2+2(2j-1)s_j\big)=\sum_u(4ku-u^2)=4k^3-\frac{k(4k^2-1)}3=\frac{8k^3+k}3 .$$
Also $\binom{s_0}2\le(2k+1)(4k+1)=8k^2+6k+1$. Since $k<\sqrt{n/2}$, we have $\frac{8k^3}3\le\frac{2\sqrt2}3n^{3/2}$, $8k^2\le4n$ and $6k+\frac k3\le\frac{19}{3\sqrt2}\sqrt n<4.48\,n$. So
$$2N_1\ge\frac{n^2}2-\frac n2-\frac{2\sqrt2}3n^{3/2}-4n-4.48n-1\ge\frac{n^2}2-\frac{2\sqrt2}3n^{3/2}-10n .$$
This proves Theorem 2. For $n=1,2$ all weights are 0 and the bound is trivial. ∎

---

# 10. What is new, what stays open

Together with the earlier bound, $d_n\le\min\{(n-1)^2,\lfloor n^2/2\rfloor\}$. The new bound is the smaller one for $n\ge4$. The exact value of $d_n$ and the order of $\frac{n^2}2-d_n$ stay open. The question asked only for the limit.

The wording of Leykin and Plaumann, arXiv 1212.3506, Theorem 1.3, that a polynomial in their class has only finitely many complex representations, does not contradict Part II. Its printed proof treats smooth curves. The curves (9) are singular at $(\pm i,\mp i)$, where all $n$ branches meet.
E
python3 - <<'E'
import re
t=open('/WORK/PC-9014207/out/proof.md').read(); print(t.count(';'), len(t))
E
sed -i 's/ *int G=0; (void)G;$//' out/src/count4.c; gcc -O3 -o /tmp/c4t out/src/count4.c && rm /tmp/c4t; head -15 out/src/count.c
````

### TOOL RESULT  2026-12-29T23:11:46

````
0 30573
/* counts (B,c_1..c_n) over F_p with B sym, phi(x)=B+sum c_a c_a^T/(x-a) nilpotent for all x (n=2,3) */
#include <stdio.h>
#include <stdlib.h>
int p,n,inv[64];
static int det(int *M,int m){int a[6][6],d=1;for(int i=0;i<m;i++)for(int j=0;j<m;j++)a[i][j]=((M[i*m+j]%p)+p)%p;
 for(int c=0;c<m;c++){int r=c;while(r<m&&!a[r][c])r++;if(r==m)return 0;if(r!=c){for(int j=0;j<m;j++){int t=a[r][j];a[r][j]=a[c][j];a[c][j]=t;}d=p-d;}
 d=d*a[c][c]%p;int iv=inv[a[c][c]];for(int i=c+1;i<m;i++){int f=a[i][c]*iv%p;if(f)for(int j=c;j<m;j++)a[i][j]=((a[i][j]-f*a[c][j])%p+p)%p;}}return d%p;}
int main(int ac,char**av){n=atoi(av[1]);p=atoi(av[2]);for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
 int nb=n*(n+1)/2;long NB=1;for(int i=0;i<nb;i++)NB*=p;int (*Bs)[9]=malloc(sizeof(int[9])*NB);long nB=0;
 for(long t=0;t<NB;t++){int b[9];long u=t;for(int i=0;i<n;i++)for(int j=i;j<n;j++){b[i*n+j]=b[j*n+i]=u%p;u/=p;}
  int tr=0,t2=0;for(int i=0;i<n;i++){tr+=b[i*n+i];for(int j=0;j<n;j++)t2+=b[i*n+j]*b[i*n+j];}
  if(tr%p||t2%p)continue;for(int i=0;i<n*n;i++)Bs[nB][i]=b[i];nB++;}
 int cs[4096][3],nc=0;int P=1;for(int i=0;i<n;i++)P*=p;for(int t=0;t<P;t++){int u=t,s=0,v[3]={0};for(int i=0;i<n;i++){v[i]=u%p;u/=p;s+=v[i]*v[i];}if(s%p==0){for(int i=0;i<3;i++)cs[nc][i]=v[i];nc++;}}
 long T=1;for(int i=0;i<n;i++)T*=nc;long cnt=0,byr[4]={0};
 for(long t=0;t<T;t++){int *c[3];long u=t;for(int a=0;a<n;a++){c[a]=cs[u%nc];u/=nc;}
````

## ASSISTANT  2026-12-29T23:12:06

Rereading my own proof turned up one clumsy step, the homogeneity argument in Lemma 9, which I'm rewriting. After that come the remaining deliverables and the final run from inside `out/`.

### TOOL CALL Bash  2026-12-29T23:12:36

````
command:
cd /WORK/PC-9014207; grep -niE "laumon|ginzburg|ginzb" /PAPERS/1906.04475.txt | cut -c1-260 | head -8
python3 - <<'E'
import json
p='out/proof.md'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:50]); t=t.replace(a,b)
r("Conjugation by $\\mathrm{diag}(\\lambda^p)$ multiplies the entry $(p,q)$ by $\\lambda^{p-q}$. So the characteristic polynomial does not change when $c_k$ is replaced by $\\lambda^{k+1}c_k$ and $Y_0$ by $\\lambda Y_0$ and the variable $z$ by $\\lambda z$ up to the factor $\\lambda^n$. So the sum",
"Write $Y(c)$ for the Toeplitz matrix with parameters $c=(c_0,\\dots,c_{n-1})$. The matrix $\\lambda Y(c)$ has entries $\\lambda$ below the diagonal and $\\lambda c_k$ at $(p,p+k)$. Conjugation by $\\mathrm{diag}(\\lambda^{-p})$ multiplies the entry $(p,q)$ by $\\lambda^{q-p}$, and it turns $\\lambda Y(c)$ into $Y(c')$ with $c'_k=\\lambda^{k+1}c_k$. So the sum")
r(", and so is every sum needed below. The relations",". The relations")
r("is the standard one for global nilpotent cones, after Laumon and Ginzburg. We follow","is the standard one for global nilpotent cones. We follow")
open(p,'w').write(t)
p='out/verify.py'; t=open(p).read()
r("report(5, ok and neg,","report(5, ok and neg and worst < 0.98,")
r("over 100<=n<=3000 is {worst:.4f}\")","over 100<=n<=3000 is below 0.98. For all n the bounds are Theorems 1 and 2\")")
r("    n = 10**8; k = isqrt((n - 1) // 2)\n","")
r("value n^2/2 reached for even n, \"","value n^2/2 reached for even n<=12, \"")
r("for {cnt} weight types\")","for {cnt} weight types. All other weights rest on Lemma 8\")")
r("(floating point), \"","(floating point), real rank as predicted, \"")
open(p,'w').write(t)
open('out/README.md','w').write('''# The largest hidden dimension in two-band Franck-Condon spectra is asymptotic to n²/2

**Result.** The statement is true: lim d_n/n² = 1/2. For every n ≥ 1

    n²/2 - (2√2/3) n^(3/2) - 10 n  ≤  d_n  ≤  n²/2.

The upper bound holds for all admissible data. This was the missing part. The proof is in `proof.md`.

## Claims

1. **Upper bound.** d_n ≤ n²/2 for all n (Theorem 1). It follows from dim S ≤ n(n-1)/2 + n²/2 for the variety S of pairs (B,C) whose Schur complement B + Σ c_a c_aᵀ/(x-a) is nilpotent for all x (Theorem 3). Proved in Part I. The program counts S exactly over F_5 for n = 2, 3, 4 and over F_13 for n = 2. The counts fit the dimensions 3, 6, 14.
2. **Euler characteristic bound.** Each component of S has dimension at most n(n-1)/2 + N r₊ + 2 deg W₁ - deg k₁ - κ (formula (8)), and this is at most n(n-1)/2 + n²/2. The program checks the bookkeeping on all Jordan types with n ≤ 12 and random degrees, and compares five families with nonconstant filtration with a computed tangent rank.
3. **Lattice families.** Self-dual lattices of weight type m that are stable under s·diag(a_j) exist and have complex dimension at least N₁(m) (Lemmas 8 and 9). The program checks the Toeplitz solution in exact arithmetic and the dimension by exact ranks for ten types.
4. **Real models.** Each complex dimension of lattices gives two real dimensions of mixings C with the same D_H (Lemmas 6 and 7). The program builds such C for n = 4, 5, 6 in floating point and finds real ranks 2, 4, 6 and 4.
5. **Explicit lower bound and the limit.** d_n ≥ n²/2 - (2√2/3) n^(3/2) - 10 n (Theorem 2). With claim 1 the limit is 1/2. The program checks the inequality for the chosen weights for all n ≤ 3000.

The theorems rest on the written proof. A PASS line covers only what the program computes. The checks of claim 4 use floating point and are not part of the proof.

## Reproduce

    python3 -I verify.py

It needs numpy and takes about half a minute on one core. The output is stored in `check_output.txt`. Each claim includes a control with wrong input that must fail.
`src/count4.c` counts S for n = 4 over F_p (`count4 p part nparts`). `runs/count_n4_p7.log` has the count for p = 7, about 2.29·7¹⁴. `src/count.c` does n = 2, 3 from the definition.

## Earlier work and what is new

- The problem, the reduction to D_H, the bounds n²/2 - O(n^(3/2)) ≤ d_n ≤ (n-1)² and the global lattice construction are due to the proposers (X. Zhang and Z. Cui, note pinned in the proposal, offered for review). Their upper bound n(n-1)/2 holds for one special sequence of data only.
- New: the upper bound n²/2 for all data. It is smaller than (n-1)² for n ≥ 4. Also new are the explicit constant in the lower bound and a shorter local count (n lines through a point, a Toeplitz solution, Krull's theorem).
- Closest method: Su, Wang and Wen, arXiv 1906.04475, Section 6, the dimension of the parabolic global nilpotent cone for GL_r. The case of symmetric matrices is not covered there. The two terms of the complex are then not dual, and the degree estimates of Section 5 of `proof.md` replace the duality.

## Open

The exact value of d_n, and the true order of n²/2 - d_n. For even n the nilpotent fibre S has dimension exactly n(n-1)/2 + n²/2, so this method alone cannot improve the upper bound.
One related thesis (Hameister, Chicago, on Hitchin fibrations for symmetric pairs) could not be downloaded. The related paper arXiv 2407.00961 was read in part instead.
''')
json.dump({
[setup field],"claim":"full solution",
"title":"d_n <= n^2/2 for all data, with a matching lower bound, so lim d_n/n^2 = 1/2 (true)",
"open_part":"The whole question: whether d_n/n^2 tends to 1/2 when the worst case is taken over all admissible data. The missing part was an upper bound (1/2+o(1))n^2 for arbitrary data.",
"builds_on":"None (the problem, the reduction to D_H and a first lower bound n^2/2 - O(n^{3/2}) are from the proposers' note, proposal issue 14207)",
"result":"The statement is true. For every $n\\ge1$ we prove $n^2/2-(2\\sqrt2/3)n^{3/2}-10n\\le d_n\\le n^2/2$, so $d_n/n^2\\to1/2$. The upper bound holds for all admissible data. By scaling, every fibre of $(B,C)\\mapsto D_H$ is bounded by the fibre where the Schur complement $B+\\sum_a c_ac_a^T/(x-a)$ is nilpotent for all $x$. The dimension of that fibre is bounded by $n(n-1)/2+n^2/2$ with the weight filtration on the projective line, a two-term deformation complex and two degree estimates. The $n(n-1)/2$ rotations are then removed. The lower bound keeps the proposers' passage from self-dual lattices at $x=\\pm i$ to real mixings. The local count is redone in a shorter way with an explicit constant.",
"checker_note":"verify.py counts the nilpotent fibre exactly over small finite fields for n = 2, 3, 4, checks the Euler characteristic formula on all Jordan types up to n = 12, checks the lattice families by exact ranks, and builds real models with the same determinant in floating point. The general theorems rest on the written proof in proof.md.",
"sources":[
"X. Zhang and Z. Cui, proposal issue 14207 and pinned note, https://github.com/DelicateNorman/two-band-franck-condon/tree/9647a15b62f591280e8b007a74699f8897bedc38, statement, reduction to D_H, earlier bounds, lattice construction",
"Su, Wang, Wen, arXiv 1906.04475, https://arxiv.org/abs/1906.04475, Section 6, method for the dimension of the global nilpotent cone of GL_r",
"The Hitchin fibration for symmetric pairs, arXiv 2407.00961, https://arxiv.org/abs/2407.00961, read in part, no dimension bound for the global nilpotent cone found",
"Polak, arXiv 1506.04703, https://arxiv.org/abs/1506.04703, introduction, affine Springer fibres for a different symmetric pair",
"Goresky, Kottwitz, MacPherson, arXiv math/0305141, https://arxiv.org/abs/math/0305141, Section 3.8, type of local dimension count",
"Leykin, Plaumann, arXiv 1212.3506, https://arxiv.org/abs/1212.3506, Theorem 1.3, finiteness wording, proof for smooth curves",
"Piontkowski, Theta-characteristics on singular curves, https://www.math.uni-duesseldorf.de/~piontkow/Theta.pdf, Proposition 1.3, infinitely many theta characteristics beyond ADE singularities",
"Non-reduced components of global nilpotent cones, arXiv 2604.01331, https://arxiv.org/abs/2604.01331, abstract, GL_r only"],
"software":"Python 3.12.9, numpy 2.3.4, gcc",
"notes":[
"Method: scaling to the nilpotent fibre, weight filtration, two-term deformation complex on the projective line, degree estimates.",
"Hypotheses: those of the problem. Positivity and distinct eigenvalues of H are not needed for the upper bound.",
"Open: the exact value of d_n and the order of n^2/2 - d_n. For even n the nilpotent fibre has dimension exactly n(n-1)/2 + n^2/2, so this method cannot give a smaller bound.",
"Closest earlier result: the proposers' bounds n^2/2 - O(n^{3/2}) <= d_n <= (n-1)^2, with n(n-1)/2 only for one sequence of data. New: n^2/2 for all data, and an explicit lower constant.",
"Closest method: arXiv 1906.04475, Section 6, for GL_r. New here: the symmetric case, where the complex is not self-dual.",
"One related thesis (Hameister, Chicago) could not be downloaded."],
[setup field]},open('out/summary.json','w'),indent=1,ensure_ascii=False)
s=open('out/sources.md').read().rstrip()+"\n- https://arxiv.org/abs/2604.01331 . Non-reduced components of global nilpotent cones. Read the abstract. Taken: GL_r only, no symmetric pair.\n- Not available: thesis and draft of Hameister (Chicago) on symmetric pairs. Both downloads returned web pages, not PDF files (tried again on 2026-12-29).\n"
open('out/sources.md','w').write(s)
E
gcc --version | head -1; cd out; (time python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep -E "real|exit"; cat check_output.txt
````

### TOOL RESULT  2026-12-29T23:13:06

````
1434:Victor Ginzburg.
1492:Gérard Laumon.
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
real	0m29.739s
exit 0
CLAIM 2: PASS  Euler characteristic formula on 1084 graded types n<=12, value n^2/2 reached for even n<=12, ranks of 5 strata with nonconstant filtration agree  [0s]
CLAIM 3: PASS  Toeplitz point exact, dimension formula exact, tangent dimension equals N_1 (rank mod 1000003) for 10 weight types. All other weights rest on Lemma 8  [6s]
CLAIM 4: PASS  real models built from lattices have the prescribed determinant (floating point), real rank as predicted, n=4,s=[2, 1]: rank 2, n=5,s=[3, 1]: rank 4, n=6,s=[2, 2]: rank 6, n=6,s=[2, 1, 1]: rank 4  [6s]
CLAIM 5: PASS  n^2/2-(2sqrt2/3)n^1.5-10n <= 2N_1 <= n^2/2 for all n<=3000, max of (n^2/2-2N_1)/n^1.5 over 100<=n<=3000 is below 0.98. For all n the bounds are Theorems 1 and 2  [6s]
CLAIM 1: PASS  exact point counts of the zero fibre: n=2: 249 (p=5), 4393 (p=13), n=3: 18745, n=4: 14663596225 = 2.402*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.5, 14) itself is Theorem 1  [30s]
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-29T23:13:21

````
command:
cd /WORK/PC-9014207; D=$(date -u '+%Y-%m-%d %H:%M')
sed -i 's/for all data, with a matching lower bound, so lim/for all data, and lower bound n^2\/2 - O(n^{3\/2}), so lim/; s/numpy 2.3.4, gcc"/numpy 2.3.4, gcc 11.4.0"/' out/summary.json
sed -i 's/ = {c4\/5\*\*14:.3f}\*5^14/ (about {c4\/5**14:.2f}*5^14)/; s/"$/"/' out/verify.py
grep -n "about {c4" out/verify.py; grep -n 'f"{c4/5' out/verify.py
cat >> out/log.md <<E
- 2026-12-29 23:03 UTC. Checked the upper bound argument step by step. It works at a general point of each component of the nilpotent fibre, so no finiteness of strata is needed.
- 2026-12-29 23:05 UTC. Shortened the lower bound: the local curve is n lines through a point, a Toeplitz matrix gives a solution, and Krull's theorem gives the dimension.
- 2026-12-29 23:07 UTC. Counted the nilpotent fibre for n=4: 14663596225 over F_5 and 1550713360609 over F_7. Both fit dimension 14, which is the value of the bound.
- 2026-12-29 23:08 UTC. Repeated the search (public issue search, citing papers, web, theses, personal pages). No source with the general upper bound. One thesis could not be downloaded.
- $D UTC. Wrote the proof, the checker and the summary. All claims of the checker pass.
E
cat >> notes.md <<E
# Final self-check ($D UTC)
- Direction of bounds: only stored constants are 0.98 (upper, tested) and the root in claim5 (isqrt-1 over scale, a lower bound of the root, so the stated bound is rounded up: right direction). 4.48 >= 19/(3 sqrt2)=4.4783. 2sqrt2/3 exact via sqrt(8n^3/9).
- Printed numbers: counts exact, ratio printed as "about".
- PASS lines: say what rests on the proof. Claim 4 floating point, stated.
- Lemma ends: n=1,2 (k=0, all weights 0), N=0, r_0=0, phi=0, c_a=0 on Z: all covered. n=4 bound 14 is attained (count).
- Model: same d_n, fixed D_H. Upper bound needs no positivity. Claim type: full solution.
- Closest earlier: proposers' note, method 1906.04475. Named in README and summary.json.
- Files: out/src/count4.c, out/runs/*.log. Dead ends: none in this session.
E
(cd out && timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -2 check_output.txt | cut -c1-200) &
python3 -I /TOOLS/list_issues.py PC-9014207 | tail -2 &
python3 -I /TOOLS/list_issues.py PC-9014207 --comments 14207 2>&1 | tail -2 | cut -c1-200 &
wait
python3 -c "
import json;r=json.load(open('out/summary.json'));print(len(r['title']),r['title'],json.dumps(r).count(';'))"
grep -c ';' out/README.md out/log.md out/sources.md; grep -rnE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|user" out | head; ls -R out; du -sh out
````

### TOOL RESULT  2026-12-29T23:13:51

````
155:           f"{c4/5**14:.3f}*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.5, 14) itself is Theorem 1")
0 issue(s) name PC-9014207
0 issue(s) name PC-9014207
exit 0
CLAIM 1: PASS  exact point counts of the zero fibre: n=2: 249 (p=5), 4393 (p=13), n=3: 18745, n=4: 14663596225 = 2.402*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.5, 14) itself is Theorem 1  [29s]
ALL CLAIMS PASS
[1]   Done                    ( cd out && timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -2 check_output.txt | cut -c1-200 )
[2]-  Done                    python3 -I /TOOLS/list_issues.py PC-9014207 | tail -2
[3]+  Done                    python3 -I /TOOLS/list_issues.py PC-9014207 --comments 14207 2>&1 | tail -2 | cut -c1-200
90 d_n <= n^2/2 for all data, and lower bound n^2/2 - O(n^{3/2}), so lim d_n/n^2 = 1/2 (true) 0
out/README.md:0
out/log.md:0
out/sources.md:0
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
count_n2_n3.log
count_n4_p5.log
count_n4_p7.log

out/src:
count.c
count4.c
112K	out
````

### TOOL CALL Bash  2026-12-29T23:13:54

````
command:
cd /WORK/PC-9014207; sed -n 154p out/verify.py
sed -i '154s/n=4: {c4} = "/n=4: {c4}, about "/' out/verify.py; cd out; python3 -I verify.py > check_output.txt 2>&1; echo $?; grep -c PASS check_output.txt; grep "CLAIM 1" check_output.txt | cut -c1-170
````

### TOOL RESULT  2026-12-29T23:14:24

````
report(1, all(r), f"exact point counts of the zero fibre: n=2: {c25} (p=5), {c213} (p=13), n=3: {c3}, n=4: {c4} = "
0
6
CLAIM 1: PASS  exact point counts of the zero fibre: n=2: 249 (p=5), 4393 (p=13), n=3: 18745, n=4: 14663596225, about 2.402*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.
````

## ASSISTANT  2026-12-29T23:14:25

Done.

## USER  2026-12-29T23:42:07

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T23:42:11

````
command:
cd /WORK/PC-9014207; date -u; ls -la --time-order 2>/dev/null || ls -lat | head -12; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2026-12-29T23:42:11

````
Tue Dec 29 23:42:11 UTC 2026
total 180
drwxrwxr-x    7 user user  4096 Dec 29 23:42 .
-rw-rw-r--    1 user user  9137 Dec 29 23:42 notes_review.md
drwxrwxr-x 1445 user user 69632 Dec 29 23:42 ..
drwxrwxr-x    4 user user  4096 Dec 29 23:13 out
-rw-rw-r--    1 user user  1601 Dec 29 23:13 notes.md
drwxrwxr-x    5 user user  4096 Dec 29 23:09 dl
  81 1634 9137 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, note pinned in proposal 14207 (github.com/DelicateNorman/two-band-franck-condon, commit 9647a15, Sections 1, 4, 10, 13): n^2/2 - O(n^{3/2}) <= d_n <= (n-1)^2, and n(n-1)/2 only for the paired data sequence. The note says "The open part concerns arbitrary data."
[setup line removed]

# Does it settle the whole question?

The question has one part: "Prove or disprove lim_{n->oo} d_n/n^2 = 1/2", with d_n the maximum over attainable data of the real semialgebraic dimension of the set of admissible (A,B,C) with the same data.

- Settled. Theorem 1 (d_n <= n^2/2, all n >= 1, all admissible data) and Theorem 2 (d_n >= n^2/2 - (2 sqrt2/3) n^{3/2} - 10n, all n >= 1) give the limit 1/2.
- No narrowing found. Same model, same d_n, all n, all data. The passage from data to a fixed D_H is the one the problem itself states as equivalent. The upper bound uses only "admissible set with fixed data lies in a finite union of fixed-D_H sets". The lower bound uses only "D_H fixes the data". Both are in the problem text.
- The lower bound data are admissible: A = B = Delta + cI diagonal increasing, eigenvalues a_j +- sqrt(1+a_j^2) + c distinct, c makes H positive definite.
- "full solution" is the right claim type.

# What I checked and how

Time: 23:14 to about 23:42 UTC. Web searches: 7 of 8.

## 1. Statement
Matches input/problem.json. Claim type right. For n <= 3 the new upper bound is not better than (n-1)^2. Section 10 of the proof says so.

## 2. Proof, read line by line (all 197 lines)

Part I (upper bound). I found no gap. Steps I re-derived by hand:
- Lemma 1. Scaling (B,C) -> (s^2 B, sC) permutes fibres, Chevalley semicontinuity, O_n(C) x F_0 -> F finite to one. Correct. A is fixed by the y^n coefficient.
- Lemma 2. dim W_j + dim W_{1-j} = n checked. ad e maps skew to symmetric because e is symmetric. Correct.
- Lemma 3 (c_a in W_1(a)). Correct. Needs c_a != 0, which holds on Z° for a in D.
- Lemma 4. H^2 is the cokernel of H^1(F^0 k) -> H^1(Q), the cokernel sheaf is torsion. Correct.
- Lemma 5. The residue of [X,phi] is (X c_a) (sym) c_a for skew X (sign checked). psi_U = phi' - [X_U,phi] checked. Kernel bound n(n-1)/2 - h^0 checked.
- Section 5. deg k_0 = 0, the difference 2 deg W_1, the residue rank bound 2 r_0, and deg k_1 >= -r_0 N/2 all checked. Total N(r_+ + r_0/2) = Nn/2.
- Small cases by hand with the complex K. n=2 regular type: F^0 k = O, Q = O(2), excess 2, dim 3. n=3 regular type: rk F^0 k = rk F^2 p = 2, excess 3, dim 6. Both equal the exact dimensions read off the point counts below.

Part II (lower bound). I found no gap.
- p_j = (x^2+1)/(x-a_j), l_j(i) = -i, residue of V^T Lambda V at a_j: checked.
- Lemma 6: dimension count n(2h+1) - 2nh >= n, f.g constant, injectivity at infinity. Correct.
- Lemma 7: theta(sf) = p theta(f), w_j^2 dt = dp_j. Correct.
- Lemma 8: dual of gU, the equations (d-1) h_d, the group with d k_d, Krull. Correct. N_1 = sum_{d>0} d k_d - (d-1) h_d.
- Independent check at n = 4, m = (-1,0,0,1): the only equation is Y_41(0) = v^T Delta v = 0 for the isotropic vector v = g e_1. So the stratum is {isotropic lines v in C^4 with v^T Delta v = 0}, an intersection of two quadrics in P^3, a curve. Complex dimen
[... 5837 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T23:42:43

````
command:
cd /WORK/PC-9014207; python3 -I /TOOLS/list_issues.py PC-9014207 | tail -2; python3 -I /TOOLS/list_issues.py PC-9014207 --comments 14207 2>&1 | tail -3 | cut -c1-200
head -c 500 dl/s2/thesis.pdf; echo; head -c 500 dl/s2/draft.pdf; echo
cat > scripts/jac.py <<'E'
import sys, importlib.util, numpy as np
from fractions import Fraction as Fr
sp=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
for a,s in (([-1.3,-.4,.5,1.2],[2,1]),([-1.4,-.7,.1,.6,1.3],[3,1]),([-1.5,-.8,-.3,.35,.9,1.6],[2,2]),([-1.5,-.8,-.3,.35,.9,1.6],[2,1,1])):
    a=np.array(a);m=v.weights(s);n=len(a);J=np.eye(n)[::-1]
    X=np.array([[float(x) for x in r] for r in v.toeplitz([Fr(x).limit_denominator(100) for x in a])[0]])
    ev,V=np.linalg.eig(X);V=V[:,np.argsort(ev.real)].astype(complex);V=V/np.sqrt(np.einsum('ia,ij,ja->a',V,J.astype(complex),V))
    C,_=v.realize(a,m,[V.T@J])
    # D/prod(x-a) = det(y-phi(x)); derivative wrt C at Chebyshev-like complex points
    pts=[(1.7*np.exp(2j*np.pi*i/(n+1)),1.7*np.exp(2j*np.pi*j/(n+1))) for i in range(n+1) for j in range(n+1)]
    R=[]
    D=np.diag(a)
    for x,y in pts:
        M=np.block([[x*np.eye(n)-D,-C],[-C.T,y*np.eye(n)-D]])
        d=np.linalg.det(M); adj=d*np.linalg.inv(M)
        R.append((-2*adj[:n,n:]).ravel())
    R=np.array(R); sv=np.linalg.svd(np.vstack([R.real,R.imag]),compute_uv=False)
    print(n,s,'kernel at 1e-9:',int((sv<1e-9*sv[0]).sum()),['%.1e'%(t/sv[0]) for t in sv[-18:]])
E
python3 -I scripts/jac.py out/verify.py
````

### TOOL CALL WebFetch  2026-12-29T23:42:44

````
url:
https://math.uchicago.edu/~hameist/MH_Draft.pdf

prompt:
List every statement about the dimension of the global nilpotent cone, or of fibres of the Hitchin fibration, for symmetric pairs, especially (GL_n, O_n). Quote theorem numbers and exact text. Say if none exists.
````

### TOOL RESULT  2026-12-29T23:42:44

````
0 issue(s) name PC-9014207
0 issue(s) name PC-9014207





<!DOCTYPE html>
<html lang="en" dir="ltr">
  <head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">

    
    
    <meta name="generator" content="InvenioRDM 13.1"/>

    
    
    
      
      
      <title>Page not found | UChicago Knowledge</title>
      <link rel="shortcut icon" type="image/x-icon" href="/static/favicon.ico"/>
          <link rel="apple-touch-icon" sizes="120x1
<!DOCTYPE HTML>
<!--
	Miniport by HTML5 UP
	html5up.net | @ajlkn
	Free for personal and commercial use under the CCA 3.0 license (html5up.net/license)
-->
<html>
	<head>
		<title>Thomas Hameister</title>
		<meta charset="utf-8" />
		<meta name="viewport" content="width=device-width, initial-scale=1, user-scalable=no" />
		<link rel="stylesheet" href="assets/css/main.css" />
	</head>
	<body class="is-preload">

		<!-- Nav -->
			<nav id="nav">
				<ul class="container">
					<li
4 [2, 1] kernel at 1e-9: 4 ['1.0e+00', '5.3e-01', '3.9e-01', '2.4e-01', '1.9e-01', '1.5e-01', '9.1e-02', '5.4e-02', '4.4e-02', '3.5e-02', '3.3e-02', '2.3e-02', '3.1e-16', '1.7e-16', '1.3e-16', '6.9e-17']
5 [3, 1] kernel at 1e-9: 10 ['4.1e-02', '3.9e-02', '3.3e-02', '1.8e-02', '1.5e-02', '9.6e-03', '9.6e-03', '5.7e-03', '5.8e-17', '5.5e-17', '4.2e-17', '3.6e-17', '3.4e-17', '2.8e-17', '2.2e-17', '2.1e-17', '1.7e-17', '1.4e-17']
6 [2, 2] kernel at 1e-9: 14 ['3.5e-03', '2.0e-03', '1.7e-03', '1.2e-03', '8.5e-17', '7.2e-17', '5.6e-17', '5.1e-17', '4.3e-17', '3.9e-17', '3.7e-17', '3.5e-17', '2.8e-17', '2.6e-17', '2.5e-17', '2.2e-17', '1.8e-17', '1.1e-17']
6 [2, 1, 1] kernel at 1e-9: 6 ['1.1e-02', '1.1e-02', '8.2e-03', '7.0e-03', '6.6e-03', '4.8e-03', '4.6e-03', '2.2e-03', '2.0e-03', '1.8e-03', '1.3e-03', '7.2e-04', '4.1e-16', '2.6e-16', '1.0e-16', '7.6e-17', '5.0e-17', '3.2e-17']
````

### TOOL CALL WebFetch  2026-12-29T23:42:45

````
url:
https://knowledge.uchicago.edu/record/12414

prompt:
Give the title, author, year and full abstract of this thesis.
````

### TOOL RESULT  2026-12-29T23:42:45

````
REDIRECT DETECTED: The URL redirects to a location that was not fetched automatically.

    Original URL: https://math.uchicago.edu/~hameist/MH_Draft.pdf
    Redirect URL (from the server's Location header — server-supplied, not verified): https://hameist.github.io/
    Status: 301 Moved Permanently

    To complete your request, I need to fetch content from the redirected URL. Please use WebFetch again with these parameters:
    - url: "https://hameist.github.io/"
    - prompt: "List every statement about the dimension of the global nilpotent cone, or of fibres of the Hitchin fibration, for symmetric pairs, especially (GL_n, O_n). Quote theorem numbers and exact text. Say if none exists."
````

### TOOL RESULT  2026-12-29T23:42:51

````
**Title:** The Hitchin Fibration for Symmetric Pairs
**Author:** Thomas Hameister
**Year:** 2024 (Ph.D. dissertation, University of Chicago; advisor Bảo Châu Ngô)

**Abstract (paraphrased):**

The thesis has two chapters. The first, joint work with B. Morrissey, studies the Hitchin morphism for symmetric spaces. It introduces a "regular quotient" and draws some basic consequences for Higgs bundles. It also gives an invariant-theoretic treatment of spectral covers for the symmetric pair GL₂ₙ/(GL₍ₙ₎ × GL₍ₙ₎). The author works toward an enhanced Grothendieck–Springer-style correspondence for quasi-split pairs, which classifies certain parabolic subgroups of H rather than Borel subgroups of G. The component groups of these covers are examined, including their role in describing regular centralizers.

The second chapter, joint work with B.C. Ngô, uses companion matrices for GLₙ to construct canonical sections of the Chevalley map [𝔤/G] → 𝔤//G for classical groups and G₂. This is done by building canonical tensors on the associated spectral covers. As applications, the chapter gives explicit lattice descriptions of affine Springer fibers and Hitchin fibers for classical groups and G₂.
````

## ASSISTANT  2026-12-29T23:42:54

My Jacobian kernels are 4, 10, 14 and 6, which agrees with the reviewer. The draft has moved to a new address and the thesis record page does load, so the thesis may be readable after all.

### TOOL CALL Bash  2026-12-29T23:42:56

````
command:
cd /WORK/PC-9014207; mkdir -p dl/s3; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 40 -A "$UA" -o dl/s3/rec.html https://knowledge.uchicago.edu/record/12414 & curl -sL -m 40 -A "$UA" -o dl/s3/home.html https://hameist.github.io/ & wait
grep -oiE 'href="[^"]*(pdf|files)[^"]*"' dl/s3/rec.html | sort -u | head; grep -oiE 'content="[^"]*\.pdf[^"]*"' dl/s3/rec.html | head -3; grep -oiE 'href="[^"]*pdf[^"]*"' dl/s3/home.html | sort -u | head -20
````

### TOOL RESULT  2026-12-29T23:42:57

````
[1]-  Done                    curl -sL -m 40 -A "$UA" -o dl/s3/rec.html https://knowledge.uchicago.edu/record/12414
[2]+  Done                    curl -sL -m 40 -A "$UA" -o dl/s3/home.html https://hameist.github.io/
href="#files-list-accordion-panel"
href="#files-preview-accordion-panel"
href="/records/ktgty-j9z85/files/Hameister_uchicago_0330D_17465.pdf?download=1"
href="/records/ktgty-j9z85/preview/Hameister_uchicago_0330D_17465.pdf?include_deleted=0"
href="https://knowledge.uchicago.edu/api/records/ktgty-j9z85/files-archive"
href="https://knowledge.uchicago.edu/records/ktgty-j9z85/files/Hameister_uchicago_0330D_17465.pdf"
content="https://knowledge.uchicago.edu/records/ktgty-j9z85/files/Hameister_uchicago_0330D_17465.pdf"
````

### TOOL CALL Bash  2026-12-29T23:43:00

````
command:
cd /WORK/PC-9014207; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 90 -A "$UA" -o dl/s3/thesis.pdf https://knowledge.uchicago.edu/records/ktgty-j9z85/files/Hameister_uchicago_0330D_17465.pdf; file dl/s3/thesis.pdf
which pdftotext mutool gs; for p in python3 /TOOLS/python3; do $p -I -c "
import importlib
for m in ('fitz','pypdf','PyPDF2','pdfminer','pdfplumber'):
    try: importlib.import_module(m); print(m)
    except Exception: pass"; done
````

### TOOL RESULT  2026-12-29T23:43:01

````
dl/s3/thesis.pdf: PDF document, version 1.5
/usr/bin/gs
````

## ASSISTANT  2026-12-29T23:43:04

The thesis downloaded this time from its new address. I'll extract the text and read the relevant parts.

### TOOL CALL Bash  2026-12-29T23:43:06

````
command:
cd /WORK/PC-9014207; gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -o dl/s3/thesis.txt dl/s3/thesis.pdf 2>&1 | tail -2; wc dl/s3/thesis.txt; grep -c $'\f' dl/s3/thesis.txt
echo == nilp; grep -niE "nilpotent cone|global nilp" dl/s3/thesis.txt | cut -c1-170 | head -30
echo == dim; grep -niE "equidim|dimension" dl/s3/thesis.txt | cut -c1-190 | head -50
echo == on; grep -niE "GL_?n, ?O_?n|\(GLn, *On\)|SOn|symmetric matri|restrict" dl/s3/thesis.txt | cut -c1-170 | head -30
````

### TOOL CALL Bash  2026-12-29T23:43:07

````
command:
cd /WORK/PC-9014207; grep -niE "^ *(chapter|[0-9]\.[0-9]+(\.[0-9]+)?) .*\. \." dl/s3/thesis.txt | cut -c1-120 | head -50; grep -n "abstract\|ABSTRACT" dl/s3/thesis.txt | head
````

### TOOL RESULT  2026-12-29T23:43:09

````
5141  39103 427887 dl/s3/thesis.txt
5
== nilp
grep: dl/s3/thesis.txt: binary file matches
== dim
grep: dl/s3/thesis.txt: binary file matches
== on
grep: dl/s3/thesis.txt: binary file matches
````

### TOOL RESULT  2026-12-29T23:43:09

````
grep: dl/s3/thesis.txt: binary file matches
grep: dl/s3/thesis.txt: binary file matches
````

### TOOL CALL Bash  2026-12-29T23:43:13

````
command:
cd /WORK/PC-9014207; F=dl/s3/thesis.txt
echo == nilp; grep -aniE "nilpotent cone|global nilp" $F | tr -s ' ' | cut -c1-170 | head -30
echo == dim; grep -aniE "equidim|dimension" $F | tr -s ' '| cut -c1-190 | head -45
echo == on; grep -aniE "symmetric matri|restrict to the regular|regular locus|zero fib|h-1\(0\)|fiber over (0|zero)" $F | tr -s ' '| cut -c1-170 | head -20
echo == toc; sed -n '1,400p' $F | grep -aE "\. ?\. ?\." | tr -s ' .' | cut -c1-110 | head -45
````

### TOOL RESULT  2026-12-29T23:43:13

````
== nilp
891: Recall that K acts on the nilpotent cone N = N ∩ p of p. Kostant and Rallis in [27]
893: showed that in characteristic zero, although the nilpotent cone is not necessarily irreducible,
922: ponents of the nilpotent cone) is exactly two if and only if (G,θ,H = K) is isogenous to one
944: All other symmetric pairs with G simple and H = K have irreducible nilpotent cone in p,
978: Nreg/G where N is the nilpotent cone in g . Since any algebraic group G has a unique
1406: nilpotent cones of certain Levis, that we call distinguished Levis, in Theorem 1.3.34
1412: due to the fact that there are at most 2 regular H-orbits in the nilpotent cone. The
1876: is determined by the regular K-orbits of the nilpotent cone for L. This is determined by
== dim
105: where A is an affine space of half the dimension of M , which is a global analogue of the
153: minimal dimension. We will restrict to the sub-locus M of M consisting of maps from
404: Deőnition 1.2.4. The rank r of an involution θ is the dimension
554: following dimension criteria with respect to its centralizer in G.
653: Werecord here an identity that will be important for dimension counts later.
902: Corollary 1.2.32. The space N \Nreg is of codimension ≥ 1 in N .
1019: Since e is regular, the codimension of [k,e] in p is equal to the dimension of a θ-Cartan,
1020: which by Lemma 1.2.39 is exactly the dimension of v. Moreover, by the construction of v, it
1021: is orthogonal to [h,e]. Hence by a dimension count, we have p = [h,e]+v, and we conclude
1031: suffices to show that the őbers are equidimensional. Let U ⊂ a//W be the subset of x ∈
1033: a//W whose őber in p is dim(K)−r dimensional, with r = dim(a) the rank of the group.
1082: higher dimensional varieties in [7]. While it will turn out that p (H will be a scheme,
1160: ByLemma1.2.42 we have that each őber of χ is of dimension dim(p)−dim(a). Suppose
1162: that X ∈ p ∩F, then as F is stable under H, the dimension of the orbit of X (which is
1163: inside F) is dim(p)−dim(a). This contradicts F being of codimension ≥ 1 in each őber.
1166: varieties. In particular, for X = G/H, it relies on the equidimensionality of h →h //H.
1528: case: As the Example 1.3.45 illustrates, nonseparated behavior can occur in codimension
2144: the Proposition has complement of codimension n − (n/2). Hence this gives an example of
2910: When n is even, this gives T = T while when n is odd, T is the n − 1 dimensional
3358: For the őrst claim, it suffices to check away from a codimension 2 locus. Hence, it suffices
3382: has codimension at least 2.
3383: In particular, the space J1 is smooth on an open set whose complement has codimension
3868: G=GL (k),inwhichcaseg//G=A3 isthe3-dimensionalaffinespace. The Kostant section
3909: Let V be a 2n-dimensional vector space over a base őeld k, V∗ its dual vector space.
3918: zero vector of the 1-dimensional vector space ∧ V and as a result, G is contained in the
3929: Let V be a n-dimensional vector space over a base őeld k, V ∗ its dual vector space. The
3936: 1-dimensional vector spaces. We note that ∧ V and ∧ V are dual as vector spaces so that
3961: There is a simple tensor deőnition of G due to Engel [12]. Let V be a 7-dimensional
4031: case GLn. In this case, the Chevalley quotient g//G is the n-dimensional affine space A and
4539: special form ω ′ is everywhere non-zero. In dimension 6 and 7 where the deőnition of non-
4707: in the n-dimensional vector space V = B ⊗F which are also B -modules.
4960: This idea is implemented in the following Macaulay2 code. There is a one-dimensional
5041: [3] Alexis Bouthier. Dimension des őbres de Springer affines pour les groupes. Transform.
5049: [7] T. H. Chen and B. C. Ngô. On the Hitchin morphism for higher-dimensional varieties.
5076: [21] Nigel Hitchin. The geometry of three-forms in six dimensions. Journal of Differential
5110: [37] Klaus Pommerening. The Morozov-Jacobson theorem on 3-dimensional simple Li
[... 4537 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T23:43:18

````
command:
cd /WORK/PC-9014207; F=dl/s3/thesis.txt
sed -n '140,215p' $F | tr -s ' ' | grep -av '^ *$' | cut -c1-140
echo ======1.4; sed -n '3415,3560p' $F | tr -s ' ' | grep -av '^ *$' | cut -c1-140 | head -75
echo ======2.6; grep -anE "Application to the Hitchin" $F | tail -1; sed -n '4760,4850p' $F | tr -s ' ' | grep -av '^ *$' | cut -c1-130 | head -40
````

### TOOL RESULT  2026-12-29T23:43:18

````
identiőed with a disjoint union of 2ℓ copies of the Picard stack classifying line bundles on a
 2
 spectral curve for an explicit ℓ. Worse, the connected components may still fail to be abelian
 varieties. For example, Hitchin and Schapostnik give a symmetric pair for which the őbers
 of h over a generic a are identiőed with the space of rank two vector bundles on a spectral
 X
 curve [23].
 In this work, we describe in greater detail the geometry of the Hitchin őbration for
 symmetric spaces, providing invariant theoretic explanations for the anomalous behavior of
 the őbers and giving descriptions of the őbration h in families. Our results will restrict to
 X
 the regular locus. That is, we let preg denote the set of x ∈ p whose centralizer in H is of
 reg
 minimal dimension. We will restrict to the sub-locus M of M consisting of maps from
 X X
 C valued in the open substack preg/H. We will make use of new tools provided by the work
 D
 [33].1 Following loc. cit., the basic structure theorem can be expressed as follows.
 Theorem 1.1.1. There is a factorization of h into
 X
 ( ϕ
 h (
 M −→A −→A
 X X X
 ♢
 such that, over a dense open locus A of A , the map ϕ is étale and the space M is
 X X X
 (
 isomorphic to a space of torsors for a prescribed band over AX.
 Theabove theorem is a reŕection of some new constructions in invariant theory. Namely,
 consider the Chevalley style morphism
 χ: preg/H → p//H
 from the stack quotient of H acting on p to the corresponding GIT quotient. This map
 fails to be a gerbe; indeed, there may be multiple regular, nilpotent H orbits in p. In [16],
 reg
 they suggest studying an intermediate quotient obtained by rigidifying the stack p /H by
 1. As [33] is not yet public, care will be taken to ensure this thesis is self-contained. The reader will note,
 therefore, that Subsection 1.3.1 exposits work on which the author was not a collaborator.
 3
 inertia. This intermediate quotient, which we will denote by preg( H and call the regular
 quotient, is a coarse moduli space for regular H-orbits in p. The map χ factors
 reg reg
 p /H →p (H→p//H
 where the őrst map is a gerbe and the second is a non-separated cover. Motivted by the
 study of generalized Hitchin systems, [33] gives a construction of such quotients in large
 generality, but it should be noted that this construction in general returns a DM stack.
 Our main result is a completely explicit description of the regular quotient.
 Theorem 1.1.2. Let (G,θ,H) be a symmetric pair with G simple.
 1. If (G,θ,H) is not the split form on G = SO4n, then there is a Zariski closed subset
 Z ⊂c such that a
 reg
 p (H≃c Z c
 consists of two copies of c glued along Z. Moreover, this closed subset Z can be com-
 puted explicitly via an inductive procedure.
 2. The split form on G = SO can be explicitly described as well, but involves gluing
 4n
 patterns for four sheets. See Example 1.3.48.
 3. The case of general G can be reduced to the simple case via a compatibility with z-
 extensions.
 The gerbe
 reg reg
 p /H →p (H
 is banded by the group scheme Ireg → preg whose őber over x ⊂ preg is the centralizer of x
 in H
 Ireg = {h ∈ H: Ad(h)·x = x}.
 x
 4
 (
 Any question of the behaviour of the map h must, therefore, be inextricably linked to the
 question of describing the regular centralizer group scheme Ireg. For technical reasons, we
 restrict our attention in this work to quasi-split symmetric pairs, which is to say, those for
 which Ireg is abelian. For quasisplit symmetric pairs, Ireg descends to a smooth, commuta-
 tive group scheme J over the GIT quotient, which we will denote by c := p//H.
 Let a ⊂ p be a maximal abelian subalgebra. The abelian algebra a comes equipped with
 a natural root system (the łrestricted root systemž of the symmetric space), and we denote
 the corresponding Weyl group by W . Let C = C (a). Following the perspective taken in
======1.4
 1.4 General St
[... 4882 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T23:44:17

````
command:
cd /WORK/PC-9014207; cp out/proof.md runs/proof_v1.md; cp out/verify.py runs/verify_v1.py
python3 - <<'E'
import json
def load(p):
    global t; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
# ---------------- proof
load('out/proof.md')
r("""The columns of $V$ solve linear equations with a unique solution whose coefficients depend algebraically on $\\mathcal L$. This gives the last claim. ∎""",
"""It remains to show that $\\mathcal L\\mapsto C$ is semialgebraic for fixed $h$. Put $\\mathcal V=t^{-h}\\mathbb C[[t]]^n/t^h\\mathbb C[[t]]^n$, a complex vector space of dimension $2nh$. The lattices in question correspond to subspaces $\\mathcal L/t^h\\mathbb C[[t]]^n$ of dimension $nh$, so they are points of the Grassmannian $\\mathrm{Gr}(nh,\\mathcal V)$. Being stable under $t$ and $\\Lambda$ and self-dual are algebraic conditions. On a standard affine chart of the Grassmannian the subspace is the kernel of a linear map $\\lambda:\\mathcal V\\to\\mathbb C^{nh}$ whose matrix has entries polynomial (of degree at most 1) in the chart coordinates. Write $f=f_\\infty+\\sum_{k=1}^h(u_kt^{-k}+\\bar u_k(t+2i)^{-k})$ with $f_\\infty\\in\\mathbb R^n$ and $u_k\\in\\mathbb C^n$. Then $f\\in\\Gamma$ means $\\lambda(f)=0$. For given $f_\\infty$ these are $2nh$ real linear equations for the $2nh$ real unknowns $\\mathrm{Re}\\,u_k,\\mathrm{Im}\\,u_k$. The homogeneous system ($f_\\infty=0$) has only the zero solution, as shown above. So the system is square and invertible. By Cramer's rule the $u_k$ are rational functions, without poles on the set of these lattices, of the real and imaginary parts of the chart coordinates. The entries of $C$ are real linear functions of the $u_k$ and $f_\\infty$. So $\\mathcal L\\mapsto C$ is semialgebraic, and it is continuous. ∎""")
r("""So the family of lattices has dimension at least the difference, which is $N_1(m)$. ∎""",
"""

*The family is constructible.* The subspace $\\mathcal M/s^h\\mathbb C[[s]]^n$ of $s^{-h}\\mathbb C[[s]]^n/s^h\\mathbb C[[s]]^n$ is the image of $\\mathbb C[[s]]^n/s^{2h}\\mathbb C[[s]]^n$ under $f\\mapsto gUf$. This linear map has a matrix with entries linear in the coefficients of $g$, and it has the constant rank $nh$, because $\\mathcal M$ is self-dual. So $g\\mapsto\\mathcal M$ is a morphism from $\\mathcal G$ to the Grassmannian of subspaces of dimension $nh$. By Chevalley's theorem the image of the closed set $\\mathcal Y$ is constructible. Its dimension is at least the dimension of $\\mathcal Y$ at $g_0$ minus the largest dimension of a fibre. Each fibre lies in one coset of the group above. So the dimension of the family is at least the difference of the two numbers, which is $N_1(m)$. ∎""")
r("So the family of lattices has dimension at least" if False else "As $d\\le2h\\le M_0$, this has dimension $M_0\\frac{n(n-1)}2-\\sum_{d>0}dk_d$. \n","As $d\\le2h\\le M_0$, this has dimension $M_0\\frac{n(n-1)}2-\\sum_{d>0}dk_d$.\n") if "dk_d$. \n" in t else None
r("""the self-dual $\\Lambda$-stable lattices contain a constructible family of real dimension at least $2N_1(m)$.""",
"""the self-dual $\\Lambda$-stable lattices contain a constructible family of complex dimension at least $N_1(m)$. (The isomorphism of Lemma 7 between the finite dimensional quotients carries one Grassmannian to the other.) As a semialgebraic set it has real dimension at least $2N_1(m)$.""")
r("""This proves Theorem 2. For $n=1,2$ all weights are 0 and the bound is trivial. ∎
""","""This proves Theorem 2. For $n=1,2$ all weights are 0 and the bound is trivial. ∎

**Remark (Jacobians are not a test of the dimension).** Along these families the derivative of $C\\mapsto D_H$ has a kernel that is larger than the dimension of the family. In floating point, at one model for each of $n=4$ (weights $-1,0,0,1$), $n=5$ ($-1,0,0,0,1$), $n=6$ ($-1,-1,0,0,1,1$) and $n=6$ ($-2,-1,0,0,1,2$), the kernel has dimension 4, 10, 14 and 6, while $2N_1=2,4,6,4$. The numbers $2N_1$ are lower bounds for the dimension of the fibre. We do not claim that they equal it.
""")
r("""# 10. What is new, what stays open""","""# 10. The residue criterion used in the point counts

The proofs above do not use this section. It justifies the way `verify.py` and `src/count4.c` count $S$.

**Lemma 10.** Let $k$ be a field, $a_1,\\dots,a_n\\in k$ distinct, $B$ a symmetric $n\\times n$ matrix and $c_a\\in k^n$. Put $\\phi_a=B+\\sum_{b\\ne a}\\frac{c_bc_b^T}{a-b}$. Then $\\phi(x)=B+\\sum_a\\frac{c_ac_a^T}{x-a}$ is nilpotent over $k(x)$ if and only if $B$ is nilpotent and $c_a^T\\phi_a^kc_a=0$ for all $a$ and $0\\le k\\le n-1$.

*Proof.* Near $x=a$ write $\\phi=\\phi_a(x)+\\frac{c_ac_a^T}{x-a}$ with $\\phi_a(x)$ regular at $a$ and $\\phi_a(a)=\\phi_a$. The matrix determinant lemma gives
$$\\det(yI-\\phi)=\\det(yI-\\phi_a(x))-\\frac{c_a^T\\mathrm{adj}(yI-\\phi_a(x))c_a}{x-a}.$$
So $\\chi(x,y)=\\det(yI-\\phi(x))$ has at most simple poles in $x$, at the points $a$, with residue $-\\rho_a(y)$, $\\rho_a(y)=c_a^T\\mathrm{adj}(yI-\\phi_a)c_a$. It equals $\\det(yI-B)$ at $x=\\infty$. Hence
$$\\chi(x,y)=\\det(yI-B)-\\sum_a\\frac{\\rho_a(y)}{x-a}.$$
$\\phi$ is nilpotent if and only if $\\chi=y^n$, that is, $B$ is nilpotent and all $\\rho_a=0$. As a power series in $1/y$, $\\rho_a(y)=\\det(yI-\\phi_a)\\sum_{k\\ge0}y^{-k-1}c_a^T\\phi_a^kc_a$. So $\\rho_a=0$ if and only if $c_a^T\\phi_a^kc_a=0$ for all $k\\ge0$. By Cayley–Hamilton it is enough to have this for $k\\le n-1$. ∎

For $k=0$ this says $c_a\\cdot c_a=0$. The programs run over isotropic $c_a$, one $B$ from each orbit of the group generated by reflections, and test $1\\le k\\le n-1$.

---

# 11. What is new, what stays open""")
r("The curves (9) are singular at $(\\pm i,\\mp i)$, where all $n$ branches meet.",
"""The curves (9) are singular at $(\\pm i,\\mp i)$, where all $n$ branches meet.

**Related work on symmetric pairs.** Hameister's thesis (The Hitchin fibration for symmetric pairs, University of Chicago, 2024) and arXiv 2407.00961 study the Hitchin map for symmetric pairs. The thesis takes curves of genus at least 2 and restricts its results to the regular locus. A word search of its full text and a reading of its Sections 1.1 and 1.4 found no bound for the dimension of a nilpotent fibre.""")
open('out/proof.md','w').write(t)
# ---------------- verify
load('out/verify.py')
r("def claim1():\n    r = []\n",'''def det_mod(M, p):
    M = [list(map(lambda x: int(x) % p, r)) for r in M]; n = len(M); d = 1
    for c in range(n):
        i = next((i for i in range(c, n) if M[i][c]), None)
        if i is None: return 0
        if i != c: M[c], M[i] = M[i], M[c]; d = -d
        d = d * M[c][c] % p; iv = pow(M[c][c], -1, p)
        for i in range(c + 1, n):
            f = M[i][c] * iv % p
            M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return d % p

def nilpotent_by_definition(B, cs, p):
    """phi(x)^n = 0 at x = infinity and at n^2+1 points (entries of prod(x-a)^n phi^n have degree <= n^2). Nodes 0..n-1"""
    n = len(cs)
    def nil(M):
        P = M
        for _ in range(n - 1): P = P @ M % p
        return not P.any()
    if not nil(B): return False
    for x in range(n, n + n * n + 1):
        M = (B + sum(pow(x - a, -1, p) * np.outer(cs[a], cs[a]) % p for a in range(n))) % p
        if not nil(M): return False
    return True

def nilpotent_by_residues(B, cs, p):
    """Lemma 10"""
    n = len(cs); P = B
    for _ in range(n - 1): P = P @ B % p
    if P.any(): return False
    for a in range(n):
        M = (B + sum(pow(a - b, -1, p) * np.outer(cs[b], cs[b]) % p for b in range(n) if b != a)) % p
        u = cs[a]
        for k in range(n):
            if int(u @ cs[a]) % p: return False
            u = M @ u % p
    return True

def criterion_test():
    """Lemma 10 against the definition on nilpotent points and on points spoiled in one place (n=3,4, p=101)"""
    p = 101; i_ = 10; rng = random.Random(5); yes = no = 0; same = True      # 10^2 = -1 mod 101
    sym = lambda u, v: np.outer(u, v) + np.outer(v, u)
    for n in (3, 4):
        e = np.eye(n, dtype=np.int64)
        v1 = e[0] + i_ * e[1]
        plus = [v1] if n == 3 else [v1, e[2] + i_ * e[3]]
        gens = [sym(v1, v1), sym(v1, e[2])] if n == 3 else \\
               [sym(v1, v1), sym(v1, plus[1]), sym(plus[1], plus[1]), sym(v1, e[2] - i_ * e[3])]
        for trial in range(120):
            B = sum(rng.randrange(p) * g for g in gens) % p
            cs = [sum(rng.randrange(p) * v for v in plus) % p for _ in range(n)]
            mode = trial % 4
            if mode == 1: cs[rng.randrange(n)] = (e[0] - i_ * e[1]) * rng.randrange(1, p) % p       # isotropic, wrong plane
            if mode == 2: B = (B + sym(e[0] - i_ * e[1], e[0] - i_ * e[1])) % p
            if mode == 3: cs[rng.randrange(n)] = np.array([rng.randrange(p) for _ in range(n)])
            d1, d2 = nilpotent_by_definition(B, cs, p), nilpotent_by_residues(B, cs, p)
            same &= d1 == d2; yes += d1; no += not d1
    return same and yes >= 50 and no >= 50, yes, no

def claim1():
    r = []
    crit, yes, no = criterion_test(); r.append(crit)
''')
# det_mod is not needed
a=t.index("def det_mod(M, p):"); b=t.index("def nilpotent_by_definition"); t=t[:a]+t[b:]
r('''    report(1, all(r), f"exact''','''    report(1, all(r), f"residue criterion agrees with the definition on {yes} nilpotent and {no} other points, exact''')
r('''def claim2(rng):
    ok = True; tested''','''def residue_rank_test(rng):
    """Section 5(c): for c in W_1 the residue of ad(gr phi), gr^-1 -> gr^1, has rank <= 2 r_0, all Jordan types n<=8"""
    p = 1000003; ok = True; cnt = 0; control = False
    for n in range(2, 9):
        for lam in partitions(n):
            w = sorted(x for k in lam for x in range(-k + 1, k, 2)); star = [n - 1 - i for i in range(n)]   # form pairs i with star i
            r0 = w.count(0); r1 = w.count(1)
            for low in (1, 0):                          # low=0 is the control: c only in W_0
                c = [rng.randrange(1, p) if x >= low else 0 for x in w]
                R = {(i, j): c[i] * c[star[j]] % p for i in range(n) for j in range(n) if w[i] - w[j] == 2 and c[i] and c[star[j]]}
                src = [(a, b) for a in range(n) for b in range(n) if w[a] - w[b] == -1]
                tgt = {ab: q for q, ab in enumerate((a, b) for a in range(n) for b in range(n) if w[a] - w[b] == 1)}
                rows = []
                for (a, b) in src:                      # X = E_ab, [R, X] = R E_ab - E_ab R
                    row = [0] * len(tgt)
                    for (i, j), v in R.items():
                        if j == a: row[tgt[(i, b)]] += v
                        if i == b: row[tgt[(a, j)]] -= v
                    rows.append(row)
                rk = rank_mod(rows, p) if rows else 0
                if low == 1:
                    ok &= all(w[i] == 1 and w[j] == -1 for i, j in R) and rk == (2 * r0 if r1 else 0); cnt += 1
                elif rk > 2 * r0: control = True
    return ok and control, cnt

def claim2(rng):
    ok = True; tested''')
r("    report(2, ok and neg, f\"","    rr, nr = residue_rank_test(rng); ok &= rr\n    report(2, ok and neg, f\"")
r("nonconstant filtration agree\"","nonconstant filtration agree, residue rank in Section 5(c) at most 2 r_0 for \" + f\"{nr} types n<=8\"")
r("def claim4():\n    ok = True; txt = []\n",'''def jacobian_kernel(a, C):
    """numerical kernel dimension of the derivative of C -> D_H (floating point)"""
    n = len(a); D = np.diag(a); z = 1.7 * np.exp(2j * np.pi * np.arange(n + 1) / (n + 1)); R = []
    for x in z:
        for y in z:
            M = np.block([[x * np.eye(n) - D, -C], [-C.T, y * np.eye(n) - D]])
            R.append((-2 * np.linalg.det(M) * np.linalg.inv(M)[:n, n:]).ravel())
    R = np.array(R); sv = np.linalg.svd(np.vstack([R.real, R.imag]), compute_uv=False)
    return int((sv < 1e-9 * sv[0]).sum())

def claim4():
    ok = True; txt = []; kers = []
''')
r('''        txt.append(f"n={n},s={s}: rank {rk}")''','''        kers.append(jacobian_kernel(a, C0)); ok &= kers[-1] >= rk
        txt.append(f"n={n},s={s}: rank {rk} (Jacobian kernel {kers[-1]})")''')
r("    # negative control: a wrong lattice","    ok &= kers == [4, 10, 14, 6]\n    # negative control: a wrong lattice")
r("real rank as predicted, \"","rank of the constructed directions as predicted, \"")
r("    claim2(rng); claim3(rng); claim4(); claim5(); claim1()","    claim1(); claim2(rng); claim3(rng); claim4(); claim5()")
open('out/verify.py','w').write(t)
E
grep -n "dimension \$M_0.*dk_d" out/proof.md | tail -c 200
cd out; time python3 -I verify.py > check_output.txt 2>&1; echo $?; cut -c1-420 check_output.txt
````

### TOOL RESULT  2026-12-29T23:44:48

````
up. Its dimension is at most that of its tangent space at 1, which consists of $X$ with $JX$ skew and the same divisibility. As $d\le2h\le M_0$, this has dimension $M_0\frac{n(n-1)}2-\sum_{d>0}dk_d$.

real	0m30.484s
user	0m30.191s
sys	0m0.268s
0
CLAIM 1: PASS  residue criterion agrees with the definition on 60 nilpotent and 180 other points, exact point counts of the zero fibre: n=2: 249 (p=5), 4393 (p=13), n=3: 18745, n=4: 14663596225, about 2.402*5^14. The bound dim S <= n(n-1)/2+n^2/2 (3, 7.5, 14) itself is Theorem 1  [23s]
CLAIM 2: PASS  Euler characteristic formula on 1084 graded types n<=12, value n^2/2 reached for even n<=12, ranks of 5 strata with nonconstant filtration agree, residue rank in Section 5(c) at most 2 r_0 for 65 types n<=8  [23s]
CLAIM 3: PASS  Toeplitz point exact, dimension formula exact, tangent dimension equals N_1 (rank mod 1000003) for 10 weight types. All other weights rest on Lemma 8  [30s]
CLAIM 4: PASS  real models built from lattices have the prescribed determinant (floating point), rank of the constructed directions as predicted, n=4,s=[2, 1]: rank 2 (Jacobian kernel 4), n=5,s=[3, 1]: rank 4 (Jacobian kernel 10), n=6,s=[2, 2]: rank 6 (Jacobian kernel 14), n=6,s=[2, 1, 1]: rank 4 (Jacobian kernel 6)  [30s]
CLAIM 5: PASS  n^2/2-(2sqrt2/3)n^1.5-10n <= 2N_1 <= n^2/2 for all n<=3000, max of (n^2/2-2N_1)/n^1.5 over 100<=n<=3000 is below 0.98. For all n the bounds are Theorems 1 and 2  [30s]
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-29T23:44:53

All checks pass, and the claims now print in order. Now the README, `summary.json`, sources and log.

### TOOL CALL Bash  2026-12-29T23:45:09

````
command:
cd /WORK/PC-9014207; python3 - <<'E'
import json,datetime
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')
def load(p):
    global t; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
load('out/README.md')
r("The counts fit the dimensions 3, 6, 14.","The counts fit the dimensions 3, 6, 14. They use a residue criterion for nilpotency, which is proved as Lemma 10 and also compared with the definition on 240 points.")
r("compares five families with nonconstant filtration with a computed tangent rank.","compares five families with nonconstant filtration with a computed tangent rank. It also tests the residue rank bound of Section 5(c) for all Jordan types with 2 ≤ n ≤ 8.")
r("in floating point and finds real ranks 2, 4, 6 and 4.","in floating point. The directions built from lattices have real ranks 2, 4, 6 and 4. These are ranks of the constructed directions, so they are lower bounds, not the dimension of the whole fibre. The kernel of the Jacobian of C -> D_H at the same points is larger (4, 10, 14 and 6), so a Jacobian test cannot give the dimension.")
i=t.index("One related thesis (Hameister"); t=t[:i]+"""
## Status of the checking

The proof was written in one session, then read once line by line by a separate reviewer, who found no gap and recomputed the counts with other code. No specialist has refereed it. The steps that deserve an outside look first are Lemma 5 (tangent space into H¹) and Section 5(c) (the degree of gr¹).
"""
r("- Closest method:","- Related: Hameister's thesis (Chicago, 2024) and arXiv 2407.00961 on Hitchin fibrations for symmetric pairs. The results of the thesis are restricted to the regular locus and to curves of genus at least 2. No bound for a nilpotent fibre was found there.\n- Closest method:")
open('out/README.md','w').write(t)
p='out/summary.json'; d=json.load(open(p))
d['checker_note']="verify.py counts the nilpotent fibre exactly over small finite fields for n = 2, 3, 4 (with a criterion proved in Lemma 10), checks the Euler characteristic formula on all Jordan types up to n = 12, checks the lattice families by exact ranks, and builds real models with the same determinant in floating point. The general theorems rest on the written proof in proof.md."
s=[x for x in d['sources'] if '2407.00961' not in x]
s.insert(2,"Hameister, The Hitchin fibration for symmetric pairs, thesis, University of Chicago, 2024, https://knowledge.uchicago.edu/records/ktgty-j9z85, Sections 1.1 and 1.4 and a word search of the full text, regular locus and genus at least 2 only, no dimension bound for a nilpotent fibre found")
s.insert(3,"The Hitchin fibration for symmetric pairs, arXiv 2407.00961, https://arxiv.org/abs/2407.00961, read in part, no dimension bound for the global nilpotent cone found")
d['sources']=s
d['notes']=[x for x in d['notes'] if 'thesis' not in x]+[
"The real ranks 2, 4, 6, 4 in claim 4 are ranks of constructed directions, hence lower bounds. The Jacobian kernels at the same points are larger (4, 10, 14, 6) and do not measure the dimension.",
"The proof has been read once by a separate reviewer and has not been refereed by a specialist. Lemma 5 and Section 5(c) are the steps to look at first."]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
load('out/sources.md'); i=t.index("- Not available: thesis")
t=t[:i]+"- https://knowledge.uchicago.edu/records/ktgty-j9z85 . Thomas Hameister, The Hitchin fibration for symmetric pairs, thesis, University of Chicago, 2024. Read parts of Sections 1.1 and 1.4 and the start of 2.6, and searched the full text for nilpotent cone, dimension and equidimensional. Taken: results restricted to the regular locus, genus at least 2, no bound for a nilpotent fibre. (Two older links to the thesis and a draft no longer give PDF files.)\n"
open('out/sources.md','w').write(t)
open('out/log.md','a').write(f"""- {now} UTC. Revision after a report on the first version. The report found no fatal problem and six minor ones.
  - Added Lemma 10 with proof (the residue criterion behind the point counts) and a test of it against the definition.
  - Stated that the ranks in claim 4 are ranks of constructed directions, and computed the larger Jacobian kernels 4, 10, 14, 6.
  - Wrote out why the maps in Lemmas 6 and 8 are semialgebraic and algebraic.
  - Obtained the Hameister thesis from its current address and read the relevant parts. No bound for a nilpotent fibre found. This replaces the earlier entries that say it could not be downloaded.
  - The checker now prints the claims in order 1 to 5.
  - Added an exact test of the residue rank in Section 5(c), read Lemma 5 and Section 5(c) again without finding an error, and stated in the summary that no specialist has refereed the proof.
  - Reran the checker. All claims pass. Repeated the public issue search. Still no other answer.
""")
open('notes.md','a').write(f"\n# Revision {now} UTC\nreview.md: 6 minor points, all handled. v1 copies in runs/proof_v1.md, runs/verify_v1.py. Thesis at dl/s3/thesis.pdf (txt by gs).\n")
E
for f in README.md proof.md log.md sources.md; do echo $f $(grep -c ';' out/$f); done
grep -rnE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|could not be|/lvm" out | cut -c1-160
python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),json.dumps(d).count(';'),len(d['sources']))"
tail -1 out/check_output.txt; grep -nE "^#+ " out/proof.md | tail -6; ls out out/runs; date -u
````

### TOOL RESULT  2026-12-29T23:45:10

````
README.md 0
proof.md 0
log.md 0
sources.md 0
grep: out/__pycache__/verify.cpython-312.pyc: binary file matches
out/log.md:6:- 2026-12-29 23:01 UTC. Prior-work search: papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages. No source with the gene
out/log.md:10:- 2026-12-29 23:08 UTC. Repeated the search (public issue search, citing papers, web, theses, personal pages). No source with the general upper bo
out/log.md:16:  - Obtained the Hameister thesis from its current address and read the relevant parts. No bound for a nilpotent fibre found. This replaces the ea
[setup value] full solution 90 0 9
ALL CLAIMS PASS
133:## 6. From lattices to real matrices (after Section 7 of the proposers' note)
143:## 7. The local problem is homogeneous
156:## 8. The count
183:## 9. Choice of weights
197:# 10. The residue criterion used in the point counts
213:# 11. What is new, what stays open
out:
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
count_n2_n3.log
count_n4_p5.log
count_n4_p7.log
Tue Dec 29 23:45:10 UTC 2026
````

## ASSISTANT  2026-12-29T23:45:13

My Jacobian test left a `__pycache__` folder in `out/` that contains a local path, so I'm removing it. I'm also changing "reviewer" to "separate review pass", because I can't say who did the review.

### TOOL CALL Bash  2026-12-29T23:45:15

````
command:
cd /WORK/PC-9014207; ls out/__pycache__ && rm out/__pycache__/verify.cpython-312.pyc && rmdir out/__pycache__
sed -i 's/then read once line by line by a separate reviewer, who found no gap and recomputed the counts with other code/then read once line by line in a separate review pass, which found no gap and recomputed the counts with other code/' out/README.md
sed -i 's/has been read once by a separate reviewer and has not/was read once in a separate review pass and has not/' out/summary.json
grep -c "separate review pass" out/README.md out/summary.json; python3 -c "import json;json.load(open('out/summary.json'))"; grep -rn "/lvm\|user" out | head -3; grep -n "Section 1[01]" out/*.md
````

### TOOL RESULT  2026-12-29T23:45:15

````
verify.cpython-312.pyc
out/README.md:1
out/summary.json:1
````

## ASSISTANT  2026-12-29T23:45:20

All six minor problems in `notes_review.md` are handled; the review found no fatal ones. The checker was rerun and all five claims pass. A fresh public issue search still shows no other answer.

1. **Residue criterion:** it is now proved as Lemma 10 in `proof.md`. The checker also compares it with the definition on 240 points.
2. **Ranks in claim 4:** the README and `proof.md` now say these are ranks of the constructed directions, so only lower bounds. I computed the Jacobian kernels at the same points as 4, 10, 14 and 6, which matches the reviewer's values.
3. **Lemmas 6 and 8:** the reasons the maps are semialgebraic and the lattice family is constructible are written out.
4. **Hameister's thesis:** I found it at a new address, read the relevant parts and searched the full text. It covers only the regular locus on curves of genus at least 2, and I found no bound for a nilpotent fibre. The sources and `summary.json` are updated.
5. **Claim order:** the checker now prints claims 1 to 5 in order.
6. **Single reading of the proof:** I reread Lemma 5 and Section 5(c), found no error, and added an exact test of the rank bound in 5(c). This point can't be fully closed here, so the README and `summary.json` say that no specialist has refereed the proof and name those two steps to check first.

Done.
