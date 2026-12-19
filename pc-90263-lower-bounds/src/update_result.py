"""One-off: rewrite result.json fields for the revision (argv: result.json, measured seconds)."""
import json, sys
p, secs = sys.argv[1], sys.argv[2]
d = json.load(open(p))
d["title_result"] = "Certified lower bounds L* >= 67 (1e-8) and >= 78 (1e-10) for the 7 targets besides X, 5 shorter words"
d["open_part"] = ("The lower-bound win criterion (explicit per-target b_i above the counting bound, with a verifiable proof) "
                  "for the seven targets other than X at both tolerances, and the per-target upper bounds at eps <= 1e-8 "
                  "for H, R_phi, Ry_pi_4, H_T and U_euler.")
d["builds_on"] = ("#2715 and #2734 (accepted words, used for the record comparison). The lower bounds were derived "
                  "independently of #3917, which treats X only and uses the same per-letter rate.")
d["result"] = (
    "No braid word of length at most 66 (reduced or not) reaches projective error at most 1e-8 for any of the 8 targets, "
    "and no word of length at most 77 reaches 1e-10, so $L^*_i \\ge 67$ and $L^*_i \\ge 78$ for every target (counting "
    "bound about 50 and about 63). For X these bounds are weaker than the claim of #3917 (91 and 115, X only), so the new "
    "lower bounds are those for H, T, Rz_pi_3, R_phi, Ry_pi_4, H_T and U_euler. "
    "The proof maps the braid group by the Galois automorphism $\\omega \\to \\omega^3$ into SU(1,1), where every generator "
    "moves one point by exactly $d_0$ with $\\sinh(d_0/2) = 1/(2\\sqrt{\\phi})$, so a word of length L has "
    "$|g(a)| \\le \\cosh(r + L d_0/2)$ with $\\cosh r = \\phi$. This is the same per-letter rate $e^{d_0/2} = 1.4675563$ that "
    "#3917 uses, derived here independently. "
    "The question then becomes a finite lattice problem in $\\mathbb{Z}[\\omega]$, which is enumerated completely (about "
    "4.6e8 points at 1e-8 and 2.1e8 at 1e-10, cross-checked by a second independent enumerator) and joined exactly on "
    "$|a|^2 + \\tau|c|^2 = 1$. The only exact pairs in the 1e-8 window (one for H_T, one for U_euler) need at least 70 "
    "and 67 letters by the same displacement argument. "
    "The same enumeration at L = 70 gives exact unitaries close to the targets, and a beam search writes them as reduced "
    "words of 92 (H), 86 (R_phi), 88 (Ry_pi_4), 84 (H_T) and 83 (U_euler) letters with certified errors at most 9.09e-9, "
    "9.27e-9, 6.10e-9, 4.81e-9 and 3.15e-9, against public records 144, 139, 140, 127 and 129. With the public words for "
    "T (90), X (110) and Rz_pi_3 (93), the sum of the best word lengths over the 8 targets at 1e-8 drops from 972 to 726 "
    "and the maximum from 144 to 110.")
d["checker_note"] = (
    "verify.py (python3 -I, one core, %s s measured under heavy machine load) redoes all 32 enumerations and joins, fails "
    "on any missing or mismatched certificate entry, checks the displacement lemma on all 16704 elements of length at "
    "most 12, and checks the enumerator against brute force, positive controls and a second independent exact-integer "
    "enumerator on two full-size lists. It certifies the five words with 60-digit interval arithmetic, and a changed "
    "letter and a widened window serve as negative controls." % secs)
d["sources"] = [s for s in d["sources"] if "#3917" not in s] + [
    "Physics Commons issue #3917 (X needs at least 91 letters at 1e-8 and 115 at 1e-10), "
    "https://github.com/OpenRSI-Foundation/physics-commons/issues/3917, body read in full: claimed X bounds, scope X only, "
    "method summary. Closest earlier result. Its certificates were not rerun.",
    "Materials of #3917 at commit 3b50138e, README.md Sec. 2, https://github.com/QingyunQian/OpenProblemHunter/tree/"
    "3b50138e88d130b8d663c67d8b4406caa2842987/problems/PC-090263-fibonacci-x-lower, conjugate embedding into SU(1,1) and "
    "per-generator norm sqrt(1+1/(4 phi)) + 1/(2 sqrt(phi)) = e^(d0/2)."]
d["notes"] = [
    "Method: Galois-conjugate displacement lemma plus complete exact lattice enumeration in Z[omega] by unit rescaling, "
    "hashed join with exact recheck, then beam synthesis of the exact approximants found.",
    "Hypotheses: the error measure, generators and target formulas of the pinned repository. The bounds hold for all "
    "words, reduced or not.",
    "Open: the exact minima. At 1e-8 the gap is 67 to (92, 90, 110, 93, 86, 88, 84, 83). At 1e-10 it is 78 to (266, 113, "
    "144, 110, 270, 278, 269, 256). For X the lower ends would be 91 and 115 if #3917 holds. No new words at 1e-10.",
    "Search evidence beyond the certified levels (src/scan.py, not rechecked by verify.py): at 1e-8, X and Rz_pi_3 have "
    "no exact pair up to L = 70. At 1e-10 all joins are empty up to L = 80.",
    "Closest earlier result: issue #3917 (open, not yet reviewed when this was written) claims L*_X >= 91 at 1e-8 and "
    ">= 115 at 1e-10 for X only, with the same conjugate embedding and the same per-letter rate e^(d0/2) = 1.4675563. "
    "For X our 67 and 78 are weaker. Lemma 3 here is an independent derivation of that rate, not the new ingredient.",
    "New beyond #3917 and the counting bound: per-target lower bounds for the seven targets other than X, a complete "
    "certified enumeration with the exact norm-equation join that covers every target, and five shorter words at 1e-8. "
    "Other related work: KBS arXiv:1310.4150 Sec. III (Gauss complexity grows by about 12.5 per F T^k step).",
    "The words are the best found by a beam search, not proved optimal."]
d["hold_reason"] = ""
assert len(d["title_result"]) <= 110, len(d["title_result"])
txt = json.dumps(d, indent=2, ensure_ascii=False)
assert ";" not in txt
open(p, "w").write(txt + "\n")
print("title", len(d["title_result"]), "result sentences approx", d["result"].count(". ") + 1)
