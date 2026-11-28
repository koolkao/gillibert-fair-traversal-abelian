# Referee report on FT-POWER.md (Theorem 8)

**Verdict: CORRECT.** I found no mathematical error and no gap that needs a new idea; the issues below are all presentation-level. Everything was checked by hand (no tools). Three things I could not check are listed at the end.

## What I verified

**§1 Model and classes.**
- The multiplication table is right: (a,1)(b,0) = (a+kb,1) and (a,1)(b,1) = (a+kb+z,0).
- Γ exists, since θ = k· has θ² = id and θ(z) = z.
- (bτ)⁻¹ = b*τ with b* = −kb − z (uses kz = z), and b** = b.
- The reflection edges seen from side 1 are {(a′,0),(a′+b*,1)}, so with F = F* the edge set is as stated, with Cay(A, kR) on side 1.
- The class of an edge {x, xs} is {s, s⁻¹}, well defined because x⁻¹y determines s up to inversion. A side-1 edge of difference ±kr therefore lies in class {r, −r}, even if ±kr is itself in R.
- The translation count (1 translate per class-c edge if s² ≠ 1, 2 if s² = 1) holds in any group, so w*_c = |c|(n−1)/|S| is the right target.

**Lemma 0.** Correct. All four product cases close up; the only non-trivial one is (w+b,1)(w′+b,1) = (w + kw′ + (b − b*), 0), which needs b* ∈ T_F, i.e. exactly class-closure. Hence for class-closed T, |⟨T⟩| agrees with the Dih(A) value for the same (A, R, F). The four identifications v_{R,1}, v_{R,2}, v_{F,1}, v_{F,2} with v(U), v(U ∪ Fτ) − v(Fτ), v(R ∪ Tτ) − v(R), v(Tτ) all check.

**Lemma A.**
- (a) Steps εk ≡ 1 and +1 give c_t ≡ t. Correct.
- (b) Correct in every detail:
  - k is odd and g = gcd(k+1, q) is even.
  - Each super-block has even length 2h, so global parity equals local parity and the connecting −1 step falls on an odd t.
  - x_{j+1} ≡ x_j − 2 because q | h(k+1).
  - ⟨k+1⟩ = gZ_q has h elements; x_j ≡ −2j hits the even residues mod g and x_j + k the odd ones, each once for 0 ≤ j < g/2.
  - The edge cases g = q (h = 1) and q = 2 work.
- (O) ⇒ (a) or (b) for every cyclic section: correct. A section of order q has q | e, so gcd(k, q) = 1; if q is odd then q | o and k ≡ ±1 (mod q).
- The modulus is the right one: r_j + L_{j−1} has order exactly q, so the c_t r_j are distinct mod L_{j−1} iff the c_t are distinct mod q. The side-1 step is literally ±k·r_j.

**Lemma B, Family 1.** Every edge claim checks.
- The side-1 half of P_1 has consecutive differences k(q_i − q_{i−1}) = k r_j, which is (a,1)·r_j, class c_j.
- It covers b_1 + K_0 (uses kK_0 = K_0) and ends at b_1 + (1+k)u.
- The correction (1+k)u ∈ K_0 in a_t keeps a_t ≡ ā_t, and the join (a_t, 0) ~ (a_t + b_{i_t}, 1) is exactly the previous block's endpoint.
- Disjointness and covering follow from the M_R distinct cosets.
- The counts are the greedy increments of v_{R,1} and v_{F,1}.

**Lemma B, Family 2.**
- The Haar part uses only side-0-to-side-1 edges, so it transfers verbatim and ends on side 1.
- σ = 0 stage: v ∈ L_{j−1}, g_t ≡ t r_j, ends on side 0. Correct.
- σ = 1 stage: after an even block the join is on side 1 with difference ±k r_j, after an odd block on side 0 with difference ±r_j. This is exactly Lemma A's parity convention.
- End side: side 1 if q is odd, side 0 at (g_{q−1}, 0) with g_{q−1} ∈ L_j if q is even. Once σ = 0 it stays 0, so the bookkeeping is consistent.
- Counts: (q_j − 1)[A : L_j] for c_j, and F-counts multiplied by M_F. Correct.

**Per-element versus per-class counts.** Correct. An edge (a,0) ~ (a+b,1) has side-0 label b and class {b, b*}. Summing element counts over an adjacent pair telescopes to the class increment. The mid-class prefix is not class-closed, but only the dihedral formula is evaluated there, not v of Γ.

**§4 Transfer of the blend.** Valid.
- (A, R, F) is itself a legitimate Theorem 7 instance: F ≠ ∅ and K_0 + K_F = A, and Theorem 7 allows arbitrary F ⊆ A.
- Its rotation classes are identical and its w*(T) = |T|(2m−1)/(r+f) is the same.
- So (R) for all U ⊊ C_R and (F) for all T ⊊ F are purely statements about (A, R, F), and class-closed T are a subfamily.
- Weber on the ground set Φ needs only class-closed T.
- The totals match: 2m − 1 in both families.

