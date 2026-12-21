# PC-90516: finitely many even moments do not determine the number of triangles

**Result.** For every $r\ge1$ there are two connected graphs on the same number of sites whose interchange
operators $A_G$ have the same moments $M_2,M_4,\dots,M_{2r}$ but different numbers of triangles. Disconnected pairs
(triangles plus stars against stars) exist as well. So the "more modestly" part of Question 4 of arXiv:2610.14373 has
a negative answer for every $r$. The paper had shown only that $r=4$ is not enough (Proposition 7(c)). The first
part of Question 4 (the full spectrum) stays open. The results show that any positive answer must use moments of
unbounded order.

Quote of the open question (arXiv:2610.14373, section 9.1): "Is the number of triangles N_K3(G) determined by the
full Cayley spectrum of Gamma(G)? More modestly, is it determined by finitely many even moments M_2, M_4, ..., M_2r?
By Proposition 7 (c), r = 4 is not enough."

Method in one line: cumulants of $Z_G(t)=\operatorname{tr}e^{tA_G}/n!$ are additive over disjoint unions and local
(sums over connected subgraphs with at most $j+1$ sites). Star cumulants are polynomials of exact degree $j$ whose
leading coefficients are the semicircle cumulants. These are non-zero, a known fact (arXiv:1203.3157, section 5)
for which proof.md also gives a short proof via the Bessel product. So star cumulant vectors span every
$\mathbb{Q}^r$, and the triangle vector is a rational combination of them. Gluing tailed pieces at one vertex gives
connected pairs.

## Claims (all checked by `verify.py`, proofs in `proof.md`)

1. (Lemmas 1 to 4) $M_k=n!\,W_k$, where $W_k$ counts identity words. $Z$ is multiplicative over disjoint unions and
   ignores isolated sites, so cumulants $\kappa_k$ are additive. Locality: $\kappa_{2j}(X)=\sum g_{2j}(Q)$ over edge
   sets $Q\subseteq E(X)$, with $g_{2j}(Q)=0$ unless $Q$ is connected with at most $j+1$ sites. Checked by brute force
   in the regular representation. The check reproduces Proposition 7(a) of the paper and covers all 127 edge
   subsets of a 7-edge test graph.
2. (Lemmas 5 to 7) $\kappa_{2j}(K_{1,s})$ is a polynomial in $s$ of exact degree $j$. Its leading coefficient is
   $c_{2j}$, the $2j$-th classical cumulant of the standard semicircle law, and $(-1)^{j-1}c_{2j}>0$ for every $j$
   ($c_2,\dots,c_{10}=1,-1,5,-56,1092$). Proved for all $j$. The sign statement is known (arXiv:1203.3157, section 5)
   and the leading-order semicircle behaviour of stars goes back to Biane (as described in arXiv:2203.01763). Checked
   exactly for $j\le10$ (polynomial degree and leading term) and $j\le60$ (signs). The star moment formula is
   checked against brute force for every star used, up to 8 leaves and order 18.
3. (Theorem A) For every $r$, $G_r$ = ($D_r$ triangles plus stars) and $H_r$ = (stars), on the same $n_r$ sites, have
   equal $M_2,\dots,M_{2r}$ and $T=D_r$ versus $0$. Checked for $r=1,\dots,8$, where $n_r$ = 6, 18, 15, 133, 4210, 1563820,
   1745712308, 24172835409148, and $M_{2r+2}$ differs.
4. (Theorem B) For every $r$ there are connected $G^*_r,H^*_r$ with the same number of sites and edges, equal
   $M_2,\dots,M_{2r}$ and $T(G^*_r)-T(H^*_r)\ge1$. The pairs for $r=1,2,3$ (8, 51, 167 sites, $T$ = 1 vs 0, 1 vs 0, 5 vs 0) are checked by
   counting words directly on the whole graphs, independently of the locality lemma. For $r=3$,
   $(W_2,W_4,W_6)=(171,86197,71255813)$ for both.
5. Smaller disconnected pairs, best found in a lattice-reduction search (not optimal): $r=4,5,6,7,8$ on 15, 23, 45,
   91, 143 sites (edge lists in `pairs.json`). Each is checked with exact component moments.

Remark, not claimed as a finding: $r(n)$, the number of even moments needed to separate all graphs on $n$ sites
(paper, section 9.4), grows at least like $n/(2\sqrt{\log_2 n})$ by a simple counting argument (proof.md,
section 1). This is much stronger than what Theorem A gives for $r(n)$. The content of Theorems A and B is the
triangle count, which counting does not reach.

## Reproduce

    python3 -I verify.py      # run in the folder that holds verify.py and pairs.json
                              # about 15 s, exits 0 iff all five claims pass, output in check_output.txt

Needs Python 3 with numpy and mpmath. `pairs.json` is the certificate file with all explicit pairs. Search and
exploration code is in `src/`, logs in `runs/`.

## What stays open

- The first part of Question 4: does the full spectrum determine $T$? Not settled here. Evidence (search only, not
  claimed): all cographs on at most 13 sites have pairwise distinct spectra (`src/cographs.py`, exact per-irrep
  spectra, `runs/cographs_13.log`). For the 404 connected cographs on at most 8 sites, $|V|!\,x^mZ_F(x)$ factors
  as a power of $x^2+1$ times one irreducible polynomial, and these irreducible parts are pairwise distinct
  (`runs/factor_z8.log`). So disjoint unions of such components are never cospectral unless the components match.
- Our pairs for large $r$ are big. The smallest $n$ with a pair for a given $r$ is not known (for $r=4$ the paper
  has 9 sites, connected).

## Closest earlier result and what is new

arXiv:2610.14373, Proposition 7(c): one connected pair on 9 sites with equal $M_2,\dots,M_8$ and $T=4,3$. New here: the
statement for every $r$, with connected pairs, explicit pairs for $r\le8$, and the tools behind it (cumulant
additivity and locality, the exact polynomial form of star cumulants, tail-and-glue). Known ingredients: the shuffle
identity and the rank bound for words are in the source paper (Proposition 2, Theorem 2). The non-vanishing and sign
of the semicircle cumulants is known (arXiv:1203.3157, which credits Lassalle). The semicircle limit of star
generators goes back to Biane (as described in arXiv:2203.01763). No public issue on this problem exists (checked
with the issue tool on 2026-12-19).
