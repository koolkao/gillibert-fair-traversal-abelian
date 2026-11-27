Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

PRE-PUBLICATION REVIEW. You are an independent, skeptical referee. The attached files are the complete text of a
public GitHub repository (and Zenodo record) that we intend to publish: partial results on Luc Gillibert's Fair
Traversal and Geodesic Deletion conjectures for vertex-transitive graphs. Nothing is public yet. Another referee is
reviewing the same package separately; you will not see each other's reports.

Attached, in full: README.md, NOTE.md (the mathematics), FTAbelian.lean (the 928-line Lean proof of Theorem 1),
Check.lean (independent restatement + #print axioms), BUILD-LOG.txt (from-scratch build output), lakefile.toml,
lean-toolchain, lake-manifest.json, CITATION.cff, .zenodo.json, REVIEW-RESPONSES.md (responses to an earlier round
of math reviews), code/ftab.py, code/exhaust.py, code/ftab.out, code/exhaust.out, and for reference the upstream
Left to Solve statement statements/gillibert-fair-traversal.lean (PR #339, merged) and
statements/gillibert-geodesic-deletion.lean (#334), and Gillibert's source notes fair_traversal_conjecture.tex and
geodesic_deletion_conjecture.tex. The package's Lean is built against Lean v4.33.1 / Mathlib 0df444a (the Left to
Solve CI pin).

Please check, and give a verdict per item (OK / FIX / BLOCKER) with file and line:
1. Mathematics: Theorems 1, 1', 2, 3 and their lemmas/corollaries/remarks in NOTE.md, including the Lemma 4 base
   case, the Theorem 1' examples (Dedekind groups, Z_9 x| Z_3), Corollary 2.2 (minimal counterexample is
   Cartesian-prime), the trivial-range remark (Johnson graphs), the Theorem 3 mixing weight, and the Petersen x C_m
   claim (neither edge-transitive nor Cayley). Flag anything false, unproved, or overstated.
2. Statement faithfulness: is FTAbelian.main_abelian_cayley exactly the #339 statement with IsVertexTransitive
   replaced by the abelian-labelling hypothesis (conclusion word for word)? Is the hypothesis satisfiable and exactly
   the class "connected Cayley graphs of finite abelian groups"? Does Check.lean really restate things independently
   (cay, theorem1, main_339_with_abelian_labelling, cycle5_fair)? Any junk-value or vacuity issue?
3. Soundness hygiene: sorry/axiom/native_decide/unsafe/implemented_by etc.; are the #print axioms results in
   BUILD-LOG.txt acceptable and does the log show a genuine from-scratch build of both modules on the CI pin?
4. Claims vs code: does every claim in README.md, NOTE.md, CITATION.cff and .zenodo.json about what is Lean-checked,
   paper-only, numerically checked (1605 / 231 counts, group list) and new match the files? Are Lean-checked and
   paper-only results clearly separated everywhere?
5. Novelty and credits: are known ingredients credited correctly and sufficiently (Weber 1988 Thm 14 / Edmonds 1970 /
   Shapley 1971 for Lemma 4; Mader 1971 for Lemma 3; Bermond-Favaron-Maheo 1989 for the 4-valent case; Esfahanian
   1989 for hypercubes; Watkins/Mader for connectivity; Hammack-Imrich-Klavzar)? Is credit to Gillibert for the
   conjectures and statements clear? Is the AI disclosure adequate and accurate?
6. Metadata and packaging: CITATION.cff validity (CFF 1.2.0), .zenodo.json fields, license statement, title,
   consistency of version/date, reproducibility instructions.
7. Anything else that would embarrass us after publication.

End with an overall verdict: PUBLISH / PUBLISH AFTER FIXES / DO NOT PUBLISH, and a numbered list of required fixes.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE README.md =====
# Fair Traversal for abelian Cayley graphs (Lean-checked), and product theorems for Gillibert's conjectures

Partial results on two open conjectures of Luc Gillibert about vertex-transitive graphs, **Fair Traversal** and
**Geodesic Deletion**. Both conjectures remain open. The mathematics is in [`NOTE.md`](NOTE.md).

## 1. The conjectures

From Gillibert's notes (with GPT 6 Astra, dated 17 November 2026) in
[github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert). The formal
statements, also by Gillibert, are Left to Solve PRs #339 and #334 (GuillaumeBAUD-coder/open-math-agents, merged).

- **Fair Traversal.** Every connected vertex-transitive graph with at least two vertices has a nonempty finite
  multiset of Hamiltonian paths in which every edge occurs equally often: there are positive integers r, k and
  Hamiltonian paths P_1, …, P_r (repetitions allowed) such that every edge lies on exactly k of them. This implies
  Lovász's conjecture in its Hamiltonian-path form.
- **Geodesic Deletion.** In a connected vertex-transitive graph G with at least three vertices, deleting the vertex
  set of any geodesic (shortest path) leaves a connected graph.

Gillibert's third conjecture, Equal Halves, is false: see our counterexamples,
[koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample)
(doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314)). Gillibert's PR #2 to his repository adds
a note on that counterexample.

## 2. Results

| | Statement | Status |
|---|---|---|
| **Theorem 1** | Fair Traversal holds for every connected Cayley graph of a finite abelian group, equivalently every connected graph with a vertex-transitive abelian group of automorphisms. | **Lean-checked** (Lean 4 / Mathlib, `FTAbelian.lean`, `Check.lean`) |
| **Theorem 1′** | The same for Cay(Γ, S), Γ any finite group, when ⟨s⟩ is normal in Γ for every s ∈ S (e.g. all Dedekind groups, or Z_9 ⋊ Z_3 with a suitable S). | paper only |
| **Theorem 2** | If G_2 has GD+ (Geodesic Deletion with nonempty remainder, which is equivalent to GD for vertex-transitive graphs on ≥ 3 vertices) and G_1 is connected, then G_1 □ G_2 has GD+. Hence Geodesic Deletion holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs, and a smallest vertex-transitive counterexample is Cartesian-prime. | paper only |
| **Theorem 3** | If G_1 and G_2 are connected, vertex-transitive and fair, then G_1 □ G_2 is fair. | paper only |

**Proof idea for Theorem 1.** Let v(T) = n − n/|⟨T⟩| for T ⊆ S. For each ordering of S, a back-and-forth
("snake") Hamiltonian path through the cosets of the growing subgroups uses each generator class exactly as often
as the greedy (marginal) vector of v says (Lemma 2, new as far as we searched). The uniform vector
x_s = (n − 1)/|S| satisfies x(T) ≤ v(T) (Lemma 3), so by Weber's theorem (core ⊆ Weber set, 1988, applied to the
dual game; Lemma 4) it is a rational convex combination of greedy vectors. Averaging the corresponding snakes over
all translations makes every edge equally used.

Known ingredients are credited in `NOTE.md` §7: Weber (1988) for Lemma 4 (also Edmonds 1970 and Shapley 1971, since v
is submodular), Mader (1971) for Lemma 3 in substance, Bermond–Favaron–Maheo (1989), from which the 4-valent case of
Theorem 1 already follows, and Esfahanian (1989), from which the hypercube case of Theorem 2 (dimension ≥ 4) follows.

## 3. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.33.1) and Mathlib (commit
`0df444a360eaa60ab8c11dca51a86af692955474`, the v4.33.1 release, which Left to Solve CI uses) are pinned by
`lean-toolchain`, `lakefile.toml` and `lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds FTAbelian.lean and Check.lean
```

The build prints `#print axioms` for each main theorem; each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of both modules and a scan
for `sorry`, `admit`, `axiom`, `native_decide` and similar escape hatches (none occur).

Numerics (optional; Python 3, standard library only): `sh code/run_all.sh` reproduces `code/ftab.out` and
`code/exhaust.out` in a few minutes. They run the construction of Theorem 1 in exact rational arithmetic and count
the paths through every edge directly. All 1605 pairs (A, S) with A ∈ {Z_2, …, Z_14, Z_2², Z_2 × Z_4, Z_3²,
Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6} and every symmetric generating set S pass, plus 231 random pairs
with |A| ≤ 30. Isomorphic graphs are not merged. These scripts are a sanity check, not part of the proof.

## 4. The Lean statements

