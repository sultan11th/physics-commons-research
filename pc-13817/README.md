# All real AME(4,6) tensors in the twenty sparse classes are isolated modulo O(6)^4

**Answer to the question: yes.** Let Φ be any real tensor in any of the twenty classes (complex local unitaries and party permutations applied to
a real AME tensor with exact support E ∪ P or E ∪ P'). Then there is r > 0 such that every real AME tensor within distance r of Φ is
(O_1⊗O_2⊗O_3⊗O_4)Φ with O_j in O(6). Φ and the nearby tensors may have any support.

The proof gives more. It covers every real tensor equivalent to any member of the two complex phase families with support E ∪ P or E ∪ P' (12 free word
phases each). It also shows that a member of these families is equivalent to a real tensor only if it lies in one of the twenty classes.

## Claims (proof in `proof.md`, exact checks in `verify.py`)

1. Structure. The product vectors of maximal overlap 1/6 with any member of the two families are exactly its 12 classical words. Real AME
   tensors with exact support E ∪ P or E ∪ P' are members up to a diagonal local unitary.
2. Local maps from a member to its complex conjugate are monomial on the labels 0,3,4,5 and Clifford on the labels 1,2. If all four factors are symmetric
   matrices, every classical word is fixed.
3. A member of either family is equivalent to a real tensor if and only if it lies in one of the twenty classes.
4. At each of the twenty representatives the kernel of the complex linearization is known exactly: orbit directions, word phases (11 dimensions), and three
   extra lines for the classes 1, 2, 9, 10, 11, 12.
5. At every real form at most two of the extra lines are real directions, and their second-order obstructions are independent. With claims 1 to 4 this gives the
   isolation theorem.
6. The orbit of a representative contains at most 16 (classes 1 to 8) or 48 (classes 9 to 20) real tensors modulo O(6)^4. The direct rank at all 704 listed real
   forms agrees with claims 4 and 5. 192 of these forms do not contain E in their support.

## Reproduce

`python3 -I verify.py` (about 40 seconds on one core, needs numpy, reads `certificate.json`). `python3 -I verify.py 20` splits claim 6 over 20 processes.
Expected output: `check_output.txt`. The line of claim 6 lists, for all twenty classes, how many real forms have each kernel dimension. The checker includes negative controls (a flipped sign, an altered phase, a dependent triple).

`src/make_certificate.py` found the symmetry maps and extra lines stored in `certificate.json`. `src/independent_test.py` is a separate floating-point test with no shared
code. From 4147 random starts it found 276 real forms in the twenty classes, all of the type the proof predicts. In 102 trials a real form was perturbed and projected back
to the real AME set. The result was always on the O(6)^4 orbit, with misfit at most 1.05e-6 (the largest logged value is 1.044e-06, logs in `runs/`).

## Closest earlier result

arXiv 2610.16673 (Pandya), Proposition 3, proves isolation for real states whose own support is exactly E ∪ P or E ∪ P'. Section VI of that paper states the question for all real
states of the twenty classes as open. New here: the control of all real forms (claims 1 to 3), the isolation of all of them, including those with other supports, and the statement about the full
complex families. The second-order method at a point is close to the one in that paper. The description of real forms by symmetric stabilizer elements is standard.

## What stays open

Nothing of the stated question. Not covered: real AME(4,6) tensors that are not equivalent to a member of the two families. No explicit radius r is given.
