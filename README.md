# Fair Traversal for abelian Cayley graphs, product theorems, and degree-4 Geodesic Deletion: partial results on Gillibert's vertex-transitive graph conjectures (partly Lean-checked)

Partial results on two open conjectures of Luc Gillibert about vertex-transitive graphs, **Fair Traversal** and
**Geodesic Deletion**. Both conjectures remain open. The mathematics is in [`NOTE.md`](NOTE.md).

**Version 1.1.0** adds Lean proofs of Theorems 2 and 3, and Theorem 4 (Geodesic Deletion for every connected
4-regular Cayley graph of a finite abelian group, paper proof).

## 1. The conjectures

From Gillibert's notes (with GPT 6 Astra, dated 17 November 2026) in
[github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert). The formal
statements, also by Gillibert, are Left to Solve PRs #339 and #334 (GuillaumeBAUD-coder/open-math-agents; both
opened by @Gillibert and merged on 27 November 2026). All graphs are finite, simple and undirected.

- **Fair Traversal.** Every finite connected vertex-transitive graph with at least two vertices has a nonempty finite
  multiset of Hamiltonian paths in which every edge occurs equally often: there are positive integers r, k and
  Hamiltonian paths P_1, …, P_r (repetitions allowed) such that every edge lies on exactly k of them. This implies
  Lovász's conjecture in its Hamiltonian-path form.
- **Geodesic Deletion.** In a finite connected vertex-transitive graph G with at least three vertices, deleting the vertex
  set of any geodesic (shortest path) leaves a connected graph.

Gillibert's third conjecture, Equal Halves, is false: see our counterexamples,
[koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample)
(doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314)). Gillibert's PR #2 to his repository adds
a note on that counterexample.

## 2. Results

GD+ means: deleting the vertices of any geodesic (one-vertex geodesics included) leaves a connected, nonempty graph.
For connected vertex-transitive graphs with at least 3 vertices it is the same as Geodesic Deletion (`NOTE.md` §3).

| | Statement | Lean | Paper |
|---|---|---|---|
| **Theorem 1** | Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently every such graph with an abelian subgroup of automorphisms acting transitively on the vertices. | **checked**: `FTAbelian.main_abelian_cayley`; `Check.lean`: `main_339_with_abelian_labelling`, `theorem1` | `NOTE.md` §2 |
| **Theorem 1′** | The same for Cay(Γ, S), Γ any finite group, when ⟨s⟩ is normal in Γ for every s ∈ S (e.g. all Dedekind groups, or Z_9 ⋊ Z_3 with a suitable S). | — | §2 |
| **Theorem 2** | If G_1 and G_2 are connected and G_2 has GD+, then G_1 □ G_2 has GD+. No finiteness or vertex-transitivity is needed. | **checked** (new in v1.1): `GDProduct.gdPlus_boxProd`; `Check.lean`: `theorem2` | §3 |
| **Corollary 2.1** | Geodesic Deletion holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs. | Hamming graphs and hypercubes **checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the general families of tori, rook graphs and prisms not stated in Lean (the instance K_3 □ K_3 is, in `Check.lean`) | §3 |
| **Corollary 2.2** | A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime. | — | §3 |
| **Theorem 3** | If G_1 and G_2 are finite vertex-transitive graphs with at least two vertices that are fair, then G_1 □ G_2 is fair. | **checked** (new in v1.1): `FTProduct.ft_boxProd`; `Check.lean`: `theorem3`, `main_339_boxProd` | §4 |
| **Theorem 4** | Every connected 4-regular Cayley graph of a finite abelian group has GD+, so satisfies Geodesic Deletion. | — | §5 (new in v1.1) |

The Lean theorems of Theorems 2 and 3 are stated with Gillibert's own Left to Solve definitions (#334 and #339),
copied verbatim into `Check.lean`. `GDProduct.lean` also contains two #334-shaped versions of Theorem 2,
`geodesicDeletion_boxProd` and `gd_boxProd`; these are **corollaries with extra hypotheses** (finite vertex-transitive
factors, and in `gd_boxProd` the conditional form of #334 for both factors), not the one-sided theorem.

**Proof idea for Theorem 1.** Let v(T) = n − n/|⟨T⟩| for T ⊆ S. For each ordering of S, a back-and-forth
("snake") Hamiltonian path through the cosets of the growing subgroups uses each generator class {s, −s} exactly
as often as the greedy (marginal) vector of v says, after pairing each generator with its inverse (Lemma 2, new as
far as we searched). The uniform vector x_s = (n − 1)/|S| satisfies x(T) ≤ v(T) (Lemma 3), so by Weber's theorem (core ⊆ Weber set, 1988, applied to the
dual game; Lemma 4) it is a rational convex combination of greedy vectors. Averaging the corresponding snakes over
all translations makes every edge equally used.

