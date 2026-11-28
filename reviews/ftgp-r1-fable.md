# Referee report on FT-GP.md (Theorem 9), Fable (claude-fable-5-2), fresh context, no tools, 27 November 2026

(FT-GP.md §1–§4 are NOTE.md §9.1–§9.4 in v1.3. The report is unedited below this line.)

**Verdict: CORRECT.** Theorem 9 as stated (k² ≡ 1; k² ≡ −1 with m even; GP(10,2)) is proved. I found no mathematical gap, only presentational issues. This was refereed by hand with no tools, so the computational claims in §3 and §4 are unverified.

## What I checked and found sound

**§1 Reduction**
- **Automorphisms:** τ and σ map outer rim to inner rim, inner rim to O_{kx}O_{kx+k²} = O_{kx}O_{kx±1}, and spokes to spokes. So G is vertex-transitive with exactly two edge orbits (rim, spokes), even when the full automorphism group is edge-transitive.
- **Averaging count:** the number of φ with e ∈ φ(P) is |P∩O|·|G|/|O| by orbit–stabiliser, and is automatically an integer.
- **Threshold:** s̄/m = (2m−1−s̄)/(2m) gives s̄ = (2m−1)/3.
- **P_low:** it is Hamiltonian because gcd(k,m) = 1 makes the inner rim one m-cycle, and it has exactly 1 spoke ≤ (2m−1)/3.
- **Mixing:** a rational convex combination of s_hi and 1 hits the threshold; taking integer multiples of the two G-orbits gives equal positive coverage on both edge orbits.

**§2 Bands**
- **Rows:** well defined since d | m; k ≡ −1 (mod d); 1+k has order p in Z_m. If d is odd then m is odd, so 2(1+k) also generates dZ_m.
- **Square band:** period j visits O_{x+j(1+k)}, O_{x+1+j(1+k)}, I_{x+1+j(1+k)}, I_{x+(j+1)(1+k)}. These are 4p distinct vertices, exactly rows i and i+1, closing after p periods. It contains all 2p spokes of those rows, and I_x precedes O_x.
- **Hexagon band:** the inner vertices x+2+2j(1+k), x+2+k+2j(1+k), x+2(j+1)(1+k) lie in rows i+2, i+1, i. This gives 6p distinct vertices and 2p spokes, closing at I_x → O_x.
- **Chain:** entries are at O_0, O_2, O_4, … with x < d ≤ m, so there is no wrap-around. The exit O_{x+1} is in the band's top row and O_{x+2} is in the next band's lowest row. Only rim edges are dropped.
- **Spoke count:** (d/2)·2p = m for d even; ((d−3)/2)·2p + 2p = (d−1)m/d ≥ 2m/3 for d odd.
- **Edge cases:**
  - p = 1 (k ≡ −1, prism): squares O_x O_{x+1} I_{x+1} I_x and hexagon O_x O_{x+1} O_{x+2} I_{x+2} I_{x+1} I_x.
  - d = 2: a single band, already a Hamiltonian cycle with m spokes.
  - d = 3: hexagon alone, 2m/3 spokes.
  - GP(3,1) via −k: path O_0 I_0 I_1 I_2 O_2 O_1, 2 spokes ≥ 5/3.
  - GP(4,1): 8-cycle O_0 O_1 I_1 I_2 O_2 O_3 I_3 I_0.
  - GP(8,3): d = 4, p = 2, first band O_0 O_1 I_1 I_4 O_4 O_5 I_5 I_0.
  - GP(10,3): d = 2, a 20-cycle with 10 spokes.
  - GP(15,4): d = 5 gives 12 spokes ≥ 29/3; Γ ≅ Z_3 × D_5 is right.

**Proof of Theorem 9**
- **k² ≡ 1:** if both gcd(k±1, m) = 1 then m | 1, so the case split is exhaustive for m ≥ 2; gcd(−k+1, m) = gcd(k−1, m).
- **k² ≡ −1, m even:** k is odd, so d ≥ 2. In fact d | gcd(k²−1, k²+1) | 2, so d = 2 always and the path is a single square band.
- **m odd:** the same divisibility gives gcd(k±1, m) = 1, so the bands do not exist.
- **GP(10,2):** it is the dodecahedron, which is edge-transitive and Hamiltonian; averaging gives 120·19/30 = 76 per edge.

**Citations**
- Frucht–Graver–Watkins (vertex-transitive iff k² ≡ ±1 or (10,2)) and Nedela–Škoviera (Cayley iff k² ≡ 1) are stated correctly.

**§4**
- It is correctly flagged as open/partial, both in the theorem's bracket and in the section.
- "Every prime factor ≡ 1 (mod 4)" is correct.
- All ten listed (m,k) pairs do satisfy k² ≡ −1.
- The alternating-sequence path has the right edge types (inner ±k at even t, outer ±1 at odd t).
- I confirmed (5,2) by hand: c = 0, 2, 1, 3, 4.

## Issues

1. **(Minor) "iff" in §1 is loosely worded.** A mixture with s̄ = (2m−1)/3 is fair only after G-symmetrisation; the converse (any fair mixture has this s̄) holds by double counting. Suggested wording: "the G-symmetrisation of a mixture is fair iff …; hence a fair mixture exists iff some rational mixture has s̄ = (2m−1)/3".

2. **(Minor) The standing hypothesis gcd(k,m) = 1 excludes GP(10,2).** The theorem includes it, with gcd = 2. Either state the hypothesis only for §§1–2 (it follows from k² ≡ ±1 anyway) or define GP(m,k) in general and note that P_low and §1 need coprimality.

3. **(Minor) The parenthetical after the proof is sloppy.** "gcd(k±1, m) divides k² − 1 ≡ −2" should read: the gcd divides both k²−1 and m | k²+1, hence divides 2, hence is 1 for m odd.

4. **(Minor, improvement) The k² ≡ −1, m even case can be stated more sharply.** It forces m ≡ 2 (mod 4) and d = 2, so the result is a Hamiltonian cycle alternating rim/spoke, with no chain needed. Worth saying so, since it makes that case a one-liner.

5. **(Minor) §3 and §4 are inconsistent on (41,9).** §3 lists it as a DFS search-limit failure, while §4 reports an alternating sequence for it, which gives 41 spokes and settles Fair Traversal for that graph. Cross-reference them. Likewise §4 could say explicitly that Fair Traversal is established (computer-assisted) for m = 5, 13, 17, 25, 29, 37, 41, 61, 85 with the listed k, and open in general.

6. **(Minor) Define the length of the alternating sequence in §4.** It needs c_0, …, c_{m−1}, i.e. all of Z_m; "distinct mod m" leaves the length implicit.

7. **(Cosmetic) Notation and scope.**
   - k is used both for the GP parameter and for the Fair Traversal multiplicity.
   - §2's path exists for any GP(m,k) with gcd(k+1, m) ≥ 2, but Fair Traversal follows only with §1's group; the credit line could make that distinction.
   - "Used by neither" for the connecting edge is true but unnecessary.

8. **(Unverifiable here)**
   - The 1,742-pair count and the DFS/census results in §3.
   - The non-existence claims in §4 for (17,4), (29,12), (37,6), (53,23), and the 16-spoke maximum for (17,4).
   - The FT-POWER cross-references (Cay(Γ, {τ, ρ^{±1}}), Lemma A, the §6 greedy-vector remark).

   None of these is used in the proof of Theorem 9.
