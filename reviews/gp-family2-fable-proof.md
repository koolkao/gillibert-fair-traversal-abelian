I prove the claim by a variant of your route: rotated coordinates turn the walk into two interleaved rectangular spirals, and a short lattice argument finishes it.

**Setup.** Write c = u + kv, where 1-steps move u and k-steps move v, and put p = u+v, q = v−u (so p ≡ q mod 2). Then c ≡ (s+1)p + sq (mod m), because a u-step e changes (p,q) by (e,−e), contributing (s+1)e − se = e, and a v-step e changes it by (e,e), contributing (2s+1)e = ke.

R_0 has odd length and every later block has even length, so every block after R_0 starts at odd t, with a u-step. Let σ_i = (−1)^i be the sign of R_i. After c_1, the steps group into (u,v)-pairs:

- the rest of R_0 gives s pairs (+,+);
- R_i (i ≥ 1) gives s+1−i pairs (σ_i, σ_i);
- A_i gives s−1−i pairs (−σ_i, σ_i);
- one lone u-step −σ_{s−1} remains at the end.

A pair (σ,σ) moves (p,q) by (2σ,0), and a pair (−σ,σ) moves it by (0,2σ).

**Block positions.** By induction on i, in (u,v) coordinates, with residues mod m:

| Point | i even | i odd |
|---|---|---|
| Start of A_i (end of R_i) | (s−i, s+1), c ≡ 2s−i | (i−s, s), c ≡ i−k |
| Start of R_i | (−1, i), c ≡ ki−1 (i ≥ 2) | (1, 2s+1−i), c ≡ −ki |

The induction step is: start of R_{i+1} = start of A_i + (s−1−i)(−σ_i, σ_i), and end of R_{i+1} = start of R_{i+1} − σ_i(s−i)(1,1). The residues use k(s+1) ≡ s and ks ≡ −(s+1).

**Odd times.** c_1 = (1,1) in (p,q). Write (p,q) = (2X+1, 2Y+1), so the odd-time points start at (X,Y) = (0,0). By the pair rule they make axis-parallel runs:

- X: +s, Y: +(s−1), X: −s, Y: −(s−2), X: +(s−1), Y: +(s−3), …
- In general R_i gives an X-run σ_i(s+1−i) (s for i = 0) and A_i gives a Y-run σ_i(s−1−i).

These are the run lengths W−1, H−1, W−1, H−2, W−2, H−3, … with a constant turning sense, i.e. the inward spiral of the grid [0,s]×[0,s−1] (W = s+1, H = s). That spiral visits distinct cells: the first four runs peel off the boundary ring, and the rest is the same spiral on the (W−2)×(H−2) grid. The count 1 + s + Σ_{i=1}^{s−1}(s+1−i) + Σ_{i=0}^{s−2}(s−1−i) = s(s+1) matches the number of odd t.

**Even times.** c_0 = (0,0), and the steps now group into (v,u)-pairs. A v-step e followed by a u-step e′ moves (p,q) by (e+e′, e−e′). The u-step after a v-step of sign σ_i has the same sign only between two consecutive pairs of R_i. In every other case it has the opposite sign: inside A_i, at R_i→A_i, at A_i→R_{i+1}, and at R_{s−1}→final step.

So each R_i gives s−i moves (2σ_i, 0) (for i = 0, the s pairs of R_0), followed by 1 + (s−1−i) = s−i moves (0, 2σ_i). With (p,q) = (2X, 2Y) the runs are X: +s, Y: +s, X: −(s−1), Y: −(s−1), …, X: ±1, Y: ±1. After the first step (0,0)→(1,0), this is the inward spiral of [1,s]×[0,s] (W = s, H = s+1; runs W−1, H−1, W−1, H−2, W−2, …). The count is 1 + 2s + s(s−1) = s²+s+1, the number of even t.

So the even-time points are distinct, and the only one with p = 0 is (0,0).

**Distinctness in Z².** Even-time points have p even and odd-time points have p odd, so all m points are distinct in Z². They all satisfy 0 ≤ p ≤ k and 0 ≤ q ≤ k−1.

Geometrically, the visited set is the diamond |u| + |v−s| ≤ s (that is, 0 ≤ p,q ≤ 2s) with the cells p = 0, q ≥ 2 replaced by their translates by the lattice vector (p,q) = (k,−1), i.e. (u,v) = (s+1, s).

**Distinctness mod m.** Suppose c_t ≡ c_{t′}, and let Δ = (Δp, Δq) be the difference of the two points. Then Δ lies in

Λ = {Δp ≡ Δq (mod 2), (s+1)Δp + sΔq ≡ 0 (mod m)}.

Λ has index 2m in Z²: the parity condition has index 2, and (p,q) ↦ (s+1)p + sq is onto Z/m, since (1,−1) ↦ 1. The vectors (k,−1) and (1,k) lie in Λ, because (s+1)k − s = m and (s+1) + sk = m, and their determinant is k²+1 = 2m. So they form a basis of Λ.

Hence Δ = (ak+b, bk−a) for integers a, b, and |Δ|² = (a²+b²)(k²+1). The bounds give |Δ|² ≤ k² + (k−1)² < 2(k²+1), so a²+b² ≤ 1. That leaves three cases:

- Δ = ±(1,k): impossible, since |Δq| ≤ k−1.
- Δ = ±(k,−1): one point has p = 0, so it is (0,0), and the other would be (k,−1) with q < 0, which is not visited.
- Δ = 0: the two points coincide in Z², so t = t′.

Therefore c_0, …, c_{m−1} are pairwise distinct mod m. ∎

As a sanity check, the closed forms reproduce the k = 5 and k = 7 walks by hand (e.g. for k = 7: 0,7,8,15,16,23,24,6,5,12,11,18,17,10,9,2,1,19,20,13,14,21,22,4,3).

**Verdict:** the claim is proved for all odd k ≥ 3; the only step cited rather than written out in full is the standard fact that an inward rectangular spiral visits each cell once (boundary-peeling induction).