**Proof idea for Theorem 4.** A 4-regular abelian Cayley graph without involutions in S is ℤ²/Λ with the grid
adjacency, for a lattice Λ with no nonzero vector of ℓ¹-norm ≤ 2. A geodesic lifts to a monotone staircase. If no
translate of the staircase by Λ touches another one diagonally (a "contact"), the 8-neighbour collar of each translate
is a closed grid walk that avoids all translates, so every path can be rerouted around them. A contact forces either a
geodesic with at most 3 vertices (and the graph is 4-connected) or the circulants C_n(1, 2), C_n(1, 3), checked
directly. Generating sets with involutions give C_m □ C_4, (Möbius ladder) □ K_2, another lattice graph, Q_4,
K_4 □ K_2 or K_{4,4}, handled by Theorem 2 or directly.

Known ingredients are credited in `NOTE.md` §8: Weber (1988) for Lemma 4 (also Edmonds 1970 and Shapley 1971, since v
is submodular), Mader (1971) for Lemma 3 in substance, Bermond–Favaron–Maheo (1989), from which the 4-valent case of
Theorem 1 already follows, and Esfahanian (1989), from which the hypercube case of Theorem 2 (dimension ≥ 4) follows.
For Theorem 4: the lattice (L-shaped tile) model of 4-regular circulants (Wong–Coppersmith 1974; Fiol et al. 1987) and
its distance formula (Žerovnik–Pisanski 1993), the border-connectedness theorem of digital topology (Rosenfeld 1974;
Kong–Rosenfeld 1989), of which our collar lemma is a special case, and the connectivity bounds of Watkins (1970) and
Boesch–Tindell (1984).

## 3. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.33.1) and Mathlib (commit
`0df444a360eaa60ab8c11dca51a86af692955474`, the v4.33.1 release, which Left to Solve CI uses) are pinned by
`lean-toolchain`, `lakefile.toml` and `lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds FTAbelian.lean, GDProduct.lean, FTProduct.lean and Check.lean
```

The build prints `#print axioms` for each main theorem; each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of the four modules and a
scan for `sorry`, `admit`, `axiom`, `native_decide` and similar escape hatches (no active occurrence in any build
target; the textual matches are inside comments).

Numerics (optional; Python 3.9 or later, standard library only; do not run Python with `-O`, which disables the
assertions that do the checking): `sh code/run_all.sh` reproduces `code/ftab.out`, `code/exhaust.out` and
`code/nonnormal_witness.out` in a few minutes. `ftab.py` and `exhaust.py` run the construction of Theorem 1 in exact
rational arithmetic and count the paths through every edge directly. All 1605 pairs (A, S) with
A ∈ {Z_2, …, Z_14, Z_2², Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6} and S any symmetric
generating set pass, plus 231 random pairs with |A| ≤ 30 (accepted seeded trials, not deduplicated). Pairs are
counted per group presentation and labelled generating set; isomorphic graphs are not merged.
`nonnormal_witness.py` is the exhaustive search behind the two non-normal examples in `NOTE.md` §2. These scripts
are a sanity check, not part of the proof.

For Theorem 4, `code/deg4/` has the generator of all connected 4-regular abelian Cayley graphs of a given order, an
exhaustive geodesic-deletion check (`geobig.c`) and a check of the type (i) lemmas (`check_lemmas.py`).
`sh code/deg4/run_small.sh` (Python 3.9 or later and a C compiler) reproduces the runs for n ≤ 60 and n ≤ 40 in a few
minutes; the saved outputs also cover n ≤ 200 (90 graphs with more than 10^9 geodesics skipped) and n ≤ 64. No
violation was found. These are sanity checks; the proof of Theorem 4 does not use them.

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
- **`GDProduct.lean`** (576 lines, new in v1.1) proves Theorem 2:

  ```lean
  def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
    ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
      (H.induce {x | x ∉ p.support}).Connected

  theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
      (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
  ```

  `GDPlus` is the conclusion of #334 for one graph, word for word. `gdPlus_boxProd` is the faithful one-sided
  theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with extra hypotheses (see §2 above and
  `NOTE.md` §3). `gdPlus_hamming` and `gdPlus_hypercube` give the Hamming graphs and hypercubes.
