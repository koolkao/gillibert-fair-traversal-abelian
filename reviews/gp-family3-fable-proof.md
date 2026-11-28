**Notation.** Let h = (a−1)/2 (so h ≥ 2), N = m−a = 2ah+4, and note k = (m−a)/2 = ah+2. Put K = m−k = k+a = a(h+1)+2 and b = a(h−1)+2, so K = b+2a and N = K+b. Label cell x by w = −x mod m ∈ [1,m]. Then R = {w ≤ a}, and each spoke cell gets v = w−a = N−x ∈ [1,N].

## (i) Gaps are even

Since k⁻¹ = −k, cell x sits at inner-cycle position −xk = wk. So the R cell w = i (1 ≤ i ≤ a) is at position ik mod m:

- i = 2s: position m − sa, for s = 1..h.
- i = 2s+1: position k − sa = 2 + a(h−s), for s = 0..h.

Sorted, the positions are 2, 2+a, …, 2+ah = k (cells i = a, a−2, …, 1), then k+a+2 = m−ha, m−(h−1)a, …, m−a (cells i = a−1, a−3, …, 2), then back to 2 after a further a+2 steps. Consecutive differences are a (a−2 times) and a+2 (twice, after i = 1 and after i = 2). These sum to a(a−2)+2(a+2) = m, so the list is complete. The gaps are n = a−1 or a+1, both even. ∎

## Reduction to two matchings

Every spoke cell is traversed as (outer edge)–O–I–(inner edge). No gap is 0, so every I_R joins two spoke cells, and the outer run joins spoke cells m−a−1 and 0. Hence every component contains spoke cells. The components correspond to those of σ ∪ τ on the spoke cells, where τ is the outer pairing (p, q unpaired) and σ is the inner pairing, with a pair through I_R counted as a pair. So (ii) is equivalent to: starting at p and alternating σ, τ, σ, …, we visit all N spoke cells and end at q.

**σ in closed form.** Take the segment starting at R cell w = i at position u, of length L (L = a+2 if i ∈ {1,2}, else L = a). Position u+2e holds w = i+ea, and position u+2e+1 holds w = i+ea−k.

- Spoke pairs are positions (u+2e, u+2e+1) for 1 ≤ e ≤ (L−3)/2. Here i+ea−k ≤ 0, so the partner is w+m−k = w+K. The first elements are {i+ea : 1 ≤ i ≤ a, 1 ≤ e ≤ h−1} ∪ {ah+1, ah+2} = [a+1, ah+2].
- The pair through R cell i is {i+k, i−k} = {i+k, i+k+a}, with first elements [ah+3, ah+a+2] and no wrap-around.

In v-coordinates:

- **σ: v ↔ v+K for v ∈ [1,b]; v ↔ v+a for v ∈ [b+1, b+a].**

The four intervals [1,b], [b+1,b+a], [b+a+1,K], [K+1,N] partition [1,N]. Call L = [1,b], M = [b+1,K], U = [K+1,N].

**τ in closed form.** With v = N−x and N even: {1,N} (the run); {2j, 2j+1} for 2j+1 < Q; Q alone; {odd, odd+1} strictly between Q and P; P alone; {even, even+1} above P up to {N−2, N−1}. Here P = N−p and Q = N−q:

- a ≡ 3 (mod 4), h odd: P = N−1, Q = (a²+a+4)/2 = K. K and b are even.
- a ≡ 1 (mod 4), h even: P = (a²+a+8)/2 = K+2, Q = K−1. K and b are odd.

## (ii) Case a ≡ 3 (mod 4)

τ is: {1,N}; {even, even+1} on [2, K−1]; K alone; {odd, odd+1} on [K+1, N−2]; N−1 alone.

*Phase 1 (L ∪ U, descending).* Start at N−1 = K+(b−1). For odd j with 3 ≤ j ≤ b−1:

K+j →σ j →τ j−1 →σ K+j−1 →τ K+j−2.

So j drops by 2 down to j = 1. Then K+1 →σ 1 →τ N →σ b →τ b+1. This visits exactly K+1..K+b−1 and N (all of U) and 1..b (all of L), each once.

*Phase 2 (M).* Write v = b+c, c ∈ [1,2a]. On M, σ is c ↔ c+a for c ≤ a, and τ is {c, c+1} for even c ≤ 2a−2, with c = 2a (that is, K) alone. We enter at c = 1. For odd c ≤ a−2:

c →σ c+a →τ c+a+1 →σ c+1 →τ c+2.

At c = a: a →σ 2a = K = Q, the end. Visited: odd c ≤ a, all of a+1..2a−1, even c ≤ a−1, and 2a, which is all of M once. ∎

## (ii) Case a ≡ 1 (mod 4)

τ is: {1,N}; {even, even+1} on [2, K−2]; K−1 alone; {K, K+1}; K+2 alone; {even, even+1} on [K+3, N−1].

*Phase 1 (ascending).* Start at K+2 →σ 2. For even j with 2 ≤ j ≤ b−3:

j →τ j+1 →σ K+j+1 →τ K+j+2 →σ j+2.

This reaches j = b−1. Then b−1 →τ b →σ N →τ 1 →σ K+1 →τ K. Visited: 2..b and 1 (all of L); K+2, K+3..K+b−1, N, K+1 (all of U).

*Phase 2 (M).* With v = b+c, τ is {c, c+1} for odd c ≤ 2a−3, c = 2a−1 (= Q) alone, and we enter at c = 2a. Then:

2a →σ a →τ a+1 →σ 1 →τ 2.

For even c ≤ a−3:

c →σ a+c →τ a+c+1 →σ c+1 →τ c+2.

At c = a−1: a−1 →σ 2a−1 = Q, the end. Visited: 2a, a, a+1, 1; even c in [2, a−1]; odd c in [3, a−2]; a+2..2a−1. That is all of M once. ∎

In both cases the σ/τ walk from p covers all N spoke cells before stopping at q. So the edge set is a single path through every O_x and I_x with x a spoke cell, and it also contains every R vertex: the O_R lie on the run (the τ-pair {1,N}) and each I_R lies on a through σ-pair. It is therefore a Hamiltonian path with m−a spokes.

## Proved vs heuristic

- **Proved for every odd a ≥ 5:** (i) the gap sequence is a−1 (a−2 times) and a+1 (twice); the closed forms of σ and τ; and (ii) in both residue classes, via the explicit two-phase zigzag.
- **Where a ≥ 5 is used:** h ≥ 2, so b ≥ 7 and all index ranges in the loops are nonempty and valid.
- **Not proved here:** the inequality m−a ≥ (2m−1)/3 is equivalent to a²−3a+5 ≥ 0, which always holds, but I have not shown that m−a is optimal.
- **Not machine-checked:** the proof was done by hand without tools. The closed forms P = N−1, Q = K and P = K+2, Q = K−1 are algebraically identical to your (p, q), so your computer check for a ≤ 151 supports the bookkeeping but is not used in the argument.

---
**Errata (from the Astra 6.2 referee report, `gp-family3-astra-6.2.md`):** in the two phase-2 endings read
"c = 2a, hence v = b + 2a = K = Q" and "c = 2a − 1, hence v = b + 2a − 1 = K − 1 = Q" (the text mixed local and global
coordinates); and "every spoke cell uses an outer edge" holds except at the two ends p, q, where the path starts or
ends with the spoke (the proof already treats p, q as unpaired in τ).