- **`FTAbelian.lean`** (928 lines) contains the proof. Its main theorem is

  ```lean
  theorem FTAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        G.Connected →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
          (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        2 ≤ Fintype.card V →
        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
            (∀ i, (P i).IsHamiltonian) ∧
            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
  ```

  This is the Left to Solve statement of Fair Traversal (PR #339) with `IsVertexTransitive G` replaced by an
  abelian labelling of the vertices. The conclusion is #339's, word for word. `isVertexTransitive_of_labelling`
  proves that the labelling implies vertex-transitivity, so this is a special case of #339, not a different
  question. The labelling forces 0 ∉ S, S = −S and, with connectivity, ⟨S⟩ = A, so it describes exactly the
  connected Cayley graphs of finite abelian groups. `Walk.IsHamiltonian` is Mathlib's: every vertex occurs exactly
  once.
- **`Check.lean`** restates the results without using `FTAbelian`'s definitions. It copies #339's
  `IsVertexTransitive` and its conclusion verbatim, and proves
  - `main_339_with_abelian_labelling`: #339's statement with all of its hypotheses kept and the labelling added;
  - `theorem1`: Theorem 1 for a Cayley graph `cay A S` (`a ~ b ↔ b - a ∈ S`) written out from scratch, under
    `0 ∉ S`, `S = -S`, `⟨S⟩ = A` and `2 ≤ |A|`;
  - `cycle5_fair`: the hypotheses are satisfiable (the 5-cycle Cay(ℤ/5, {1, 4}));
  - and it prints the axioms of every main theorem.

**Not formalised:** Theorems 1′, 2 and 3 (paper proofs in `NOTE.md`). This is not a Left to Solve submission,
because the Left to Solve statement is the full conjecture.

## 5. What is new

New as far as we searched (Gillibert's repository and PRs, Left to Solve, Zenodo, GitHub, ProofAtlas and arXiv,
27 November 2026): Theorems 1, 1′, 2 and 3, Lemma 2, and Corollary 2.2. Lemma 4 is Weber's theorem and Lemma 3 is known in
substance. Several classical papers were checked through abstracts and secondary sources only; `NOTE.md` §7 marks them.

## 6. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics (all four theorems with proofs), the Lean summary, novelty and credits |
| `FTAbelian.lean` | the Lean proof of Theorem 1 |
| `Check.lean` | the independent restatement and the axiom report |
| `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
| `code/` | exact-arithmetic checks of Theorem 1's construction (not needed for the proof) |
| `REVIEW-RESPONSES.md`, `reviews/` | referee reviews of the mathematics and of this package before publication, and our responses |

## 7. Authorship, AI disclosure, license

- **Author:** Ming-Chih Kao (Stanford University, GitHub @koolkao).
- **AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code agents
  (Anthropic) directed by the author. Brainstorms with Gemini 4 Neon (Google) gave the idea of Theorem 2 and the sketch
  of Theorem 3; Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example and refereed the draft.
  Astra 6.2 (OpenAI) and Gemini 4 Neon refereed the mathematics independently, and reviewed this package separately
  before publication (`reviews/`). The author directed the work and is responsible for it.
- **Credit:** the conjectures and their Lean statements are Luc Gillibert's.
- **License:** Apache License 2.0 (`LICENSE`) for the code and text in this repository. The conjecture statements
  quoted in `NOTE.md`, and the definitions copied from the Left to Solve statement into `Check.lean`, are Gillibert's
  and are reproduced for reference only; they are not covered by this license.

To cite, see `CITATION.cff`.

===== FILE NOTE.md =====
# Fair Traversal for abelian Cayley graphs, and product theorems for Gillibert's conjectures

Ming-Chih Kao (Stanford University), 27 November 2026. Version 1.0.0.

Status of each result:

| Result | Status |
|---|---|
| **Theorem 1.** Fair Traversal holds for every connected Cayley graph of a finite abelian group | **Lean-checked** (`FTAbelian.lean`, `Check.lean`) and proved here on paper |
| **Theorem 1′.** The same for Cay(Γ, S) when every ⟨s⟩, s ∈ S, is normal in Γ (e.g. Dedekind groups) | paper only |
| **Theorem 2.** Geodesic Deletion (in the strengthened form GD+) is closed under Cartesian products; hence it holds for Hamming graphs, hypercubes, tori, rook graphs and prisms over GD graphs, and a smallest vertex-transitive counterexample is Cartesian-prime | paper only |
| **Theorem 3.** Fair Traversal is closed under Cartesian products of vertex-transitive graphs | paper only |

None of these settles either conjecture. Both remain open.

## 1. The conjectures

Both conjectures are by **Luc Gillibert** (with GPT 6 Astra, per the byline of his notes, dated 17 November 2026).
His repository is [github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert).
Formal Lean statements, also by Gillibert, are on Left to Solve (GuillaumeBAUD-coder/open-math-agents): PR #339
(`gillibert-fair-traversal`) and PR #334 (`gillibert-geodesic-deletion`), both merged. All graphs here are finite,
simple and undirected.

**Fair Traversal Conjecture** ([source](https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex)).
Every connected vertex-transitive graph G = (V, E) with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly, there are positive integers r, k and
Hamiltonian paths P_1, …, P_r, not necessarily distinct, such that every e ∈ E lies on exactly k of them. Gillibert
notes that it implies the Hamiltonian-path form of Lovász's conjecture. A graph with this property is called *fair*
below.

**Geodesic Deletion Conjecture** ([source](https://github.com/Gillibert/ConjecturesGillibert/blob/main/geodesic_deletion_conjecture.tex)).
Let G be a connected vertex-transitive graph with at least three vertices. For every geodesic (shortest path) P of
G, the induced subgraph G − V(P) is connected. All vertices of P, endpoints included, are deleted.

Gillibert's third conjecture, Equal Halves, is false. We gave counterexamples on 28, 30 and 36 vertices
([koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample),
doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314), v1.2.0; Lean disproof merged on Left to
Solve as PR #5576). Gillibert's PR #2 to his repository (merged 27 November 2026) adds a note on that counterexample:
it identifies one witness as an orbital graph of PSL(2, 8), confirms our counts with an independent C# search, and
credits the construction to us. The same repository (v1.2) reports exhaustive and partial computer checks of Fair
Traversal and Geodesic Deletion on small vertex-transitive graphs, with no counterexample found
(`other-conjectures/RESULTS.md` there).

**Two equivalent forms of Theorem 1's hypothesis.** A finite abelian group A of automorphisms acting transitively on
V acts regularly: if a ∈ A fixes x_0 and x = b(x_0), then a(x) = b(a(x_0)) = x, so a is the identity. Identifying V
with A by a ↦ a(x_0) and putting S = {s : x_0 ~ s(x_0)} makes G the Cayley graph Cay(A, S) (a ~ b iff b − a ∈ S),
with 0 ∉ S (no loops), S = −S (symmetry) and ⟨S⟩ = A (connectivity). So "connected Cayley graph of a finite abelian
group" and "connected graph with a vertex-transitive abelian group of automorphisms" are the same class. The Lean
hypothesis (§6) is a third form: a bijection e : V ≃ A onto a finite abelian group and a set S with
u ~ v ⇔ e(v) − e(u) ∈ S.

## 2. Theorem 1: Fair Traversal for abelian Cayley graphs

**Theorem 1.** Let A be a finite abelian group with |A| = n ≥ 2, and let S ⊆ A ∖ {0} satisfy S = −S and ⟨S⟩ = A.
Then Cay(A, S) is fair.

### Notation

The elements of S are indexed individually (s and −s are different indices when s ≠ −s). For T ⊆ S let ⟨T⟩ be
the subgroup generated by T and

  v(T) = n − n/|⟨T⟩|,  so v(∅) = 0 and v(S) = n − 1.

v(T) is n minus the number of components of the spanning subgraph whose edges have labels in T ∪ (−T) (the
components are the cosets of ⟨T⟩).

For an ordering L = (s_1, …, s_q) of S (q = |S|), the *greedy vector* is
g^L_{s_i} = v({s_1, …, s_i}) − v({s_1, …, s_{i−1}}). For a vertex sequence p = (p_0, …, p_{n−1}) and d ∈ A let
cnt_d(p) = #{i : p_{i+1} − p_i = d} and pc_d(p) = cnt_d(p) + cnt_{−d}(p) (so pc_d = 2 cnt_d when d = −d).
pc_d is unchanged by translating p and by reversing p.

### Lemma 1 (translation counting)

Let p be a Hamiltonian path (distinct vertices, consecutive differences in S) and e = {u, u + s} an edge, s ∈ S.
Then #{a ∈ A : e is an edge of p + a} = pc_s(p).

*Proof.* {p_i + a, p_{i+1} + a} = {u, u + s} holds iff (a = u − p_i and p_{i+1} − p_i = s) or
(a = u + s − p_i and p_{i+1} − p_i = −s). The translations a obtained from different pairs (i, case) are distinct.
Two from the same case force p_i = p_j, so i = j. From (i, case 1) and (j, case 2) they force
p_j = p_i + s = p_{i+1}, so j = i + 1, and then p_{j+1} = p_j − s = p_i, contradicting distinctness. For the same i
the two cases give translations differing by s ≠ 0. So the count is cnt_s(p) + cnt_{−s}(p). This includes
involutions s = −s, where one step contributes two distinct translations. ∎

### Lemma 2 (snake paths realise the greedy vectors)

For every ordering L of S there is a Hamiltonian path p^L of Cay(A, S) with pc_s(p^L) = g^L_s + g^L_{−s} for every
s ∈ S.

*Proof.* Write L = (s_1, …, s_q), H_i = ⟨s_1, …, s_i⟩ (H_0 = {0}) and g_i = g^L_{s_i} = n/|H_{i−1}| − n/|H_i|.
We build lists Q_i, each a Hamiltonian path of Cay(H_i, S ∩ H_i) starting at 0, with the invariant

  (\*) pc_d(Q_i) = (|H_i|/n) · (1 + [d = −d]) · Σ_{l ≤ i, s_l ∈ {d, −d}} g_l  for every d ∈ S.

Put Q_0 = (0). Given Q = Q_{i−1}, running from 0 to e, let s = s_i and r = [H_i : H_{i−1}]. If r = 1, put Q_i = Q
(then g_i = 0). Otherwise H_i is the disjoint union of the cosets H_{i−1} + ts, 0 ≤ t < r, and Q_i is the
concatenation of the blocks B_t = Q + ts (t even) and B_t = reverse(Q) + ts (t odd). B_t lists the coset
H_{i−1} + ts. An even block ends at e + ts and the next block starts at e + (t + 1)s; an odd block ends at ts and the
next starts at (t + 1)s. So Q_i is a Hamiltonian path of H_i. Its consecutive differences are those of Q (negated in
odd blocks) plus r − 1 joins equal to s. Since pc_d is invariant under translation and reversal,
pc_d(Q_i) = r · pc_d(Q) for d ∉ {s, −s} and pc_d(Q_i) = r · pc_d(Q) + (r − 1)(1 + [d = −d]) for d ∈ {s, −s}. As
r − 1 = (|H_i|/n) · g_i and r · |H_{i−1}| = |H_i|, (\*) is preserved. For i = q we have |H_q| = n, and the right
side of (\*) is g^L_d + g^L_{−d}: if d ≠ −d, the indices l with s_l ∈ {d, −d} are exactly the positions of d and
−d; if d = −d, it is 2 g^L_d. Put p^L = Q_q. ∎

Individual directed counts cnt_s(p^L) need not equal g^L_s; only the symmetrised count is used.

### Lemma 3 (the uniform vector lies in the anticore)

Let x_s = (n − 1)/|S| for every s ∈ S. Then x(T) := Σ_{s ∈ T} x_s ≤ v(T) for every T ⊆ S, and x(S) = v(S).

*Proof.* If ⟨T⟩ = A then x(T) ≤ x(S) = n − 1 = v(T). Otherwise let h = |⟨T⟩| < n. Since T ⊆ ⟨T⟩ ∖ {0},
|T| ≤ h − 1. Since S generates A and ⟨T⟩ ≠ A, S ⊄ ⟨T⟩, so |S| ≥ |T| + 1. Hence
|T|/|S| ≤ |T|/(|T| + 1) ≤ (h − 1)/h and x(T) ≤ (n − 1)(h − 1)/h ≤ n(h − 1)/h = v(T). This includes T = ∅. ∎

*Credit.* In substance Lemma 3 is known. It says the constant edge vector lies in the spanning-tree polytope
("uniform density"). Every connected vertex-transitive graph has edge connectivity equal to its degree (Mader 1971),
and a short counting step then gives uniform density. The edge-transitive case is Narayanan–Vartak (1981). Our
counting proof is self-contained. Since Hamiltonian paths are spanning trees, uniform density is necessary for
fairness; for vertex-transitive graphs it always holds, so this condition alone can never yield a counterexample.

### Lemma 4 (anticore ⊆ convex hull of the greedy vectors)

Let N be a finite set, v : 2^N → ℚ any set function with v(∅) = 0, F ⊆ N, R ⊆ N ∖ F, and x ∈ ℚ^R with
x(U) ≤ v(F ∪ U) − v(F) for all U ⊆ R and x(R) = v(F ∪ R) − v(F). Then x is a convex combination, with rational
coefficients, of the vectors g^{F,L} (L an ordering of R; g^{F,L}_{l_i} = v(F ∪ {l_1, …, l_i}) − v(F ∪ {l_1, …, l_{i−1}})).

*Proof,* by induction on |R|.
- **|R| = 0.** x is the empty vector, which is the greedy vector of the empty ordering; take coefficient 1.
- **|R| = 1.** x(R) = v(F ∪ R) − v(F) says x is the single greedy vector.
- **|R| ≥ 2, case (a): some U with ∅ ≠ U ⊊ R is tight** (x(U) = v(F ∪ U) − v(F)). Then x|_U satisfies the
  hypotheses for (F, U), and x|_{R∖U} satisfies them for (F ∪ U, R ∖ U), since
  x(W) = x(U ∪ W) − x(U) ≤ v(F ∪ U ∪ W) − v(F ∪ U). Both sets are nonempty and smaller than R. By induction both
  restrictions are rational convex combinations of greedy vectors, and g^{F,L_1} ⊕ g^{F∪U,L_2} = g^{F,L_1 L_2}.
  Multiply out the two combinations.
- **|R| ≥ 2, case (b): no proper nonempty U is tight.** Pick i ≠ j in R and move x along ±(e_i − e_j). The largest
  admissible steps ε₊ = min{slack(U) : i ∈ U, j ∉ U} and ε₋ = min{slack(U) : j ∈ U, i ∉ U} are positive rationals
  (the sets are nonempty because U = {i}, resp. {j}, qualifies). The endpoints x′ = x + ε₊(e_i − e_j) and
  x″ = x − ε₋(e_i − e_j) satisfy the hypotheses (the total is unchanged) and each has a proper nonempty tight set.
  Then x = (ε₋ x′ + ε₊ x″)/(ε₊ + ε₋), and case (a) applies to x′ and x″. ∎

*Credit.* Lemma 4 is known: it is Weber's theorem that the core is contained in the Weber set (R. J. Weber, 1988,
Theorem 14; Cowles Foundation Discussion Paper 471R, 1978), applied to the dual game v*(T) = v(N) − v(N ∖ T). Our
hypothesis is the anticore of v, which is the core of v*, and v* has the same marginal vectors as v up to
reversing the order. Weber's proof is the same split at a tight set; our step (b) replaces his compactness argument
by an explicit segment, which keeps the coefficients rational. See also Derks (1992). No submodularity is needed. Our
v is in fact submodular (it is a graphic-matroid rank, see the Notation), so Lemma 4 is also a case of Edmonds'
polymatroid greedy theorem (1970) and Shapley's theorem on convex games (1971).

### Proof of Theorem 1

By Lemmas 3 and 4 (with F = ∅, R = S; S ≠ ∅ because n ≥ 2 and ⟨S⟩ = A) there are orderings L_1, …, L_m and rationals
λ_j ≥ 0 with Σ λ_j = 1 and Σ_j λ_j g^{L_j} = x. Let D ≥ 1 be a common denominator and μ_j = D λ_j ∈ ℕ. Take the
multiset containing, for every j and every a ∈ A, μ_j copies of the Hamiltonian path p^{L_j} + a (translation is an
automorphism, so translates of Hamiltonian paths are Hamiltonian paths). It has Dn ≥ 2 members. By Lemmas 1 and 2,
an edge e = {u, u + s} lies on

  Σ_j μ_j pc_s(p^{L_j}) = D Σ_j λ_j (g^{L_j}_s + g^{L_j}_{−s}) = D (x_s + x_{−s}) = 2D(n − 1)/|S|

members. This is independent of e and positive since n ≥ 2. (It is an integer because it counts paths.) ∎

**Lean.** Theorem 1 is proved in `FTAbelian.lean` along exactly these lines: Lemma 4 is `FTAbelian.weber`, Lemma 2 is
`inv_list`/`inv_step` (with invariant `Inv`), Lemma 3 is `adm_x`, Lemma 1 is `sum_count_edgesL`, and the assembly is
`fair_traversal_cayley`. See §6 for the statements.

### Theorem 1′ (paper only)

**Theorem 1′.** Let Γ be a finite group, |Γ| = n ≥ 2, and S = S^{−1} ⊆ Γ ∖ {1} a generating set such that ⟨s⟩ is
normal in Γ for every s ∈ S. Then Cay(Γ, S) (x ~ xs) is fair.

The normality condition is equivalent to ⟨T⟩ ⊴ ⟨T ∪ {s}⟩ for all T ⊆ S and s ∈ S. (⇒: ⟨T⟩ is generated by normal
subgroups, so it is normal in Γ. ⇐: T = {t} shows every s ∈ S normalises ⟨t⟩, and S generates Γ.) Examples:

- every Dedekind group (abelian, or Q_8 × Z_2^a × B with B abelian of odd order), with any S;
- Γ = Z_9 ⋊ Z_3 = ⟨a, b | a^9 = b^3 = 1, b a b^{−1} = a^4⟩ with S = {a^{±1}, (ab)^{±1}}. Here (ab)^3 = a^3, so
  ⟨a⟩ and ⟨ab⟩ have order 9 and index 3 in a group of order 27, hence are normal; ⟨b⟩ is not normal, so Γ is not
  Dedekind. (Example suggested by Fable.)

*Proof.* The proof of Theorem 1 goes through with left translations.
- *Lemma 1:* use the differences p_i^{−1} p_{i+1} and the translates g · p. The same distinctness argument applies,
  and pc_s is invariant under left translation and reversal (reversal inverts differences).
- *Lemma 2:* let H = H_{i−1} ⊴ K = H_i = ⟨H, s⟩, r = [K : H], and let Q be a Hamiltonian path of H from 1 to e.
  Put g_0 = 1, g_{t+1} = g_t e s e^{−1} (t even), g_{t+1} = g_t s (t odd), and B_t = g_t Q (t even),
  B_t = g_t reverse(Q) (t odd). At an even-to-odd join the vertices are g_t e and g_{t+1} e = g_t e s; at an
  odd-to-even join they are g_t and g_{t+1} = g_t s. So every join is a right multiplication by s. Since e ∈ H ⊴ K,
  g_t H = s^t H by induction, and K/H = ⟨sH⟩ has order r, so the blocks cover K exactly once.
- *Lemmas 3, 4* and the final count do not use commutativity. ∎

**Without normality the argument breaks.** Lemma 2 needs the cosets of H_{i−1} to be permuted cyclically by s. When
some ⟨s⟩ is not normal (for example a reflection in the dihedral group D_m of order 2m, m ≥ 3), a greedy vector need not be
realised by any Hamiltonian path. This only shows that this proof does not extend. It says nothing against Fair
Traversal for those graphs: for instance two reflections generating D_m give a cycle, which is fair (delete each
edge in turn).

## 3. Theorem 2: Geodesic Deletion is closed under Cartesian products (paper only)

Say a connected graph H has **property GD+** if H − V(Q) is connected **and nonempty** for every geodesic Q of H,
including one-vertex geodesics. For a connected vertex-transitive graph with n ≥ 3 vertices, GD+ is the same as
Geodesic Deletion: a geodesic through all n vertices would make G a path (any further edge would shorten it), and a
vertex-transitive path has at most 2 vertices.

**Theorem 2.** If G_2 has GD+ and G_1 is any connected graph, then G_1 □ G_2 has GD+.

*Proof.* (The idea is due to Gemini 4 Neon; the proof was checked by us and by the referees.) Let
P = ((x_0, y_0), …, (x_L, y_L)) be a geodesic of G = G_1 □ G_2. Each step changes exactly one coordinate and
d_G = d_1 + d_2. Deleting consecutive repetitions from (x_t) gives a walk P_1 of G_1, and from (y_t) a walk P_2 of
G_2; their lengths add up to L = d_1(x_0, x_L) + d_2(y_0, y_L), so both are geodesics (one may be a single vertex).

(i) For a ∈ V(G_1), the indices t with x_t = a form an interval, because P_1 visits a at most once. On it only y
changes, so S_a = {y : (a, y) ∈ V(P)} is empty or the vertex set of a subpath of P_2, which is a geodesic of G_2.
Hence the fibre F_a = {a} × (V(G_2) ∖ S_a) induces a connected graph: G_2 itself if S_a = ∅, and by GD+ otherwise.

(ii) By GD+ for P_2 there is b* ∈ V(G_2) ∖ V(P_2). Every vertex of P has second coordinate in V(P_2), so the whole
copy V(G_1) × {b*} avoids P. It induces a copy of G_1, which is connected, and it meets every fibre F_a in (a, b*).

So G − V(P) = ⋃_a F_a is connected and nonempty. ∎

**Corollary 2.1.** Let G_2 be a connected vertex-transitive graph with at least 3 vertices that satisfies Geodesic
Deletion, and G_1 any connected graph. Then G_1 □ G_2 satisfies the conclusion of Geodesic Deletion. Starting from
K_q (q ≥ 3), C_m (m ≥ 3) and Q_2 = C_4, which clearly have GD+, and inducting, Geodesic Deletion holds for:
- Hamming graphs H(d, q) = K_q^{□d} with q^d ≥ 3;
- hypercubes Q_d, d ≥ 2;
- discrete tori C_{m_1} □ ⋯ □ C_{m_k}, all m_i ≥ 3;
- rook graphs K_p □ K_q with pq ≥ 3;
- prisms H □ K_2 over connected vertex-transitive H with |H| ≥ 3 satisfying Geodesic Deletion.

*Credit.* The hypercube case Q_d, d ≥ 4, also follows from Esfahanian (1989): Q_d minus at most 2d − 3 vertices is
connected unless some vertex loses all its neighbours, a geodesic has at most d + 1 ≤ 2d − 3 vertices, and since
Q_d is bipartite a vertex off a geodesic has at most 2 neighbours on it. (d ≤ 3 is a finite check.)

**Corollary 2.2.** A vertex-transitive counterexample to Geodesic Deletion with the fewest vertices is
Cartesian-prime.

*Proof.* Let G be such a counterexample and suppose G is not prime. Every prime factor of a connected
vertex-transitive graph is vertex-transitive (Hammack–Imrich–Klavžar, *Handbook of Product Graphs*, 2nd ed., 2011,
via unique prime factorisation and the structure of the automorphism group of a product). If some prime factor H has
at least 3 vertices, write G = G′ □ H. Then H is connected, vertex-transitive and smaller than G. If H satisfies
Geodesic Deletion, it has GD+ and Theorem 2 gives GD for G, a contradiction; otherwise H is a smaller
counterexample, also a contradiction. If every prime factor is K_2, G is a hypercube Q_d with d ≥ 2, which satisfies
Geodesic Deletion by Corollary 2.1. ∎

**Remark (a trivial range).** If diam(G) + 1 < κ(G), Geodesic Deletion holds, since a geodesic has at most
diam(G) + 1 vertices. A connected vertex-transitive graph of degree d ≥ 2 has κ ≥ 2(d + 1)/3 (Watkins 1970; Mader
1970), so Geodesic Deletion holds whenever diam(G) < (2d − 1)/3. Example: every Johnson graph J(n, k) with more than
3 vertices. Take 1 ≤ k ≤ n − k; then diam = k and κ = k(n − k) (Watkins 1970, edge-transitive case). For k = 1,
n ≥ 4 gives k + 1 = 2 < n − 1; for k ≥ 2, k + 1 < 2k ≤ k(n − k).

## 4. Theorem 3: Fair Traversal is closed under Cartesian products (paper only)

**Theorem 3.** If G_1 and G_2 are connected vertex-transitive graphs (n_i ≥ 2 vertices, degree d_i) that are fair,
then G_1 □ G_2 is fair.

*Proof.* (Sketch by Gemini 4 Neon; written out and checked by Fable; checked again by the referees.) Let F_i be a
fair multiset for G_i. Since G_i has n_i d_i/2 edges and each path has n_i − 1, a uniformly chosen member of F_i
contains a given edge with probability p_i = 2(n_i − 1)/(n_i d_i). Choose P_1 = (u_1, …, u_{n_1}) ∈ F_1,
P_2 = (v_1, …, v_{n_2}) ∈ F_2, α ∈ Aut(G_1) and β ∈ Aut(G_2), uniformly and independently.

*Snake A.* Traverse αP_1 in the fibre over βv_1, step along βv_1 βv_2 from the end αu_{n_1}, traverse αP_1
backwards in the next fibre, step along βv_2 βv_3 from αu_1, and so on. This is a Hamiltonian path of G_1 □ G_2.
- It uses a G_1-edge e × {v} iff e ∈ αP_1, which has probability p_1 for every e (for fixed α, because F_1 is fair).
- It uses a G_2-edge {a} × f iff f is an edge of βP_2, say the j-th (its position is unique), and a is the endpoint
  αu_{n_1} or αu_1 fixed by the parity of j. Given (P_2, β), the endpoint is uniformly distributed over V(G_1),
  because α is uniform and Aut(G_1) is transitive. So the probability is p_2/n_1 for every G_2-edge. Only the
  marginal of each endpoint matters, not their joint law.

*Snake B* (roles swapped) uses each G_2-edge with probability p_2 and each G_1-edge with probability p_1/n_2.

Using snake A with weight λ and snake B with weight 1 − λ equalises the two edge classes when
λ p_1 + (1 − λ) p_1/n_2 = λ p_2/n_1 + (1 − λ) p_2, that is,

  λ = [n_1 d_1 (n_2 − 1) − d_2 (n_1 − 1)] / [(n_1 − 1)(n_2 − 1)(d_1 + d_2)],
  1 − λ = [n_2 d_2 (n_1 − 1) − d_1 (n_2 − 1)] / [(n_1 − 1)(n_2 − 1)(d_1 + d_2)].

From 1 ≤ d_i ≤ n_i − 1, the first numerator is at least n_1(n_2 − 1) − (n_2 − 1)(n_1 − 1) = n_2 − 1 > 0 and the
second at least n_1 − 1 > 0, so 0 < λ < 1. λ is rational and all the distributions are uniform on finite sets, so
clearing denominators gives a fair multiset: with λ = a/b, take a copies of the snake-A multiset (one path for each
choice of (P_1, P_2, α, β)) and b − a copies of the snake-B multiset. ∎

**Examples.** Theorem 3 applies beyond Theorem 1. Any edge-transitive graph with a Hamiltonian path is fair (average
one Hamiltonian path over the automorphism group), so, for example, the Petersen graph is fair and so is
Petersen □ C_m (m ≥ 3). For m ≥ 3 the graph Petersen □ C_m is neither edge-transitive nor a Cayley graph. Sketch: its
automorphism group is S_5 × D_m and preserves the two edge classes. A regular subgroup Γ of order 10m would project
onto a subgroup of S_5 transitive on the 10 vertices of the Petersen graph, that is F_20, A_5 or S_5; comparing
normal subgroups that act freely (Goursat's lemma) shows that this is impossible. Not every product covered by
Theorem 3 has these properties: K_2 □ K_2 = C_4 is a Cayley graph and edge-transitive.

## 5. Remarks

- **LP form.** By LP duality, a vertex-transitive graph G is fair iff for every Aut(G)-invariant edge weighting y some
  Hamiltonian path has total weight ≥ (n − 1) · (mean edge weight). Lemma 3 together with the snake (order the
  generators by decreasing weight) is exactly this certificate for every translation-invariant y.
- **Edge-transitive graphs** (Hamming, Johnson, Kneser and all distance-transitive graphs) are fair iff they have a
  Hamiltonian path. For them Fair Traversal is equivalent to Lovász's question for the class.
- **Hamilton decompositions give fairness.** If G splits into Hamilton cycles, deleting each edge of each cycle in
  turn gives a multiset in which every edge lies on exactly n − 1 paths. Bermond, Favaron and Maheo (1989) proved
  that every connected 4-valent Cayley graph of an abelian group is Hamilton-decomposable, so the 4-valent case of
  Theorem 1 already follows from their theorem (this consequence does not seem to have been stated). Odd degrees and
  general even degrees are not covered by that route.
- **Numerical check.** `code/ftab.py` and `code/exhaust.py` run the whole construction of Theorem 1 in exact rational
  arithmetic: snake paths for each ordering, the Lemma 4 decomposition, translation averaging, and a direct count of
  the paths through every edge. All 1605 pairs (A, S) with A one of Z_2, …, Z_14, Z_2², Z_2 × Z_4, Z_3²,
  Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6 and S any symmetric generating set (isomorphic graphs not merged)
  pass, as do 231 random pairs with |A| ≤ 30. The scripts order the generator classes {s, −s} rather than the
  individual elements of S; this is Lemma 2 for an ordering of S that puts s and −s next to each other. The scripts
  are a sanity check, not part of the proof.

## 6. The Lean formalisation (Theorem 1)

`FTAbelian.lean` (928 lines; Lean v4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, the version Left to
Solve CI uses) proves

```lean
theorem FTAbelian.main_abelian_cayley :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
        (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
```

This is the Left to Solve statement `OMA.S_gillibert_fair_traversal.main` (PR #339) with the hypothesis
`IsVertexTransitive G` replaced by the abelian-labelling hypothesis; the conclusion is the same, word for word.
`isVertexTransitive_of_labelling` shows that the labelling implies `IsVertexTransitive G`, so the theorem covers a
subclass of #339's graphs. The labelling forces 0 ∉ S (no loops) and S = −S (symmetry), and with connectivity it
forces ⟨S⟩ = A (`closure_eq_top_of_connected`); conversely every connected Cayley graph of a finite abelian group has
such a labelling. So the hypothesis describes exactly the class of Theorem 1.

`Check.lean` restates the results without using the definitions of `FTAbelian.lean`: it copies #339's
`IsVertexTransitive` and conclusion verbatim, proves the #339 statement with all of #339's hypotheses kept and the
labelling added (`main_339_with_abelian_labelling`), states Theorem 1 for a Cayley graph `cay A S` written out from
scratch (`theorem1`), checks non-vacuity on the 5-cycle Cay(ℤ/5, {1, 4}) (`cycle5_fair`), and prints the axioms of
every main theorem. All report only `propext`, `Classical.choice` and `Quot.sound` (`BUILD-LOG.txt`).

Theorems 1′, 2 and 3 are not formalised in this release.

This is not a Left to Solve submission: the Left to Solve statement is the full conjecture, which remains open.

## 7. Novelty and credits

We searched Gillibert's repository and its PRs, Left to Solve (PRs and issues), Zenodo, GitHub code and repositories,
ProofAtlas and arXiv (27 November 2026) and found no partial results on Fair Traversal or Geodesic Deletion. Gillibert's notes
contain the statements, small examples and the implication FT ⇒ Lovász, and no partial results. Some of the
classical papers below were checked only through abstracts, Crossref and secondary statements (marked †).

| Claim | Verdict |
|---|---|
| Theorem 1 | **new as far as we searched**. The 4-valent case follows from Bermond–Favaron–Maheo (1989)†; edge-transitive cases are trivial. The new step is Lemma 2 (the coset snake realises every greedy vector), combined with Weber/Edmonds. |
| Theorem 1′ | **new as far as we searched** |
| Lemma 1 | standard (averaging over a regular group) |
| Lemma 2 | **new as far as we searched**. The coset snake itself is the classical inductive proof that connected Cayley graphs of abelian groups are Hamiltonian (see the survey of Witte and Gallian 1984†); tracking its generator counts is new. |
| Lemma 3 | **known in substance**: Mader (1971)† plus counting; Narayanan–Vartak (1981)† for edge-transitive graphs |
| Lemma 4 | **known**: Weber (1988), Theorem 14, applied to the dual game (we read the 1978 discussion paper); also Edmonds (1970)† and Shapley (1971)† since v is submodular; Derks (1992)† |
| Theorem 2 and Corollaries 2.1, 2.2 | **new as far as we searched**. Hypercubes Q_d, d ≥ 4, follow from Esfahanian (1989)†. Product-graph facts: Hammack–Imrich–Klavžar (2011)†. |
| Theorem 3 | **new as far as we searched**. The product snake is folklore; mixing two automorphism-averaged snakes is new. |

**Contributions of AI systems.** Theorem 2's idea and Theorem 3's sketch came from brainstorms with Gemini 4 Neon.
Fable wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example, and refereed Theorems 1–3. Astra 6.2 and Gemini 4 Neon
refereed the mathematics independently (`reviews/`).

## References

- J.-C. Bermond, O. Favaron, M. Maheo, Hamiltonian decomposition of Cayley graphs of degree 4, J. Combin. Theory
  Ser. B 46 (1989) 142–153, doi:10.1016/0095-8956(89)90040-3.
- J. Derks, A short proof of the inclusion of the core in the Weber set, Internat. J. Game Theory 21 (1992) 149–150,
  doi:10.1007/BF01245457.
- J. Edmonds, Submodular functions, matroids, and certain polyhedra (1970), reprinted in LNCS 2570 (2003) 11–26,
  doi:10.1007/3-540-36478-1_2.
- A.-H. Esfahanian, Generalized measures of fault tolerance with application to N-cube networks, IEEE Trans. Comput.
  38 (1989) 1586–1591, doi:10.1109/12.42131.
- L. Gillibert (with GPT 6 Astra), The Fair Traversal Conjecture; The Geodesic Deletion Conjecture; notes dated
  17 November 2026, https://github.com/Gillibert/ConjecturesGillibert.
- R. Hammack, W. Imrich, S. Klavžar, Handbook of Product Graphs, 2nd ed., CRC Press 2011, doi:10.1201/b10959.
- M.-C. Kao, Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs, v1.2.0, Zenodo
  2026, doi:10.5281/zenodo.24598314.
- W. Mader, Über den Zusammenhang symmetrischer Graphen, Arch. Math. 21 (1970) 331–336, doi:10.1007/BF01220924.
- W. Mader, Minimale n-fach kantenzusammenhängende Graphen, Math. Ann. 191 (1971) 21–28, doi:10.1007/BF01433466.
- H. Narayanan, M. N. Vartak, On molecular and atomic matroids, LNM 885 (1981) 358–364, doi:10.1007/BFb0092281.
- L. S. Shapley, Cores of convex games, Internat. J. Game Theory 1 (1971) 11–26, doi:10.1007/BF01753431.
- M. E. Watkins, Connectivity of transitive graphs, J. Combin. Theory 8 (1970) 23–29,
  doi:10.1016/S0021-9800(70)80005-9.
- R. J. Weber, Probabilistic values for games, in A. E. Roth (ed.), The Shapley Value, Cambridge Univ. Press 1988,
  101–120, doi:10.1017/CBO9780511528446.008 (Cowles Foundation Discussion Paper 471R, 1978).
- D. Witte, J. A. Gallian, A survey: Hamiltonian cycles in Cayley graphs, Discrete Math. 51 (1984) 293–304,
  doi:10.1016/0012-365X(84)90010-4.

===== FILE FTAbelian.lean =====
import Mathlib

/-!
# Anticore ⊆ convex hull of greedy (marginal) vectors

For any set function `v` (no submodularity needed), a vector `x` supported on `R` with
`x(U) ≤ v(F ∪ U) - v(F)` for all `U ⊆ R` and equality for `U = R` is a convex combination (over `ℚ`)
of the greedy vectors `greedy v F L`, `L` an ordering of `R`. Constructive induction on `|R|`:
split at a proper tight set, or perturb along `e_i - e_j` until a proper set becomes tight.
-/

open Finset Pointwise

namespace FTAbelian

section Weber
variable {ι : Type*} [DecidableEq ι] (v : Finset ι → ℚ)

/-- Greedy (marginal) vector of `v` along the ordering `L`, starting from the placed set `F`. -/
def greedy : Finset ι → List ι → ι → ℚ
  | _, [] => 0
  | F, a :: L => Pi.single a (v (insert a F) - v F) + greedy (insert a F) L

@[simp] lemma greedy_nil (F : Finset ι) : greedy v F [] = 0 := rfl

lemma greedy_cons (F : Finset ι) (a : ι) (L : List ι) :
    greedy v F (a :: L) = Pi.single a (v (insert a F) - v F) + greedy v (insert a F) L := rfl

lemma greedy_append (F : Finset ι) (L₁ L₂ : List ι) :
    greedy v F (L₁ ++ L₂) = greedy v F L₁ + greedy v (F ∪ L₁.toFinset) L₂ := by
  induction L₁ generalizing F with
  | nil => simp
  | cons a L ih =>
    rw [List.cons_append, greedy_cons, greedy_cons, ih, add_assoc,
      show insert a F ∪ L.toFinset = F ∪ (a :: L).toFinset by
        ext; simp only [mem_union, mem_insert, List.toFinset_cons]; tauto]

/-- The greedy vectors of orderings of `R` (relative to `F`). -/
def Gset (F R : Finset ι) : Set (ι → ℚ) :=
  {y | ∃ L : List ι, L.Nodup ∧ L.toFinset = R ∧ y = greedy v F L}

/-- `x` lies in the anticore of the contracted game on `R`. -/
def Adm (F R : Finset ι) (x : ι → ℚ) : Prop :=
  (∀ j, j ∉ R → x j = 0) ∧ (∀ U ⊆ R, ∑ j ∈ U, x j ≤ v (F ∪ U) - v F) ∧
    ∑ j ∈ R, x j = v (F ∪ R) - v F

lemma split_step (R : Finset ι)
    (IH : ∀ R' : Finset ι, R'.card < R.card → ∀ F x, Adm v F R' x → x ∈ convexHull ℚ (Gset v F R'))
    (F : Finset ι) (x : ι → ℚ) (hx : Adm v F R x) (U : Finset ι) (hU : U ⊆ R) (hU0 : U.Nonempty)
    (hUR : U ≠ R) (ht : ∑ j ∈ U, x j = v (F ∪ U) - v F) :
    x ∈ convexHull ℚ (Gset v F R) := by
  obtain ⟨hsupp, hle, heq⟩ := hx
  set x₁ : ι → ℚ := fun j => if j ∈ U then x j else 0 with hx₁
  set x₂ : ι → ℚ := fun j => if j ∈ U then 0 else x j with hx₂
  have hsplit : x = x₁ + x₂ := by
    funext j; simp only [Pi.add_apply, hx₁, hx₂]; split_ifs <;> simp
  have hs₁ : ∀ W ⊆ U, ∑ j ∈ W, x₁ j = ∑ j ∈ W, x j := fun W hW =>
    sum_congr rfl fun j hj => by simp [hx₁, hW hj]
  have hs₂ : ∀ W, Disjoint W U → ∑ j ∈ W, x₂ j = ∑ j ∈ W, x j := fun W hW =>
    sum_congr rfl fun j hj => by simp [hx₂, Finset.disjoint_left.1 hW hj]
  have hA₁ : Adm v F U x₁ := by
    refine ⟨fun j hj => by simp [hx₁, hj], fun W hW => ?_, ?_⟩
    · rw [hs₁ W hW]; exact hle W (hW.trans hU)
    · rw [hs₁ U le_rfl, ht]
  have hA₂ : Adm v (F ∪ U) (R \ U) x₂ := by
    refine ⟨fun j hj => ?_, fun W hW => ?_, ?_⟩
    · by_cases hjU : j ∈ U
      · simp [hx₂, hjU]
      · simp only [hx₂, hjU, if_false]
        exact hsupp j (fun hjR => hj (mem_sdiff.2 ⟨hjR, hjU⟩))
    · have hWU : Disjoint W U := disjoint_of_subset_left hW sdiff_disjoint
      rw [hs₂ W hWU]
      have h1 := hle (U ∪ W) (union_subset hU (hW.trans sdiff_subset))
      rw [sum_union hWU.symm, ht, ← union_assoc] at h1
      linarith
    · have hWU : Disjoint (R \ U) U := sdiff_disjoint
      rw [hs₂ _ hWU]
      have h1 := heq
      rw [← union_sdiff_of_subset hU, sum_union hWU.symm, ht, ← union_assoc] at h1
      linarith
  have hc₁ : U.card < R.card := card_lt_card (Finset.ssubset_iff_subset_ne.2 ⟨hU, hUR⟩)
  have hc₂ : (R \ U).card < R.card := by
    rw [card_sdiff_of_subset hU]
    have := hU0.card_pos
    have := card_le_card hU
    omega
  have h₁ := IH U hc₁ F x₁ hA₁
  have h₂ := IH (R \ U) hc₂ (F ∪ U) x₂ hA₂
  have hmem : x ∈ convexHull ℚ (Gset v F U + Gset v (F ∪ U) (R \ U)) := by
    rw [convexHull_add, hsplit]; exact Set.add_mem_add h₁ h₂
  refine convexHull_mono ?_ hmem
  rintro y ⟨y₁, ⟨L₁, hn₁, hL₁, rfl⟩, y₂, ⟨L₂, hn₂, hL₂, rfl⟩, rfl⟩
  refine ⟨L₁ ++ L₂, ?_, ?_, ?_⟩
  · refine List.nodup_append.2 ⟨hn₁, hn₂, ?_⟩
    intro a ha b hb hab
    subst hab
    have h1 : a ∈ U := by rw [← hL₁]; exact List.mem_toFinset.2 ha
    have h2 : a ∈ R \ U := by rw [← hL₂]; exact List.mem_toFinset.2 hb
    exact (mem_sdiff.1 h2).2 h1
  · rw [List.toFinset_append, hL₁, hL₂, union_sdiff_of_subset hU]
  · rw [greedy_append, hL₁]

/-- slack of a set -/
def slack (F : Finset ι) (x : ι → ℚ) (U : Finset ι) : ℚ := v (F ∪ U) - v F - ∑ j ∈ U, x j

/-- `e_i - e_j` -/
def dlt (i j : ι) : ι → ℚ := fun k => (if k = i then 1 else 0) - (if k = j then 1 else 0)

lemma sum_dlt (i j : ι) (U : Finset ι) :
    ∑ k ∈ U, dlt i j k = (if i ∈ U then 1 else 0) - (if j ∈ U then 1 else 0) := by
  simp [dlt, sum_sub_distrib, sum_ite_eq']

lemma perturb (R : Finset ι)
    (IH : ∀ R' : Finset ι, R'.card < R.card → ∀ F x, Adm v F R' x → x ∈ convexHull ℚ (Gset v F R'))
    (F : Finset ι) (x : ι → ℚ) (hx : Adm v F R x)
    (hnt : ∀ U ⊆ R, U.Nonempty → U ≠ R → ∑ j ∈ U, x j < v (F ∪ U) - v F)
    (i j : ι) (hi : i ∈ R) (hj : j ∈ R) (hij : i ≠ j) :
    ∃ ε : ℚ, 0 < ε ∧ x + ε • dlt i j ∈ convexHull ℚ (Gset v F R) := by
  obtain ⟨hsupp, hle, heq⟩ := hx
  set P := R.powerset.filter (fun U => i ∈ U ∧ j ∉ U) with hP
  have hPne : (P.image (slack v F x)).Nonempty := by
    refine (Finset.Nonempty.image ⟨{i}, ?_⟩ _)
    simp [hP, hi, Ne.symm hij]
  set ε := (P.image (slack v F x)).min' hPne with hε
  obtain ⟨U₀, hU₀P, hU₀ε⟩ := Finset.mem_image.1 (min'_mem _ hPne)
  have hU₀ : U₀ ⊆ R ∧ i ∈ U₀ ∧ j ∉ U₀ := by
    simp only [hP, mem_filter, mem_powerset] at hU₀P; exact ⟨hU₀P.1, hU₀P.2⟩
  have hεle : ∀ U ∈ P, ε ≤ slack v F x U := fun U hU =>
    min'_le _ _ (mem_image_of_mem _ hU)
  have hpos : ∀ U ∈ P, 0 < slack v F x U := by
    intro U hU
    simp only [hP, mem_filter, mem_powerset] at hU
    have := hnt U hU.1 ⟨i, hU.2.1⟩ (fun h => hU.2.2 (h ▸ hj))
    simp only [slack]; linarith
  have hεpos : 0 < ε := by
    have h := hpos U₀ hU₀P; rw [hU₀ε] at h; exact h
  refine ⟨ε, hεpos, ?_⟩
  set x' := x + ε • dlt i j with hx'
  have hsum' : ∀ U : Finset ι, ∑ k ∈ U, x' k =
      ∑ k ∈ U, x k + ε * ((if i ∈ U then 1 else 0) - (if j ∈ U then 1 else 0)) := by
    intro U
    simp only [hx', Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, ← mul_sum, sum_dlt]
  have hA' : Adm v F R x' := by
    refine ⟨fun k hk => ?_, fun U hU => ?_, ?_⟩
    · simp only [hx', Pi.add_apply, Pi.smul_apply, smul_eq_mul, dlt, hsupp k hk]
      have h1 : k ≠ i := fun h => hk (h ▸ hi)
      have h2 : k ≠ j := fun h => hk (h ▸ hj)
      simp [h1, h2]
    · rw [hsum']
      by_cases h1 : i ∈ U
      · by_cases h2 : j ∈ U
        · simp only [h1, h2, if_true, sub_self, mul_zero, add_zero]; exact hle U hU
        · have : U ∈ P := by simp [hP, hU, h1, h2]
          have := hεle U this
          simp only [slack] at this
          simp only [h1, h2, if_true, if_false, sub_zero, mul_one]; linarith
      · by_cases h2 : j ∈ U
        · simp only [h1, h2, if_true, if_false, zero_sub, mul_neg, mul_one]
          linarith [hle U hU]
        · simp only [h1, h2, if_false, sub_self, mul_zero, add_zero]; exact hle U hU
    · rw [hsum']; simp [hi, hj, heq]
  apply split_step v R IH F x' hA' U₀ hU₀.1 ⟨i, hU₀.2.1⟩ (fun h => hU₀.2.2 (h ▸ hj))
  rw [hsum']
  have : slack v F x U₀ = ε := hU₀ε
  simp only [slack] at this
  simp only [hU₀.2.1, hU₀.2.2, if_true, if_false, sub_zero, mul_one]
  linarith

theorem weber : ∀ (n : ℕ) (R : Finset ι), R.card = n → ∀ (F : Finset ι) (x : ι → ℚ),
    Adm v F R x → x ∈ convexHull ℚ (Gset v F R) := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ihn =>
  intro R hR F x hx
  have IH : ∀ R' : Finset ι, R'.card < R.card → ∀ F x, Adm v F R' x →
      x ∈ convexHull ℚ (Gset v F R') := fun R' h F x hx => ihn R'.card (hR ▸ h) R' rfl F x hx
  rcases Nat.lt_or_ge R.card 2 with hlt | hge
  · -- |R| ≤ 1
    apply subset_convexHull
    rcases Nat.lt_or_ge R.card 1 with h0 | h1
    · have hR0 : R = ∅ := card_eq_zero.1 (by omega : R.card = 0)
      refine ⟨[], List.nodup_nil, by simp [hR0], ?_⟩
      funext k; simp [hx.1 k (by simp [hR0])]
    · obtain ⟨a, ha⟩ := card_eq_one.1 (by omega : R.card = 1)
      refine ⟨[a], List.nodup_singleton a, by simp [ha], ?_⟩
      have h3 := hx.2.2
      simp only [ha, sum_singleton] at h3
      funext k
      simp only [greedy_cons, greedy_nil, add_zero]
      by_cases hk : k = a
      · subst hk; simp [h3, union_comm, ← insert_eq]
      · simp [Pi.single_apply, hk, hx.1 k (by simp [ha, hk])]
  · by_cases hT : ∃ U ⊆ R, U.Nonempty ∧ U ≠ R ∧ ∑ j ∈ U, x j = v (F ∪ U) - v F
    · obtain ⟨U, hU, hU0, hUR, ht⟩ := hT
      exact split_step v R IH F x hx U hU hU0 hUR ht
    · push Not at hT
      have hnt : ∀ U ⊆ R, U.Nonempty → U ≠ R → ∑ j ∈ U, x j < v (F ∪ U) - v F :=
        fun U hU h0 h1 => lt_of_le_of_ne (hx.2.1 U hU) (hT U hU h0 h1)
      obtain ⟨i, hi, j, hj, hij⟩ := one_lt_card.1 (by omega : 1 < R.card)
      obtain ⟨ε₁, hε₁, h₁⟩ := perturb v R IH F x hx hnt i j hi hj hij
      obtain ⟨ε₂, hε₂, h₂⟩ := perturb v R IH F x hx hnt j i hj hi hij.symm
      have hconv := convex_convexHull ℚ (Gset v F R) h₁ h₂
        (div_nonneg hε₂.le (by linarith) : 0 ≤ ε₂ / (ε₁ + ε₂))
        (div_nonneg hε₁.le (by linarith) : 0 ≤ ε₁ / (ε₁ + ε₂))
        (by field_simp; ring)
      convert hconv using 1
      funext k
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, dlt]
      field_simp
      split_ifs <;> ring

end Weber

end FTAbelian

/-!
# Snake paths in Cayley graphs of finite abelian groups

A path is a start vertex plus a list of steps. `verts a ds` lists its vertices. The snake of `ds`
along `s` concatenates `r` translated copies of the path, alternately reversed, joined by `s`-steps.
-/

namespace FTAbelian

section Snake
variable {A : Type} [AddCommGroup A] [DecidableEq A]

/-- vertices of the path starting at `a` with steps `ds` -/
def verts : A → List A → List A
  | a, [] => [a]
  | a, d :: ds => a :: verts (a + d) ds

@[simp] lemma verts_nil (a : A) : verts a [] = [a] := rfl
@[simp] lemma verts_cons (a d : A) (ds : List A) : verts a (d :: ds) = a :: verts (a + d) ds := rfl

lemma verts_add (a c : A) (ds : List A) : verts (a + c) ds = (verts a ds).map (· + c) := by
  induction ds generalizing a with
  | nil => simp
  | cons d ds ih =>
    simp only [verts_cons, List.map_cons]
    rw [add_right_comm, ih]

lemma verts_shift (c : A) (ds : List A) : verts c ds = (verts 0 ds).map (· + c) := by
  simpa using verts_add 0 c ds

lemma verts_append (a s : A) (ds₁ ds₂ : List A) :
    verts a (ds₁ ++ s :: ds₂) = verts a ds₁ ++ verts (a + ds₁.sum + s) ds₂ := by
  induction ds₁ generalizing a with
  | nil => simp
  | cons d ds ih => simp [ih, add_assoc]

/-- reversed step list -/
def rev (ds : List A) : List A := (ds.map (fun x => -x)).reverse

lemma rev_cons (d : A) (ds : List A) : rev (d :: ds) = rev ds ++ [-d] := by
  simp [rev]

lemma sum_rev (ds : List A) : (rev ds).sum = -ds.sum := by
  induction ds with
  | nil => simp [rev]
  | cons d ds ih => rw [rev_cons, List.sum_append, ih]; simp [add_comm]

lemma verts_rev (a : A) (ds : List A) : verts (a + ds.sum) (rev ds) = (verts a ds).reverse := by
  induction ds generalizing a with
  | nil => simp [rev]
  | cons d ds ih =>
    rw [rev_cons, show (rev ds ++ [-d]) = rev ds ++ (-d) :: [] from rfl, verts_append, verts_nil,
      List.sum_cons, ← add_assoc, ih, sum_rev, verts_cons, List.reverse_cons]
    congr 2
    abel

/-- the snake with `t + 1` blocks -/
def snk (ds : List A) (s : A) : ℕ → List A
  | 0 => ds
  | t + 1 => snk ds s t ++ s :: (if Even (t + 1) then ds else rev ds)

lemma sum_snk (ds : List A) (s : A) (t : ℕ) :
    (snk ds s t).sum = (if Even t then ds.sum else 0) + t • s := by
  induction t with
  | zero => simp [snk]
  | succ t ih =>
    rw [snk, List.sum_append, ih, List.sum_cons]
    by_cases ht : Even t
    · have : ¬ Even (t + 1) := by rw [Nat.even_add_one]; exact not_not.2 ht
      simp only [ht, this, if_true, if_false, sum_rev, succ_nsmul]; abel
    · have : Even (t + 1) := by rw [Nat.even_add_one]; exact ht
      simp only [ht, this, if_true, if_false, succ_nsmul]; abel

/-- block `i` of the snake (as vertices) -/
def blk (V : List A) (s : A) (i : ℕ) : List A :=
  (if Even i then V else V.reverse).map (· + i • s)

lemma verts_snk (ds : List A) (s : A) (t : ℕ) :
    verts 0 (snk ds s t) = (List.range (t + 1)).flatMap (blk (verts 0 ds) s) := by
  induction t with
  | zero => simp [snk, blk]
  | succ t ih =>
    rw [snk, verts_append, ih, sum_snk,
      show List.range (t + 1 + 1) = List.range (t + 1) ++ [t + 1] from List.range_succ,
      List.flatMap_append]
    congr 1
    simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil, blk]
    have key := verts_rev (0 : A) ds
    rw [zero_add] at key
    by_cases ht : Even t
    · have h1 : ¬ Even (t + 1) := by rw [Nat.even_add_one]; exact not_not.2 ht
      simp only [ht, h1, if_true, if_false]
      rw [show (0 : A) + (ds.sum + t • s) + s = ds.sum + (t + 1) • s by rw [succ_nsmul]; abel,
        verts_add, key]
    · have h1 : Even (t + 1) := by rw [Nat.even_add_one]; exact ht
      simp only [ht, h1, if_true, if_false]
      rw [show (0 : A) + (0 + t • s) + s = (t + 1) • s by rw [succ_nsmul]; abel,
        verts_shift ((t + 1) • s) ds]

/-- paired step count -/
def pc (d : A) (ds : List A) : ℕ := ds.count d + ds.count (-d)

lemma count_rev (d : A) (ds : List A) : (rev ds).count d = ds.count (-d) := by
  rw [rev, List.count_reverse]
  have := List.count_map_of_injective ds (fun x : A => -x) neg_injective (-d)
  simpa using this

lemma pc_rev (d : A) (ds : List A) : pc d (rev ds) = pc d ds := by
  simp [pc, count_rev, add_comm]

lemma pc_snk (d : A) (ds : List A) (s : A) (t : ℕ) :
    pc d (snk ds s t) = (t + 1) * pc d ds +
      t * ((if s = d then 1 else 0) + (if s = -d then 1 else 0)) := by
  induction t with
  | zero => simp [snk]
  | succ t ih =>
    have hb : pc d (if Even (t + 1) then ds else rev ds) = pc d ds := by
      split_ifs
      · rfl
      · exact pc_rev d ds
    have : pc d (snk ds s t ++ s :: (if Even (t + 1) then ds else rev ds)) =
        pc d (snk ds s t) + pc d (if Even (t + 1) then ds else rev ds) +
          ((if s = d then 1 else 0) + (if s = -d then 1 else 0)) := by
      simp only [pc, List.count_append, List.count_cons, beq_iff_eq]
      split_ifs <;> omega
    rw [snk, this, ih, hb]
    ring

omit [DecidableEq A] in
lemma mem_snk (S : Finset A) (hneg : ∀ x ∈ S, -x ∈ S) (ds : List A) (hds : ∀ x ∈ ds, x ∈ S)
    (s : A) (hs : s ∈ S) (t : ℕ) : ∀ x ∈ snk ds s t, x ∈ S := by
  induction t with
  | zero => simpa [snk] using hds
  | succ t ih =>
    intro x hx
    simp only [snk, List.mem_append, List.mem_cons] at hx
    rcases hx with hx | rfl | hx
    · exact ih x hx
    · exact hs
    · split_ifs at hx
      · exact hds x hx
      · simp only [rev, List.mem_reverse, List.mem_map] at hx
        obtain ⟨y, hy, rfl⟩ := hx
        exact hneg y (hds y hy)

end Snake

end FTAbelian

namespace FTAbelian

section Graph
variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]
  (S : Finset A) (G : SimpleGraph A) (hG : ∀ a b, G.Adj a b ↔ b - a ∈ S)

include hG in
lemma neg_mem_of : ∀ x ∈ S, -x ∈ S := by
  intro x hx
  have h1 : G.Adj 0 x := (hG 0 x).2 (by simpa using hx)
  simpa using (hG x 0).1 h1.symm

include hG in
lemma zero_not_mem_of : (0 : A) ∉ S := by
  intro h
  exact G.irrefl ((hG 0 0).2 (by simpa using h))

/-- the walk with start `a` and steps `ds` -/
def walkOf : (a : A) → (ds : List A) → (∀ x ∈ ds, x ∈ S) → Σ b, G.Walk a b
  | a, [], _ => ⟨a, SimpleGraph.Walk.nil⟩
  | a, d :: ds, h =>
    ⟨(walkOf (a + d) ds (fun x hx => h x (List.mem_cons_of_mem d hx))).1,
      SimpleGraph.Walk.cons ((hG a (a + d)).2 (by simpa using h d (by simp)))
        (walkOf (a + d) ds (fun x hx => h x (List.mem_cons_of_mem d hx))).2⟩

/-- edges of that walk -/
def edgesL : A → List A → List (Sym2 A)
  | _, [] => []
  | a, d :: ds => s(a, a + d) :: edgesL (a + d) ds

lemma walkOf_support (a : A) (ds : List A) (h : ∀ x ∈ ds, x ∈ S) :
    (walkOf S G hG a ds h).2.support = verts a ds := by
  induction ds generalizing a with
  | nil => rfl
  | cons d ds ih => simp [walkOf, ih]

lemma walkOf_edges (a : A) (ds : List A) (h : ∀ x ∈ ds, x ∈ S) :
    (walkOf S G hG a ds h).2.edges = edgesL a ds := by
  induction ds generalizing a with
  | nil => rfl
  | cons d ds ih => simp [walkOf, edgesL, ih]

lemma ind_sym2 (u s d c : A) (hs : s ≠ 0) :
    (if s(c, c + d) = s(u, u + s) then 1 else 0 : ℕ) =
      (if c = u ∧ d = s then 1 else 0) + (if c = u + s ∧ d = -s then 1 else 0) := by
  classical
  by_cases h1 : c = u ∧ d = s
  · have h2 : ¬ (c = u + s ∧ d = -s) := by
      rintro ⟨h3, -⟩
      apply hs
      have h4 : u = u + s := h1.1 ▸ h3
      simpa using h4
    rw [if_pos h1, if_neg h2, if_pos (by rw [h1.1, h1.2])]
  · by_cases h2 : c = u + s ∧ d = -s
    · rw [if_neg h1, if_pos h2, if_pos]
      rw [h2.1, h2.2, add_neg_cancel_right, Sym2.eq_swap]
    · rw [if_neg h1, if_neg h2, if_neg]
      rw [Sym2.eq_iff]
      rintro (⟨h3, h4⟩ | ⟨h3, h4⟩)
      · apply h1
        refine ⟨h3, ?_⟩
        rw [h3] at h4
        exact add_left_cancel h4
      · apply h2
        refine ⟨h3, ?_⟩
        rw [h3] at h4
        rw [eq_neg_iff_add_eq_zero]
        calc d + s = (u + s + d) - u := by abel
          _ = 0 := by rw [h4, sub_self]

lemma sum_count_edgesL (u s : A) (hs : s ≠ 0) (ds : List A) :
    ∑ c : A, (edgesL c ds).count s(u, u + s) = pc s ds := by
  induction ds with
  | nil => simp [edgesL, pc]
  | cons d ds ih =>
    have h1 : ∑ c : A, (edgesL (c + d) ds).count s(u, u + s) =
        ∑ c : A, (edgesL c ds).count s(u, u + s) :=
      Fintype.sum_equiv (Equiv.addRight d) (fun c => (edgesL (c + d) ds).count s(u, u + s))
        (fun c => (edgesL c ds).count s(u, u + s)) (fun c => rfl)
    have h2 : ∑ c : A, (if s(c, c + d) = s(u, u + s) then 1 else 0 : ℕ) =
        (if d = s then 1 else 0) + (if d = -s then 1 else 0) := by
      rw [Finset.sum_congr rfl (fun c _ => ind_sym2 u s d c hs), Finset.sum_add_distrib]
      congr 1
      · by_cases hd : d = s <;> simp [hd]
      · by_cases hd : d = -s <;> simp [hd]
    simp only [edgesL, List.count_cons, beq_iff_eq, Finset.sum_add_distrib, h1, ih, h2]
    simp only [pc, List.count_cons, beq_iff_eq]
    omega

/-- the game: `v(T) = n - n/|⟨T⟩|` -/
noncomputable def vfun (T : Finset A) : ℚ :=
  (Fintype.card A : ℚ) - Fintype.card A / (Nat.card (AddSubgroup.closure (T : Set A)) : ℚ)

/-- invariant of the snake construction -/
def Inv (T : Finset A) (ds : List A) (γ : A → ℚ) : Prop :=
  (∀ x ∈ ds, x ∈ S) ∧ (verts 0 ds).Nodup ∧
    (∀ a, a ∈ verts 0 ds ↔ a ∈ AddSubgroup.closure (T : Set A)) ∧
    ∀ d, (pc d ds : ℚ) * Fintype.card A = (verts 0 ds).length * (γ d + γ (-d))

omit [DecidableEq A] in
lemma card_of_list (H : AddSubgroup A) (l : List A) (hl : l.Nodup) (hm : ∀ a, a ∈ l ↔ a ∈ H) :
    Nat.card H = l.length := by
  classical
  rw [← List.toFinset_card_of_nodup hl]
  have e : H ≃ (l.toFinset : Set A) :=
    Equiv.subtypeEquivRight (fun a => by simp [hm])
  rw [Nat.card_congr e, Nat.card_coe_set_eq, Set.ncard_coe_finset]

omit [DecidableEq A] in
lemma card_le_of_subset (H : AddSubgroup A) (F : Finset A) (hF : ∀ a ∈ F, a ∈ H) :
    F.card ≤ Nat.card H := by
  have h1 : Nat.card (F : Set A) = F.card := by rw [Nat.card_coe_set_eq, Set.ncard_coe_finset]
  rw [← h1]
  exact Nat.card_le_card_of_injective (fun a : (F : Set A) => (⟨a.1, hF a.1 a.2⟩ : H))
    (fun a b h => Subtype.ext (by simpa using congrArg Subtype.val h))

include hG in
lemma inv_step (T : Finset A) (ds : List A) (γ : A → ℚ) (hI : Inv S T ds γ) (s : A)
    (hs : s ∈ S) :
    ∃ ds', Inv S (insert s T) ds' (γ + Pi.single s (vfun (insert s T) - vfun T)) := by
  obtain ⟨hst, hnd, hmem, hcnt⟩ := hI
  obtain ⟨H, hH⟩ : ∃ H, H = AddSubgroup.closure (T : Set A) := ⟨_, rfl⟩
  obtain ⟨K, hK⟩ : ∃ K, K = AddSubgroup.closure (insert s (T : Set A)) := ⟨_, rfl⟩
  obtain ⟨V, hV⟩ : ∃ V, V = verts 0 ds := ⟨_, rfl⟩
  rw [← hV] at hnd hmem hcnt
  rw [← hH] at hmem
  obtain ⟨r, hr⟩ : ∃ r, r = addOrderOf ((s : A ⧸ H)) := ⟨_, rfl⟩
  have hr0 : 0 < r := hr ▸ addOrderOf_pos _
  have hsmulH : ∀ m : ℕ, m • s ∈ H ↔ r ∣ m := by
    intro m
    rw [hr, addOrderOf_dvd_iff_nsmul_eq_zero, ← QuotientAddGroup.mk_nsmul,
      QuotientAddGroup.eq_zero_iff]
  have hHK : H ≤ K := by rw [hH, hK]; exact AddSubgroup.closure_mono (Set.subset_insert _ _)
  have hsK : s ∈ K := by rw [hK]; exact AddSubgroup.subset_closure (Set.mem_insert _ _)
  have hv : verts 0 (snk ds s (r - 1)) = (List.range r).flatMap (blk V s) := by
    rw [verts_snk, Nat.sub_add_cancel hr0, hV]
  have hmemblk : ∀ i a, a ∈ blk V s i ↔ ∃ h ∈ V, a = h + i • s := by
    intro i a
    simp only [blk]
    split_ifs <;> simp [List.mem_map, eq_comm]
  have hnd' : (verts 0 (snk ds s (r - 1))).Nodup := by
    rw [hv, List.nodup_flatMap]
    refine ⟨fun i _ => ?_, ?_⟩
    · simp only [blk]
      split_ifs
      · exact hnd.map (add_left_injective _)
      · exact (List.nodup_reverse.2 hnd).map (add_left_injective _)
    · refine (List.pairwise_lt_range (n := r)).imp_of_mem ?_
      intro i j _ hj hij
      rw [Function.onFun, List.disjoint_left]
      intro a ha hb
      obtain ⟨h1, hh1, rfl⟩ := (hmemblk i a).1 ha
      obtain ⟨h2, hh2, he⟩ := (hmemblk j _).1 hb
      have hj' : j < r := List.mem_range.1 hj
      obtain ⟨k, rfl⟩ : ∃ k, j = i + k := ⟨j - i, by omega⟩
      have hk : k • s ∈ H := by
        rw [add_nsmul] at he
        have : k • s = h1 - h2 := by
          calc k • s = (h2 + (i • s + k • s)) - h2 - i • s := by abel
            _ = (h1 + i • s) - h2 - i • s := by rw [he]
            _ = h1 - h2 := by abel
        rw [this]
        exact H.sub_mem ((hmem h1).1 hh1) ((hmem h2).1 hh2)
      have hdvd := (hsmulH k).1 hk
      have hkpos : 0 < k := by omega
      have := Nat.le_of_dvd hkpos hdvd
      omega
  have hmem' : ∀ a, a ∈ verts 0 (snk ds s (r - 1)) ↔ a ∈ K := by
    intro a
    rw [hv, List.mem_flatMap]
    constructor
    · rintro ⟨i, -, ha⟩
      obtain ⟨h, hh, rfl⟩ := (hmemblk i a).1 ha
      exact K.add_mem (hHK ((hmem h).1 hh)) (K.nsmul_mem hsK i)
    · intro ha
      have hKle : K ≤ (AddSubgroup.zmultiples ((s : A ⧸ H))).comap (QuotientAddGroup.mk' H) := by
        rw [hK, AddSubgroup.closure_le]
        intro x hx
        rcases hx with rfl | hx
        · exact AddSubgroup.mem_zmultiples _
        · simp only [SetLike.mem_coe, AddSubgroup.mem_comap, QuotientAddGroup.mk'_apply]
          rw [(QuotientAddGroup.eq_zero_iff x).2 (hH ▸ AddSubgroup.subset_closure hx)]
          exact zero_mem _
      have h1 := hKle ha
      rw [AddSubgroup.mem_comap, QuotientAddGroup.mk'_apply, AddSubgroup.mem_zmultiples_iff] at h1
      obtain ⟨m, hm⟩ := h1
      have hm0 : 0 ≤ m % (r : ℤ) := Int.emod_nonneg m (by exact_mod_cast hr0.ne')
      have hm1 : m % (r : ℤ) < r := Int.emod_lt_of_pos m (by exact_mod_cast hr0)
      obtain ⟨i, hi⟩ : ∃ i : ℕ, (i : ℤ) = m % (r : ℤ) := ⟨_, Int.toNat_of_nonneg hm0⟩
      have hir : i < r := by omega
      have hq : ((a - i • s : A) : A ⧸ H) = 0 := by
        rw [QuotientAddGroup.mk_sub, QuotientAddGroup.mk_nsmul, ← natCast_zsmul, hi, hr,
          mod_addOrderOf_zsmul, hm, sub_self]
      exact ⟨i, List.mem_range.2 hir,
        (hmemblk i a).2 ⟨a - i • s, (hmem _).2 ((QuotientAddGroup.eq_zero_iff _).1 hq), by abel⟩⟩
  have hlen : (verts 0 (snk ds s (r - 1))).length = r * V.length := by
    rw [hv, List.length_flatMap]
    have : ∀ i, (blk V s i).length = V.length := by
      intro i; simp only [blk]; split_ifs <;> simp
    simp only [this, List.map_const', List.length_range, List.sum_replicate, smul_eq_mul]
  have hcH : (Nat.card H : ℚ) = V.length := by exact_mod_cast card_of_list H V hnd hmem
  have hcK : (Nat.card K : ℚ) = r * V.length := by
    have : Nat.card K = r * V.length := by rw [card_of_list K _ hnd' hmem', hlen]
    exact_mod_cast this
  have hvK : vfun (insert s T) = (Fintype.card A : ℚ) - Fintype.card A / (r * V.length) := by
    rw [vfun, Finset.coe_insert, ← hK, hcK]
  have hvH : vfun T = (Fintype.card A : ℚ) - Fintype.card A / V.length := by
    rw [vfun, ← hH, hcH]
  refine ⟨snk ds s (r - 1), mem_snk S (neg_mem_of S G hG) ds hst s hs (r - 1), hnd',
    fun a => by rw [hmem', hK, Finset.coe_insert], ?_⟩
  intro d
  have hpc := pc_snk d ds s (r - 1)
  rw [Nat.sub_add_cancel hr0] at hpc
  have hc := hcnt d
  have hL : (0 : ℚ) < V.length := by
    have : (0 : A) ∈ V := by rw [hV]; cases ds <;> simp
    exact_mod_cast List.length_pos_of_mem this
  have hrq : (0 : ℚ) < r := by exact_mod_cast hr0
  rw [hpc, hlen, hvK, hvH]
  simp only [Pi.add_apply, Pi.single_apply]
  have hi1 : (if s = d then (1 : ℚ) else 0) = if d = s then 1 else 0 := by
    by_cases h : d = s
    · simp [h]
    · simp [h, Ne.symm h]
  have hi2 : (if s = -d then (1 : ℚ) else 0) = if -d = s then 1 else 0 := by
    by_cases h : -d = s
    · simp [h]
    · simp [h, Ne.symm h]
  push_cast [Nat.cast_sub (Nat.one_le_iff_ne_zero.2 hr0.ne')]
  have hcc : (r : ℚ) * V.length * ((Fintype.card A : ℚ) - Fintype.card A / (r * V.length) -
      ((Fintype.card A : ℚ) - Fintype.card A / V.length)) = r * Fintype.card A - Fintype.card A := by
    field_simp
    ring
  generalize ((Fintype.card A : ℚ) - Fintype.card A / (r * V.length) -
      ((Fintype.card A : ℚ) - Fintype.card A / V.length)) = c at hcc ⊢
  rw [hi1, hi2]
  have hs1 : (if d = s then c else 0) = c * (if d = s then 1 else 0) := by split_ifs <;> ring
  have hs2 : (if -d = s then c else 0) = c * (if -d = s then 1 else 0) := by split_ifs <;> ring
  rw [hs1, hs2]
  generalize (if d = s then (1 : ℚ) else 0) = I1
  generalize (if -d = s then (1 : ℚ) else 0) = I2
  linear_combination (r : ℚ) * hc - (I1 + I2) * hcc

include hG in
lemma inv_list (L : List A) (hL : ∀ x ∈ L, x ∈ S) : ∀ (T : Finset A) (ds : List A) (γ : A → ℚ),
    Inv S T ds γ → ∃ ds', Inv S (T ∪ L.toFinset) ds' (γ + greedy vfun T L) := by
  induction L with
  | nil => intro T ds γ h; exact ⟨ds, by simpa using h⟩
  | cons a L ih =>
    intro T ds γ h
    obtain ⟨ds1, h1⟩ := inv_step S G hG T ds γ h a (hL a (by simp))
    obtain ⟨ds2, h2⟩ := ih (fun x hx => hL x (by simp [hx])) (insert a T) ds1 _ h1
    refine ⟨ds2, ?_⟩
    rw [greedy_cons, ← add_assoc,
      show T ∪ (a :: L).toFinset = insert a T ∪ L.toFinset by
        ext; simp only [Finset.mem_union, Finset.mem_insert, List.toFinset_cons]; tauto]
    exact h2

lemma inv_init : Inv S ∅ [] 0 := by
  refine ⟨by simp, by simp, fun a => ?_, fun d => by simp [pc]⟩
  simp [AddSubgroup.closure_empty, AddSubgroup.mem_bot, eq_comm]

omit [DecidableEq A] in
lemma S_nonempty (hgen : AddSubgroup.closure (S : Set A) = ⊤) (hn : 2 ≤ Fintype.card A) :
    S.Nonempty := by
  have : Nontrivial A := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨a, ha⟩ := exists_ne (0 : A)
  by_contra hS
  rw [Finset.not_nonempty_iff_eq_empty] at hS
  have h1 : a ∈ AddSubgroup.closure (S : Set A) := by rw [hgen]; exact AddSubgroup.mem_top a
  rw [hS, Finset.coe_empty, AddSubgroup.closure_empty, AddSubgroup.mem_bot] at h1
  exact ha h1

include hG in
lemma adm_x (hgen : AddSubgroup.closure (S : Set A) = ⊤) (hn : 2 ≤ Fintype.card A) :
    Adm vfun ∅ S (fun s => if s ∈ S then ((Fintype.card A : ℚ) - 1) / S.card else 0) := by
  have hv0 : vfun (∅ : Finset A) = 0 := by
    simp [vfun, AddSubgroup.closure_empty, AddSubgroup.card_bot]
  have hσ : (0 : ℚ) < S.card := by exact_mod_cast (S_nonempty S hgen hn).card_pos
  have hn' : (2 : ℚ) ≤ Fintype.card A := by exact_mod_cast hn
  refine ⟨fun j hj => by simp [hj], fun U hU => ?_, ?_⟩
  · rw [Finset.empty_union, hv0, sub_zero,
      Finset.sum_congr rfl (fun j hj => if_pos (hU hj)), Finset.sum_const, nsmul_eq_mul]
    by_cases htop : AddSubgroup.closure (U : Set A) = ⊤
    · have hvU : vfun U = (Fintype.card A : ℚ) - 1 := by
        rw [vfun, htop, AddSubgroup.card_top, Nat.card_eq_fintype_card]
        have : (Fintype.card A : ℚ) ≠ 0 := by positivity
        field_simp
      rw [hvU]
      have hUS : (U.card : ℚ) ≤ S.card := by exact_mod_cast Finset.card_le_card hU
      rw [mul_div_assoc', div_le_iff₀ hσ]
      nlinarith
    · have hUS : U.card + 1 ≤ S.card := by
        have hne : U ≠ S := fun h => htop (h ▸ hgen)
        have := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.2 ⟨hU, hne⟩)
        omega
      have hUh : U.card + 1 ≤ Nat.card (AddSubgroup.closure (U : Set A)) := by
        have h0U : (0 : A) ∉ U := fun h => zero_not_mem_of S G hG (hU h)
        have := card_le_of_subset (AddSubgroup.closure (U : Set A)) (insert 0 U) (by
          intro a ha
          rcases Finset.mem_insert.1 ha with rfl | ha
          · exact zero_mem _
          · exact AddSubgroup.subset_closure ha)
        rwa [Finset.card_insert_of_notMem h0U] at this
      rw [vfun]
      generalize Nat.card (AddSubgroup.closure (U : Set A)) = h at hUh
      have hσ' : (U.card : ℚ) + 1 ≤ S.card := by exact_mod_cast hUS
      have hh' : (U.card : ℚ) + 1 ≤ h := by exact_mod_cast hUh
      have hu : (0 : ℚ) ≤ U.card := by positivity
      have hh : (0 : ℚ) < h := by linarith
      rw [show (Fintype.card A : ℚ) - Fintype.card A / h = Fintype.card A * (h - 1) / h by
        field_simp, mul_div_assoc', div_le_div_iff₀ hσ hh]
      nlinarith [mul_le_mul_of_nonneg_left hσ'
          (by nlinarith : (0 : ℚ) ≤ Fintype.card A * (h - 1)),
        mul_nonneg hu hh.le,
        mul_nonneg (by linarith : (0 : ℚ) ≤ Fintype.card A) (by linarith : (0 : ℚ) ≤ h - U.card - 1)]
  · rw [Finset.empty_union, hv0, sub_zero, Finset.sum_congr rfl (fun j hj => if_pos hj),
      Finset.sum_const, nsmul_eq_mul, vfun, hgen, AddSubgroup.card_top, Nat.card_eq_fintype_card]
    have : (Fintype.card A : ℚ) ≠ 0 := by positivity
    field_simp

include hG in
/-- **Fair Traversal for Cayley graphs of finite abelian groups.** If `G` is the Cayley graph
`a ~ b ↔ b - a ∈ S` of a finite abelian group `A` with generating set `S` and `|A| ≥ 2`, then
there is a nonempty finite family of Hamiltonian paths covering every edge exactly `k ≥ 1` times.
The conclusion is literally that of `OMA.S_gillibert_fair_traversal.main`. -/
theorem fair_traversal_cayley (hgen : AddSubgroup.closure (S : Set A) = ⊤)
    (hn : 2 ≤ Fintype.card A) :
    ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
      ∃ (a b : Fin r → A) (P : ∀ i, G.Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  classical
  have hx := weber vfun S.card S rfl ∅ _ (adm_x S G hG hgen hn)
  obtain ⟨ι, hιf, w, z, hw0, hw1, hz, hsum⟩ := mem_convexHull_iff_exists_fintype.1 hx
  have hz' : ∀ i, ∃ L : List A, L.Nodup ∧ L.toFinset = S ∧ z i = greedy vfun ∅ L := hz
  choose L hLn hLS hLz using hz'
  have hLmem : ∀ i, ∀ x ∈ L i, x ∈ S := fun i x hx => by
    rw [← hLS i]; exact List.mem_toFinset.2 hx
  have hds : ∀ i, ∃ ds, Inv S (∅ ∪ (L i).toFinset) ds (0 + greedy vfun ∅ (L i)) :=
    fun i => inv_list S G hG (L i) (hLmem i) ∅ [] 0 (inv_init S)
  choose ds hds using hds
  have hInv : ∀ i, Inv S S (ds i) (z i) := by
    intro i; have := hds i; rw [Finset.empty_union, hLS i, zero_add, ← hLz i] at this; exact this
  have hall : ∀ i a, a ∈ verts 0 (ds i) := fun i a =>
    ((hInv i).2.2.1 a).2 (by rw [hgen]; exact AddSubgroup.mem_top a)
  have hlen : ∀ i, (verts 0 (ds i)).length = Fintype.card A := by
    intro i
    rw [← card_of_list ⊤ _ (hInv i).2.1 (fun a => ⟨fun _ => AddSubgroup.mem_top a,
      fun _ => hall i a⟩), AddSubgroup.card_top, Nat.card_eq_fintype_card]
  have hnpos : (0 : ℚ) < Fintype.card A := by exact_mod_cast (by omega : 0 < Fintype.card A)
  have hpc : ∀ i d, (pc d (ds i) : ℚ) = z i d + z i (-d) := by
    intro i d
    have := (hInv i).2.2.2 d
    rw [hlen i] at this
    have h2 : (Fintype.card A : ℚ) ≠ 0 := hnpos.ne'
    field_simp at this
    linarith
  -- clear denominators
  set D : ℕ := ∏ i, (w i).den with hD
  have hDpos : 0 < D := Finset.prod_pos (fun i _ => (w i).den_pos)
  set m : ι → ℕ := fun i => D / (w i).den * (w i).num.toNat with hmdef
  have hm : ∀ i, (m i : ℚ) = D * w i := by
    intro i
    have hdvd : (w i).den ∣ D := Finset.dvd_prod_of_mem _ (Finset.mem_univ i)
    have hnum : (0 : ℤ) ≤ (w i).num := Rat.num_nonneg.2 (hw0 i)
    have h1 : ((w i).num.toNat : ℚ) = ((w i).num : ℚ) := by
      exact_mod_cast congrArg (Int.cast : ℤ → ℚ) (Int.toNat_of_nonneg hnum)
    have hden : ((w i).den : ℚ) ≠ 0 := by exact_mod_cast (w i).den_ne_zero
    simp only [hmdef]
    rw [Nat.cast_mul, Nat.cast_div hdvd hden, h1]
    conv_rhs => rw [← Rat.num_div_den (w i)]
    field_simp
  -- the family
  let J := Σ i : ι, Fin (m i) × A
  let eqv := Fintype.equivFin J
  let W : (j : J) → Σ b, G.Walk j.2.2 b := fun j => walkOf S G hG j.2.2 (ds j.1) (hInv j.1).1
  have hWsupp : ∀ j, (W j).2.support = (verts 0 (ds j.1)).map (· + j.2.2) := by
    intro j; simp only [W]; rw [walkOf_support, verts_shift]
  have hWnd : ∀ j, (W j).2.support.Nodup := by
    intro j; rw [hWsupp]; exact (hInv j.1).2.1.map (add_left_injective _)
  have hWham : ∀ j, (W j).2.IsHamiltonian := by
    intro j a
    apply List.count_eq_one_of_mem (hWnd j)
    rw [hWsupp, List.mem_map]
    exact ⟨a - j.2.2, hall _ _, by abel⟩
  have hWend : ∀ j e, (if e ∈ (W j).2.edges then 1 else 0 : ℕ) =
      (edgesL j.2.2 (ds j.1)).count e := by
    intro j e
    have hnd := (SimpleGraph.Walk.IsPath.mk' (hWnd j)).isTrail.edges_nodup
    have hWe : (W j).2.edges = edgesL j.2.2 (ds j.1) := walkOf_edges S G hG _ _ _
    rw [← hWe]
    split_ifs with h
    · exact (List.count_eq_one_of_mem hnd h).symm
    · exact (List.count_eq_zero_of_not_mem h).symm
  have hn' : (2 : ℚ) ≤ Fintype.card A := by exact_mod_cast hn
  have hcnt : ∀ u s : A, s ∈ S →
      ((Finset.univ.filter fun t : Fin (Fintype.card J) =>
          s(u, u + s) ∈ (W (eqv.symm t)).2.edges).card : ℚ)
        = 2 * D * ((Fintype.card A : ℚ) - 1) / S.card := by
    intro u s hs
    have hs0 : s ≠ 0 := fun h => zero_not_mem_of S G hG (h ▸ hs)
    rw [Finset.card_filter,
      Equiv.sum_comp eqv.symm (fun j => if s(u, u + s) ∈ (W j).2.edges then 1 else 0)]
    simp only [hWend]
    rw [Fintype.sum_sigma]
    simp only [Fintype.sum_prod_type, sum_count_edgesL u s hs0, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, smul_eq_mul]
    push_cast
    simp only [hpc, hm]
    have h1 := congrFun hsum s
    have h2 := congrFun hsum (-s)
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at h1 h2
    rw [if_pos hs] at h1
    rw [if_pos (neg_mem_of S G hG s hs)] at h2
    rw [show (∑ i, (D : ℚ) * w i * (z i s + z i (-s))) =
        D * (∑ i, w i * z i s) + D * (∑ i, w i * z i (-s)) by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun i _ => by ring), h1, h2]
    ring
  obtain ⟨s0, hs0⟩ := S_nonempty S hgen hn
  obtain ⟨k, hk⟩ : ∃ k, k = (Finset.univ.filter fun t : Fin (Fintype.card J) =>
      s((0 : A), 0 + s0) ∈ (W (eqv.symm t)).2.edges).card := ⟨_, rfl⟩
  have hkq : (k : ℚ) = 2 * D * ((Fintype.card A : ℚ) - 1) / S.card := by
    rw [hk]; exact hcnt 0 s0 hs0
  have hkpos : 0 < k := by
    have hσ : (0 : ℚ) < S.card := by exact_mod_cast (S_nonempty S hgen hn).card_pos
    have hD' : (0 : ℚ) < D := by exact_mod_cast hDpos
    have h3 : (0 : ℚ) < (Fintype.card A : ℚ) - 1 := by linarith
    have : (0 : ℚ) < k := by
      rw [hkq]; exact div_pos (mul_pos (mul_pos two_pos hD') h3) hσ
    exact_mod_cast this
  have hkr : k ≤ Fintype.card J := by
    rw [hk]
    exact (Finset.card_filter_le _ _).trans (by simp)
  refine ⟨Fintype.card J, k, lt_of_lt_of_le hkpos hkr, hkpos,
    fun t => (eqv.symm t).2.2, fun t => (W (eqv.symm t)).1, fun t => (W (eqv.symm t)).2,
    fun t => hWham _, ?_⟩
  intro e he
  revert he
  refine Sym2.ind (fun a b => ?_) e
  intro he
  rw [SimpleGraph.mem_edgeSet, hG] at he
  have hb : s(a, b) = s(a, a + (b - a)) := by congr 1; abel
  rw [hb]
  exact_mod_cast (hcnt a (b - a) he).trans hkq.symm

end Graph

end FTAbelian

namespace FTAbelian

section Extra
variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]
  (S : Finset A) (G : SimpleGraph A) (hG : ∀ a b, G.Adj a b ↔ b - a ∈ S)

include hG in
lemma closure_eq_top_of_connected (hc : G.Connected) :
    AddSubgroup.closure (S : Set A) = ⊤ := by
  rw [eq_top_iff]
  intro a _
  obtain ⟨p⟩ := hc.preconnected 0 a
  suffices h : ∀ u v (p : G.Walk u v), u ∈ AddSubgroup.closure (S : Set A) →
      v ∈ AddSubgroup.closure (S : Set A) from h 0 a p (zero_mem _)
  intro u v p
  induction p with
  | nil => exact id
  | @cons u v w h p ih =>
    intro hu
    apply ih
    have hs := (hG u v).1 h
    rw [show v = u + (v - u) by abel]
    exact add_mem hu (AddSubgroup.subset_closure hs)

include hG in
/-- The same theorem with connectivity as hypothesis (the form of the Left to Solve statement). -/
theorem fair_traversal_cayley_of_connected (hc : G.Connected) (hn : 2 ≤ Fintype.card A) :
    ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
      ∃ (a b : Fin r → A) (P : ∀ i, G.Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k :=
  fair_traversal_cayley S G hG (closure_eq_top_of_connected S G hG hc) hn


/-- **Fair Traversal for every connected graph with a regular abelian group of automorphisms**,
given as a labelling `e : V ≃ A` of the vertices by a finite abelian group with
`G.Adj u v ↔ e v - e u ∈ S`. The conclusion is literally that of the Left to Solve statement
`OMA.S_gillibert_fair_traversal.main` for this `G`. -/
theorem fair_traversal_of_abelian_labelling {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (e : V ≃ A)
    (S : Finset A) (hG : ∀ u v, G.Adj u v ↔ e v - e u ∈ S) (hc : G.Connected)
    (hn : 2 ≤ Fintype.card V) :
    ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
      ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e' ∈ G.edgeSet, (Finset.univ.filter fun i => e' ∈ (P i).edges).card = k := by
  classical
  let G' : SimpleGraph A := G.comap e.symm
  have hG' : ∀ a b, G'.Adj a b ↔ b - a ∈ S := by
    intro a b
    simp only [G', SimpleGraph.comap_adj, hG, Equiv.apply_symm_apply]
  let φ : G' ≃g G := { toEquiv := e.symm, map_rel_iff' := by intro a b; rfl }
  have hc' : G'.Connected := φ.connected_iff.2 hc
  have hn' : 2 ≤ Fintype.card A := by rwa [← Fintype.card_congr e]
  obtain ⟨r, k, hr, hk, a, b, P, hP, hcnt⟩ :=
    fair_traversal_cayley_of_connected S G' hG' hc' hn'
  refine ⟨r, k, hr, hk, fun i => φ (a i), fun i => φ (b i),
    fun i => (P i).map φ.toHom, fun i => (hP i).map φ.toHom φ.bijective, ?_⟩
  intro e' he'
  have he'' : Sym2.map φ.symm e' ∈ G'.edgeSet :=
    (SimpleGraph.Iso.map_mem_edgeSet_iff φ.symm).2 he'
  rw [← hcnt _ he'']
  congr 1
  ext i
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, SimpleGraph.Walk.edges_map]
  have hinj : Function.Injective (Sym2.map (φ.toHom : A → V)) := Sym2.map.injective φ.injective
  have hback : Sym2.map (φ.toHom : A → V) (Sym2.map φ.symm e') = e' := by
    rw [Sym2.map_map]
    have hid : ((φ.toHom : A → V) ∘ φ.symm) = id := by funext x; simp
    rw [hid, Sym2.map_id]
    rfl
  conv_lhs => rw [← hback]
  exact List.mem_map_of_injective hinj

/-- The vertex-transitivity notion of the Left to Solve statement (copied verbatim). -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

/-- Graphs with an abelian labelling are vertex-transitive (translations), so the class of
`main_abelian_cayley` lies inside the hypotheses of the Left to Solve statement. -/
lemma isVertexTransitive_of_labelling {V : Type} (G : SimpleGraph V) (A : Type) [AddCommGroup A]
    (e : V ≃ A) (S : Finset A) (hG : ∀ u v, G.Adj u v ↔ e v - e u ∈ S) : IsVertexTransitive G := by
  intro u v
  let τ : V ≃ V := (e.trans (Equiv.addRight (e v - e u))).trans e.symm
  refine ⟨{ toEquiv := τ, map_rel_iff' := ?_ }, ?_⟩
  · intro a b
    simp only [τ, Equiv.trans_apply, Equiv.coe_addRight, Equiv.apply_symm_apply, hG]
    rw [show e b + (e v - e u) - (e a + (e v - e u)) = e b - e a by abel]
  · simp [τ]

/-- **The Left to Solve statement of Fair Traversal (`gillibert-fair-traversal`, PR #339),
restricted to graphs that admit a regular abelian group of automorphisms** (equivalently, Cayley
graphs of finite abelian groups). Same conclusion, word for word. -/
theorem main_abelian_cayley :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
        (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  intro V _ _ G hc hcay hn
  obtain ⟨A, _, _, _, e, S, hG⟩ := hcay
  exact fair_traversal_of_abelian_labelling G A e S hG hc hn

end Extra

end FTAbelian

#print axioms FTAbelian.main_abelian_cayley
#print axioms FTAbelian.isVertexTransitive_of_labelling

===== FILE Check.lean =====
import FTAbelian

/-!
# Independent check: Fair Traversal for Cayley graphs of finite abelian groups

This file restates, without using any definition from `FTAbelian.lean`, what the proof establishes,
and prints the axioms of every main theorem.

**The conjecture** (Luc Gillibert and GPT 6 Astra, "The Fair Traversal Conjecture", note dated
17 November 2026, https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex):
every connected vertex-transitive graph with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly: there are positive integers `r, k`
and Hamiltonian paths `P_1, …, P_r`, not necessarily distinct, such that every edge lies on exactly `k`
of them.

**The Left to Solve statement** (`statements/gillibert-fair-traversal.lean` in
GuillaumeBAUD-coder/open-math-agents, merged in PR #339, author @Gillibert; checked against upstream
`main` at commit 294c8ce671ef8d963d5a1496d30f42998562ac55) is copied below as `IsVertexTransitive` and
`FairFamily`, character for character except that the conclusion is given a name. Its `main` is

```
theorem main :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  sorry
```

We do **not** prove that statement. We prove it for the graphs that carry an abelian labelling
(equivalently: the Cayley graphs of finite abelian groups; equivalently: the connected graphs with a
vertex-transitive abelian group of automorphisms, see NOTE.md §1).
-/

namespace FTCheck

open SimpleGraph

/-- Copied verbatim from the Left to Solve statement (#339). -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

/-- The conclusion of the Left to Solve statement (#339), verbatim, for a fixed graph `G`. -/
def FairFamily {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) : Prop :=
  ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
    ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
      (∀ i, (P i).IsHamiltonian) ∧
      ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k

/-- The extra hypothesis: the vertices can be labelled by a finite abelian group `A` so that
`u ~ v` iff the label difference lies in a fixed set `S`. -/
def HasAbelianLabelling {V : Type} (G : SimpleGraph V) : Prop :=
  ∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
    (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S

/-! ## 1. The Left to Solve statement, restricted to graphs with an abelian labelling

The hypotheses of #339 are all kept (connected, vertex-transitive, at least two vertices); the
abelian labelling is added. The conclusion is #339's, verbatim. -/

theorem main_339_with_abelian_labelling :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      HasAbelianLabelling G → FairFamily G :=
  fun G hc _ hn hlab => FTAbelian.main_abelian_cayley G hc hlab hn

/-- The vertex-transitivity hypothesis of #339 is redundant here: an abelian labelling already gives
vertex-transitivity (by translations). So the restricted class is a subclass of #339's class. -/
theorem isVertexTransitive_of_hasAbelianLabelling {V : Type} (G : SimpleGraph V)
    (h : HasAbelianLabelling G) : IsVertexTransitive G := by
  obtain ⟨A, _, _, _, e, S, hG⟩ := h
  exact FTAbelian.isVertexTransitive_of_labelling G A e S hG

/-- `FTAbelian.main_abelian_cayley` has exactly this type (checked by the elaborator). -/
example :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → HasAbelianLabelling G → 2 ≤ Fintype.card V → FairFamily G :=
  @FTAbelian.main_abelian_cayley

/-! ## 2. Theorem 1 in the paper's form: `Cay(A, S)` for a finite abelian group

`A` a finite abelian group with `|A| ≥ 2`, `S ⊆ A` with `0 ∉ S`, `S = -S` and `⟨S⟩ = A`. The Cayley
graph `Cay(A, S)` (`a ~ b` iff `b - a ∈ S`) is written out here from scratch. -/

/-- The Cayley graph `Cay(A, S)`. -/
def cay (A : Type) [AddCommGroup A] (S : Finset A) (h0 : (0 : A) ∉ S)
    (hneg : ∀ s ∈ S, -s ∈ S) : SimpleGraph A where
  Adj a b := b - a ∈ S
  symm := ⟨fun a b h => by simpa [neg_sub] using hneg _ h⟩
  loopless := ⟨fun a h => h0 (by simpa using h)⟩

theorem theorem1 (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (S : Finset A)
    (h0 : (0 : A) ∉ S) (hneg : ∀ s ∈ S, -s ∈ S)
    (hgen : AddSubgroup.closure (S : Set A) = ⊤) (hn : 2 ≤ Fintype.card A) :
    FairFamily (cay A S h0 hneg) :=
  FTAbelian.fair_traversal_cayley S (cay A S h0 hneg) (fun _ _ => Iff.rfl) hgen hn

/-! ## 3. Non-vacuity: a concrete instance

The 5-cycle `Cay(ℤ/5, {1, 4})` satisfies every hypothesis, so the theorems are not vacuous. -/

theorem cycle5_fair :
    FairFamily (cay (ZMod 5) {1, 4} (by decide) (by decide)) := by
  refine theorem1 (ZMod 5) {1, 4} (by decide) (by decide) ?_ (by simp)
  rw [eq_top_iff]
  intro x _
  have h1 : (1 : ZMod 5) ∈ AddSubgroup.closure ((({1, 4} : Finset (ZMod 5)) : Set (ZMod 5))) :=
    AddSubgroup.subset_closure (by simp)
  have := AddSubgroup.nsmul_mem _ h1 x.val
  rwa [nsmul_eq_mul, mul_one, ZMod.natCast_zmod_val] at this

end FTCheck

/-! ## Axioms -/

#print axioms FTCheck.main_339_with_abelian_labelling
#print axioms FTCheck.isVertexTransitive_of_hasAbelianLabelling
#print axioms FTCheck.theorem1
#print axioms FTCheck.cycle5_fair
#print axioms FTAbelian.main_abelian_cayley
#print axioms FTAbelian.fair_traversal_cayley
#print axioms FTAbelian.weber

===== FILE BUILD-LOG.txt =====
Build log: Lean v4.33.1 / Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 (the Left to Solve CI pin), from-scratch build
of this package's two modules (.lake/build removed first; Mathlib already compiled), 2026-11-27T19:33Z.
The lake output below is unedited. The 17 warnings are all in FTAbelian.lean and are linter notices (unused simp arguments,
section variables included but unused); none is a proof warning. There is no `declaration uses 'sorry'` line.

$ rm -rf .lake/build && lake build
⚠ [8706/8709] Built FTAbelian (31s)
warning: FTAbelian.lean:191:28: This simp argument is unused:
  union_comm

Hint: Omit it from the simp argument list.
  [apply] simp [h3, ← insert_eq]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:191:40: This simp argument is unused:
  ← insert_eq

Hint: Omit it from the simp argument list.
  [apply] simp [h3, union_comm]

Note: Simp arguments with `←` have the additional effect of removing the other direction from the simp set, even if the simp argument itself is unused. If the hint above does not work, try replacing `←` with `-` to only get that effect and silence this warning.

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:192:14: This simp argument is unused:
  Pi.single_apply

Hint: Omit it from the simp argument list.
  [apply] simp [hk, hx.1 k (by simp [ha, hk])]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:233:8: automatically included section variable(s) unused in theorem `FTAbelian.verts_nil`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:234:8: automatically included section variable(s) unused in theorem `FTAbelian.verts_cons`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:236:0: automatically included section variable(s) unused in theorem `FTAbelian.verts_add`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:246:0: automatically included section variable(s) unused in theorem `FTAbelian.verts_append`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:255:0: automatically included section variable(s) unused in theorem `FTAbelian.rev_cons`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:372:0: automatically included section variable(s) unused in theorem `FTAbelian.neg_mem_of`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:378:0: automatically included section variable(s) unused in theorem `FTAbelian.zero_not_mem_of`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:395:0: automatically included section variable(s) unused in theorem `FTAbelian.walkOf_support`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:401:0: automatically included section variable(s) unused in theorem `FTAbelian.walkOf_edges`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:407:0: automatically included section variable(s) unused in theorem `FTAbelian.ind_sym2`:
  [Fintype A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:465:0: automatically included section variable(s) unused in theorem `FTAbelian.card_of_list`:
  [Fintype A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:625:56: This simp argument is unused:
  eq_comm

Hint: Omit it from the simp argument list.
  [apply] simp [AddSubgroup.closure_empty, AddSubgroup.mem_bot]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:642:43: This simp argument is unused:
  AddSubgroup.card_bot

Hint: Omit it from the simp argument list.
  [apply] simp [vfun, AddSubgroup.closure_empty]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:823:0: automatically included section variable(s) unused in theorem `FTAbelian.closure_eq_top_of_connected`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
info: FTAbelian.lean:927:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: FTAbelian.lean:928:0: 'FTAbelian.isVertexTransitive_of_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [8708/8709] Built Check (15s)
info: Check.lean:118:0: 'FTCheck.main_339_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:119:0: 'FTCheck.isVertexTransitive_of_hasAbelianLabelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:120:0: 'FTCheck.theorem1' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:121:0: 'FTCheck.cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:122:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:123:0: 'FTAbelian.fair_traversal_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:124:0: 'FTAbelian.weber' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (8709 jobs).

$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTAbelian.lean Check.lean
Check.lean:29:  sorry
FTAbelian.lean:907:restricted to graphs that admit a regular abelian group of automorphisms** (equivalently, Cayley
(both matches are inside comments: Check.lean:29 quotes the upstream Left to Solve statement, whose proof is
 'sorry' because the conjecture is open; FTAbelian.lean:907 is the English word 'admit' in a docstring)

$ wc -l FTAbelian.lean Check.lean
     928 FTAbelian.lean
     124 Check.lean
    1052 total

$ shasum -a 256 FTAbelian.lean Check.lean
d4773d490f9a9dc6282b610097ad1a32c4091dcacf69554616f32b19ca883980  FTAbelian.lean
e52f227974d08369770bdf07cf158c3d68cfa7593f334cf8c89a1fa4308466f4  Check.lean

===== FILE lakefile.toml =====
name = "ftabelian"
defaultTargets = ["FTAbelian", "Check"]

# Mathlib is pinned to one commit (the v4.33.1 release, the version used by Left to Solve CI);
# lean-toolchain names the matching Lean.
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "0df444a360eaa60ab8c11dca51a86af692955474"

[[lean_lib]]
name = "FTAbelian"

[[lean_lib]]
name = "Check"

===== FILE lean-toolchain =====
leanprover/lean4:v4.33.1

===== FILE lake-manifest.json =====
{
 "version": "1.2.0",
 "packagesDir": ".lake/packages",
 "packages": [
  {
   "url": "https://github.com/leanprover-community/mathlib4",
   "type": "git",
   "subDir": null,
   "scope": "",
   "rev": "0df444a360eaa60ab8c11dca51a86af692955474",
   "name": "mathlib",
   "manifestFile": "lake-manifest.json",
   "inputRev": "0df444a360eaa60ab8c11dca51a86af692955474",
   "inherited": false,
   "configFile": "lakefile.lean"
  },
  {
   "url": "https://github.com/leanprover-community/plausible",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "b7eb3304aeae834b12dda98993a37f6a41f6f0bb",
   "name": "plausible",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"
  },
  {
   "url": "https://github.com/leanprover-community/LeanSearchClient",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "5f4d51b81cbd3f6b32b156bfad9056621a040404",
   "name": "LeanSearchClient",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"
  },
  {
   "url": "https://github.com/leanprover-community/import-graph",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "16f02aa7642864af59f1ff0e384a015994db9118",
   "name": "importGraph",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"
  },
  {
   "url": "https://github.com/leanprover-community/ProofWidgets4",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "4be2e3d5087eeb272cf5a8853b8f9dd025ef5957",
   "name": "proofwidgets",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.lean"
  },
  {
   "url": "https://github.com/leanprover-community/aesop",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "3448c0bcc5ce01b2d1546e483ec3620e32df3d0e",
   "name": "aesop",
   "manifestFile": "lake-manifest.json",
   "inputRev": "master",
   "inherited": true,
   "configFile": "lakefile.toml"
  },
  {
   "url": "https://github.com/leanprover-community/quote4",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "92c15be17b7caf78c2ad767ec40f89052d908d81",
   "name": "Qq",
   "manifestFile": "lake-manifest.json",
   "inputRev": "master",
   "inherited": true,
   "configFile": "lakefile.toml"
  },
  {
   "url": "https://github.com/leanprover-community/batteries",
   "type": "git",
   "subDir": null,
   "scope": "leanprover-community",
   "rev": "4488d40d070b9700d4d5a6aa342f0d40c31b2a2d",
   "name": "batteries",
   "manifestFile": "lake-manifest.json",
   "inputRev": "main",
   "inherited": true,
   "configFile": "lakefile.toml"
  },
  {
   "url": "https://github.com/leanprover/lean4-cli",
   "type": "git",
   "subDir": null,
   "scope": "leanprover",
   "rev": "6130a47896ce867c6a4a55373441e59e565bad0f",
   "name": "Cli",
   "manifestFile": "lake-manifest.json",
   "inputRev": "v4.33.0",
   "inherited": true,
   "configFile": "lakefile.toml"
  }
 ],
 "name": "ftabelian",
 "lakeDir": ".lake",
 "fixedToolchain": false
}

===== FILE CITATION.cff =====
cff-version: 1.2.0
message: "If you use these results, please cite them as below."
title: "Fair Traversal for abelian Cayley graphs (Lean-checked), and product theorems for Gillibert's vertex-transitive graph conjectures"
authors:
  - family-names: Kao
    given-names: Ming-Chih
    affiliation: Stanford University
type: software
abstract: >-
  Partial results on two open conjectures of Luc Gillibert about finite connected vertex-transitive graphs. Fair
  Traversal: the graph has a nonempty finite multiset of Hamiltonian paths covering every edge equally often.
  Geodesic Deletion: deleting the vertices of any geodesic leaves a connected graph. Theorem 1 (Lean-checked, Lean 4 /
  Mathlib v4.33.1): Fair Traversal holds for every connected Cayley graph of a finite abelian group (equivalently,
  every connected graph with a vertex-transitive abelian automorphism group); the Lean theorem is the Left to Solve
  statement (PR #339) with an abelian-labelling hypothesis in place of vertex-transitivity and the same conclusion.
  Proved on paper only: Theorem 1' (the same when every cyclic subgroup generated by a generator is normal, e.g.
  Dedekind groups); Theorem 2 (Geodesic Deletion, in a strengthened form, is closed under Cartesian products, so it
  holds for Hamming graphs, hypercubes, tori and rook graphs, and a smallest vertex-transitive counterexample is
  Cartesian-prime); Theorem 3 (Fair Traversal is closed under Cartesian products of vertex-transitive graphs). Both
  conjectures remain open. The proof of Theorem 1 combines coset snake Hamiltonian paths that realise every greedy
  vector of v(T) = n - n/|<T>| with Weber's theorem (core in the Weber set, 1988) and translation averaging. Known
  ingredients are credited (Weber 1988; Edmonds 1970; Shapley 1971; Mader 1971; Bermond-Favaron-Maheo 1989;
  Esfahanian 1989). Written by Claude Code agents directed by the author, who is responsible for the work.
version: 1.0.0
date-released: 2026-11-27
license: Apache-2.0
repository-code: "https://github.com/koolkao/gillibert-fair-traversal-abelian"
keywords: [vertex-transitive graphs, Cayley graphs, Hamiltonian paths, Lovász conjecture, geodesics, Cartesian product, Weber set, Lean 4]
references:
  - type: generic
    title: "The Fair Traversal Conjecture; The Geodesic Deletion Conjecture"
    authors: [{family-names: Gillibert, given-names: Luc}, {name: "GPT 6 Astra"}]
    year: 2026
    url: "https://github.com/Gillibert/ConjecturesGillibert"
  - type: data
    title: "Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs"
    authors: [{family-names: Kao, given-names: Ming-Chih}]
    version: 1.2.0
    year: 2026
    doi: 10.5281/zenodo.24598314
  - type: generic
    title: "Probabilistic values for games"
    authors: [{family-names: Weber, given-names: Robert J.}]
    collection-title: "The Shapley Value: Essays in Honor of Lloyd S. Shapley"
    year: 1988
    start: 101
    end: 120
    doi: 10.1017/CBO9780511528446.008
  - type: article
    title: "Minimale n-fach kantenzusammenhängende Graphen"
    authors: [{family-names: Mader, given-names: W.}]
    journal: "Mathematische Annalen"
    volume: 191
    start: 21
    end: 28
    year: 1971
    doi: 10.1007/BF01433466
  - type: article
    title: "Hamiltonian decomposition of Cayley graphs of degree 4"
    authors: [{family-names: Bermond, given-names: J.-C.}, {family-names: Favaron, given-names: O.}, {family-names: Maheo, given-names: M.}]
    journal: "Journal of Combinatorial Theory, Series B"
    volume: 46
    start: 142
    end: 153
    year: 1989
    doi: 10.1016/0095-8956(89)90040-3
  - type: article
    title: "Generalized measures of fault tolerance with application to N-cube networks"
    authors: [{family-names: Esfahanian, given-names: A.-H.}]
    journal: "IEEE Transactions on Computers"
    volume: 38
    start: 1586
    end: 1591
    year: 1989
    doi: 10.1109/12.42131

===== FILE .zenodo.json =====
{
  "title": "Fair Traversal for abelian Cayley graphs (Lean-checked), and product theorems for Gillibert's vertex-transitive graph conjectures",
  "upload_type": "software",
  "version": "1.0.0",
  "creators": [
    {
      "name": "Kao, Ming-Chih",
      "affiliation": "Stanford University"
    }
  ],
  "description": "Partial results on two open conjectures of Luc Gillibert (with GPT 6 Astra, notes of 17 November 2026, github.com/Gillibert/ConjecturesGillibert) about finite connected vertex-transitive graphs. Fair Traversal: every such graph with at least two vertices has a nonempty finite multiset of Hamiltonian paths in which every edge occurs equally often. Geodesic Deletion: for such a graph with at least three vertices, deleting the vertex set of any geodesic leaves a connected graph. Theorem 1 (machine-checked in Lean 4 / Mathlib, Lean v4.33.1, Mathlib 0df444a; axioms propext, Classical.choice and Quot.sound only): Fair Traversal holds for every connected Cayley graph of a finite abelian group, equivalently for every connected graph with a vertex-transitive abelian group of automorphisms. The Lean theorem is the Left to Solve statement of Fair Traversal (PR #339, by Gillibert) with the vertex-transitivity hypothesis replaced by an abelian labelling of the vertices, with the same conclusion word for word; an independent check file restates it and Theorem 1 for an explicitly written Cayley graph, and shows the hypotheses are satisfiable. Proved on paper only: Theorem 1' (the same for Cay(G, S) when every cyclic subgroup generated by an element of S is normal, e.g. Dedekind groups); Theorem 2 (Geodesic Deletion, in a strengthened form GD+, is closed under Cartesian products with an arbitrary connected factor, so it holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs, and a smallest vertex-transitive counterexample is Cartesian-prime); Theorem 3 (Fair Traversal is closed under Cartesian products of vertex-transitive graphs). Both conjectures remain open. The proof of Theorem 1: for every ordering of the generators, a back-and-forth (snake) Hamiltonian path through cosets realises the greedy vector of the set function v(T) = n - n/|<T>|; the uniform vector lies in the anticore of v; by Weber's theorem (core contained in the Weber set, 1988, applied to the dual game) it is a rational convex combination of greedy vectors; averaging the snakes over all translations equalises edge usage. An exact-arithmetic Python check of the construction passes on 1605 small abelian Cayley graphs (labelled generating sets) and 231 random ones. Theorems 1, 1', 2 and 3 are new as far as we searched. Known ingredients are credited: Weber 1988 (Lemma 4; also Edmonds 1970 and Shapley 1971), Mader 1971 (Lemma 3 in substance), Bermond, Favaron and Maheo 1989 (the 4-valent case of Theorem 1 follows from their Hamilton decompositions), Esfahanian 1989 (the hypercube case of Theorem 2 in dimension at least 4 follows). The related counterexamples to Gillibert's Equal Halves conjecture are doi:10.5281/zenodo.24598314. The text, Lean code and scripts were written by Claude Code agents directed by the author; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and Astra 6.2 and Gemini 4 Neon reviewed the work independently. The author is responsible for the work.",
  "license": "Apache-2.0",
  "keywords": [
    "vertex-transitive graphs",
    "Cayley graphs",
    "Hamiltonian paths",
    "Lovász conjecture",
    "geodesics",
    "Cartesian product",
    "Weber set",
    "Lean 4"
  ],
  "related_identifiers": [
    {
      "identifier": "https://github.com/Gillibert/ConjecturesGillibert",
      "relation": "isSupplementTo",
      "scheme": "url"
    },
    {
      "identifier": "10.5281/zenodo.24598314",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1017/CBO9780511528446.008",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1007/BF01433466",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0095-8956(89)90040-3",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1109/12.42131",
      "relation": "references",
      "scheme": "doi"
    }
  ]
}

===== FILE REVIEW-RESPONSES.md =====
# Review responses

Two rounds of review. Every finding is listed with what we did. Full review texts are in `reviews/`, unedited.

## Round 1: referee reviews of the mathematics (27 November 2026)

Reviewers: Fable (claude-fable-5-2), then Astra 6.2 (`codex exec`, read-only) and Gemini 4 Neon (`agy`, plan mode),
independently; neither saw the other's report. Astra and Gemini were given the draft write-up, the Left to Solve
statement (#339) and the statement of our main Lean theorem (`reviews/math-review-prompt.md`).

**Verdicts.** All three: Theorems 1, 1′, 2 and 3 **CORRECT**; Astra and Gemini: the Lean main statement is **faithful**
to #339 plus exactly the abelian-labelling hypothesis (same conclusion; the hypothesis characterises connected
abelian Cayley graphs and implies vertex-transitivity).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 1.1 | Fable | Theorem 1′: the translates g_t were used without being defined. | Fixed before the Astra/Gemini round (NOTE.md §2, Theorem 1′, Lemma 2). |
| 1.2 | Fable | Theorem 2: small fixes. | Applied before the Astra/Gemini round. |
| 1.3 | Astra, Gemini | Lemma 4 is stated for all R ⊆ N ∖ F, but the induction starts at \|R\| = 1. (Theorem 1 uses R = S ≠ ∅, and case (a) never produces an empty set, so the application is unaffected.) | Fixed: NOTE.md §2, Lemma 4 now has the base case \|R\| = 0 (the empty vector is the greedy vector of the empty ordering, coefficient 1), and the proof of Theorem 1 notes S ≠ ∅. The Lean `weber` theorem is proved for every R. |
| 1.4 | Astra | "It fails as stated when some ⟨s⟩ is not normal" is too strong: failure to realise a greedy vector disproves only the extension of Lemma 2, not Fair Traversal (two reflections generating a dihedral group give a cycle, which is fair). The D_24 parity obstruction is reported without an instance. | Agreed. NOTE.md §2 now says only that the proof does not extend, gives Astra's cycle example, and no longer cites the unverified D_24 claim. |
| 1.5 | Astra | The parenthetical "non-Cayley, non-edge-transitive families" after Theorem 3 is too broad: K_2 □ K_2 = C_4 is in the stated product class and is both Cayley and edge-transitive. | Agreed. NOTE.md §4 now names one specific family, Petersen □ C_m (m ≥ 3), as neither edge-transitive nor Cayley, with a proof sketch (following Gemini's argument, §3 of its report), and says explicitly that C_4 = K_2 □ K_2 is both. |
| 1.6 | Gemini | Z_9 ⋊ Z_3 example: a, b and the action are not defined. | Fixed: NOTE.md gives the presentation ⟨a, b \| a^9 = b^3 = 1, bab^{−1} = a^4⟩, the computation (ab)^3 = a^3, and why ⟨a⟩, ⟨ab⟩ are normal and ⟨b⟩ is not. |
| 1.7 | Gemini | Remark on the trivial range: κ ≥ 2(d+1)/3 needs d ≥ 2 (n ≥ 3); attribution to Watkins vs Mader. | Fixed: the remark now says "degree d ≥ 2" and cites both Watkins (1970) and Mader (1970), with DOIs. |
| 1.8 | Astra | Verification scope: the review excerpt ends at `:= by`, so the axiom report could not be checked from it. | Answered by this package: `BUILD-LOG.txt` is a from-scratch build with the `#print axioms` output, and the full proof is included. |
| 1.9 | Gemini | (Observation) v is submodular for every finite group, not only abelian ones. | Noted; not needed. NOTE.md says v is a graphic-matroid rank, which gives submodularity directly. |
| 1.10 | Astra | Leave priority of the three graph results open; Lemma 4 is classical. | Agreed: NOTE.md §7 says "new as far as we searched" for Theorems 1–3 and credits Weber, Edmonds, Shapley and Derks for Lemma 4. |

===== FILE code/ftab.py =====
#!/usr/bin/env python3
"""Lane D (27 Nov 2026): Fair Traversal for Cayley graphs of finite abelian groups.
Constructive check of the proof: snake Hamiltonian paths for every ordering of generator types,
exact (Fraction) decomposition of the target vector into greedy vectors of v(T) = n - n/|<T>|
(tight-set / perturbation induction), translation averaging, and a direct edge-count check."""
import itertools, sys, random
from fractions import Fraction as Fr
from math import lcm

def elements(mods):
    return list(itertools.product(*[range(m) for m in mods]))
def add(a, b, mods): return tuple((x + y) % m for x, y, m in zip(a, b, mods))
def neg(a, mods): return tuple((-x) % m for x, m in zip(a, mods))
def subgroup(gens, mods):
    z = tuple(0 for _ in mods); H = {z}; fr = [z]
    while fr:
        nf = []
        for h in fr:
            for g in gens:
                y = add(h, g, mods)
                if y not in H: H.add(y); nf.append(y)
        fr = nf
    return H

def snake(order, mods):
    """Hamiltonian path of Cay(A, S) built by the snake along the type order; returns vertex list."""
    z = tuple(0 for _ in mods); path = [z]; H = {z}; used = []
    for s in order:
        used.append(s); K = subgroup(used, mods)
        r = len(K) // len(H)
        blocks = []; Q = path
        for t in range(r):
            ts = z
            for _ in range(t): ts = add(ts, s, mods)
            B = Q if t % 2 == 0 else Q[::-1]
            if t % 2 == 1:   # odd block: reverse(Q) translated by t*s
                blocks += [add(q, ts, mods) for q in B]
            else:
                blocks += [add(q, ts, mods) for q in B]
        path = blocks; H = K
    return path

def typ(d, mods): return min(d, neg(d, mods))

def check_path(path, Sset, mods, n):
    assert len(path) == n and len(set(path)) == n
    for a, b in zip(path, path[1:]):
        assert tuple((y - x) % m for x, y, m in zip(a, b, mods)) in Sset

def decompose(F, R, x, v):
    R = list(R)
    if len(R) == 1:
        return [(Fr(1), R)]
    def slack(U): return v(F | set(U)) - v(F) - sum(x[u] for u in U)
    for k in range(1, len(R)):
        for U in itertools.combinations(R, k):
            if slack(U) == 0:
                rest = [r for r in R if r not in U]
                A = decompose(F, U, x, v); B = decompose(F | set(U), rest, x, v)
                return [(a * b, L1 + L2) for a, L1 in A for b, L2 in B]
    i, j = R[0], R[1]
    ep = min(slack(U) for k in range(1, len(R)) for U in itertools.combinations(R, k) if i in U and j not in U)
    em = min(slack(U) for k in range(1, len(R)) for U in itertools.combinations(R, k) if j in U and i not in U)
    assert ep > 0 and em > 0
    x1 = dict(x); x1[i] += ep; x1[j] -= ep
    x2 = dict(x); x2[i] -= em; x2[j] += em
    out = [(c * em / (ep + em), L) for c, L in decompose(F, R, x1, v)]
    out += [(c * ep / (ep + em), L) for c, L in decompose(F, R, x2, v)]
    return out

def run(mods, S):
    A = elements(mods); n = len(A); z = tuple(0 for _ in mods)
    Sset = set(S) | {neg(s, mods) for s in S}; assert z not in Sset
    assert len(subgroup(list(Sset), mods)) == n
    types = sorted({typ(s, mods) for s in Sset})
    w = {t: (1 if t == neg(t, mods) else 2) for t in types}
    Ssz = len(Sset)
    def v(T): return Fr(n) - Fr(n, len(subgroup(list(T), mods))) if T else Fr(0)
    x = {t: Fr((n - 1) * w[t], Ssz) for t in types}
    # anticore check for all T
    for k in range(1, len(types) + 1):
        for T in itertools.combinations(types, k):
            assert sum(x[t] for t in T) <= v(set(T))
    dec = decompose(set(), types, x, v)
    assert sum(c for c, _ in dec) == 1 and all(c >= 0 for c, _ in dec)
    # greedy vector == snake counts; recombination == x
    acc = {t: Fr(0) for t in types}
    paths = []
    for c, L in dec:
        p = snake(L, mods); check_path(p, Sset, mods, n)
        cnt = {t: 0 for t in types}
        for a, b in zip(p, p[1:]):
            cnt[typ(tuple((y - q) % m for q, y, m in zip(a, b, mods)), mods)] += 1
        pref = set(); 
        for t in L:
            g = v(pref | {t}) - v(pref); pref |= {t}
            assert cnt[t] == g, (L, cnt, t, g)
        for t in types: acc[t] += c * cnt[t]
        paths.append((c, p))
    assert acc == x
    # translation averaging with integer multiplicities, direct edge count
    D = lcm(*[c.denominator for c, _ in paths])
    cover = {}
    for c, p in paths:
        mult = int(c * D)
        for a in A:
            for u, y in zip(p, p[1:]):
                e = frozenset((add(u, a, mods), add(y, a, mods)))
                cover[e] = cover.get(e, 0) + mult
    alle = {frozenset((a, add(a, s, mods))) for a in A for s in Sset}
    assert set(cover) == alle
    ks = set(cover.values())
    assert len(ks) == 1
    return n, len(types), len(dec), D * n, ks.pop()

if __name__ == '__main__':
    random.seed(1)
    tests = 0
    for mods in [(5,), (6,), (8,), (12,), (2, 2), (2, 4), (3, 3), (2, 6), (2, 2, 2), (4, 4), (2, 2, 3), (2, 2, 2, 2), (3, 6), (30,), (2, 3, 4)]:
        A = elements(mods); nz = [a for a in A if any(a)]
        for trial in range(25):
            k = random.randint(1, min(4, len(nz)))
            S = random.sample(nz, k)
            Sset = set(S) | {neg(s, mods) for s in S}
            if len(subgroup(list(Sset), mods)) != len(A): continue
            res = run(mods, S); tests += 1
    print("all ok,", tests, "graphs")

===== FILE code/exhaust.py =====
#!/usr/bin/env python3
"""Exhaustive check of Theorem 1 (NOTE.md) on small abelian groups: for every group below and every set T of
generator classes {s, -s} that generates the group, run ftab.run (snake paths, exact greedy decomposition,
translation averaging, direct edge count). Each (group, symmetric generating set) pair is counted once;
isomorphic Cayley graphs are not merged."""
import itertools, sys
from ftab import *
groups = [(m,) for m in range(2, 15)] + [(2, 2), (2, 4), (3, 3), (2, 6), (2, 2, 2), (2, 2, 3), (2, 8), (3, 6)]
tot = 0; maxdec = 0
for mods in groups:
    A = elements(mods); nz = [a for a in A if any(a)]
    types = sorted({typ(a, mods) for a in nz})
    for k in range(1, len(types) + 1):
        for T in itertools.combinations(types, k):
            Sset = set(T) | {neg(s, mods) for s in T}
            if len(subgroup(list(Sset), mods)) != len(A): continue
            r = run(mods, list(T)); tot += 1; maxdec = max(maxdec, r[2])
    print(mods, "done", tot, flush=True)
print("EXHAUSTIVE OK", tot, "connected abelian Cayley graphs (labelled generating sets); max #orderings used", maxdec)

===== FILE code/ftab.out =====
all ok, 231 graphs

===== FILE code/exhaust.out =====
(2,) done 1
(3,) done 2
(4,) done 4
(5,) done 7
(6,) done 12
(7,) done 19
(8,) done 31
(9,) done 45
(10,) done 72
(11,) done 103
(12,) done 157
(13,) done 220
(14,) done 339
(2, 2) done 343
(2, 4) done 363
(3, 3) done 374
(2, 6) done 478
(2, 2, 2) done 570
(2, 2, 3) done 674
(2, 8) done 1130
(3, 6) done 1605
EXHAUSTIVE OK 1605 connected abelian Cayley graphs (labelled generating sets); max #orderings used 183

===== FILE code/run_all.sh =====
#!/bin/sh
# Reproduces code/*.out (Python 3, standard library only). Run from the repository root or from code/.
cd "$(dirname "$0")"
python3 ftab.py > ftab.out
python3 exhaust.py > exhaust.out

===== FILE upstream/statements/gillibert-fair-traversal.lean =====
import Mathlib

/-!
# Fair traversal conjecture (Hamiltonian paths in vertex-transitive graphs)

Source: https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex
Credit: @Gillibert

Every finite connected vertex-transitive graph with at least two vertices admits a nonempty
finite multiset of Hamiltonian paths in which every edge occurs equally often.

Explicit form used here (from the source): there are positive integers `r, k` and Hamiltonian
paths `P 0, …, P (r - 1)`, not necessarily distinct, such that every edge `e` of `G` lies on
exactly `k` of them.

Translation notes:
* The multiset is an indexed family `P : ∀ i : Fin r, G.Walk (a i) (b i)`; repetitions are
  allowed, so this is exactly a finite multiset of Hamiltonian paths.
* `Walk.IsHamiltonian` (Mathlib) means every vertex occurs exactly once in the walk.
* A path and its reverse have the same edges, so orienting each path changes nothing.
* `IsVertexTransitive` is the same definition as `LovaszConjecture.IsVertexTransitive`
  in formal-conjectures. Taking `P 0` recovers `LovaszConjecture.HasHamiltonianPath`.
-/

namespace OMA.S_gillibert_fair_traversal

open SimpleGraph

/-- A graph is vertex-transitive if any vertex can be mapped to any other by an automorphism. -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

theorem main :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  sorry

end OMA.S_gillibert_fair_traversal

===== FILE upstream/statements/gillibert-geodesic-deletion.lean =====
import Mathlib

/-!
# Geodesic deletion conjecture (vertex-transitive graphs)

Source: https://github.com/Gillibert/ConjecturesGillibert/blob/main/geodesic_deletion_conjecture.tex
Credit: @Gillibert

Let `G` be a finite connected vertex-transitive graph with at least three vertices.
For every geodesic `P` of `G`, the induced subgraph `G - V(P)` is connected.

Translation notes:
* A geodesic is a walk `p : G.Walk u v` that is a path and has length `G.dist u v`.
  The source does not exclude the one-vertex geodesic (`u = v`), so it is included. This does
  not change the conjecture: a connected vertex-transitive graph on at least 3 vertices has
  vertex connectivity at least 2 (Watkins 1970: at least 2(d+1)/3 for degree d ≥ 2), so deleting
  a single vertex never disconnects it.
* `G - V(P)` is `G.induce {x | x ∉ p.support}`: every vertex of `P`, endpoints included,
  is deleted.
* Mathlib's `Connected` requires a nonempty vertex type. Under the hypotheses the remaining
  set is never empty: a geodesic through all `n` vertices forces `G` to be the path on `n`
  vertices, which is not vertex-transitive for `n ≥ 3`.
* `IsVertexTransitive` is the same definition as `LovaszConjecture.IsVertexTransitive`
  in formal-conjectures.
-/

namespace OMA.S_gillibert_geodesic_deletion

open SimpleGraph

/-- A graph is vertex-transitive if any vertex can be mapped to any other by an automorphism. -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

theorem main :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  sorry

end OMA.S_gillibert_geodesic_deletion

===== FILE upstream/fair_traversal_conjecture.tex =====
\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[margin=25mm]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{microtype}

\newtheorem{conjecture}{Conjecture}
\newtheorem{proposition}{Proposition}
\theoremstyle{remark}
\newtheorem*{remark}{Remark}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.45em}

\title{The Fair Traversal Conjecture}
\author{Luc Gillibert, GPT 6 Astra}
\date{17/11/2026}

\begin{document}
\maketitle
\vspace{-2em}

All graphs are finite, simple, and undirected. A graph is
\emph{vertex-transitive} if its automorphism group acts transitively on
its vertices. A \emph{Hamiltonian path} visits every vertex exactly
once; the one-vertex path is allowed.

\begin{conjecture}[Fair Traversal]
Every connected vertex-transitive graph with at least two vertices admits
a nonempty finite multiset of Hamiltonian paths in which every edge
occurs equally often.
\end{conjecture}

More explicitly, for every such graph $G=(V,E)$ there exist positive
integers $r,k$ and Hamiltonian paths $P_1,\ldots,P_r$, not necessarily
distinct, such that
\[
  \bigl|\{i\in\{1,\ldots,r\}:e\in E(P_i)\}\bigr|=k
  \qquad\text{for every }e\in E.
\]
Thus complete traversals can be chosen so that no edge is favored.
Writing $n=|V|$ and $m=|E|$, counting edge occurrences gives
$r(n-1)=km$. In particular, choosing an index uniformly from
$\{1,\ldots,r\}$ uses each edge with probability $(n-1)/m$.

\begin{conjecture}[Lov\'asz, Hamiltonian-path formulation]
Every connected vertex-transitive graph has a Hamiltonian path.
\end{conjecture}

\begin{proposition}
The Fair Traversal Conjecture implies Lov\'asz's conjecture.
\end{proposition}

\begin{proof}
Assume the Fair Traversal Conjecture, and let $G$ be a connected
vertex-transitive graph. If $G$ has one vertex, that vertex alone is a
Hamiltonian path. Otherwise, the Fair Traversal Conjecture supplies a
nonempty multiset $\{P_1,\ldots,P_r\}$ of Hamiltonian paths in $G$.
Since $r\geq 1$, the path $P_1$ exists and is a Hamiltonian path in $G$.
This proves Lov\'asz's conjecture.
\end{proof}

\begin{remark}
The implication uses only the nonemptiness of the collection. The
additional demand in Fair Traversal is equal edge usage. For example,
on a cycle with $n\geq 3$ vertices, deleting each edge in turn produces
$n$ Hamiltonian paths, and every edge belongs to exactly $n-1$ of them.
\end{remark}

\end{document}

===== FILE upstream/geodesic_deletion_conjecture.tex =====
\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[margin=25mm]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{microtype}

\newtheorem{conjecture}{Conjecture}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.45em}

\title{The Geodesic Deletion Conjecture}
\author{Luc Gillibert, GPT 6 Astra}
\date{17/11/2026}

\begin{document}
\maketitle
\vspace{-2em}

All graphs in this note are finite, simple, and undirected. A graph is
\emph{vertex-transitive} if, for any two vertices, an automorphism maps
one to the other. A \emph{geodesic} is a shortest path between its
endpoints. We regard a graph consisting of a single vertex as connected.

\begin{conjecture}[Geodesic Deletion]
Let $G$ be a connected vertex-transitive graph with at least three
vertices. For every geodesic $P$ in $G$, the graph
\[
  \boxed{G-V(P)\text{ is connected}.}
\]
\end{conjecture}

Here $G-V(P)$ denotes the induced subgraph on
$V(G)\setminus V(P)$: all vertices of $P$, including both endpoints,
are deleted, together with their incident edges. Thus the conjecture
asserts that \emph{every} shortest route can be removed without
disconnecting the remaining vertices. A path with this property is
called \emph{nonseparating}.

\paragraph{Elementary examples.}
For a cycle $C_n$ with $n\geq 3$, a geodesic occupies a consecutive arc
of length at most $\lfloor n/2\rfloor$. Deleting its vertices leaves a
nonempty path, possibly a single vertex. For a complete graph $K_n$
with $n\geq 3$, a geodesic has at most two vertices, so its deletion
leaves a nonempty complete graph.

\paragraph{Edge-transitivity is insufficient.}
The complete bipartite graph $K_{2,3}$ is edge-transitive. Write its
parts as $\{a,b\}$ and $\{x,y,z\}$. The path $a,x,b$ is a geodesic,
since $a$ and $b$ are nonadjacent and have distance two. Deleting its
vertices leaves the two isolated vertices $y$ and $z$. Hence the
vertex-transitivity hypothesis cannot simply be replaced by
edge-transitivity.

\paragraph{The shortest-path condition is essential.}
In the cube $Q_3$, whose vertices are binary strings of length three
and whose edges join strings differing in exactly one coordinate,
consider the induced path
\[
  000,\ 001,\ 011,\ 111,\ 110.
\]
Its deletion leaves the isolated vertex $010$ and the separate edge
$100\text{--}101$. This path has length four, whereas its endpoints
have distance two. Thus even in a vertex-transitive graph, deleting
an induced path need not leave a connected graph.

\paragraph{Motivation.}
The conjecture links a metric condition on a single path to a global
connectivity property of its complement. Vertex-transitivity alone
does not make all geodesics equivalent under automorphisms, so the
universal quantifier over shortest paths is a substantive requirement.


\end{document}