- **`FTProduct.lean`** (871 lines, new in v1.1) proves Theorem 3 as `FTProduct.ft_boxProd`: for finite
  vertex-transitive `G` and `H` with at least two vertices, `FTConcl G → FTConcl H → FTConcl (G □ H)`, where
  `FTConcl` is #339's conclusion word for word and `IsVertexTransitive` is #339's definition.
- **`Check.lean`** restates the results without using the definitions of the three proof files. It copies #339's
  `IsVertexTransitive` and conclusion (`FairFamily`) and #334's conclusion (`GeodesicDeletion`) verbatim, checks by
  `Iff.rfl` that `GDPlus` and `FTConcl` are these definitions, and proves
  - `main_339_with_abelian_labelling`: #339's statement with all of its hypotheses kept and the labelling added;
  - `theorem1`: Theorem 1 for a Cayley graph `cay A S` (`a ~ b ↔ b - a ∈ S`) written out from scratch, under
    `0 ∉ S`, `S = -S`, `⟨S⟩ = A` and `2 ≤ |A|`;
  - `cycle5_fair`: the hypotheses are satisfiable (the 5-cycle Cay(ℤ/5, {1, 4}));
  - `theorem2`: Theorem 2 with #334's conclusion, and `main_334_boxProd`, the corollary with extra hypotheses;
  - `theorem3`: Theorem 3 with #339's definitions and explicit binders, and `main_339_boxProd`: when G and H satisfy
    all hypotheses and the conclusion of #339, so does G □ H;
  - non-vacuity: `rook33_geodesicDeletion` (K_3 □ K_3), the hypercubes, `cycle5_box_cycle5_fair` (C_5 □ C_5);
  - and it prints the axioms of every main theorem.

**Not formalised:** Theorems 1′ and 4 and Corollary 2.2 (paper proofs in `NOTE.md`). This is not a Left to Solve
submission, because the Left to Solve statements are the full conjectures.

## 5. What is new

New as far as we searched (Gillibert's repository and PRs, Left to Solve, Zenodo, GitHub, ProofAtlas and arXiv,
27 November 2026; repeated for Theorem 4; apart from our own v1.0.0 release): Theorems 1, 1′, 2, 3 and 4, Lemma 2, and Corollary 2.2. Lemma 4 is Weber's
theorem and Lemma 3 is known in substance. In Theorem 4 the lattice model and its distance formula are standard and
the collar lemma is a case of a known theorem of digital topology; the contact analysis is new as far as we searched.
Gillibert's notes contain the cases of cycles and complete graphs. Several classical papers were checked through
abstracts and secondary sources only; `NOTE.md` §8 marks them.

## 6. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics (all five theorems with proofs), the Lean summary, novelty and credits |
| `FTAbelian.lean` | the Lean proof of Theorem 1 |
| `GDProduct.lean` | the Lean proof of Theorem 2 and of Corollary 2.1 for Hamming graphs and hypercubes |
| `FTProduct.lean` | the Lean proof of Theorem 3 |
| `Check.lean` | the independent restatement and the axiom report |
| `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
| `code/` | exact-arithmetic checks of Theorem 1's construction, and the search behind the non-normal examples (not needed for the proofs) |
| `code/deg4/` | sanity checks of Theorem 4 (not needed for the proof) |
| `REVIEW-RESPONSES.md`, `reviews/` | referee reviews of the mathematics and of this package before publication, and our responses |

## 7. Authorship, AI disclosure, license

- **Author:** Ming-Chih Kao (Stanford University, GitHub @koolkao).
- **AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code agents
  (Anthropic) directed by the author. Brainstorms with Gemini 4 Neon (Google) gave the idea of Theorem 2 and the sketch
  of Theorem 3; Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example and refereed the draft. For
  v1.1, Fable proposed the contact and collar argument of Theorem 4 and the counting form of Theorem 3 used in Lean,
  and Gemini 4 Neon independently proposed another proof of Theorem 4.
  Astra 6.2 (OpenAI) and Gemini 4 Neon refereed the mathematics (v1.0 and Theorem 4) independently, and reviewed
  each release separately before publication (`reviews/`); in those reviews they also supplied the two non-normal examples and the proof for
  Petersen □ C_m in `NOTE.md`. The author directed the work and is responsible for it.
- **Credit:** the conjectures and their Lean statements are Luc Gillibert's.
- **License:** Apache License 2.0 (`LICENSE`) for the code and text in this repository. The conjecture statements
  quoted in `NOTE.md`, and the definitions and statement text copied from the Left to Solve statements into
  `FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean` and `Check.lean`, are Gillibert's and are reproduced for
  reference only; they are not covered by this license.

To cite, see `CITATION.cff`.