**FT-DIHEDRAL parts that FT-POWER relies on.** I re-derived all of them and found nothing false:
- Lemma 1 (directed snake) and its counts.
- The formulas for λ, D, N_λ, N_{1−λ} and their positivity.
- Lemma 3, every case, including q = 1 with c = 1 and M_F = 2.
- Lemma 4, including the bracket comparison at ρ = 1 − 1/h_R (zero for q = 1, positive for q ≥ 2, with strictness coming from the dropped terms).
- The R = ∅ computation.

**Corollaries.** All are genuine instances.
- SD_{2^n}: k = 2^{n−2} − 1, k² ≡ 1 mod 2^{n−1}, o = 1.
- M_{2^n}: k = 2^{n−2} + 1, o = 1.
- A group with cyclic index-2 subgroup C = ⟨ρ⟩ and τ ∉ C is Γ(C, k, τ²): k² ≡ 1 because τ² ∈ C centralises C, and kz = z because τ commutes with τ².
- For |C| = 2^a p^b, k² ≡ 1 mod p^b forces k ≡ ±1.
- SD_16 × Z_3 = Γ(Z_24, 19, 0); M_16 × Z_9 is similar.
- §6 arithmetic is right: Z_15 ⋊_4 Z_2 ≅ Z_3 × D_5, greedy vectors (28,1) and (14,15), target (58/3, 29/3), which would need λ = 8/21.

## Issues

1. **(Minor, wording) §4 list of facts used.** The parenthetical "they use only |T| ≤ |⟨T−T⟩|, f ≤ |K_F|, r ≤ |K_0| − 1, K_0 + K_F = A" is incomplete. Lemmas 3–4 also use:
   - h_T ≥ t + 1 for symmetric T ⊆ A∖{0};
   - h_R ≥ 2;
   - M_F = [K_0 : K_0 ∩ K_F];
   - that a rotation class of size 1 is an involution (q = 1 case).

   All are true here. Replace the list with the clean argument: (A, R, F) is an instance of Theorem 7, whose Lemmas 3–4 are statements about (A, R, F) alone for all subsets.

2. **(Minor) Lemma B, "equal, by Lemma 0, to …".** This holds only for class-closed T. At mid-class element prefixes, v_{F,i} is the dihedral formula and is not v(Tτ) in Γ. The next paragraph handles this implicitly; say it explicitly, e.g. "v_{F,i} is defined by the formula on all subsets; it coincides with the Γ quantity on unions of classes".

3. **(Minor) "Per-element reflection count" is undefined.** The same edge is labelled b from side 0 and b* from side 1. State the convention (label = side-1 coordinate minus side-0 coordinate). The proof uses it consistently.

4. **(Minor) §2 last sentence.** Add the two one-line justifications: q divides e because the exponent of a section divides e, and gcd(k, q) = 1 because k² ≡ 1 mod e. Lemma A needs the latter as a hypothesis.

5. **(Minor) (O) is stronger than what is used.** The proof needs alternating sequences only for the odd indices q = [L_j : L_{j−1}] that arise at σ = 1 stages. "Needed by the method" should read "sufficient; the method can fail without it (§6)".

6. **(Minor) Corollary 8′, first bullet.** The classification and the appeal to Theorems 1, 7 and 7′ are unnecessary. Any group with a cyclic index-2 subgroup is a Γ(C, k, z), and for a 2-group o = 1, so Theorem 8 alone covers it, including k = ±1 via Lemma A(a). The one-line reason that such a group is a Γ(C, k, z) (see "Corollaries" above) should be written out.

7. **(Nit) Corollary 8′, third bullet.** The examples have A = Z_24 and Z_72, which are cyclic of order 2^a p^b and already fall under the second bullet. They do not illustrate "more generally". Use a non-cyclic A, or an o with two prime factors, e.g. Z_120 with k ≡ 3 mod 8 and k ≡ 1 mod 15.

8. **(Nit) Family 1 step 5 indexing.** With d_i = b_1 − b_{i+1}, the count for b_j is [Ā : B̄_{j−2}] − [Ā : B̄_{j−1}] in Lemma 1's indexing. As written it is right only if B̄_j := ⟨b_1 − b_i : i ≤ j⟩ + K_0; define it. FT-DIHEDRAL has the same ambiguity.

9. **(Nit) Family 2, σ = 1.** State that v ∈ b_1 + L_{j−1}. Also state that translations by A and reversal preserve classes; this is used silently in "q copies of the old counts".

10. **(Nit) FT-DIHEDRAL Lemma 3, case f = 1.** The step "t/r ≤ (h_T − 1)/h_T" needs two sub-cases:
    - ⟨T⟩ ≠ A: r ≥ t + 1 and t ≤ h_T − 1.
    - ⟨T⟩ = A: t ≤ r − 1 ≤ m − 2.

    It is true but unstated.

## Not verified

- **Computational non-existence claims.** No alternating sequence for (q, k) = (15, 4); non-realisability of (14, 15); the Z_21 and order-18 failures in §6. These are not load-bearing for Theorem 8.
- **FT-ABELIAN Lemma 4 (Weber).** The proof is cut off mid-sentence in the text supplied. The statement is standard and is what §4 needs; I relied on the statement and on the note's Lean claim.
- **§5 experiment logs.** I did not see them; my verdict rests on the paper proof alone.
