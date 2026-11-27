Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

PRE-PUBLICATION REVIEW OF A RELEASE DELTA (v1.0.0 -> v1.1.0). You are an independent, skeptical referee. The attached
files are the complete text of the files that are new or changed in version 1.1.0 of a public GitHub repository (and
Zenodo record), github.com/koolkao/gillibert-fair-traversal-abelian: partial results on Luc Gillibert's Fair Traversal
and Geodesic Deletion conjectures for vertex-transitive graphs. v1.0.0 (Theorem 1 in Lean: Fair Traversal for abelian
Cayley graphs; Theorems 1', 2, 3 on paper) is already public and was reviewed before; v1.1.0 is NOT public yet.
Another referee is reviewing the same delta separately; you will not see each other's reports.

What v1.1.0 adds: (a) Lean proofs of Theorem 2 (GDProduct.lean; gdPlus_boxProd is meant to be the faithful one-sided
theorem; geodesicDeletion_boxProd and gd_boxProd are corollaries with extra hypotheses and must be labelled so) and
Theorem 3 (FTProduct.lean: ft_boxProd); Check.lean restates them against the Left to Solve definitions of #334 and #339
copied verbatim (FTConcl's definition is displayed and checked by Iff.rfl), with non-vacuity examples and
#print axioms. (b) Theorem 4 (NOTE.md section 5, paper proof): Geodesic Deletion (as GD+) for every connected
4-regular Cayley graph of a finite abelian group, with credits for known ingredients (lattice/L-shaped tile model,
distance formula, digital-topology border theorem, Watkins/Boesch-Tindell connectivity). An earlier draft of Theorem 4
and the Lean statements were refereed (round 3 in REVIEW-RESPONSES.md, both referees: Theorem 4 correct); check that
the fixes are in and that nothing new is wrong. (c) Updated README (Lean vs paper table), NOTE.md, CITATION.cff and
.zenodo.json (version 1.1.0), code/deg4/ (sanity checks of Theorem 4), BUILD-LOG.txt (from-scratch build).

Attached in full: README.md, NOTE.md, GDProduct.lean, FTProduct.lean, Check.lean, BUILD-LOG.txt, lakefile.toml,
lean-toolchain, CITATION.cff, .zenodo.json, REVIEW-RESPONSES.md, code/deg4/run_small.sh, code/deg4/gen4.py,
code/deg4/check_lemmas.py, code/deg4/geobig.c, code/deg4/geobig_5_60.summary, code/deg4/geobig_61_200.summary,
code/deg4/lemmas_5_40.out, code/deg4/lemmas_41_64.out; for reference (not shipped) the upstream Left to Solve
statements #334 and #339 and our internal novelty-search notes for Theorem 4. FTAbelian.lean (Theorem 1, unchanged
since v1.0.0) is not attached; it is built in BUILD-LOG.txt. Lean v4.33.1 / Mathlib 0df444a (Left to Solve CI pin).

Please check, and give a verdict per item (OK / FIX / BLOCKER) with file and line:
1. Mathematics of Theorem 4 (NOTE.md section 5): the type classification, the lattice model and distance formula,
   monotone lift and (star), the contact table (every case), the collar decomposition and rerouting, Case II (L <= 2
   via Watkins; L >= 3 via C_n(1,2), C_n(1,3), the bound m <= n - 2), type (ii) (all three intersections, Moebius
   ladder geodesics, the covering map f for I = {0, b + c}), type (iii). Also the new Lean paragraphs in sections 3, 4
   and 7 and Corollary 2.1's Lean/paper split. Flag anything false, unproved, or overstated.
2. Statement faithfulness: is GDProduct.gdPlus_boxProd (and Check.theorem2) exactly "G1, G2 connected, G2 satisfies
   #334's conclusion => G1 box G2 does"? Are geodesicDeletion_boxProd / gd_boxProd clearly labelled as corollaries with
   extra hypotheses everywhere (docstrings, NOTE, README)? Is ft_boxProd / Check.theorem3 exactly Theorem 3 with
   #339's definitions (FTConcl = #339's conclusion)? Are main_334_boxProd and main_339_boxProd correct readings? Any
   junk-value, universe or vacuity issue? Are the non-vacuity examples genuine?
3. Soundness hygiene: sorry/axiom/native_decide/unsafe/implemented_by/decide misuse; are the #print axioms results in
   BUILD-LOG.txt acceptable, and does the log show a genuine from-scratch build of all four modules on the CI pin?
4. Claims vs code: does every claim in README.md, NOTE.md, CITATION.cff and .zenodo.json about what is Lean-checked,
   paper-only, numerically checked (counts, ranges, skipped graphs) and new match the files? Are Lean-checked and
   paper-only results clearly separated everywhere?
5. Novelty and credits for Theorem 4 and the Lean work (compare with the novelty notes); credit to Gillibert; AI
   disclosure adequate and accurate?
6. Metadata and packaging: CITATION.cff validity (CFF 1.2.0), .zenodo.json fields, version/date/title consistency,
   reproducibility instructions (lake build, code/deg4/run_small.sh).
7. Anything else that would embarrass us after publication.

End with an overall verdict: PUBLISH / PUBLISH AFTER FIXES / DO NOT PUBLISH, and a numbered list of required fixes.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE README.md =====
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
| **Theorem 2** | If G_2 has GD+ and G_1 is connected, then G_1 □ G_2 has GD+. No finiteness or vertex-transitivity is needed. | **checked** (new in v1.1): `GDProduct.gdPlus_boxProd`; `Check.lean`: `theorem2` | §3 |
| **Corollary 2.1** | Geodesic Deletion holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs. | Hamming graphs and hypercubes **checked** (`gdPlus_hamming`, `gdPlus_hypercube`); tori, rook graphs, prisms not stated in Lean | §3 |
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
27 November 2026; repeated for Theorem 4): Theorems 1, 1′, 2, 3 and 4, Lemma 2, and Corollary 2.2. Lemma 4 is Weber's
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

===== FILE NOTE.md =====
# Fair Traversal for abelian Cayley graphs, product theorems, and degree-4 Geodesic Deletion: partial results on Gillibert's vertex-transitive graph conjectures (partly Lean-checked)

Ming-Chih Kao (Stanford University). Version 1.1.0, 27 November 2026 (v1.0.0: 27 November 2026).

**New in v1.1.0:** Lean proofs of Theorems 2 and 3 (`GDProduct.lean`, `FTProduct.lean`, restated in `Check.lean`
against the Left to Solve definitions), and Theorem 4 (Geodesic Deletion for every connected 4-regular Cayley graph
of a finite abelian group; paper proof, §5).

Status of each result:

| Result | Status |
|---|---|
| **Theorem 1.** Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices | **Lean-checked** (`FTAbelian.lean`, `Check.lean`) and proved here on paper |
| **Theorem 1′.** The same for Cay(Γ, S) when every ⟨s⟩, s ∈ S, is normal in Γ (e.g. Dedekind groups) | paper only |
| **Theorem 2.** If G_2 has GD+ (the strengthened form of Geodesic Deletion) and G_1 is connected, then G_1 □ G_2 has GD+ | **Lean-checked** (`GDProduct.gdPlus_boxProd`; restated as `theorem2` in `Check.lean`) and proved here |
| **Corollary 2.1.** Geodesic Deletion holds for Hamming graphs, hypercubes, tori, rook graphs and prisms over GD graphs | Hamming graphs and hypercubes **Lean-checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the rest paper only |
| **Corollary 2.2.** A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime | paper only |
| **Theorem 3.** Fair Traversal is closed under Cartesian products of finite vertex-transitive graphs | **Lean-checked** (`FTProduct.ft_boxProd`; restated as `theorem3` in `Check.lean`) and proved here |
| **Theorem 4.** Geodesic Deletion (as GD+) holds for every connected 4-regular Cayley graph of a finite abelian group | paper only (new in v1.1) |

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
credits the construction to us. Our Equal Halves repository (v1.2.0) also reports exhaustive and partial computer
checks of Fair Traversal and Geodesic Deletion on small vertex-transitive graphs, with no counterexample found
(`other-conjectures/RESULTS.md` there).

Gillibert's notes also contain small cases, which we use below. The Geodesic Deletion note proves the conjecture for
cycles C_n and complete graphs K_n (n ≥ 3), shows that edge-transitivity cannot replace vertex-transitivity
(K_{2,3}), and that "geodesic" cannot be weakened to "induced path" (Q_3). The Fair Traversal note gives a fair
family for cycles (delete each edge in turn) and proves that Fair Traversal implies Lovász's conjecture.

**Two equivalent forms of Theorem 1's hypothesis.** A finite abelian group A of automorphisms acting transitively on
V acts regularly: if a ∈ A fixes x_0 and x = b(x_0), then a(x) = b(a(x_0)) = x, so a is the identity. Identifying V
with A by a ↦ a(x_0) and putting S = {s : x_0 ~ s(x_0)} makes G the Cayley graph Cay(A, S) (a ~ b iff b − a ∈ S),
with 0 ∉ S (no loops), S = −S (symmetry) and ⟨S⟩ = A (connectivity). So "connected Cayley graph of a finite abelian
group" and "connected graph with an abelian subgroup of automorphisms acting transitively on the vertices" are the
same class. (The full automorphism group need not be abelian: for the 5-cycle it is the dihedral group of order 10.) The Lean
hypothesis (§7) is a third form: a bijection e : V ≃ A onto a finite abelian group and a set S with
u ~ v ⇔ e(v) − e(u) ∈ S.

## 2. Theorem 1: Fair Traversal for abelian Cayley graphs

**Theorem 1.** Let A be a finite abelian group with |A| = n ≥ 2, and let S ⊆ A ∖ {0} satisfy S = −S and ⟨S⟩ = A.
Then Cay(A, S) is fair.

### Notation

The elements of S are indexed individually (s and −s are different indices when s ≠ −s). For T ⊆ S let ⟨T⟩ be
the subgroup generated by T and

  v(T) = n − n/|⟨T⟩|,  so v(∅) = 0 and v(S) = n − 1.

v(T) is n minus the number of components of the spanning subgraph whose edges have labels in T ∪ (−T) (the
components are the cosets of ⟨T⟩). In other words, v(T) = r(E_T), where r is the rank function of the graphic
matroid of Cay(A, S) and E_T is the set of edges with labels in T ∪ (−T). So v is a polymatroid rank function on S
(monotone and submodular), though not itself a matroid rank: v({s}) can exceed 1.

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

### Lemma 2 (snake paths realise the greedy vectors, in paired form)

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
v is in fact submodular (it is the graphic-matroid rank evaluated on the edge classes E_T, see the Notation), so
Lemma 4 is also a case of Edmonds' polymatroid greedy theorem (1970) and Shapley's theorem on convex games (1971).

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
`fair_traversal_cayley`. See §7 for the statements.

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

**Without normality, Lemma 2 can fail.** Lemma 2 needs the cosets of H_{i−1} to be permuted cyclically by s.
Example (suggested by Astra 6.2): in S_4 take S = {a, b, c} with a = (12), b = (34), c = (23), all involutions, and
L = (a, b, c). The subgroup orders are 1, 2, 4, 24, so Lemma 2 would need a Hamiltonian path with exactly 12 a-steps,
6 b-steps and 5 c-steps. None exists. The five c-steps cut such a path into six blocks lying in left cosets of
H = ⟨a, b⟩, each covering a different 4-element coset; twelve a-steps use the whole a-matching, so every block has
steps a, b, a with product aba = b. Successive block starts then differ by right multiplication by bc, which has
order 3, so the fourth block starts where the first did. A second example (suggested by Gemini 4 Neon) is D_6, the
dihedral group of order 12 with rotation ρ of order 6 and a reflection t, with S = {t, ρ³, tρ} and L = (t, ρ³, tρ),
which needs step counts (6, 3, 2). An exhaustive search (`code/nonnormal_witness.py`) confirms that no Hamiltonian
path has these counts in either graph (344 and 38 Hamiltonian paths from the identity, respectively).

This only shows that this proof does not extend; it says nothing against Fair Traversal for these graphs. For
instance, two reflections generating a dihedral group give a cycle, which is fair (delete each edge in turn).

## 3. Theorem 2: Geodesic Deletion is closed under Cartesian products (Lean-checked)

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

**Lean.** `GDProduct.gdPlus_boxProd` proves Theorem 2 exactly as stated: `GDPlus` is, word for word, the conclusion
of the Left to Solve statement #334 for one graph (Mathlib's `Connected` includes nonemptiness, so it is GD+), and the
only hypotheses are that G_1 and G_2 are connected and G_2 has GD+; no finiteness or vertex-transitivity is assumed.
The two #334-shaped versions in `GDProduct.lean` are **corollaries with extra hypotheses**, not the one-sided theorem:
`geodesicDeletion_boxProd` assumes both factors finite and vertex-transitive and |V(G_2)| ≥ 3 (and also concludes that
G_1 □ G_2 satisfies the hypotheses of #334), and `gd_boxProd` assumes the conditional form `GD` of #334 ("if
connected, vertex-transitive and with ≥ 3 vertices, then GD+") for **both** factors, both finite and
vertex-transitive, one of them with at least 3 vertices. Note that this conditional `GD` holds vacuously for K_2,
whereas GD+ fails for K_2; Theorem 2 needs GD+ itself for the second factor. See §7.

**Corollary 2.1** (Lean-checked for Hamming graphs and hypercubes: `gdPlus_top`, `gdPlus_hamming`, `gdPlus_Q2`,
`gdPlus_hypercube`; the C_m base case and the tori, rook graphs and prisms are paper only). Let G_2 be a connected
vertex-transitive graph with at least 3 vertices that satisfies Geodesic Deletion, and G_1 any connected graph. Then G_1 □ G_2 satisfies the conclusion of Geodesic Deletion. Starting from
K_q (q ≥ 3), C_m (m ≥ 3) and Q_2 = C_4, which have GD+ (for K_q and C_m this is in Gillibert's note; C_4 minus a
geodesic is a path or a vertex), and inducting, Geodesic Deletion holds for:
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

## 4. Theorem 3: Fair Traversal is closed under Cartesian products (Lean-checked)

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

**Lean.** `FTProduct.ft_boxProd` proves Theorem 3 for finite vertex-transitive G and H with at least two vertices
each, with hypotheses and conclusion `FTConcl`, which is #339's conclusion word for word (`Check.lean` displays the
definition and checks `FTConcl G ↔ FairFamily G` by `Iff.rfl`). Connectedness is not assumed; it follows from the
conclusion of #339, which provides a Hamiltonian path. The formal proof is the same argument in counting form
(suggested by Fable): each fair family is first averaged over the automorphism group, which makes it *balanced*
(every vertex is the first vertex of the same number of paths, and the last vertex of the same number); snakes are
taken over all pairs of paths; the two snake families are mixed with positive integer weights obtained from the
strict inequalities behind 0 < λ < 1. The paths are handled as lists (`IsHamList`) and converted back to Mathlib walks
at the end.

**Examples.** Theorem 3 applies beyond Theorem 1. Any edge-transitive graph with a Hamiltonian path is fair (average
one Hamiltonian path over the automorphism group), so, for example, the Petersen graph is fair and so is
Petersen □ C_m (m ≥ 3). For m ≥ 3 the graph Petersen □ C_m is neither edge-transitive nor a Cayley graph (proof
below, following the referees' arguments; not needed elsewhere). Not every product covered by Theorem 3 has these
properties: K_2 □ K_2 = C_4 is a Cayley graph and edge-transitive.

*Proof.* Write D_m for the dihedral group of order 2m and view the Petersen vertices as the 2-subsets of {1, …, 5}.
- The Petersen graph is Cartesian-prime (it has no 4-cycle) and shares no prime factor with C_m (for m = 4,
  C_4 = K_2 □ K_2). So every automorphism of the product is a product of automorphisms of the factors, the
  automorphism group is S_5 × D_m, and it preserves the two edge classes. Hence the graph is not edge-transitive.
- Suppose Γ ≤ S_5 × D_m acts regularly, so |Γ| = 10m. Its projection B ≤ D_m is transitive on the cycle, and the
  kernel K = Γ ∩ (S_5 × 1) acts freely on the Petersen vertices. Since |B| ≤ 2m, |K| ≥ 5, and freeness gives
  |K| ∈ {5, 10}. Every involution of S_5 fixes a 2-subset, so K has no involution: |K| = 5, K ≅ C_5 and B = D_m.
- The projection A ≤ S_5 of Γ normalises K, so A ≤ N_{S_5}(C_5) = C_5 ⋊ C_4 of order 20. A is transitive on the 10
  vertices, so |A| ∈ {10, 20}. If |A| = 10, A would act regularly on the 10 vertices, but its involutions fix
  2-subsets; so |A| = 20 and A/K ≅ C_4.
- Then (a, b) ↦ aK is a well-defined surjection from B = D_m onto C_4 (well defined because the kernel of Γ → B is
  K). This is impossible: the abelianisation of D_m has exponent at most 2. ∎

## 5. Theorem 4: Geodesic Deletion for degree-4 abelian Cayley graphs (paper only, new in v1.1)

**Theorem 4.** Let A be a finite abelian group and S ⊆ A ∖ {0} with S = −S, |S| = 4 and ⟨S⟩ = A. Then
G = Cay(A, S) has property GD+: for every geodesic P of G (one-vertex geodesics included), G − V(P) is connected
and nonempty. In particular, Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian
group. (Such a graph has at least 5 vertices, since 0 and the four elements of S are distinct.)

The proof uses Theorem 2 for the cases with involutions and a lattice argument for the rest. The finite case
analysis below is complete; the computer checks at the end are a sanity check only, and no step relies on them.

*Credit.* Fable (Anthropic) proposed the contact and collar argument for type (i) and the reduction of type (ii) in a
brainstorm; Gemini 4 Neon independently proposed a different proof. We wrote out and checked every step, and Astra 6.2
and Gemini 4 Neon refereed the proof independently (both: correct). Known ingredients, credited in §8: the lattice
model of 4-regular circulants and its distance formula, and the border-connectedness theorem of digital topology,
of which the collar lemma below is a special case.

### Types

Negation is an involution on S without fixed points except the involutions of A. So the number of involutions in S
is 0, 2 or 4:

- **(i)** S = {±a, ±b} with no involution. Distinctness of the four elements means exactly a, b, 2a, 2b, a + b, a − b ≠ 0.
- **(ii)** S = {±a, b, c} with 2a ≠ 0 and b ≠ c involutions (so b, c ∉ {a, −a}).
- **(iii)** S consists of four involutions.

### Type (i): lattice model

The map φ : ℤ² → A, (x, y) ↦ xa + yb, is onto since ⟨a, b⟩ = A. Let Λ = ker φ (a lattice of index |A|) and
π : ℤ² → A the induced map. The four grid steps ±e₁, ±e₂ map bijectively onto S, so G ≅ ℤ²/Λ with the grid
adjacency (x ~ y iff y − x ∈ {±e₁, ±e₂} + Λ). The nonzero vectors of ℓ¹-norm at most 2 are ±e₁, ±e₂, ±2e₁, ±2e₂ and
±e₁ ± e₂, so the conditions of type (i) say exactly that **Λ has no nonzero vector of ℓ¹-norm ≤ 2**. A walk of
length ℓ in G lifts step by step to a grid walk of length ℓ, and grid walks project to walks, so

  d_G(π x, π y) = min_{λ ∈ Λ} ‖y − x + λ‖₁.

The rest of the type (i) argument uses only this structure (a lattice Λ ⊆ ℤ² with no nonzero vector of norm ≤ 2 and
the graph ℤ²/Λ), so it also applies to the graph produced in type (ii) below.

**Lifting a geodesic.** Let P = (v_0, …, v_L) be a geodesic. Choose z_0 with π z_0 = v_0 and lift each step: z_{i+1} =
z_i + (the grid step that maps to v_{i+1} − v_i). By the triangle inequality ‖z_L − z_0‖₁ ≤ L, and by the distance
formula ‖z_L − z_0‖₁ ≥ d_G(v_0, v_L) = L. Equality in the ℓ¹ triangle inequality means that each coordinate is
monotone along the lift. A reflection of a coordinate maps Λ to a lattice with the same property and induces a graph
isomorphism, so we may assume that every step is H = e₁ or V = e₂ (a north-east staircase). Write Z = {z_0, …, z_L}
for the lifted vertex set and w ∈ {H, V}^L for the step word. Since every subpath of P is a geodesic,

  (★) ‖(z_j − z_i) − λ‖₁ ≥ j − i for all i < j and all λ ∈ Λ.

Note π^{−1}(V(P)) = Z + Λ, and z_j − z_i has nonnegative coordinates and norm j − i for i ≤ j.

**Contacts.** A *contact* is a quadruple (i, j, δ, λ) with λ ∈ Λ ∖ {0}, δ ∈ ℤ², ‖δ‖_∞ = 1 and z_i + δ = z_j + λ.
Then v_j − v_i = π(δ), so d_G(v_i, v_j) ≤ ‖δ‖₁ ≤ 2, and since P is a geodesic, |i − j| ≤ 2. (i, j, δ, λ) is a contact
iff (j, i, −δ, −λ) is one, so for diagonal δ it suffices to treat δ = (1, 1) and δ = (1, −1).

- *Axis δ* (‖δ‖₁ = 1): then |i − j| ≤ 1 and ‖λ‖₁ = ‖z_i − z_j + δ‖₁ ≤ 2, impossible.
- *δ = (1, 1)*, λ = z_i − z_j + (1, 1). For j ≥ i the vector λ is (1, 1), (0, 1), (1, 0), (−1, 1), (1, −1) or 0, none
  allowed (0 is excluded by definition). For j = i − 1, λ = (2, 1) or (1, 2) (the step from z_j to z_i is H or V);
  for j = i − 2, λ = (3, 1), (2, 2) or (1, 3) (the two steps are HH, HV or VH, or VV). By (★) applied to λ:
  (2, 1) ∈ Λ forbids every two-step window of difference (2, 0) or (1, 1) (distance 1 < 2 from λ), so the H step of
  the contact has no neighbouring step and L = 1; (1, 2) is symmetric. (3, 1) ∈ Λ forbids every three-step window
  of difference (3, 0) or (2, 1) (distance 1 < 3), so the HH of the contact has no neighbouring step and L = 2;
  (2, 2) ∈ Λ forbids every three-step window of difference (2, 1) or (1, 2), and every extension of HV or VH by one
  step has one of these, so L = 2; (1, 3) is symmetric. **So a contact with δ = ±(1, 1) forces L ≤ 2.**
- *δ = (1, −1)*, λ = z_i − z_j + (1, −1). Every case has ‖λ‖₁ ≤ 2 except λ = (1, −2) (j = i + 1, step V),
  (1, −3) (j = i + 2, steps VV), (2, −1) (j = i − 1, step H) and (3, −1) (j = i − 2, steps HH). If (1, −2) ∈ Λ,
  then (−1, 2) ∈ Λ, and a window with exactly two V's and h H's has difference (h, 2), at distance h + 1 < h + 2
  from (−1, 2); by (★) no such window exists, so w has at most one V, and the contact supplies one: w = H^p V H^q.
  In the same way (1, −3) ∈ Λ forbids windows with exactly three V's (distance h + 1 < h + 3 from (−1, 3)), and the
  contact supplies two consecutive V's: w = H^p VV H^q. By symmetry, (2, −1) gives w = V^p H V^q and (3, −1)
  gives w = V^p HH V^q.

**Case I: no contact.** For a translate T = Z + μ (μ ∈ Λ, with points t_i = z_i + μ) let
N(T) = {x ∉ T : ‖x − t‖_∞ = 1 for some t ∈ T} be its 8-neighbour collar. We claim

  N(T) = (T + (−1, 1)) ∪ (T + (1, −1)) ∪ C_0 ∪ C_L,

where C_0 = t_0 + {(−1, 1), (−1, 0), (−1, −1), (0, −1), (1, −1)} is the south-west cap and
C_L = t_L + {(−1, 1), (0, 1), (1, 1), (1, 0), (1, −1)} the north-east cap.

- *The right side avoids T.* A difference of two points of a north-east staircase has both coordinates ≥ 0 or both
  ≤ 0, so it is never ±(−1, 1). Every point of C_0 has a coordinate smaller than t_0's, so it is not in T; likewise
  for C_L and t_L.
- *Every collar point is on the right side.* Let x = t_i + δ. If δ = ±(−1, 1), x is in a diagonal translate.
  If δ = (1, 0): for i = L, x ∈ C_L; if step i + 1 is H, x = t_{i+1} ∈ T; if it is V, x = t_{i+1} + (1, −1). The case
  δ = (0, 1) is symmetric. If δ = (1, 1): for i = L, x ∈ C_L; for i = L − 1, x = t_L + (0, 1) or t_L + (1, 0), both in
  C_L; for i ≤ L − 2, the steps i + 1, i + 2 are HV or VH (x = t_{i+2} ∈ T), HH (x = t_{i+2} + (−1, 1)) or VV
  (x = t_{i+2} + (1, −1)). The cases δ = (−1, 0), (0, −1), (−1, −1) are the same argument for the reversed staircase,
  with C_0.
- *It is grid-connected.* T + (1, −1) is a grid path from t_0 + (1, −1) to t_L + (1, −1); the cap C_L, read in the
  order (1, −1), (1, 0), (1, 1), (0, 1), (−1, 1), is a grid path from there to t_L + (−1, 1); T + (−1, 1) runs back to
  t_0 + (−1, 1); and C_0, read in its order, returns to t_0 + (1, −1). So N(T) is a closed grid walk around T. (For
  L = 0 this is the ordinary 8-point ring.)

N(T) misses Z + Λ: if x = z_i + μ + δ ∈ N(T) equals z_j + λ′, then λ′ = μ would put x in T, and λ′ ≠ μ would make
(i, j, δ, λ′ − μ) a contact. Now take a grid path γ between two points of ℤ² ∖ (Z + Λ). It meets finitely many
translates. If it meets T, let γ_s be its first point in T and γ_e its last. Then γ_{s−1} and γ_{e+1} are outside T
and grid-adjacent to T, hence in N(T); replace the piece of γ between them by a path inside N(T). The new path does
not meet T, its new points avoid Z + Λ, and its other points are unchanged, so it meets fewer translates. Repeating,
we get a grid path that avoids Z + Λ. Hence ℤ² ∖ (Z + Λ) = π^{−1}(V(G) ∖ V(P)) is grid-connected. It is nonempty (it
contains N(Z)), and π maps it onto V(G) ∖ V(P) and grid edges to edges of G, so G − V(P) is connected and nonempty.

**Case II: some contact exists.**

- *L ≤ 2.* At most 3 vertices are deleted. A connected vertex-transitive graph of degree d has vertex connectivity at
  least 2(d + 1)/3 (Watkins 1970), so κ(G) ≥ 10/3, i.e. κ(G) ≥ 4; and |A| ≥ 5, because 0, ±e₁, ±e₂ have distinct
  images (their differences are nonzero vectors of norm ≤ 2). So G − V(P) is connected and nonempty. (For circulants
  the connectivity also follows from Boesch–Tindell 1984.)
- *L ≥ 3.* By the contact table, the contact is ±(1, −2), ±(1, −3), ±(2, −1) or ±(3, −1). Exchanging the roles of
  the two coordinates if necessary, (1, −k) ∈ Λ with k ∈ {2, 3} and w = H^p V^{k−1} H^q. Then e₁ ≡ k e₂ mod Λ, so
  ℤ²/Λ is cyclic, generated by e₂: identify it with ℤ_n (n = |A| ≥ 5, e₂ = 1, e₁ = k), so G = C_n(1, k), and k ≢ 0
  (mod n) because e₁ ∉ Λ. Translate P to start at 0 and read its vertices as integers before reduction mod n: the
  positions x_0 = 0 < x_1 < ⋯ < x_L are p steps of +k, then k − 1 steps of +1, then q steps of +k, ending at
  m = kp + (k − 1) + kq; consecutive positions differ by at most k.
  * *m ≤ n − 2.* Otherwise let t be the first index with x_t ≥ n − 1. Then t ≥ 1 and x_{t−1} ≤ n − 2, so
    n − 1 ≤ x_t ≤ n − 2 + k ≤ n + 1, and x_t mod n ∈ {−1, 0, 1} is within distance 1 of v_0 = 0. As P is a geodesic,
    t = d_G(v_0, v_t) ≤ 1, so n − 1 ≤ x_1 ≤ k ≤ 3, contradicting n ≥ 5.
  * Hence the deleted vertices are x_0, …, x_L ∈ [0, m] without wrap-around, and J = {m + 1, …, n − 1} is a nonempty
    arc, connected by the ±1 edges.
  * k = 2: the undeleted vertices in [0, m] are 1, 3, …, 2p − 1, chained by +2 and joined to J by 1 − 2 = −1, and
    2p + 2, 2p + 4, …, m − 1, chained by +2 and joined to J by (m − 1) + 2 = m + 1 (either chain may be empty).
  * k = 3: they are the pairs {3j + 1, 3j + 2} (j < p) and {3p + 3 + 3j, 3p + 4 + 3j} (j < q); each pair is an edge,
    consecutive pairs are joined by +3, and the chains reach J by 2 − 3 = −1 and (m − 2) + 3 = m + 1.

  So G − V(P) is connected and nonempty.

### Type (ii): S = {±a, b, c}

B = ⟨b, c⟩ ≅ ℤ_2² (b ≠ c are involutions, so b + c ≠ 0). I = ⟨a⟩ ∩ B has order at most 2, since a cyclic group has
at most one involution. Let m = ord(a) ≥ 3 in the first case and ord(a) = 2m in the other two (m ≥ 2, since 2a ≠ 0).

- *I = 0.* A = ⟨a⟩ ⊕ B and G = C_m □ C_4 (Cay(B, {b, c}) is the 4-cycle 0, b, b + c, c). C_4 = Q_2 has GD+
  (Corollary 2.1), so G has GD+ by Theorem 2.
- *I = {0, b}* (I = {0, c} is the same with b and c exchanged). Then b = ma, c ∉ ⟨a⟩, A = ⟨a⟩ ⊕ ⟨c⟩ and
  G = M □ K_2 with M = Cay(ℤ_{2m}, {±1, m}). If m = 2, M = K_4, which has GD+. If m ≥ 3, M is the Möbius ladder. In
  a Cayley graph of an abelian group a geodesic's step word contains no generator together with its inverse and
  each involution at most once (otherwise reorder and cancel to get a shorter walk). So a geodesic of M uses the chord
  m at most once and its rim steps all go the same way; after translating its start to 0 and, if needed, applying the
  automorphism x ↦ −x, V(P) = [0, p] or V(P) = [0, p] ∪ [p + m, p + m + q]. For 0 ≤ x ≤ m,
  d(0, x) = min(x, m + 1 − x), so diam M = ⌊(m + 1)/2⌋ ≤ m − 1. In the first case p ≤ m − 1 and the rest is the
  rim arc [p + 1, 2m − 1]. In the second, p + q + 1 ≤ diam M gives p + q ≤ m − 2; the rest is the two nonempty arcs
  [p + 1, p + m − 1] and [p + m + q + 1, 2m − 1], joined by the chord from p + q + 1 (in the first arc) to
  p + q + 1 + m (in the second). So M has GD+, and G = M □ K_2 has GD+ by Theorem 2 (K_2 is only the connected factor).
- *I = {0, b + c}.* Then b + c = ma. Define f : ℤ² → A by f(x, y) = xa + ⌈y/2⌉b + ⌊y/2⌋c. A horizontal step changes
  f by ±a, and a vertical step changes it by b or c (in an order depending on the parity of y; b and c are
  involutions), so f maps the four grid neighbours of each point bijectively onto the four neighbours of its image.
  f is constant on the cosets of Λ = ⟨(2m, 0), (m, 2)⟩, since 2ma = 0 and ma + b + c = 2ma = 0. f is onto: its image
  contains 0 and is closed under adding elements of S, which generate A. As |A| = |⟨a⟩|·|B|/|I| = 4m = [ℤ² : Λ], the
  induced map ℤ²/Λ → A is a bijection, and by the local bijection on neighbourhoods it is a graph isomorphism from
  ℤ²/Λ with the grid adjacency onto G. (ℤ²/Λ need not be isomorphic to A as a group; only the graph matters.) A
  nonzero vector ((2u + v)m, 2v) of Λ has ℓ¹-norm at least min(2m, m + 2) ≥ 4: if v = 0 then u ≠ 0, and if v ≠ 0 then
  2u + v ≠ 0. So Λ has no nonzero vector of norm ≤ 2 and the type (i) argument applies.

### Type (iii): four involutions

A is an elementary abelian 2-group generated by the four elements of S, so A = F_2^r with r ≤ 4, and r ≥ 3 since
|A| ≥ 5.

- r = 4: S is a basis and G = Q_4 = C_4 □ C_4, which has GD+ by Theorem 2.
- r = 3: S is 4 of the 7 nonzero vectors; let x, y, z be the other 3. If x + y + z = 0, then W = {0, x, y, z} is a
  subgroup of order 4, S = F_2^3 ∖ W is its nontrivial coset, and G = K_{4,4} (W versus S): a geodesic has at most
  3 vertices (diameter 2) and κ(K_{4,4}) = 4, so G − V(P) is connected and nonempty. Otherwise x, y, z is a basis and
  S = {x + y, y + z, x + z, x + y + z}; with u = x + y, v = y + z and t = x + y + z (a basis of F_2^3), S = {u, v, u + v, t}
  and G = Cay(⟨u, v⟩, {u, v, u + v}) □ Cay(⟨t⟩, {t}) = K_4 □ K_2, which has GD+ by Theorem 2. ∎

**Where "geodesic" is used:** the monotone lift; |i − j| ≤ 2 for contacts; (★) in the contact table; the bound
m ≤ n − 2; and, in the Möbius ladder, one chord, rim steps in one direction and p + q + 1 ≤ diam M.

**Computer checks (sanity only; `code/deg4/`).** `gen4.py` lists the connected 4-regular abelian Cayley graphs of
each order n by the classification above (type (i) by the Hermite normal forms of Λ, one per orbit of the 8
symmetries of ℤ²; types (ii) and (iii) explicitly; isomorphic graphs of different types are not merged).
`geobig.c` enumerates every geodesic from vertex 0 (enough by vertex-transitivity) and tests that its deletion leaves
a connected nonempty graph. For n = 5, …, 60: 785 graphs, 839,149 geodesics, no violation (`geobig_5_60.summary`,
reproduced by `run_small.sh`). For n = 61, …, 200: 7,720 graphs, of which 7,630 were checked completely
(8.69 · 10^9 geodesics, no violation) and 90 were skipped because they have more than 10^9 geodesics from 0
(`geobig_61_200.out`, `.summary`). `check_lemmas.py` tests, for every lattice of index n and every geodesic from 0,
the monotone lift, the contact table, the shapes forced for L ≥ 3, and the collar lemma: no failure for n = 5, …, 40
(50,413 geodesics, 2,444 with a contact; `lemmas_5_40.out`, cumulative counts) and n = 41, …, 64 (1,489,516
geodesics, 6,654 with a contact; `lemmas_41_64.out`). `brute4.py` (needs pynauty) compares the isomorphism classes
from `gen4.py` with a brute-force enumeration of all abelian groups and generating 4-sets; it agreed for n ≤ 32 when
run during development, but its output is not part of this package. None of these runs is needed for the proof.

**Not in Lean.** Formalising Theorem 4 would need the ℤ² lift and Watkins' connectivity bound (or a direct proof of
4-connectivity), which are not in Mathlib.

## 6. Remarks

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
  arithmetic: the anticore inequalities of Lemma 3 for every set of generator classes, the Lemma 4 decomposition, a
  snake path for each ordering that the decomposition uses (checked to be a Hamiltonian path with the greedy counts),
  translation averaging with integer multiplicities, and a direct count of the paths through every edge. The
  exhaustive run covers every symmetric generating set S of each of the group presentations Z_2, …, Z_14, Z_2²,
  Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6: 1605 pairs (A, S) in all, counted per
  presentation and per labelled generating set (isomorphic graphs are not merged, and the isomorphic presentations
  Z_2 × Z_6 and Z_2² × Z_3 are both run). The random run is 231 accepted seeded trials with |A| ≤ 30 (not
  deduplicated). All pass. The scripts order the generator classes {s, −s} rather than the individual elements of S;
  this is Lemma 2 for an ordering of S that puts s and −s next to each other. The scripts are a sanity check, not part
  of the proof. `code/nonnormal_witness.py` is the exhaustive search for the two examples after Theorem 1′.

## 7. The Lean formalisation (Theorems 1, 2 and 3)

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

`GDProduct.lean` (576 lines) proves Theorem 2 and the Lean part of Corollary 2.1:

```lean
def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
    (H.induce {x | x ∉ p.support}).Connected

theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
    (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
```

`gdPlus_boxProd` is the faithful one-sided theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with
extra hypotheses (see §3); `gdPlus_top`, `gdPlus_hamming` and `gdPlus_hypercube` give K_q (q ≥ 3), the Hamming graphs
H(d, q) (d ≥ 1, q ≥ 3) and the hypercubes Q_d (d ≥ 2), where `hammingGraph d q` joins two words of `Fin d → Fin q`
iff their Hamming distance is 1.

`FTProduct.lean` (871 lines) proves Theorem 3:

```lean
theorem FTProduct.ft_boxProd {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
    (G : SimpleGraph V) (H : SimpleGraph W)
    (hGv : IsVertexTransitive G) (hHv : IsVertexTransitive H) (hV : 2 ≤ Fintype.card V)
    (hW : 2 ≤ Fintype.card W) (hG : FTConcl G) (hH : FTConcl H) : FTConcl (G □ H)
```

(In the file, V and its instances are section variables.) `IsVertexTransitive` is #339's definition and `FTConcl` is
#339's conclusion, verbatim.

`Check.lean` restates both against the definitions copied verbatim from #334 and #339: `theorem2` (the conclusion of
#334 passes from a connected G_2 to G_1 □ G_2 for every connected G_1), `main_334_boxProd` (the corollary with
extra hypotheses), `theorem3`, and `main_339_boxProd` (when G and H satisfy all hypotheses and the conclusion of #339,
so does G □ H). It checks by `Iff.rfl` that `GDPlus` and `FTConcl` are those verbatim definitions, and it checks
non-vacuity on the rook graph K_3 □ K_3 (`rook33_geodesicDeletion`), the hypercubes, and C_5 □ C_5
(`cycle5_box_cycle5_fair`). All main theorems report only `propext`, `Classical.choice` and `Quot.sound`
(`BUILD-LOG.txt`).

Theorems 1′ and 4 and Corollary 2.2 are not formalised.

This is not a Left to Solve submission: the Left to Solve statements are the full conjectures, which remain open.

## 8. Novelty and credits

We searched Gillibert's repository and its PRs, Left to Solve (PRs and issues), Zenodo, GitHub code and repositories,
ProofAtlas and arXiv (27 November 2026, repeated for Theorem 4 at about 21:20 UTC) and found no prior statement of
the general results claimed here. Gillibert's notes contain the statements, the cases of cycles and complete graphs,
the examples K_{2,3} and Q_3, and the implication FT ⇒ Lovász (see §1); Corollary 2.1 uses his base cases. Some of
the classical papers below were checked only through abstracts, Crossref and secondary statements (marked †); for
Theorem 4 we read the relevant parts of the Bermond–Comellas–Hsu survey (§3), Gan–Mokhtar–Zhou and Kong–Rosenfeld (Theorem 6.1).

| Claim | Verdict |
|---|---|
| Theorem 1 | **new as far as we searched**. The 4-valent case follows from Bermond–Favaron–Maheo (1989)†; edge-transitive cases are trivial. The new step (as far as we searched) is Lemma 2 (the coset snake realises every greedy vector, after pairing each generator with its inverse), combined with Weber/Edmonds. |
| Theorem 1′ | **new as far as we searched** |
| Lemma 1 | standard (averaging over a regular group) |
| Lemma 2 | **new as far as we searched**. The coset snake itself is the classical inductive construction of Hamiltonian paths in connected Cayley graphs of abelian groups (see the survey of Witte and Gallian 1984†); tracking its generator counts is new as far as we searched. |
| Lemma 3 | **known in substance**: Mader (1971)† plus counting; Narayanan–Vartak (1981)† for edge-transitive graphs |
| Lemma 4 | **known**: Weber (1988), Theorem 14, applied to the dual game (we read the 1978 discussion paper); also Edmonds (1970)† and Shapley (1971)† since v is submodular; Derks (1992)† |
| Theorem 2 and Corollaries 2.1, 2.2 | **new as far as we searched**. Hypercubes Q_d, d ≥ 4, follow from Esfahanian (1989)†. Product-graph facts: Hammack–Imrich–Klavžar (2011)†. |
| Theorem 3 | **new as far as we searched**. The product snake is folklore; mixing two automorphism-averaged snakes is new as far as we searched. |
| Theorem 4 | **new as far as we searched**. No statement on deleting a geodesic (or any long path) from a 4-regular circulant or grid torus was found; fault-tolerance and restricted-connectivity results for circulants (Bermond–Comellas–Hsu 1995 survey, §3) delete a bounded number of vertices, while a geodesic of C_n(a, b) can have about √(n/2) vertices. The tori C_m □ C_n were already covered by Theorem 2. |
| Lattice model of type (i) | **known, standard**: 4-regular circulants as ℤ²/Λ with the grid adjacency (the L-shaped tile model of double-loop networks: Wong–Coppersmith 1974†, Fiol–Yebra–Alegre–Valero 1987†, as described in the Bermond–Comellas–Hsu survey); the distance formula d(0, πv) = min_λ ‖v − λ‖₁ is eq. (17) of Gan–Mokhtar–Zhou (2015), attributed there to Žerovnik–Pisanski (1993)†. Monotone lifts of geodesics are implicit in minimum distance diagrams. |
| Collar lemma (Case I) | **known in substance**: a special case of the border-connectedness theorem of digital topology (Rosenfeld 1974†; Kong–Rosenfeld 1989, Theorem 6.1): the complement of a staircase is one 4-component, and N(T) is its border. Our proof is self-contained. |
| Contacts, rerouting and Case II of type (i); types (ii) and (iii) | **new as far as we searched** (types (ii) and (iii) reduce to Theorem 2 by elementary group theory). |
| 4-connectivity (Case II, L ≤ 2) | **known**: Watkins (1970); for circulants also Boesch–Tindell (1984)†. |

**Authorship and AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code
agents (Anthropic) directed by the author. Theorem 2's idea and Theorem 3's sketch came from brainstorms with
Gemini 4 Neon (Google). Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example, refereed
Theorems 1–3, proposed the contact and collar argument and the type (ii) reduction for Theorem 4, and suggested the
counting form of Theorem 3 used in Lean; Gemini 4 Neon independently proposed another proof of Theorem 4. Astra 6.2
(OpenAI) and Gemini 4 Neon refereed the mathematics of v1.0, and later Theorem 4 and the Lean statements of Theorems 2
and 3, independently, and reviewed each release separately before publication; they also suggested the two examples
after Theorem 1′ and the proof for Petersen □ C_m (`reviews/`, `REVIEW-RESPONSES.md`). The author directed the work
and is responsible for it.

## References

- J.-C. Bermond, F. Comellas, D. F. Hsu, Distributed loop computer networks: a survey, J. Parallel Distrib.
  Comput. 24 (1995) 2–10, doi:10.1006/jpdc.1995.1002.
- J.-C. Bermond, O. Favaron, M. Maheo, Hamiltonian decomposition of Cayley graphs of degree 4, J. Combin. Theory
  Ser. B 46 (1989) 142–153, doi:10.1016/0095-8956(89)90040-3.
- F. Boesch, R. Tindell, Circulants and their connectivities, J. Graph Theory 8 (1984) 487–499,
  doi:10.1002/jgt.3190080406.
- J. Derks, A short proof of the inclusion of the core in the Weber set, Internat. J. Game Theory 21 (1992) 149–150,
  doi:10.1007/BF01245457.
- J. Edmonds, Submodular functions, matroids, and certain polyhedra (1970), reprinted in LNCS 2570 (2003) 11–26,
  doi:10.1007/3-540-36478-1_2.
- A.-H. Esfahanian, Generalized measures of fault tolerance with application to N-cube networks, IEEE Trans. Comput.
  38 (1989) 1586–1591, doi:10.1109/12.42131.
- M. A. Fiol, J. L. A. Yebra, I. Alegre, M. Valero, A discrete optimization problem in local networks and data
  alignment, IEEE Trans. Comput. C-36 (1987) 702–713, doi:10.1109/TC.1987.1676963.
- H.-S. Gan, H. Mokhtar, S. Zhou, Forwarding and optical indices of 4-regular circulant networks, J. Discrete
  Algorithms 35 (2015) 27–39, doi:10.1016/j.jda.2015.09.002 (arXiv:1405.6848).
- L. Gillibert (with GPT 6 Astra), The Fair Traversal Conjecture; The Geodesic Deletion Conjecture; notes dated
  17 November 2026, https://github.com/Gillibert/ConjecturesGillibert.
- R. Hammack, W. Imrich, S. Klavžar, Handbook of Product Graphs, 2nd ed., CRC Press 2011, doi:10.1201/b10959.
- M.-C. Kao, Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs, v1.2.0, Zenodo
  2026, doi:10.5281/zenodo.24598314.
- T. Y. Kong, A. Rosenfeld, Digital topology: introduction and survey, Comput. Vision Graphics Image Process. 48
  (1989) 357–393, doi:10.1016/0734-189X(89)90147-3.
- W. Mader, Über den Zusammenhang symmetrischer Graphen, Arch. Math. 21 (1970) 331–336, doi:10.1007/BF01220924.
- W. Mader, Minimale n-fach kantenzusammenhängende Graphen, Math. Ann. 191 (1971) 21–28, doi:10.1007/BF01433466.
- H. Narayanan, M. N. Vartak, On molecular and atomic matroids, LNM 885 (1981) 358–364, doi:10.1007/BFb0092281.
- A. Rosenfeld, Adjacency in digital pictures, Inform. Control 26 (1974) 24–33, doi:10.1016/S0019-9958(74)90696-2.
- L. S. Shapley, Cores of convex games, Internat. J. Game Theory 1 (1971) 11–26, doi:10.1007/BF01753431.
- M. E. Watkins, Connectivity of transitive graphs, J. Combin. Theory 8 (1970) 23–29,
  doi:10.1016/S0021-9800(70)80005-9.
- R. J. Weber, Probabilistic values for games, in A. E. Roth (ed.), The Shapley Value, Cambridge Univ. Press 1988,
  101–120, doi:10.1017/CBO9780511528446.008 (Cowles Foundation Discussion Paper 471R, 1978).
- D. Witte, J. A. Gallian, A survey: Hamiltonian cycles in Cayley graphs, Discrete Math. 51 (1984) 293–304,
  doi:10.1016/0012-365X(84)90010-4.
- C. K. Wong, D. Coppersmith, A combinatorial problem related to multimodule memory organizations, J. ACM 21
  (1974) 392–402, doi:10.1145/321832.321838.
- J. Žerovnik, T. Pisanski, Computing the diameter in multiple-loop networks, J. Algorithms 14 (1993) 226–243,
  doi:10.1006/jagm.1993.1011.

===== FILE GDProduct.lean =====
import Mathlib

/-!
# Geodesic Deletion is closed under Cartesian products (Theorem 2 of `NOTE.md`)

Gillibert's Geodesic Deletion conjecture (Left to Solve `gillibert-geodesic-deletion`, statement #334):
for a finite connected vertex-transitive graph `G` with at least three vertices and every geodesic `P`
of `G`, the induced subgraph `G − V(P)` is connected.

`GDPlus H` is the conclusion of that statement for a single graph `H` (Mathlib's `Connected` includes
`Nonempty`, so `H − V(P)` is also nonempty). This is property GD+ of `NOTE.md` §3.

* **Theorem 2** (the faithful one-sided theorem): `gdPlus_boxProd`. If `G₁` is connected, `G₂` is
  connected and `GDPlus G₂`, then `GDPlus (G₁ □ G₂)`. No finiteness and no vertex-transitivity is
  assumed.
* Corollaries with **extra hypotheses** (they are not the one-sided theorem):
  `geodesicDeletion_boxProd` (both factors finite and vertex-transitive, `|W| ≥ 3`; it also concludes
  that `G □ H` satisfies the hypotheses of #334) and `gd_boxProd` (the conditional form `GD` of #334
  assumed for both factors, both finite and vertex-transitive, one of them with at least three
  vertices).
* Other corollaries: `GDPlus.of_iso`, `gdPlus_boxProd_left`, `gdPlus_top` (K_q, q ≥ 3),
  `gdPlus_hamming` (H(d,q), q ≥ 3), `gdPlus_Q2`, `gdPlus_hypercube` (Q_d, d ≥ 2).

27 November 2026. Original proof; only Mathlib is used. `Check.lean` restates the main results
against the definitions of #334, copied verbatim.
-/

namespace GDProduct

open SimpleGraph

/-- The conclusion of the Geodesic Deletion conjecture (#334) for one graph: deleting the vertices of any
geodesic (one-vertex geodesics included) leaves a connected, nonempty induced subgraph. -/
def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
    (H.induce {x | x ∉ p.support}).Connected

section general

variable {V : Type*} {G : SimpleGraph V}

lemma length_induce {s : Set V} {u v : V} (w : G.Walk u v) (hw : ∀ x ∈ w.support, x ∈ s) :
    (w.induce s hw).length = w.length := by
  have h := congrArg Walk.length (Walk.map_induce w hw)
  rwa [Walk.length_map] at h

/-- Along a geodesic, the distance between the vertices at positions `i ≤ j` is `j - i`. -/
lemma dist_getVert {u v : V} (p : G.Walk u v) (hp : p.length = G.dist u v) {i j : ℕ}
    (hij : i ≤ j) (hj : j ≤ p.length) :
    G.dist (p.getVert i) (p.getVert j) = j - i := by
  have hsub : ((p.drop i).take (j - i)).IsSubwalk p :=
    (Walk.isSubwalk_take _ _).trans (Walk.isSubwalk_drop _ _)
  have h := length_eq_dist_of_subwalk hp hsub
  rw [Walk.take_length, Walk.drop_length, Walk.drop_getVert, Nat.add_sub_cancel' hij] at h
  rw [← h]
  omega

end general

variable {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}

lemma dist_boxProd (h₁ : G₁.Connected) (h₂ : G₂.Connected) (x y : α × β) :
    (G₁ □ G₂).dist x y = G₁.dist x.1 y.1 + G₂.dist x.2 y.2 := by
  have ha : G₁.edist x.1 y.1 ≠ ⊤ := edist_ne_top_iff_reachable.2 (h₁.preconnected x.1 y.1)
  have hb : G₂.edist x.2 y.2 ≠ ⊤ := edist_ne_top_iff_reachable.2 (h₂.preconnected x.2 y.2)
  simp only [SimpleGraph.dist, edist_boxProd]
  exact ENat.toNat_add ha hb

/-- Every second coordinate of a vertex of `w` is a vertex of the projected walk `w.ofBoxProdRight`. -/
lemma snd_mem_support_ofBoxProdRight [DecidableEq α] [DecidableRel G₂.Adj] {x y : α × β}
    (w : (G₁ □ G₂).Walk x y) : ∀ {z : α × β}, z ∈ w.support → z.2 ∈ w.ofBoxProdRight.support := by
  induction w with
  | nil =>
    intro z hz
    rw [Walk.support_nil, List.mem_singleton] at hz
    subst hz
    simp [Walk.ofBoxProdRight]
  | @cons x c y h w ih =>
    intro z hz
    rw [Walk.support_cons, List.mem_cons] at hz
    rcases x with ⟨x₁, x₂⟩
    rcases c with ⟨c₁, c₂⟩
    unfold Walk.ofBoxProdRight Or.by_cases
    split
    · rename_i hH
      rw [Walk.support_cons, List.mem_cons]
      rcases hz with rfl | hz
      · exact Or.inl rfl
      · exact Or.inr (ih hz)
    · rename_i hH
      have hx : x₂ = c₂ := by
        rw [boxProd_adj] at h
        rcases h with h | h
        · exact h.2
        · exact absurd h hH
      subst hx
      rcases hz with rfl | hz
      · exact (w.ofBoxProdRight.start_mem_support : _)
      · exact (ih hz : _)

lemma mem_support_map_iff {V W : Type*} {G : SimpleGraph V} {G' : SimpleGraph W} (f : G →g G')
    {u v : V} (p : G.Walk u v) (y : W) : y ∈ (p.map f).support ↔ ∃ x ∈ p.support, f x = y := by
  rw [Walk.support_map, List.mem_map]

lemma mem_support_induce_iff {V : Type*} {G : SimpleGraph V} {s : Set V} {u v : V} (w : G.Walk u v)
    (hw : ∀ x ∈ w.support, x ∈ s) (x : s) : x ∈ (w.induce s hw).support ↔ (x : V) ∈ w.support := by
  rw [Walk.support_induce, List.mem_attachWith]

/-- Projection of the fibre `{a} × β` of `G₁ □ G₂` onto `G₂`. -/
def fibreHom (a : α) : (G₁ □ G₂).induce {z : α × β | z.1 = a} →g G₂ where
  toFun z := z.1.2
  map_rel' {z z'} h := by
    obtain ⟨⟨z₁, z₂⟩, hz⟩ := z
    obtain ⟨⟨z₁', z₂'⟩, hz'⟩ := z'
    have hz1 : z₁ = a := hz
    have hz1' : z₁' = a := hz'
    subst hz1 hz1'
    have h' := SimpleGraph.induce_adj.1 h
    rw [boxProd_adj] at h'
    rcases h' with h' | h'
    · exact (G₁.irrefl h'.1).elim
    · exact h'.1

@[simp] lemma fibreHom_apply (a : α) (z) : (fibreHom (G₁ := G₁) (G₂ := G₂) a) z = z.1.2 := rfl

/-- The vertices of a geodesic of `G₁ □ G₂` in the fibre over `a` form (if any) the vertex set of a
geodesic of `G₂`. -/
lemma fibre_geodesic (h₁ : G₁.Connected) (h₂ : G₂.Connected) {x y : α × β}
    (p : (G₁ □ G₂).Walk x y) (hp : p.length = (G₁ □ G₂).dist x y) (a : α)
    (hS : ∃ z ∈ p.support, z.1 = a) :
    ∃ (c d : β) (q : G₂.Walk c d), q.length = G₂.dist c d ∧
      ∀ b, b ∈ q.support ↔ (a, b) ∈ p.support := by
  classical
  let P : ℕ → Prop := fun i => (p.getVert i).1 = a
  have hex : ∃ i, i ≤ p.length ∧ P i := by
    obtain ⟨z, hz, hza⟩ := hS
    obtain ⟨n, hn, hnL⟩ := Walk.mem_support_iff_exists_getVert.1 hz
    refine ⟨n, hnL, ?_⟩
    show (p.getVert n).1 = a
    rw [hn]
    exact hza
  set i₀ := Nat.find hex with hi₀def
  have hi₀ : i₀ ≤ p.length ∧ P i₀ := Nat.find_spec hex
  have hmin : ∀ n, n ≤ p.length → P n → i₀ ≤ n := fun n hn hP => Nat.find_min' hex ⟨hn, hP⟩
  set i₁ := Nat.findGreatest P p.length with hi₁def
  have hi₁P : P i₁ := Nat.findGreatest_spec (P := P) hi₀.1 hi₀.2
  have hi₁L : i₁ ≤ p.length := Nat.findGreatest_le p.length
  have hmax : ∀ n, n ≤ p.length → P n → n ≤ i₁ := fun n hn hP => Nat.le_findGreatest hn hP
  have h01 : i₀ ≤ i₁ := hmax _ hi₀.1 hi₀.2
  have hA0 : (p.getVert i₀).1 = a := hi₀.2
  have hA1 : (p.getVert i₁).1 = a := hi₁P
  -- every position between `i₀` and `i₁` lies in the fibre over `a`
  have hconv : ∀ i, i₀ ≤ i → i ≤ i₁ → P i := by
    intro i hi0 hi1
    have e1 := dist_getVert p hp h01 hi₁L
    have e2 := dist_getVert p hp hi0 (hi1.trans hi₁L)
    have e3 := dist_getVert p hp hi1 hi₁L
    rw [dist_boxProd h₁ h₂] at e1
    rw [dist_boxProd h₁ h₂] at e2
    rw [dist_boxProd h₁ h₂] at e3
    rw [hA0, hA1, SimpleGraph.dist_self, zero_add] at e1
    rw [hA0] at e2
    rw [hA1] at e3
    have tri := h₂.dist_triangle (u := (p.getVert i₀).2) (v := (p.getVert i).2)
      (w := (p.getVert i₁).2)
    have hz : G₁.dist a (p.getVert i).1 = 0 := by omega
    exact ((h₁.dist_eq_zero_iff).1 hz).symm
  -- the segment of `p` from `i₀` to `i₁`
  let q' := (p.drop i₀).take (i₁ - i₀)
  have hq'sub : q'.IsSubwalk p := (Walk.isSubwalk_take _ _).trans (Walk.isSubwalk_drop _ _)
  have hq'get : ∀ k, q'.getVert k = p.getVert (i₀ + min (i₁ - i₀) k) := by
    intro k
    simp only [q', Walk.take_getVert, Walk.drop_getVert]
  have hq'len : q'.length = i₁ - i₀ := by
    simp only [q', Walk.take_length, Walk.drop_length]
    omega
  have hq'F : ∀ z ∈ q'.support, z ∈ {z : α × β | z.1 = a} := by
    intro z hz
    obtain ⟨k, rfl, hk⟩ := Walk.mem_support_iff_exists_getVert.1 hz
    rw [hq'get]
    exact hconv _ (by omega) (by omega)
  let q := (q'.induce _ hq'F).map (fibreHom a)
  refine ⟨_, _, q, ?_, ?_⟩
  · have hlq : q.length = q'.length := by
      simp only [q, Walk.length_map, length_induce]
    have h := length_eq_dist_of_subwalk hp hq'sub
    rw [dist_boxProd h₁ h₂] at h
    have e1 : ((p.drop i₀).getVert (i₁ - i₀)).1 = a := by
      rw [Walk.drop_getVert, Nat.add_sub_cancel' h01]
      exact hA1
    rw [hA0, e1, SimpleGraph.dist_self, zero_add] at h
    rw [hlq]
    exact h
  · intro b
    constructor
    · intro hb
      obtain ⟨⟨z, hzF⟩, hz, hzb⟩ := (mem_support_map_iff (fibreHom a) _ b).1 hb
      have hz' : z ∈ q'.support := (mem_support_induce_iff q' hq'F ⟨z, hzF⟩).1 hz
      have hzp : z ∈ p.support := hq'sub.support_subset hz'
      rw [fibreHom_apply] at hzb
      have hzF' : z.1 = a := hzF
      have hz'' : (a, b) = z := Prod.ext hzF'.symm hzb.symm
      rw [hz'']
      exact hzp
    · intro hb
      obtain ⟨n, hn, hnL⟩ := Walk.mem_support_iff_exists_getVert.1 hb
      have hPn : P n := by
        show (p.getVert n).1 = a
        rw [hn]
      have h0 := hmin n hnL hPn
      have h1 := hmax n hnL hPn
      have hget : q'.getVert (n - i₀) = (a, b) := by
        rw [hq'get, show i₀ + min (i₁ - i₀) (n - i₀) = n by omega, hn]
      have hmem : (a, b) ∈ q'.support := by
        rw [← hget]
        exact Walk.getVert_mem_support _ _
      exact (mem_support_map_iff (fibreHom a) _ b).2
        ⟨⟨(a, b), rfl⟩, (mem_support_induce_iff q' hq'F ⟨(a, b), rfl⟩).2 hmem, rfl⟩

/-- **Theorem 2.** Geodesic Deletion (in the form `GDPlus`) passes from `G₂` to `G₁ □ G₂` for every
connected `G₁`. -/
theorem gdPlus_boxProd (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) :
    GDPlus (G₁ □ G₂) := by
  classical
  intro x y p _hpath hp
  -- a row `α × {b*}` that misses `p`
  obtain ⟨bs, hbs⟩ : ∃ b, ∀ z ∈ p.support, z.2 ≠ b := by
    have hlen := Walk.length_boxProd p
    have hd := dist_boxProd h₁ h₂ x y
    have l1 := dist_le p.ofBoxProdLeft
    have l2 := dist_le p.ofBoxProdRight
    have hp2 : p.ofBoxProdRight.length = G₂.dist x.2 y.2 := by omega
    obtain ⟨⟨b, hb⟩⟩ := (hgd _ _ _ (p.ofBoxProdRight.isPath_of_length_eq_dist hp2) hp2).nonempty
    exact ⟨b, fun z hz h => hb (h ▸ snd_mem_support_ofBoxProdRight p hz)⟩
  have hrow : ∀ a : α, (a, bs) ∉ p.support := fun a h => hbs _ h rfl
  obtain ⟨a₀⟩ := h₁.nonempty
  rw [connected_iff_exists_forall_reachable]
  refine ⟨⟨(a₀, bs), hrow a₀⟩, ?_⟩
  rintro ⟨⟨a, b⟩, hab⟩
  -- a walk in the fibre over `a` from `bs` to `b` that misses `p`
  obtain ⟨w, hw⟩ : ∃ w : G₂.Walk bs b, ∀ c ∈ w.support, (a, c) ∉ p.support := by
    by_cases hS : ∃ z ∈ p.support, z.1 = a
    · obtain ⟨c, d, q, hq, hqs⟩ := fibre_geodesic h₁ h₂ p hp a hS
      have hconn := hgd c d q (q.isPath_of_length_eq_dist hq) hq
      have hbs' : bs ∉ q.support := fun h => hrow a ((hqs bs).1 h)
      have hb' : b ∉ q.support := fun h => hab ((hqs b).1 h)
      obtain ⟨w'⟩ := hconn.preconnected ⟨bs, hbs'⟩ ⟨b, hb'⟩
      let w'' := w'.map (Embedding.induce _).toHom
      have hw'' : ∀ c ∈ w''.support, (a, c) ∉ p.support := by
        intro c hc
        obtain ⟨⟨c', hc'⟩, _, hcc⟩ := (mem_support_map_iff _ w' c).1 hc
        have hcc' : c' = c := hcc
        subst hcc'
        exact fun h => hc' ((hqs c').2 h)
      exact ⟨w'', hw''⟩
    · obtain ⟨w⟩ := h₂.preconnected bs b
      exact ⟨w, fun c _ h => hS ⟨_, h, rfl⟩⟩
  obtain ⟨u⟩ := h₁.preconnected a₀ a
  let W := (u.boxProdLeft G₂ bs).append (w.boxProdRight G₁ a)
  have hW : ∀ z ∈ W.support, z ∈ {z | z ∉ p.support} := by
    intro z hz
    rw [Walk.mem_support_append_iff] at hz
    rcases hz with hz | hz
    · obtain ⟨a', _, rfl⟩ := (mem_support_map_iff _ u z).1 hz
      exact hrow a'
    · obtain ⟨c, hc, rfl⟩ := (mem_support_map_iff _ w z).1 hz
      exact hw c hc
  exact ⟨W.induce _ hW⟩

end GDProduct

/-! ## Corollaries: isomorphism invariance, both factors, statement #334, Hamming graphs, hypercubes -/

namespace GDProduct

open SimpleGraph

section iso

variable {V W : Type*} {G : SimpleGraph V} {G' : SimpleGraph W}

lemma dist_le_of_iso (e : G ≃g G') (u v : V) : G'.dist (e u) (e v) ≤ G.dist u v := by
  by_cases h : G.Reachable u v
  · obtain ⟨w, hw⟩ := h.exists_walk_length_eq_dist
    rw [← hw]
    exact (dist_le (w.map e.toHom)).trans_eq (Walk.length_map _ _)
  · have h' : ¬ G'.Reachable (e u) (e v) := fun h' => h (Iso.reachable_iff.1 h')
    rw [dist_eq_zero_of_not_reachable h']
    exact Nat.zero_le _

lemma dist_iso (e : G ≃g G') (u v : V) : G'.dist (e u) (e v) = G.dist u v := by
  refine le_antisymm (dist_le_of_iso e u v) ?_
  simpa using dist_le_of_iso e.symm (e u) (e v)

/-- `GDPlus` is invariant under graph isomorphism. -/
theorem GDPlus.of_iso (e : G ≃g G') (h : GDPlus G) : GDPlus G' := by
  intro u v p _ hp
  let q := p.map e.symm.toHom
  have hq : q.length = G.dist (e.symm.toHom u) (e.symm.toHom v) := by
    simp only [q, Walk.length_map, hp]
    exact (dist_iso e.symm u v).symm
  have hc := h _ _ q (q.isPath_of_length_eq_dist hq) hq
  have hbij : Set.BijOn e {x | x ∉ q.support} {y | y ∉ p.support} := by
    refine ⟨?_, e.injective.injOn, ?_⟩
    · intro x hx h'
      apply hx
      exact (mem_support_map_iff _ p x).2 ⟨e x, h', by simp⟩
    · intro y hy
      refine ⟨e.symm y, ?_, by simp⟩
      intro hmem
      obtain ⟨z, hz, hzy⟩ := (mem_support_map_iff _ p _).1 hmem
      have : z = y := by simpa using congrArg e hzy
      exact hy (this ▸ hz)
  exact (Iso.induce e hbij).connected_iff.1 hc

end iso

variable {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}

/-- Theorem 2 with the roles of the factors exchanged. -/
theorem gdPlus_boxProd_left (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₁) :
    GDPlus (G₁ □ G₂) :=
  (gdPlus_boxProd h₂ h₁ hgd).of_iso (boxProdComm G₂ G₁)

/-- `GD G ∧ GD H → GD (G □ H)` for connected factors (only one factor needs `GD`). -/
theorem gdPlus_boxProd_of_both (h₁ : G₁.Connected) (h₂ : G₂.Connected)
    (hgd : GDPlus G₁ ∧ GDPlus G₂) : GDPlus (G₁ □ G₂) :=
  gdPlus_boxProd h₁ h₂ hgd.2

/-! ### Link with the Left to Solve statement #334 -/

/-- Same definition as in statement #334 (`OMA.S_gillibert_geodesic_deletion.IsVertexTransitive`). -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

/-- The Cartesian product of vertex-transitive graphs is vertex-transitive. -/
theorem isVertexTransitive_boxProd (h₁ : IsVertexTransitive G₁) (h₂ : IsVertexTransitive G₂) :
    IsVertexTransitive (G₁ □ G₂) := by
  rintro ⟨a, b⟩ ⟨a', b'⟩
  obtain ⟨φ, hφ⟩ := h₁ a a'
  obtain ⟨ψ, hψ⟩ := h₂ b b'
  refine ⟨⟨Equiv.prodCongr φ.toEquiv ψ.toEquiv, ?_⟩, ?_⟩
  · intro x y
    obtain ⟨x₁, x₂⟩ := x
    obtain ⟨y₁, y₂⟩ := y
    show (G₁ □ G₂).Adj (φ x₁, ψ x₂) (φ y₁, ψ y₂) ↔ (G₁ □ G₂).Adj (x₁, x₂) (y₁, y₂)
    simp only [boxProd_adj, Iso.map_adj_iff, EmbeddingLike.apply_eq_iff_eq]
  · show (φ a, ψ b) = (a', b')
    rw [hφ, hψ]

/-- The conjecture of statement #334, for one fixed finite graph `G`. -/
def GD {V : Type} [Fintype V] (G : SimpleGraph V) : Prop :=
  G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V → GDPlus G

/-- **Corollary of Theorem 2 with extra hypotheses** (not the one-sided theorem, which is
`gdPlus_boxProd`): if `G` and `H` are finite, connected and vertex-transitive, `H` has at least three
vertices and satisfies the conclusion of #334, then `G □ H` satisfies all hypotheses of #334 and its
conclusion. The vertex-transitivity of `G` and `H` is used only for the conjunct
`IsVertexTransitive (G □ H)`; `3 ≤ Fintype.card W` is implied by `hH` and `hgd`. -/
theorem geodesicDeletion_boxProd {V W : Type} [Fintype V] [Fintype W]
    (G : SimpleGraph V) (H : SimpleGraph W) (hG : G.Connected) (hGt : IsVertexTransitive G)
    (hH : H.Connected) (hHt : IsVertexTransitive H) (hW : 3 ≤ Fintype.card W)
    (hgd : ∀ (u v : W) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
      (H.induce {x | x ∉ p.support}).Connected) :
    (G □ H).Connected ∧ IsVertexTransitive (G □ H) ∧ 3 ≤ Fintype.card (V × W) ∧
      ∀ (u v : V × W) (p : (G □ H).Walk u v), p.IsPath → p.length = (G □ H).dist u v →
        ((G □ H).induce {x | x ∉ p.support}).Connected := by
  refine ⟨hG.boxProd hH, isVertexTransitive_boxProd hGt hHt, ?_, gdPlus_boxProd hG hH hgd⟩
  have : 1 ≤ Fintype.card V := Fintype.card_pos_iff.2 hG.nonempty
  rw [Fintype.card_prod]
  nlinarith

/-- **Corollary of Theorem 2 with extra hypotheses** (not the one-sided theorem): `GD G ∧ GD H →
GD (G □ H)` in the sense of statement #334, for finite connected vertex-transitive factors one of
which has at least three vertices. `GD` is the conditional form of #334 for one graph, so it holds
vacuously for graphs with fewer than three vertices (e.g. `K₂`, for which `GDPlus` fails); the proof
uses `GD` of one factor only. (Two-vertex factors: `K₂ □ K₂ = Q₂`, see `gdPlus_Q2` and
`gdPlus_hypercube`.) -/
theorem gd_boxProd {V W : Type} [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W)
    (hG : G.Connected) (hGt : IsVertexTransitive G) (hH : H.Connected) (hHt : IsVertexTransitive H)
    (hcard : 3 ≤ Fintype.card V ∨ 3 ≤ Fintype.card W) (hgd : GD G ∧ GD H) : GD (G □ H) := by
  intro _ _ _
  rcases hcard with hV | hW
  · exact gdPlus_boxProd_left hG hH (hgd.1 hG hGt hV)
  · exact gdPlus_boxProd hG hH (hgd.2 hH hHt hW)

/-! ### Base cases: complete graphs and the 4-cycle -/

/-- Complete graphs on at least three vertices satisfy `GDPlus`. -/
theorem gdPlus_top {V : Type*} [Fintype V] (hV : 3 ≤ Fintype.card V) :
    GDPlus (⊤ : SimpleGraph V) := by
  classical
  intro u v p hpath hp
  have hle : p.length ≤ 1 := by
    rw [hp]
    by_cases huv : u = v
    · simp [huv]
    · simp [dist_top_of_ne huv]
  have hsupp : p.support.toFinset.card ≤ 2 := by
    calc p.support.toFinset.card ≤ p.support.length := List.toFinset_card_le _
      _ = p.length + 1 := Walk.length_support _
      _ ≤ 2 := by omega
  have hne : ∃ x, x ∉ p.support := by
    by_contra hcon
    simp only [not_exists, not_not] at hcon
    have : (Finset.univ : Finset V) ⊆ p.support.toFinset := fun x _ => List.mem_toFinset.2 (hcon x)
    have := Finset.card_le_card this
    rw [Finset.card_univ] at this
    omega
  obtain ⟨x, hx⟩ := hne
  rw [connected_iff_exists_forall_reachable]
  refine ⟨⟨x, hx⟩, fun y => ?_⟩
  by_cases hxy : (⟨x, hx⟩ : {x | x ∉ p.support}) = y
  · rw [hxy]
  · exact Adj.reachable ((top_adj _ _).2 fun h => hxy (Subtype.ext h))

/-- A connected induced subgraph criterion: every vertex of `T` is within distance two of `t₀`
inside `T`. -/
lemma connected_induce_of_radius_two {V : Type*} {G : SimpleGraph V} {T : Set V} (t₀ : V)
    (ht₀ : t₀ ∈ T)
    (h : ∀ t ∈ T, t = t₀ ∨ G.Adj t₀ t ∨ ∃ s ∈ T, G.Adj t₀ s ∧ G.Adj s t) :
    (G.induce T).Connected := by
  rw [connected_iff_exists_forall_reachable]
  refine ⟨⟨t₀, ht₀⟩, ?_⟩
  rintro ⟨t, ht⟩
  rcases h t ht with rfl | hadj | ⟨s, hs, h1, h2⟩
  · exact Reachable.refl _
  · exact Adj.reachable (show (G.induce T).Adj ⟨t₀, ht₀⟩ ⟨t, ht⟩ from hadj)
  · exact (Adj.reachable (show (G.induce T).Adj ⟨t₀, ht₀⟩ ⟨s, hs⟩ from h1)).trans
      (Adj.reachable (show (G.induce T).Adj ⟨s, hs⟩ ⟨t, ht⟩ from h2))

/-! ### Hamming graphs and hypercubes -/

/-- The Hamming graph `H(d, q)`: words of length `d` over `Fin q`, adjacent iff they differ in exactly
one coordinate. `H(d, 2)` is the hypercube `Q_d`. -/
def hammingGraph (d q : ℕ) : SimpleGraph (Fin d → Fin q) where
  Adj x y := hammingDist x y = 1
  symm := ⟨fun x y (h : hammingDist x y = 1) => (hammingDist_comm y x).trans h⟩
  loopless := ⟨fun x (h : hammingDist x x = 1) => by simp at h⟩

instance (d q : ℕ) : DecidableRel (hammingGraph d q).Adj := fun x y =>
  inferInstanceAs (Decidable (hammingDist x y = 1))

lemma hammingDist_cons {d q : ℕ} (a b : Fin q) (x y : Fin d → Fin q) :
    hammingDist (Fin.cons a x : Fin (d + 1) → Fin q) (Fin.cons b y) =
      (if a = b then 0 else 1) + hammingDist x y := by
  simp only [hammingDist, Finset.card_filter, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]
  split_ifs <;> simp_all

/-- `H(d + 1, q) ≅ K_q □ H(d, q)`. -/
def hammingIso (d q : ℕ) :
    SimpleGraph.boxProd (⊤ : SimpleGraph (Fin q)) (hammingGraph d q) ≃g hammingGraph (d + 1) q where
  toEquiv := Fin.consEquiv (fun _ => Fin q)
  map_rel_iff' {x y} := by
    obtain ⟨a, x⟩ := x
    obtain ⟨b, y⟩ := y
    show hammingDist (Fin.cons a x : Fin (d + 1) → Fin q) (Fin.cons b y) = 1 ↔
      (SimpleGraph.boxProd (⊤ : SimpleGraph (Fin q)) (hammingGraph d q)).Adj (a, x) (b, y)
    rw [hammingDist_cons, boxProd_adj, top_adj]
    dsimp only
    by_cases hab : a = b
    · subst hab
      rw [if_pos rfl, zero_add]
      constructor
      · intro h
        exact Or.inr ⟨h, rfl⟩
      · rintro (⟨h, -⟩ | ⟨h, -⟩)
        · exact absurd rfl h
        · exact h
    · rw [if_neg hab]
      constructor
      · intro h
        exact Or.inl ⟨hab, hammingDist_eq_zero.1 (by omega)⟩
      · rintro (⟨-, rfl⟩ | ⟨-, h⟩)
        · rw [hammingDist_self]
        · exact absurd h hab

lemma hammingGraph_connected (d q : ℕ) (hq : 1 ≤ q) : (hammingGraph d q).Connected := by
  induction d with
  | zero =>
    have : Nonempty (Fin 0 → Fin q) := ⟨Fin.elim0⟩
    exact Connected.of_subsingleton
  | succ d ih =>
    have : Nonempty (Fin q) := ⟨⟨0, hq⟩⟩
    exact (hammingIso d q).connected_iff.1 (connected_top.boxProd ih)

/-- Hamming graphs `H(d, q)`, `d ≥ 1`, `q ≥ 3`, satisfy Geodesic Deletion. -/
theorem gdPlus_hamming (d q : ℕ) (hq : 3 ≤ q) : GDPlus (hammingGraph (d + 1) q) := by
  have : Nonempty (Fin q) := ⟨⟨0, by omega⟩⟩
  exact (gdPlus_boxProd_left connected_top (hammingGraph_connected d q (by omega))
    (gdPlus_top (V := Fin q) (by simpa using hq))).of_iso (hammingIso d q)

/-- The finite fact behind the base case `Q₂`: after deleting the vertices `u, w, v` of a geodesic,
some remaining vertex `t₀` reaches every remaining vertex in at most two steps inside the remainder.
(Stated with `∨` only, so that `decide` finds the instances.) -/
def Q2Ok (u w v t₀ : Fin 2 → Fin 2) : Prop :=
  ¬ (t₀ = u ∨ t₀ = w ∨ t₀ = v) ∧ ∀ t, t = u ∨ t = w ∨ t = v ∨
    t = t₀ ∨ (hammingGraph 2 2).Adj t₀ t ∨
      ∃ s, ¬ (s = u ∨ s = w ∨ s = v) ∧ (hammingGraph 2 2).Adj t₀ s ∧ (hammingGraph 2 2).Adj s t

instance (u w v t₀ : Fin 2 → Fin 2) : Decidable (Q2Ok u w v t₀) :=
  inferInstanceAs (Decidable (¬ (t₀ = u ∨ t₀ = w ∨ t₀ = v) ∧ ∀ t, t = u ∨ t = w ∨ t = v ∨
    t = t₀ ∨ (hammingGraph 2 2).Adj t₀ t ∨
      ∃ s, ¬ (s = u ∨ s = w ∨ s = v) ∧ (hammingGraph 2 2).Adj t₀ s ∧ (hammingGraph 2 2).Adj s t))

/-- The shapes of the vertex lists `[u, w, v]` of geodesics with at most three vertices. -/
def Q2Hyp (u w v : Fin 2 → Fin 2) : Prop :=
  ((hammingGraph 2 2).Adj u w ∧ (hammingGraph 2 2).Adj w v ∧ ¬ u = v) ∨ (u = w ∧ w = v) ∨
    ((hammingGraph 2 2).Adj u w ∧ w = v)

instance (u w v : Fin 2 → Fin 2) : Decidable (Q2Hyp u w v) :=
  inferInstanceAs (Decidable (((hammingGraph 2 2).Adj u w ∧ (hammingGraph 2 2).Adj w v ∧ ¬ u = v) ∨
    (u = w ∧ w = v) ∨ ((hammingGraph 2 2).Adj u w ∧ w = v)))

lemma q2_key : ∀ u w v : Fin 2 → Fin 2, ¬ Q2Hyp u w v ∨ ∃ t₀, Q2Ok u w v t₀ := by
  decide

lemma q2_rad : ∀ u v : Fin 2 → Fin 2, ∃ w, (u = w ∨ (hammingGraph 2 2).Adj u w) ∧
    (w = v ∨ (hammingGraph 2 2).Adj w v) := by
  decide

/-- Base case `Q_2 = C_4`. -/
theorem gdPlus_Q2 : GDPlus (hammingGraph 2 2) := by
  intro u v p hpath hp
  have hd : (hammingGraph 2 2).dist u v ≤ 2 := by
    obtain ⟨w, h1, h2⟩ := q2_rad u v
    rcases h1 with rfl | h1 <;> rcases h2 with rfl | h2
    · simp
    · exact (dist_le h2.toWalk).trans (by simp)
    · exact (dist_le h1.toWalk).trans (by simp)
    · exact (dist_le (Walk.cons h1 h2.toWalk)).trans (by simp)
  have hl : p.length ≤ 2 := by rw [hp]; exact hd
  -- read off the (at most three) vertices of `p`
  obtain ⟨a, b, c, hsupp, hcase⟩ : ∃ a b c, (∀ x, x ∈ p.support ↔ x = a ∨ x = b ∨ x = c) ∧
      (((hammingGraph 2 2).Adj a b ∧ (hammingGraph 2 2).Adj b c ∧ a ≠ c) ∨ (a = b ∧ b = c) ∨
        ((hammingGraph 2 2).Adj a b ∧ b = c)) := by
    match p, hpath, hl with
    | .nil, _, _ => exact ⟨u, u, u, by simp, Or.inr (Or.inl ⟨rfl, rfl⟩)⟩
    | .cons h .nil, _, _ => exact ⟨_, _, _, by simp, Or.inr (Or.inr ⟨h, rfl⟩)⟩
    | .cons h (.cons h' .nil), hpath, _ =>
      refine ⟨_, _, _, by simp, Or.inl ⟨h, h', ?_⟩⟩
      intro hac
      subst hac
      simp [Walk.cons_isPath_iff] at hpath
    | .cons _ (.cons _ (.cons _ _)), _, hl =>
      simp only [Walk.length_cons] at hl
      omega
  obtain ⟨t₀, h0, ht⟩ := (q2_key a b c).resolve_left (not_not.2 hcase)
  refine connected_induce_of_radius_two t₀ (by simpa [hsupp] using h0) ?_
  intro t htT
  have htT' : ¬ (t = a ∨ t = b ∨ t = c) := fun h => htT ((hsupp t).2 h)
  rcases ht t with h | h | h | h | h | ⟨s, hs, h1, h2⟩
  · exact absurd (Or.inl h) htT'
  · exact absurd (Or.inr (Or.inl h)) htT'
  · exact absurd (Or.inr (Or.inr h)) htT'
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · exact Or.inr (Or.inr ⟨s, (show s ∉ p.support from fun h => hs ((hsupp s).1 h)), h1, h2⟩)

/-- Hypercubes `Q_d`, `d ≥ 2`, satisfy Geodesic Deletion. -/
theorem gdPlus_hypercube (d : ℕ) : GDPlus (hammingGraph (d + 2) 2) := by
  induction d with
  | zero => exact gdPlus_Q2
  | succ d ih =>
    have : Nonempty (Fin 2) := ⟨0⟩
    show GDPlus (hammingGraph (d + 2 + 1) 2)
    exact (gdPlus_boxProd connected_top (hammingGraph_connected (d + 2) 2 (by omega)) ih).of_iso
      (hammingIso (d + 2) 2)

end GDProduct

#print axioms GDProduct.gdPlus_boxProd
#print axioms GDProduct.geodesicDeletion_boxProd
#print axioms GDProduct.gd_boxProd
#print axioms GDProduct.gdPlus_hamming
#print axioms GDProduct.gdPlus_hypercube

===== FILE FTProduct.lean =====
import Mathlib

/-!
# Fair Traversal is closed under Cartesian products (Theorem 3 of `NOTE.md`)

Main result: `ft_boxProd`. If `G` and `H` are finite vertex-transitive graphs with at least two vertices
and both satisfy the conclusion of Left to Solve statement #339 (`gillibert-fair-traversal`), copied word
for word as `FTConcl`, then so does `G □ H`. (Connectivity is not needed.) No sorry; axioms propext,
Classical.choice, Quot.sound. `Check.lean` restates `ft_boxProd` against the definitions of #339.
27 November 2026; original proof using only Mathlib. Proof route: Fable's "balanced" counting
(brainstorm, 27 Nov): average over automorphisms to make each family balanced, snakes over all pairs,
mix the two snake families with natural-number weights.

Hamiltonian paths are handled as lists (`Nodup`, covering, `IsChain G.Adj`); their edges are `ledges`.
Snake: `snake l₁ l₂` runs through the fibres `{a} × V₂` in the order of `l₁`, alternately along `l₂` and
its reverse. Counting (Fable's "balanced" version): if a family on `G₁` is fair with multiplicity `k₁` and
a family on `G₂` is fair (`k₂`) and balanced (every vertex starts `s₂` paths and ends `s₂` paths), the
snakes over all pairs use every `G₂`-edge `N₁ k₂` times and every `G₁`-edge `k₁ s₂` times.
-/

namespace FTProduct

open SimpleGraph

section lists

variable {V W : Type*}

/-- Unordered consecutive pairs of a list. -/
def ledges : List V → List (Sym2 V)
  | a :: b :: l => s(a, b) :: ledges (b :: l)
  | _ => []

@[simp] lemma ledges_nil : ledges ([] : List V) = [] := rfl
@[simp] lemma ledges_single (a : V) : ledges [a] = [] := rfl
@[simp] lemma ledges_cons_cons (a b : V) (l : List V) :
    ledges (a :: b :: l) = s(a, b) :: ledges (b :: l) := rfl

lemma mem_ledges_cons (a : V) (l : List V) (e : Sym2 V) :
    e ∈ ledges (a :: l) ↔ (∃ b, l.head? = some b ∧ e = s(a, b)) ∨ e ∈ ledges l := by
  cases l with
  | nil => simp
  | cons b l => simp

lemma mem_ledges_append (l₁ l₂ : List V) (e : Sym2 V) :
    e ∈ ledges (l₁ ++ l₂) ↔ e ∈ ledges l₁ ∨ e ∈ ledges l₂ ∨
      ∃ x y, l₁.getLast? = some x ∧ l₂.head? = some y ∧ e = s(x, y) := by
  induction l₁ with
  | nil => simp
  | cons a t ih =>
    rw [List.cons_append, mem_ledges_cons, mem_ledges_cons, ih]
    cases t with
    | nil =>
      simp
      exact or_comm
    | cons b t =>
      simp [List.getLast?_cons_cons]
      exact or_assoc.symm

lemma mem_of_mem_ledges : ∀ {l : List V} {e : Sym2 V}, e ∈ ledges l → ∀ x ∈ e, x ∈ l
  | a :: b :: l, e, h, x, hx => by
      rw [ledges_cons_cons, List.mem_cons] at h
      rcases h with rfl | h
      · rw [Sym2.mem_iff] at hx
        rcases hx with rfl | rfl <;> simp
      · exact List.mem_cons_of_mem _ (mem_of_mem_ledges h x hx)
  | [], e, h, _, _ => by simp at h
  | [_], e, h, _, _ => by simp at h

lemma mem_ledges_map (f : V → W) : ∀ (l : List V) (e : Sym2 W),
    e ∈ ledges (l.map f) ↔ ∃ x y, s(x, y) ∈ ledges l ∧ e = s(f x, f y)
  | [], e => by simp
  | [a], e => by simp
  | a :: b :: l, e => by
      have ih := mem_ledges_map f (b :: l) e
      simp only [List.map_cons] at ih ⊢
      simp only [ledges_cons_cons, List.mem_cons, ih]
      constructor
      · rintro (rfl | ⟨x, y, hxy, rfl⟩)
        · exact ⟨a, b, Or.inl rfl, rfl⟩
        · exact ⟨x, y, Or.inr hxy, rfl⟩
      · rintro ⟨x, y, hxy | hxy, rfl⟩
        · left
          rcases Sym2.eq_iff.1 hxy with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
          · rfl
          · exact Sym2.eq_swap
        · exact Or.inr ⟨x, y, hxy, rfl⟩

lemma mem_ledges_map_of_injective {f : V → W} (hf : Function.Injective f) (l : List V) (x y : V) :
    s(f x, f y) ∈ ledges (l.map f) ↔ s(x, y) ∈ ledges l := by
  rw [mem_ledges_map]
  constructor
  · rintro ⟨x', y', h, he⟩
    rcases Sym2.eq_iff.1 he with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [hf h1, hf h2]
      exact h
    · rw [hf h1, hf h2, Sym2.eq_swap]
      exact h
  · intro h
    exact ⟨x, y, h, rfl⟩

lemma mem_ledges_reverse (l : List V) (e : Sym2 V) : e ∈ ledges l.reverse ↔ e ∈ ledges l := by
  induction l with
  | nil => simp
  | cons a t ih =>
    rw [List.reverse_cons, mem_ledges_append, ih, mem_ledges_cons a t e]
    constructor
    · rintro (h | h | ⟨x, y, hx, hy, rfl⟩)
      · exact Or.inr h
      · simp at h
      · simp only [List.head?_cons, Option.some.injEq] at hy
        subst hy
        rw [List.getLast?_reverse] at hx
        exact Or.inl ⟨x, hx, Sym2.eq_swap⟩
    · rintro (⟨b, hb, rfl⟩ | h)
      · exact Or.inr (Or.inr ⟨b, a, by rw [List.getLast?_reverse]; exact hb, rfl, Sym2.eq_swap⟩)
      · exact Or.inl h

lemma ledges_nodup : ∀ {l : List V}, l.Nodup → (ledges l).Nodup
  | a :: b :: l, h => by
      rw [ledges_cons_cons, List.nodup_cons]
      refine ⟨fun hm => ?_, ledges_nodup (List.nodup_cons.1 h).2⟩
      exact (List.nodup_cons.1 h).1 (mem_of_mem_ledges hm a (Sym2.mem_mk_left a b))
  | [], _ => List.nodup_nil
  | [_], _ => List.nodup_nil

lemma length_ledges : ∀ l : List V, (ledges l).length = l.length - 1
  | [] => rfl
  | [_] => rfl
  | a :: b :: l => by
      rw [ledges_cons_cons, List.length_cons, length_ledges (b :: l)]
      simp

lemma ledges_sub {G : SimpleGraph V} : ∀ {l : List V}, l.IsChain G.Adj → ∀ e ∈ ledges l, e ∈ G.edgeSet
  | a :: b :: l, h, e, he => by
      rw [List.isChain_cons_cons] at h
      rw [ledges_cons_cons, List.mem_cons] at he
      rcases he with rfl | he
      · exact G.mem_edgeSet.2 h.1
      · exact ledges_sub h.2 e he
  | [], _, e, he => by simp at he
  | [_], _, e, he => by simp at he

end lists

section snake

variable {V₁ V₂ : Type*}

/-- The snake: fibres over `l₁` in order, alternately along `l₂` and its reverse. -/
def snake : List V₁ → List V₂ → List (V₁ × V₂)
  | [], _ => []
  | a :: l₁, l₂ => l₂.map (a, ·) ++ snake l₁ l₂.reverse

lemma snake_cons (a : V₁) (l₁ : List V₁) (l₂ : List V₂) :
    snake (a :: l₁) l₂ = l₂.map (a, ·) ++ snake l₁ l₂.reverse := rfl

lemma mem_snake : ∀ (l₁ : List V₁) (l₂ : List V₂) (x : V₁ × V₂), x ∈ snake l₁ l₂ ↔ x.1 ∈ l₁ ∧ x.2 ∈ l₂
  | [], l₂, x => by simp [snake]
  | a :: l₁, l₂, x => by
      rw [snake_cons, List.mem_append, mem_snake l₁ l₂.reverse x, List.mem_reverse, List.mem_map,
        List.mem_cons]
      constructor
      · rintro (⟨y, hy, rfl⟩ | ⟨h1, h2⟩)
        · exact ⟨Or.inl rfl, hy⟩
        · exact ⟨Or.inr h1, h2⟩
      · rintro ⟨h1 | h1, h2⟩
        · exact Or.inl ⟨x.2, h2, Prod.ext h1.symm rfl⟩
        · exact Or.inr ⟨h1, h2⟩

lemma snake_nodup : ∀ {l₁ : List V₁} {l₂ : List V₂}, l₁.Nodup → l₂.Nodup → (snake l₁ l₂).Nodup
  | [], _, _, _ => List.nodup_nil
  | a :: l₁, l₂, h₁, h₂ => by
      rw [snake_cons]
      refine List.Nodup.append ?_ (snake_nodup (List.nodup_cons.1 h₁).2 (List.nodup_reverse.2 h₂)) ?_
      · exact h₂.map (fun x y h => by simpa using h)
      · intro x hx hx'
        rw [List.mem_map] at hx
        obtain ⟨y, _, rfl⟩ := hx
        exact (List.nodup_cons.1 h₁).1 ((mem_snake _ _ _).1 hx').1

lemma head?_snake_cons (a : V₁) (l₁ : List V₁) {l₂ : List V₂} (h : l₂ ≠ []) :
    (snake (a :: l₁) l₂).head? = l₂.head?.map (a, ·) := by
  rw [snake_cons, List.head?_append_of_ne_nil _ (by simpa using h), List.head?_map]

lemma isChain_snake {G₁ : SimpleGraph V₁} {G₂ : SimpleGraph V₂} :
    ∀ {l₁ : List V₁} {l₂ : List V₂}, l₁.IsChain G₁.Adj → l₂.IsChain G₂.Adj → l₂ ≠ [] →
      (snake l₁ l₂).IsChain (G₁ □ G₂).Adj
  | [], _, _, _, _ => by simp [snake]
  | a :: l₁, l₂, h₁, h₂, hne => by
      rw [snake_cons]
      have h₂r : l₂.reverse.IsChain G₂.Adj := by
        rw [List.isChain_reverse]
        exact h₂.imp (fun x y h => h.symm)
      refine List.IsChain.append ?_ (isChain_snake (List.IsChain.tail h₁ : _) h₂r
        (by simpa using hne)) ?_
      · rw [List.isChain_map]
        exact h₂.imp (fun x y h => (boxProd_adj).2 (Or.inr ⟨h, rfl⟩))
      · intro x hx y hy
        cases l₁ with
        | nil => simp [snake] at hy
        | cons a' l₁ =>
          rw [head?_snake_cons _ _ (by simpa using hne), List.head?_reverse] at hy
          rw [List.getLast?_map] at hx
          obtain ⟨z, hz, rfl⟩ := Option.mem_map.1 hx
          obtain ⟨z', hz', rfl⟩ := Option.mem_map.1 hy
          have hzz : z = z' :=
            Option.some_injective _ ((Option.mem_def.1 hz).symm.trans (Option.mem_def.1 hz'))
          subst hzz
          rw [List.isChain_cons_cons] at h₁
          exact (boxProd_adj).2 (Or.inl ⟨h₁.1, rfl⟩)

/-- Every edge of a snake inside a fibre comes from an edge of `l₂`. -/
lemma mem_ledges_snake_fibre :
    ∀ {l₁ : List V₁} (l₂ : List V₂), l₁.Nodup → ∀ (a : V₁) (b b' : V₂),
      (s((a, b), (a, b')) ∈ ledges (snake l₁ l₂) ↔ a ∈ l₁ ∧ s(b, b') ∈ ledges l₂)
  | [], l₂, _, a, b, b' => by simp [snake]
  | c :: l₁, l₂, h₁, a, b, b' => by
      rw [snake_cons, mem_ledges_append, mem_ledges_snake_fibre l₂.reverse (List.nodup_cons.1 h₁).2,
        mem_ledges_reverse, mem_ledges_map, List.mem_cons]
      have hc : c ∉ l₁ := (List.nodup_cons.1 h₁).1
      constructor
      · rintro (⟨x, y, hxy, he⟩ | ⟨ha, hb⟩ | ⟨x, y, hx, hy, he⟩)
        · rcases Sym2.eq_iff.1 he with ⟨h1, h2⟩ | ⟨h1, h2⟩
          · simp only [Prod.mk.injEq] at h1 h2
            obtain ⟨rfl, rfl⟩ := h1
            obtain ⟨-, rfl⟩ := h2
            exact ⟨Or.inl rfl, hxy⟩
          · simp only [Prod.mk.injEq] at h1 h2
            obtain ⟨rfl, rfl⟩ := h1
            obtain ⟨-, rfl⟩ := h2
            exact ⟨Or.inl rfl, by rw [Sym2.eq_swap]; exact hxy⟩
        · exact ⟨Or.inr ha, hb⟩
        · exfalso
          cases l₁ with
          | nil => simp [snake] at hy
          | cons c' l₁ =>
            have hy' := hy
            rw [head?_snake_cons] at hy'
            · rw [List.getLast?_map] at hx
              obtain ⟨z, _, rfl⟩ := Option.mem_map.1 (show x ∈ _ from hx)
              obtain ⟨z', _, rfl⟩ := Option.mem_map.1 (show y ∈ _ from hy')
              rcases Sym2.eq_iff.1 he with ⟨h1, h2⟩ | ⟨h1, h2⟩
              · simp only [Prod.mk.injEq] at h1 h2
                exact hc (by rw [show c = c' from h1.1.symm.trans h2.1]; exact List.mem_cons_self ..)
              · simp only [Prod.mk.injEq] at h1 h2
                exact hc (by rw [show c = c' from h2.1.symm.trans h1.1]; exact List.mem_cons_self ..)
            · intro hnil
              simp [List.reverse_eq_nil_iff.1 hnil] at hx
      · rintro ⟨rfl | ha, hb⟩
        · exact Or.inl ⟨b, b', hb, rfl⟩
        · exact Or.inr (Or.inl ⟨ha, hb⟩)

end snake

section snake2

variable {V₁ V₂ : Type*}

lemma sym2_fst {a a' c c' : V₁} {b b' z z' : V₂} (h : s((a, b), (a', b')) = s((c, z), (c', z'))) :
    s(a, a') = s(c, c') := by
  have := congrArg (Sym2.map Prod.fst) h
  simpa using this

lemma sym2_snd {a a' c c' : V₁} {b b' z z' : V₂} (h : s((a, b), (a', b')) = s((c, z), (c', z'))) :
    s(b, b') = s(z, z') := by
  have := congrArg (Sym2.map Prod.snd) h
  simpa using this

/-- Edges of a snake between two fibres: they sit at the junctions, and the second coordinate is the
last or the first vertex of `l₂` according to a parity that depends only on `l₁` and the edge. -/
lemma mem_ledges_snake_cross :
    ∀ {l₁ : List V₁}, l₁.Nodup → ∀ {a a' : V₁}, a ≠ a' → ∃ c : Bool, ∀ (l₂ : List V₂), l₂ ≠ [] →
      ∀ b, (s((a, b), (a', b)) ∈ ledges (snake l₁ l₂) ↔
        s(a, a') ∈ ledges l₁ ∧ (if c then l₂.getLast? else l₂.head?) = some b)
  | [], _, a, a', _ => ⟨true, fun l₂ _ b => by simp [snake]⟩
  | c₀ :: t, h₁, a, a', haa => by
      have hc₀ : c₀ ∉ t := (List.nodup_cons.1 h₁).1
      obtain ⟨c', hc'⟩ := mem_ledges_snake_cross (List.nodup_cons.1 h₁).2 haa
      -- edges inside the first fibre are never of this form
      have hblock : ∀ (l₂ : List V₂) (b : V₂),
          s((a, b), (a', b)) ∉ ledges (l₂.map (c₀, ·)) := by
        intro l₂ b hm
        rw [mem_ledges_map] at hm
        obtain ⟨x, y, _, he⟩ := hm
        have := sym2_fst he
        rcases Sym2.eq_iff.1 this with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · exact haa (h1.trans h2.symm)
        · exact haa (h1.trans h2.symm)
      by_cases hj : ∃ c₁, t.head? = some c₁ ∧ s(a, a') = s(c₀, c₁)
      · obtain ⟨c₁, hc₁, hs⟩ := hj
        refine ⟨true, fun l₂ hl₂ b => ?_⟩
        have hin : s(a, a') ∈ ledges (c₀ :: t) := (mem_ledges_cons _ _ _).2 (Or.inl ⟨c₁, hc₁, hs⟩)
        rw [if_pos rfl, and_iff_right hin]
        obtain ⟨t', rfl⟩ : ∃ t', t = c₁ :: t' := by
          cases t with
          | nil => simp at hc₁
          | cons x t' =>
            simp only [List.head?_cons, Option.some.injEq] at hc₁
            exact ⟨t', by rw [hc₁]⟩
        rw [snake_cons, mem_ledges_append]
        have hrev : l₂.reverse ≠ [] := by simpa using hl₂
        rw [head?_snake_cons _ _ hrev, List.head?_reverse, List.getLast?_map]
        constructor
        · rintro (h | h | ⟨x, y, hx, hy, he⟩)
          · exact absurd h (hblock l₂ b)
          · exfalso
            have hm := mem_of_mem_ledges h (a, b) (Sym2.mem_mk_left _ _)
            have hm' := mem_of_mem_ledges h (a', b) (Sym2.mem_mk_right _ _)
            rw [mem_snake] at hm hm'
            rcases Sym2.eq_iff.1 hs with ⟨h1, _⟩ | ⟨_, h2⟩
            · exact hc₀ (by rw [← h1]; exact hm.1)
            · exact hc₀ (by rw [← h2]; exact hm'.1)
          · obtain ⟨z, hz, rfl⟩ := Option.mem_map.1 (show x ∈ _ from hx)
            obtain ⟨z', hz', rfl⟩ := Option.mem_map.1 (show y ∈ _ from hy)
            have h2 := sym2_snd he
            have hb : b = z := by
              rcases Sym2.eq_iff.1 h2 with ⟨h, _⟩ | ⟨_, h⟩ <;> exact h
            rw [hb]
            exact Option.mem_def.1 hz
        · intro hb
          refine Or.inr (Or.inr ⟨(c₀, b), (c₁, b), ?_, ?_, ?_⟩)
          · rw [hb]; rfl
          · rw [hb]; rfl
          · rcases Sym2.eq_iff.1 hs with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
            · rfl
            · exact Sym2.eq_swap
      · refine ⟨!c', fun l₂ hl₂ b => ?_⟩
        have hrev : l₂.reverse ≠ [] := by simpa using hl₂
        have hin : s(a, a') ∈ ledges (c₀ :: t) ↔ s(a, a') ∈ ledges t := by
          rw [mem_ledges_cons]
          constructor
          · rintro (h | h)
            · exact absurd h hj
            · exact h
          · exact Or.inr
        rw [hin, snake_cons, mem_ledges_append, hc' l₂.reverse hrev b, List.getLast?_reverse,
          List.head?_reverse]
        have hjun : ¬ ∃ x y, (l₂.map (c₀, ·)).getLast? = some x ∧ (snake t l₂.reverse).head? = some y ∧
            s((a, b), (a', b)) = s(x, y) := by
          rintro ⟨x, y, hx, hy, he⟩
          cases t with
          | nil => simp [snake] at hy
          | cons c₁ t' =>
            rw [head?_snake_cons _ _ hrev] at hy
            rw [List.getLast?_map] at hx
            obtain ⟨z, _, rfl⟩ := Option.mem_map.1 (show x ∈ _ from hx)
            obtain ⟨z', _, rfl⟩ := Option.mem_map.1 (show y ∈ _ from hy)
            exact hj ⟨c₁, rfl, sym2_fst he⟩
        constructor
        · rintro (h | h | h)
          · exact absurd h (hblock l₂ b)
          · cases c' <;> simpa using h
          · exact absurd h hjun
        · intro h
          refine Or.inr (Or.inl ?_)
          cases c' <;> simpa using h

end snake2

section family

variable {V : Type*} [DecidableEq V]

/-- A Hamiltonian path of `G`, as a list. -/
def IsHamList (G : SimpleGraph V) (l : List V) : Prop :=
  l.Nodup ∧ (∀ v, v ∈ l) ∧ l.IsChain G.Adj

lemma IsHamList.ne_nil {G : SimpleGraph V} {l : List V} (h : IsHamList G l) (v : V) : l ≠ [] :=
  fun he => by simpa [he] using h.2.1 v

/-- The family `L` uses every edge of `G` exactly `k` times. -/
def Fair {ι : Type*} [Fintype ι] (G : SimpleGraph V) (L : ι → List V) (k : ℕ) : Prop :=
  ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ ledges (L i)).card = k

/-- Every vertex is the first vertex of exactly `s` paths and the last vertex of exactly `s` paths. -/
def Balanced {ι : Type*} [Fintype ι] (L : ι → List V) (s : ℕ) : Prop :=
  ∀ v, (Finset.univ.filter fun i => (L i).head? = some v).card = s ∧
    (Finset.univ.filter fun i => (L i).getLast? = some v).card = s

end family

section count

variable {V₁ V₂ : Type*} [DecidableEq V₁] [DecidableEq V₂]
variable {ι₁ ι₂ : Type*} [Fintype ι₁] [Fintype ι₂]

/-- Snakes over all pairs use every edge inside a fibre `N₁ k₂` times. -/
theorem snake_count_fibre {G₁ : SimpleGraph V₁} {G₂ : SimpleGraph V₂} {L₁ : ι₁ → List V₁}
    {L₂ : ι₂ → List V₂} (h₁ : ∀ i, IsHamList G₁ (L₁ i)) {k₂ : ℕ} (hf₂ : Fair G₂ L₂ k₂) (a : V₁)
    {b b' : V₂} (hbb : G₂.Adj b b') :
    (Finset.univ.filter fun p : ι₁ × ι₂ =>
      s((a, b), (a, b')) ∈ ledges (snake (L₁ p.1) (L₂ p.2))).card = Fintype.card ι₁ * k₂ := by
  have : (Finset.univ.filter fun p : ι₁ × ι₂ =>
      s((a, b), (a, b')) ∈ ledges (snake (L₁ p.1) (L₂ p.2))) =
      (Finset.univ : Finset ι₁) ×ˢ (Finset.univ.filter fun j => s(b, b') ∈ ledges (L₂ j)) := by
    ext ⟨i, j⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_product]
    rw [mem_ledges_snake_fibre _ (h₁ i).1]
    exact ⟨fun h => h.2, fun h => ⟨(h₁ i).2.1 a, h⟩⟩
  rw [this, Finset.card_product, Finset.card_univ, hf₂ _ (G₂.mem_edgeSet.2 hbb)]

/-- Snakes over all pairs use every edge between two fibres `k₁ s₂` times. -/
theorem snake_count_cross {G₁ : SimpleGraph V₁} {G₂ : SimpleGraph V₂} {L₁ : ι₁ → List V₁}
    {L₂ : ι₂ → List V₂} (h₁ : ∀ i, IsHamList G₁ (L₁ i)) (h₂ : ∀ j, IsHamList G₂ (L₂ j))
    {k₁ s₂ : ℕ} (hf₁ : Fair G₁ L₁ k₁) (hb₂ : Balanced L₂ s₂) {a a' : V₁} (haa : G₁.Adj a a')
    (b : V₂) :
    (Finset.univ.filter fun p : ι₁ × ι₂ =>
      s((a, b), (a', b)) ∈ ledges (snake (L₁ p.1) (L₂ p.2))).card = k₁ * s₂ := by
  have hne : ∀ j, L₂ j ≠ [] := fun j h => by simpa [h] using (h₂ j).2.1 b
  rw [Finset.card_filter, Fintype.sum_prod_type]
  have key : ∀ i, (∑ j, if s((a, b), (a', b)) ∈ ledges (snake (L₁ i) (L₂ j)) then 1 else 0) =
      if s(a, a') ∈ ledges (L₁ i) then s₂ else 0 := by
    intro i
    obtain ⟨c, hc⟩ := mem_ledges_snake_cross (V₂ := V₂) (h₁ i).1 haa.ne
    by_cases hA : s(a, a') ∈ ledges (L₁ i)
    · rw [if_pos hA]
      have e : ∀ j, (s((a, b), (a', b)) ∈ ledges (snake (L₁ i) (L₂ j))) ↔
          (if c then (L₂ j).getLast? else (L₂ j).head?) = some b := fun j => by
        rw [hc _ (hne j) b]
        exact ⟨fun h => h.2, fun h => ⟨hA, h⟩⟩
      simp_rw [e]
      rw [← Finset.card_filter]
      cases c
      · simpa using (hb₂ b).1
      · simpa using (hb₂ b).2
    · rw [if_neg hA]
      refine Finset.sum_eq_zero fun j _ => ?_
      rw [if_neg]
      rw [hc _ (hne j) b]
      exact fun h => hA h.1
  refine (Finset.sum_congr rfl (fun i _ => key i)).trans ?_
  rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, smul_eq_mul,
    hf₁ _ (G₁.mem_edgeSet.2 haa)]

end count

section relations

variable {V : Type*} [Fintype V] [DecidableEq V] {ι : Type*} [Fintype ι]

lemma IsHamList.length {G : SimpleGraph V} {l : List V} (h : IsHamList G l) :
    l.length = Fintype.card V := by
  rw [← List.toFinset_card_of_nodup h.1, ← Finset.card_univ]
  congr 1
  ext v
  simp [h.2.1 v]

lemma card_eq_of_balanced {G : SimpleGraph V} {L : ι → List V} (hL : ∀ i, IsHamList G (L i)) {s : ℕ}
    (hb : Balanced L s) [Nonempty V] : Fintype.card ι = Fintype.card V * s := by
  have hh : ∀ i, ∃ h, (L i).head? = some h :=
    fun i => ⟨_, List.head?_eq_head ((hL i).ne_nil (Classical.arbitrary V))⟩
  calc Fintype.card ι = ∑ i : ι, ∑ v : V, (if (L i).head? = some v then 1 else 0) := by
        rw [← Finset.card_univ, Finset.card_eq_sum_ones]
        refine Finset.sum_congr rfl fun i _ => ?_
        obtain ⟨h, hh⟩ := hh i
        simp [hh]
    _ = ∑ v : V, ∑ i : ι, (if (L i).head? = some v then 1 else 0) := Finset.sum_comm
    _ = ∑ _v : V, s := Finset.sum_congr rfl fun v _ => by rw [← Finset.card_filter]; exact (hb v).1
    _ = Fintype.card V * s := by simp

lemma ledges_toFinset {G : SimpleGraph V} [DecidableRel G.Adj] {l : List V} (h : IsHamList G l) :
    G.edgeFinset.filter (fun e => e ∈ ledges l) = (ledges l).toFinset := by
  ext e
  simp only [Finset.mem_filter, mem_edgeFinset, List.mem_toFinset]
  exact ⟨fun h' => h'.2, fun h' => ⟨ledges_sub h.2.2 e h', h'⟩⟩

lemma card_ledges {G : SimpleGraph V} {l : List V} (h : IsHamList G l) :
    (ledges l).toFinset.card = Fintype.card V - 1 := by
  rw [List.toFinset_card_of_nodup (ledges_nodup h.1), length_ledges, h.length]

lemma fair_count {G : SimpleGraph V} [DecidableRel G.Adj] {L : ι → List V}
    (hL : ∀ i, IsHamList G (L i)) {k : ℕ} (hf : Fair G L k) :
    k * G.edgeFinset.card = Fintype.card ι * (Fintype.card V - 1) := by
  calc k * G.edgeFinset.card = ∑ e ∈ G.edgeFinset, k := by rw [Finset.sum_const, smul_eq_mul, mul_comm]
    _ = ∑ e ∈ G.edgeFinset, ∑ i : ι, (if e ∈ ledges (L i) then 1 else 0) := by
        refine Finset.sum_congr rfl fun e he => ?_
        rw [← Finset.card_filter, hf e ((mem_edgeFinset).1 he)]
    _ = ∑ i : ι, ∑ e ∈ G.edgeFinset, (if e ∈ ledges (L i) then 1 else 0) := Finset.sum_comm
    _ = ∑ _i : ι, (Fintype.card V - 1) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.card_filter, ledges_toFinset (hL i), card_ledges (hL i)]
    _ = Fintype.card ι * (Fintype.card V - 1) := by simp

lemma card_edges_ge {G : SimpleGraph V} [DecidableRel G.Adj] {l : List V} (h : IsHamList G l) :
    Fintype.card V - 1 ≤ G.edgeFinset.card := by
  rw [← card_ledges h, ← ledges_toFinset h]
  exact Finset.card_filter_le _ _

lemma card_edges_le (G : SimpleGraph V) [DecidableRel G.Adj] :
    2 * G.edgeFinset.card ≤ Fintype.card V * (Fintype.card V - 1) := by
  have h := G.card_edgeFinset_le_card_choose_two
  rw [Nat.choose_two_right] at h
  calc 2 * G.edgeFinset.card ≤ 2 * (Fintype.card V * (Fintype.card V - 1) / 2) := by omega
    _ ≤ Fintype.card V * (Fintype.card V - 1) := Nat.mul_div_le _ _

end relations

/-- The arithmetic behind the positivity of the mixing weights. -/
lemma pos_aux {n₁ m₁ m₂ s₁ N₁ N₂ k₁ k₂ E₁ E₂ : ℕ} (hn₁ : n₁ = m₁ + 1) (hm₁ : 1 ≤ m₁)
    (hm₂ : 1 ≤ m₂) (hN₁ : N₁ = n₁ * s₁) (hN₂ : 0 < N₂) (hk₁ : k₁ * E₁ = N₁ * m₁)
    (hk₂ : k₂ * E₂ = N₂ * m₂) (hE₁ : m₁ ≤ E₁) (hE₂ : m₂ ≤ E₂) (hE₁' : 2 * E₁ ≤ n₁ * m₁)
    (hs₁ : 0 < s₁) : k₂ * s₁ < N₂ * k₁ := by
  have hE₁p : 0 < E₁ := by omega
  have hE₂p : 0 < E₂ := by omega
  have key : (k₂ * s₁) * (E₁ * E₂) < (N₂ * k₁) * (E₁ * E₂) := by
    have l : (k₂ * s₁) * (E₁ * E₂) = (s₁ * N₂) * (E₁ * m₂) := by
      calc (k₂ * s₁) * (E₁ * E₂) = s₁ * E₁ * (k₂ * E₂) := by ring
        _ = (s₁ * N₂) * (E₁ * m₂) := by rw [hk₂]; ring
    have r : (N₂ * k₁) * (E₁ * E₂) = (s₁ * N₂) * (E₂ * (n₁ * m₁)) := by
      calc (N₂ * k₁) * (E₁ * E₂) = N₂ * E₂ * (k₁ * E₁) := by ring
        _ = (s₁ * N₂) * (E₂ * (n₁ * m₁)) := by rw [hk₁, hN₁]; ring
    have hlt : E₁ * m₂ < E₂ * (n₁ * m₁) := by
      have a1 : E₁ * m₂ ≤ E₁ * E₂ := Nat.mul_le_mul_left _ hE₂
      have a2 : 2 * E₁ * E₂ ≤ n₁ * m₁ * E₂ := Nat.mul_le_mul_right _ hE₁'
      have a3 : 0 < E₁ * E₂ := Nat.mul_pos hE₁p hE₂p
      nlinarith
    rw [l, r]
    exact Nat.mul_lt_mul_of_pos_left hlt (Nat.mul_pos hs₁ hN₂)
  exact Nat.lt_of_mul_lt_mul_right key

section mixed

variable {V₁ V₂ : Type*} [DecidableEq V₁] [DecidableEq V₂]
variable {ι₁ ι₂ : Type*} [Fintype ι₁] [Fintype ι₂]

lemma mem_ledges_map_swap (l : List (V₂ × V₁)) (a : V₁) (b : V₂) (a' : V₁) (b' : V₂) :
    s((a, b), (a', b')) ∈ ledges (l.map Prod.swap) ↔ s((b, a), (b', a')) ∈ ledges l :=
  mem_ledges_map_of_injective Prod.swap_injective l (b, a) (b', a')

lemma sum_fin_prod {c : ℕ} {κ : Type*} [Fintype κ] (g : κ → ℕ) :
    ∑ x : Fin c × κ, g x.2 = c * ∑ y, g y := by
  rw [Fintype.sum_prod_type]
  simp

/-- `cA` copies of the snakes of `(L₁, L₂)` and `cB` swapped copies of the snakes of `(L₂, L₁)`. -/
def mixed (L₁ : ι₁ → List V₁) (L₂ : ι₂ → List V₂) (cA cB : ℕ) :
    (Fin cA × (ι₁ × ι₂)) ⊕ (Fin cB × (ι₂ × ι₁)) → List (V₁ × V₂) :=
  Sum.elim (fun x => snake (L₁ x.2.1) (L₂ x.2.2))
    (fun y => (snake (L₂ y.2.1) (L₁ y.2.2)).map Prod.swap)

theorem mixed_ham {G₁ : SimpleGraph V₁} {G₂ : SimpleGraph V₂} {L₁ : ι₁ → List V₁} {L₂ : ι₂ → List V₂}
    (h₁ : ∀ i, IsHamList G₁ (L₁ i)) (h₂ : ∀ j, IsHamList G₂ (L₂ j)) [Nonempty V₁] [Nonempty V₂]
    (cA cB : ℕ) : ∀ x, IsHamList (G₁ □ G₂) (mixed L₁ L₂ cA cB x) := by
  rintro (⟨_, i, j⟩ | ⟨_, j, i⟩)
  · refine ⟨snake_nodup (h₁ i).1 (h₂ j).1, fun v => (mem_snake _ _ _).2 ⟨(h₁ i).2.1 _, (h₂ j).2.1 _⟩,
      isChain_snake (h₁ i).2.2 (h₂ j).2.2 ((h₂ j).ne_nil (Classical.arbitrary V₂))⟩
  · refine ⟨(snake_nodup (h₂ j).1 (h₁ i).1).map Prod.swap_injective, fun v => ?_, ?_⟩
    · exact List.mem_map.2 ⟨v.swap, (mem_snake _ _ _).2 ⟨(h₂ j).2.1 _, (h₁ i).2.1 _⟩, Prod.swap_swap v⟩
    · show List.IsChain _ ((snake (L₂ j) (L₁ i)).map Prod.swap)
      rw [List.isChain_map]
      exact (isChain_snake (h₂ j).2.2 (h₁ i).2.2 ((h₁ i).ne_nil (Classical.arbitrary V₁))).imp
        (fun p q h => (boxProdComm G₂ G₁).map_adj_iff.2 h)

theorem mixed_fair {G₁ : SimpleGraph V₁} {G₂ : SimpleGraph V₂} {L₁ : ι₁ → List V₁}
    {L₂ : ι₂ → List V₂} (h₁ : ∀ i, IsHamList G₁ (L₁ i)) (h₂ : ∀ j, IsHamList G₂ (L₂ j))
    {k₁ s₁ k₂ s₂ : ℕ} (hf₁ : Fair G₁ L₁ k₁) (hb₁ : Balanced L₁ s₁) (hf₂ : Fair G₂ L₂ k₂)
    (hb₂ : Balanced L₂ s₂) {cA cB : ℕ} (hA : k₂ * s₁ + cA = Fintype.card ι₂ * k₁)
    (hB : k₁ * s₂ + cB = Fintype.card ι₁ * k₂) :
    Fair (G₁ □ G₂) (mixed L₁ L₂ cA cB) (cA * (Fintype.card ι₁ * k₂) + cB * (k₂ * s₁)) := by
  intro e he
  have hsplit : (Finset.univ.filter fun x => e ∈ ledges (mixed L₁ L₂ cA cB x)).card =
      cA * (Finset.univ.filter fun p : ι₁ × ι₂ => e ∈ ledges (snake (L₁ p.1) (L₂ p.2))).card +
      cB * (Finset.univ.filter fun q : ι₂ × ι₁ =>
        e ∈ ledges ((snake (L₂ q.1) (L₁ q.2)).map Prod.swap)).card := by
    rw [Finset.card_filter, Finset.card_filter, Finset.card_filter, Fintype.sum_sum_type]
    congr 1
    · exact sum_fin_prod (fun p : ι₁ × ι₂ => if e ∈ ledges (snake (L₁ p.1) (L₂ p.2)) then 1 else 0)
    · exact sum_fin_prod (fun q : ι₂ × ι₁ =>
        if e ∈ ledges ((snake (L₂ q.1) (L₁ q.2)).map Prod.swap) then 1 else 0)
  rw [hsplit]
  induction e using Sym2.ind with
  | _ x y =>
  obtain ⟨a, b⟩ := x
  obtain ⟨a', b'⟩ := y
  rw [mem_edgeSet, boxProd_adj] at he
  rcases he with ⟨haa, hbb⟩ | ⟨hbb, haa⟩
  · -- an edge between two fibres
    simp only at haa hbb
    subst hbb
    rw [snake_count_cross h₁ h₂ hf₁ hb₂ haa b]
    have hB' : (Finset.univ.filter fun q : ι₂ × ι₁ =>
        s((a, b), (a', b)) ∈ ledges ((snake (L₂ q.1) (L₁ q.2)).map Prod.swap)).card =
        Fintype.card ι₂ * k₁ := by
      simp_rw [mem_ledges_map_swap]
      exact snake_count_fibre h₂ hf₁ b haa
    rw [hB', ← hA, ← hB]
    ring
  · -- an edge inside a fibre
    simp only at haa hbb
    subst haa
    rw [snake_count_fibre h₁ hf₂ a hbb]
    have hB' : (Finset.univ.filter fun q : ι₂ × ι₁ =>
        s((a, b), (a, b')) ∈ ledges ((snake (L₂ q.1) (L₁ q.2)).map Prod.swap)).card =
        k₂ * s₁ := by
      simp_rw [mem_ledges_map_swap]
      exact snake_count_cross h₂ h₁ hf₂ hb₁ hbb a
    rw [hB']

end mixed

section aut

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Automorphisms of `G` as permutations. -/
abbrev AutG (G : SimpleGraph V) := {σ : Equiv.Perm V // ∀ a b, G.Adj (σ a) (σ b) ↔ G.Adj a b}

noncomputable instance (G : SimpleGraph V) : Fintype (AutG G) :=
  Fintype.ofFinite _

instance (G : SimpleGraph V) : Nonempty (AutG G) := ⟨⟨Equiv.refl V, fun _ _ => Iff.rfl⟩⟩

lemma aut_symm {G : SimpleGraph V} (σ : AutG G) (a b : V) :
    G.Adj (σ.1.symm a) (σ.1.symm b) ↔ G.Adj a b := by
  rw [← σ.2 (σ.1.symm a) (σ.1.symm b)]
  simp

/-- `ψ⁻¹ ∘ σ ∘ φ`. -/
def autConj {G : SimpleGraph V} (φ ψ σ : AutG G) : AutG G :=
  ⟨φ.1.trans (σ.1.trans ψ.1.symm), fun a b => by
    simp only [Equiv.trans_apply]
    rw [aut_symm ψ, σ.2, φ.2]⟩

def autInv {G : SimpleGraph V} (σ : AutG G) : AutG G := ⟨σ.1.symm, aut_symm σ⟩

/-- Defined by the same formula as in statement #339 / #334. -/
def IsVertexTransitive (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

lemma stab_card {G : SimpleGraph V} (hvt : IsVertexTransitive G) (x v x₀ : V) :
    (Finset.univ.filter fun σ : AutG G => σ.1 x = v).card =
      (Finset.univ.filter fun σ : AutG G => σ.1 x₀ = x₀).card := by
  obtain ⟨φ, hφ⟩ := hvt x₀ x
  obtain ⟨ψ, hψ⟩ := hvt x₀ v
  let φ' : AutG G := ⟨φ.toEquiv, fun a b => φ.map_adj_iff⟩
  let ψ' : AutG G := ⟨ψ.toEquiv, fun a b => ψ.map_adj_iff⟩
  refine Finset.card_nbij' (autConj φ' ψ') (autConj (autInv φ') (autInv ψ')) ?_ ?_ ?_ ?_
  · intro σ hσ
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at hσ ⊢
    show ψ.symm (σ.1 (φ x₀)) = x₀
    rw [hφ, hσ, ← hψ]
    exact ψ.symm_apply_apply x₀
  · intro τ hτ
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at hτ ⊢
    show ψ (τ.1 (φ.symm x)) = v
    rw [← hφ, φ.symm_apply_apply, hτ, hψ]
  · intro σ _
    apply Subtype.ext
    ext y
    show ψ (ψ.symm (σ.1 (φ (φ.symm y)))) = σ.1 y
    simp
  · intro τ _
    apply Subtype.ext
    ext y
    show ψ.symm (ψ (τ.1 (φ.symm (φ y)))) = τ.1 y
    simp

variable {ι : Type*} [Fintype ι]

/-- All images of a family under automorphisms. -/
def balancedFam (G : SimpleGraph V) (L : ι → List V) : ι × AutG G → List V :=
  fun p => (L p.1).map p.2.1

lemma balancedFam_ham {G : SimpleGraph V} {L : ι → List V} (hL : ∀ i, IsHamList G (L i)) :
    ∀ p, IsHamList G (balancedFam G L p) := by
  rintro ⟨i, σ⟩
  refine ⟨(hL i).1.map σ.1.injective, fun v => List.mem_map.2 ⟨σ.1.symm v, (hL i).2.1 _, by simp⟩, ?_⟩
  rw [balancedFam, List.isChain_map]
  exact (hL i).2.2.imp (fun x y h => (σ.2 x y).2 h)

lemma balancedFam_fair {G : SimpleGraph V} {L : ι → List V} {k : ℕ} (hf : Fair G L k) :
    Fair G (balancedFam G L) (Fintype.card (AutG G) * k) := by
  intro e he
  induction e using Sym2.ind with
  | _ x y =>
  rw [Finset.card_filter, Fintype.sum_prod_type, Finset.sum_comm]
  have key : ∀ σ : AutG G, (∑ i : ι, if s(x, y) ∈ ledges (balancedFam G L (i, σ)) then 1 else 0) = k := by
    intro σ
    have e1 : ∀ i, s(x, y) ∈ ledges (balancedFam G L (i, σ)) ↔
        s(σ.1.symm x, σ.1.symm y) ∈ ledges (L i) := by
      intro i
      have := mem_ledges_map_of_injective σ.1.injective (L i) (σ.1.symm x) (σ.1.symm y)
      simp only [Equiv.apply_symm_apply] at this
      exact this
    simp_rw [e1]
    rw [← Finset.card_filter]
    exact hf _ ((mem_edgeSet G).2 ((aut_symm σ x y).2 ((mem_edgeSet G).1 he)))
  rw [Finset.sum_congr rfl (fun σ _ => key σ)]
  simp

lemma balancedFam_balanced {G : SimpleGraph V} (hvt : IsVertexTransitive G) {L : ι → List V}
    (hL : ∀ i, IsHamList G (L i)) [Nonempty V] (x₀ : V) :
    Balanced (balancedFam G L)
      (Fintype.card ι * (Finset.univ.filter fun σ : AutG G => σ.1 x₀ = x₀).card) := by
  intro v
  have hne : ∀ i, L i ≠ [] := fun i => (hL i).ne_nil (Classical.arbitrary V)
  constructor
  · rw [Finset.card_filter, Fintype.sum_prod_type]
    have key : ∀ i, (∑ σ : AutG G, if (balancedFam G L (i, σ)).head? = some v then 1 else 0) =
        (Finset.univ.filter fun σ : AutG G => σ.1 x₀ = x₀).card := by
      intro i
      have e1 : ∀ σ : AutG G, (balancedFam G L (i, σ)).head? = some v ↔
          σ.1 ((L i).head (hne i)) = v := by
        intro σ
        rw [balancedFam, List.head?_map, List.head?_eq_head (hne i)]
        simp
      simp_rw [e1]
      rw [← Finset.card_filter]
      exact stab_card hvt _ _ _
    rw [Finset.sum_congr rfl (fun i _ => key i)]
    simp
  · rw [Finset.card_filter, Fintype.sum_prod_type]
    have key : ∀ i, (∑ σ : AutG G, if (balancedFam G L (i, σ)).getLast? = some v then 1 else 0) =
        (Finset.univ.filter fun σ : AutG G => σ.1 x₀ = x₀).card := by
      intro i
      have e1 : ∀ σ : AutG G, (balancedFam G L (i, σ)).getLast? = some v ↔
          σ.1 ((L i).getLast (hne i)) = v := by
        intro σ
        rw [balancedFam, List.getLast?_map, List.getLast?_eq_getLast (hne i)]
        simp
      simp_rw [e1]
      rw [← Finset.card_filter]
      exact stab_card hvt _ _ _
    rw [Finset.sum_congr rfl (fun i _ => key i)]
    simp

end aut

section walks

variable {V : Type*} [DecidableEq V] {G : SimpleGraph V}

lemma mem_edges_iff_ledges : ∀ {u v : V} (p : G.Walk u v) (e : Sym2 V),
    e ∈ p.edges ↔ e ∈ ledges p.support
  | _, _, .nil, e => by simp
  | _, _, .cons h p, e => by
      rw [Walk.edges_cons, Walk.support_cons, List.mem_cons, mem_edges_iff_ledges p e,
        Walk.support_eq_cons p, ledges_cons_cons, List.mem_cons]

lemma support_ofSupport : ∀ (l : List V) (hne : l ≠ []) (hc : l.IsChain G.Adj),
    (Walk.ofSupport l hne hc).support = l
  | [], hne, _ => absurd rfl hne
  | [_], _, _ => rfl
  | a :: b :: l, _, hc => by
      have ih := support_ofSupport (b :: l) (List.cons_ne_nil b l) hc.of_cons
      exact (congrArg (a :: ·) ih : _)

end walks

section final

variable {V : Type} [Fintype V] [DecidableEq V]

/-- The conclusion of statement #339 (Fair Traversal) for one graph, word for word. -/
def FTConcl (G : SimpleGraph V) : Prop :=
  ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
    ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
      (∀ i, (P i).IsHamiltonian) ∧
      ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k

lemma toLists {G : SimpleGraph V} (h : FTConcl G) :
    ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧ ∃ L : Fin r → List V, (∀ i, IsHamList G (L i)) ∧ Fair G L k := by
  obtain ⟨r, k, hr, hk, a, b, P, hP, hc⟩ := h
  refine ⟨r, k, hr, hk, fun i => (P i).support,
    fun i => ⟨(hP i).isPath.support_nodup, (hP i).mem_support, (P i).isChain_adj_support⟩,
    fun e he => ?_⟩
  rw [← hc e he]
  congr 1
  ext i
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  exact (mem_edges_iff_ledges (P i) e).symm

lemma card_filter_equiv {ι κ : Type*} [Fintype ι] [Fintype κ] (eqv : κ ≃ ι) (p : ι → Prop)
    [DecidablePred p] :
    (Finset.univ.filter fun j => p (eqv j)).card = (Finset.univ.filter p).card := by
  rw [← Fintype.card_subtype, ← Fintype.card_subtype]
  exact Fintype.card_congr (eqv.subtypeEquiv fun _ => Iff.rfl)

lemma ofLists {G : SimpleGraph V} {ι : Type*} [Fintype ι] [Nonempty ι] (L : ι → List V)
    (hL : ∀ i, IsHamList G (L i)) {k : ℕ} (hf : Fair G L k) (hk : 0 < k) [Nonempty V] :
    FTConcl G := by
  let eqv := Fintype.equivFin ι
  have hne : ∀ i, L i ≠ [] := fun i => (hL i).ne_nil (Classical.arbitrary V)
  refine ⟨Fintype.card ι, k, Fintype.card_pos, hk, fun j => (L (eqv.symm j)).head (hne _),
    fun j => (L (eqv.symm j)).getLast (hne _), fun j => Walk.ofSupport _ (hne _) (hL _).2.2, ?_, ?_⟩
  · intro j v
    rw [support_ofSupport]
    exact List.count_eq_one_of_mem (hL _).1 ((hL _).2.1 v)
  · intro e he
    rw [← hf e he]
    have : ∀ j, e ∈ (Walk.ofSupport _ (hne (eqv.symm j)) (hL (eqv.symm j)).2.2).edges ↔
        e ∈ ledges (L (eqv.symm j)) := fun j => by
      rw [mem_edges_iff_ledges, support_ofSupport]
    simp_rw [this]
    exact card_filter_equiv eqv.symm (fun i => e ∈ ledges (L i))

/-- **Theorem 3.** Fair Traversal (the conclusion of statement #339) passes to Cartesian products of
vertex-transitive graphs with at least two vertices. -/
theorem ft_boxProd {W : Type} [Fintype W] [DecidableEq W] (G : SimpleGraph V) (H : SimpleGraph W)
    (hGv : IsVertexTransitive G) (hHv : IsVertexTransitive H) (hV : 2 ≤ Fintype.card V)
    (hW : 2 ≤ Fintype.card W) (hG : FTConcl G) (hH : FTConcl H) : FTConcl (G □ H) := by
  classical
  have : Nonempty V := Fintype.card_pos_iff.1 (by omega)
  have : Nonempty W := Fintype.card_pos_iff.1 (by omega)
  obtain ⟨r₁, k₁, hr₁, hk₁, L₁, hL₁, hf₁⟩ := toLists hG
  obtain ⟨r₂, k₂, hr₂, hk₂, L₂, hL₂, hf₂⟩ := toLists hH
  have : Nonempty (Fin r₁) := ⟨⟨0, hr₁⟩⟩
  have : Nonempty (Fin r₂) := ⟨⟨0, hr₂⟩⟩
  let x₀ : V := Classical.arbitrary V
  let y₀ : W := Classical.arbitrary W
  set c₁ := (Finset.univ.filter fun σ : AutG G => σ.1 x₀ = x₀).card
  set c₂ := (Finset.univ.filter fun σ : AutG H => σ.1 y₀ = y₀).card
  set M₁ := balancedFam G L₁
  set M₂ := balancedFam H L₂
  have hM₁ := balancedFam_ham hL₁
  have hM₂ := balancedFam_ham hL₂
  have hfM₁ := balancedFam_fair (G := G) hf₁
  have hfM₂ := balancedFam_fair (G := H) hf₂
  have hbM₁ := balancedFam_balanced hGv hL₁ x₀
  have hbM₂ := balancedFam_balanced hHv hL₂ y₀
  set N₁ := Fintype.card (Fin r₁ × AutG G)
  set N₂ := Fintype.card (Fin r₂ × AutG H)
  set K₁ := Fintype.card (AutG G) * k₁
  set K₂ := Fintype.card (AutG H) * k₂
  set S₁ := Fintype.card (Fin r₁) * c₁
  set S₂ := Fintype.card (Fin r₂) * c₂
  have hAut₁ : 0 < Fintype.card (AutG G) := Fintype.card_pos_iff.2 ⟨⟨Equiv.refl V, fun _ _ => Iff.rfl⟩⟩
  have hAut₂ : 0 < Fintype.card (AutG H) := Fintype.card_pos_iff.2 ⟨⟨Equiv.refl W, fun _ _ => Iff.rfl⟩⟩
  have hN₁p : 0 < N₁ := Fintype.card_pos
  have hN₂p : 0 < N₂ := Fintype.card_pos
  have hK₁p : 0 < K₁ := Nat.mul_pos hAut₁ hk₁
  have hK₂p : 0 < K₂ := Nat.mul_pos hAut₂ hk₂
  have hN₁ : N₁ = Fintype.card V * S₁ := card_eq_of_balanced hM₁ hbM₁
  have hN₂ : N₂ = Fintype.card W * S₂ := card_eq_of_balanced hM₂ hbM₂
  have hS₁p : 0 < S₁ := by
    rcases Nat.eq_zero_or_pos S₁ with h | h
    · rw [h, mul_zero] at hN₁; omega
    · exact h
  have hS₂p : 0 < S₂ := by
    rcases Nat.eq_zero_or_pos S₂ with h | h
    · rw [h, mul_zero] at hN₂; omega
    · exact h
  have hE₁ := fair_count hM₁ hfM₁
  have hE₂ := fair_count hM₂ hfM₂
  have hEg₁ := card_edges_ge (hM₁ (Classical.arbitrary _))
  have hEg₂ := card_edges_ge (hM₂ (Classical.arbitrary _))
  have hEl₁ := card_edges_le G
  have hEl₂ := card_edges_le H
  have hlt₁ : K₂ * S₁ < N₂ * K₁ :=
    pos_aux (n₁ := Fintype.card V) (m₁ := Fintype.card V - 1) (m₂ := Fintype.card W - 1)
      (by omega) (by omega) (by omega) hN₁ hN₂p hE₁ hE₂ hEg₁ hEg₂ hEl₁ hS₁p
  have hlt₂ : K₁ * S₂ < N₁ * K₂ :=
    pos_aux (n₁ := Fintype.card W) (m₁ := Fintype.card W - 1) (m₂ := Fintype.card V - 1)
      (by omega) (by omega) (by omega) hN₂ hN₁p hE₂ hE₁ hEg₂ hEg₁ hEl₂ hS₂p
  obtain ⟨cA, hcA⟩ := Nat.exists_eq_add_of_lt hlt₁
  obtain ⟨cB, hcB⟩ := Nat.exists_eq_add_of_lt hlt₂
  have hA : K₂ * S₁ + (cA + 1) = N₂ * K₁ := by omega
  have hB : K₁ * S₂ + (cB + 1) = N₁ * K₂ := by omega
  have : Nonempty ((Fin (cA + 1) × ((Fin r₁ × AutG G) × (Fin r₂ × AutG H))) ⊕
      (Fin (cB + 1) × ((Fin r₂ × AutG H) × (Fin r₁ × AutG G)))) :=
    ⟨Sum.inl (0, Classical.arbitrary _, Classical.arbitrary _)⟩
  exact ofLists (mixed M₁ M₂ (cA + 1) (cB + 1)) (mixed_ham hM₁ hM₂ _ _)
    (mixed_fair hM₁ hM₂ hfM₁ hbM₁ hfM₂ hbM₂ hA hB)
    (Nat.add_pos_left (Nat.mul_pos (Nat.succ_pos _) (Nat.mul_pos hN₁p hK₂p)) _)

end final

end FTProduct

#print axioms FTProduct.ft_boxProd

===== FILE Check.lean =====
import FTAbelian
import GDProduct
import FTProduct

/-!
# Independent check: Fair Traversal for Cayley graphs of finite abelian groups, and the product theorems

This file restates, without using any definition from `FTAbelian.lean`, `GDProduct.lean` or
`FTProduct.lean`, what the proofs establish (one exception: the hypercube example in section 4 uses
`GDProduct.hammingGraph`, whose definition is displayed there), and prints the axioms of every main
theorem.
Sections 1–3: Theorem 1 against statement #339. Section 4: Theorem 2 against statement #334.
Section 5: Theorem 3 against statement #339.

**The conjecture** (Luc Gillibert and GPT 6 Astra, "The Fair Traversal Conjecture", note dated
17 November 2026, https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex):
every connected vertex-transitive graph with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly: there are positive integers `r, k`
and Hamiltonian paths `P_1, …, P_r`, not necessarily distinct, such that every edge lies on exactly `k`
of them.

**The Left to Solve statement** (`statements/gillibert-fair-traversal.lean` in
GuillaumeBAUD-coder/open-math-agents, merged in PR #339, author @Gillibert; checked against upstream
`main` at commit 294c8ce671ef8d963d5a1496d30f42998562ac55, and again for v1.1 at commit
c5a7aa9364ac9e347d384440dc5a8a1515f48ef0, unchanged) is copied below as `IsVertexTransitive` and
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

**The Left to Solve statement of Geodesic Deletion** (`statements/gillibert-geodesic-deletion.lean`,
merged in PR #334, author @Gillibert; checked against upstream `main` at commit
c5a7aa9364ac9e347d384440dc5a8a1515f48ef0) has the same `IsVertexTransitive` (character for character)
and the `main`

```
theorem main :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  sorry
```

Its conclusion is copied below as `GeodesicDeletion`. We do not prove that statement either; section 4
proves that its conclusion passes from a connected graph `H` to `G □ H` for every connected `G`.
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

/-! ## 4. Theorem 2: Geodesic Deletion and Cartesian products (statement #334)

`GeodesicDeletion G` is the conclusion of #334's `main`, verbatim, for one fixed graph `G`. (The binder
`{V : Type*}` is more general than #334's `{V : Type}`; nothing else differs.) #334's
`IsVertexTransitive` is character for character the one copied above from #339. -/

/-- The conclusion of the Left to Solve statement (#334), verbatim, for a fixed graph `G`. -/
def GeodesicDeletion {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
    (G.induce {x | x ∉ p.support}).Connected

/-- `GDProduct.GDPlus` is exactly this predicate (checked by the elaborator). Its definition in
`GDProduct.lean` reads
```
def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
    (H.induce {x | x ∉ p.support}).Connected
``` -/
example {V : Type*} (G : SimpleGraph V) : GDProduct.GDPlus G ↔ GeodesicDeletion G := Iff.rfl

/-- **Theorem 2** (the one-sided theorem, faithful to NOTE.md §3): if `G₁` and `G₂` are connected and
`G₂` satisfies the conclusion of #334, then so does `G₁ □ G₂`. No finiteness, no
vertex-transitivity and no condition on `G₁` beyond connectedness. -/
theorem theorem2 {α β : Type*} (G₁ : SimpleGraph α) (G₂ : SimpleGraph β)
    (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GeodesicDeletion G₂) :
    GeodesicDeletion (G₁ □ G₂) :=
  GDProduct.gdPlus_boxProd h₁ h₂ hgd

/-- A **corollary with extra hypotheses** (both factors finite and vertex-transitive, `H` with at least
three vertices): then `G □ H` satisfies every hypothesis of #334 as well as its conclusion. This is
`GDProduct.geodesicDeletion_boxProd`, restated with the verbatim definitions. -/
theorem main_334_boxProd :
    ∀ {V W : Type} [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
      G.Connected → IsVertexTransitive G → H.Connected → IsVertexTransitive H →
      3 ≤ Fintype.card W → GeodesicDeletion H →
      (G □ H).Connected ∧ IsVertexTransitive (G □ H) ∧ 3 ≤ Fintype.card (V × W) ∧
        GeodesicDeletion (G □ H) :=
  fun G H hG hGt hH hHt hW hgd => GDProduct.geodesicDeletion_boxProd G H hG hGt hH hHt hW hgd

/-- Non-vacuity: the rook graph `K₃ □ K₃` (Mathlib's complete graph `⊤` and box product) satisfies
the conclusion of #334, from `K₃` (a base case of Gillibert's note). -/
theorem rook33_geodesicDeletion :
    GeodesicDeletion ((⊤ : SimpleGraph (Fin 3)) □ (⊤ : SimpleGraph (Fin 3))) :=
  theorem2 _ _ connected_top connected_top (GDProduct.gdPlus_top (by simp))

/-- Hypercubes `Q_d`, `d ≥ 2`, as `GDProduct.hammingGraph d 2`, whose definition reads
```
def hammingGraph (d q : ℕ) : SimpleGraph (Fin d → Fin q) where
  Adj x y := hammingDist x y = 1
```
(adjacent iff the words differ in exactly one coordinate). -/
example (d : ℕ) : GeodesicDeletion (GDProduct.hammingGraph (d + 2) 2) := GDProduct.gdPlus_hypercube d

/-! ## 5. Theorem 3: Fair Traversal and Cartesian products (statement #339)

`FTProduct.FTConcl` is #339's conclusion. Its definition in `FTProduct.lean`, under the section
variables `{V : Type} [Fintype V] [DecidableEq V]`, reads
```
def FTConcl (G : SimpleGraph V) : Prop :=
  ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
    ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
      (∀ i, (P i).IsHamiltonian) ∧
      ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
```
and the elaborator checks below that it is `FairFamily`, the verbatim copy of #339's conclusion. -/

example {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) :
    FTProduct.FTConcl G ↔ FairFamily G := Iff.rfl

/-- **Theorem 3**: if `G` and `H` are finite vertex-transitive graphs with at least two vertices that
satisfy the conclusion of #339, then so does `G □ H`. (Connectedness is not assumed: the conclusion of
#339 gives a Hamiltonian path, hence connectedness.) All binders are explicit here. -/
theorem theorem3 :
    ∀ {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
      (G : SimpleGraph V) (H : SimpleGraph W),
      IsVertexTransitive G → IsVertexTransitive H → 2 ≤ Fintype.card V → 2 ≤ Fintype.card W →
      FairFamily G → FairFamily H → FairFamily (G □ H) :=
  fun G H hGv hHv hV hW hG hH => FTProduct.ft_boxProd G H hGv hHv hV hW hG hH

/-- Theorem 3 in #339's form: when `G` and `H` satisfy all hypotheses and the conclusion of #339,
so does `G □ H`. -/
theorem main_339_boxProd :
    ∀ {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
      (G : SimpleGraph V) (H : SimpleGraph W),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V → FairFamily G →
      H.Connected → IsVertexTransitive H → 2 ≤ Fintype.card W → FairFamily H →
      (G □ H).Connected ∧ IsVertexTransitive (G □ H) ∧ 2 ≤ Fintype.card (V × W) ∧
        FairFamily (G □ H) := by
  intro V W _ _ _ _ G H hG hGv hV hGf hH hHv hW hHf
  refine ⟨hG.boxProd hH, GDProduct.isVertexTransitive_boxProd hGv hHv, ?_,
    theorem3 G H hGv hHv hV hW hGf hHf⟩
  rw [Fintype.card_prod]
  nlinarith

/-- Non-vacuity: `C₅ □ C₅`, with `C₅ = Cay(ℤ/5, {1, 4})` from section 3. -/
theorem cycle5_box_cycle5_fair :
    FairFamily (cay (ZMod 5) {1, 4} (by decide) (by decide) □
      cay (ZMod 5) {1, 4} (by decide) (by decide)) := by
  have hvt : IsVertexTransitive (cay (ZMod 5) {1, 4} (by decide) (by decide)) :=
    isVertexTransitive_of_hasAbelianLabelling _
      ⟨ZMod 5, inferInstance, inferInstance, inferInstance, Equiv.refl _, {1, 4}, fun _ _ => Iff.rfl⟩
  exact theorem3 _ _ hvt hvt (by simp) (by simp) cycle5_fair cycle5_fair

end FTCheck

/-! ## Axioms -/

#print axioms FTCheck.main_339_with_abelian_labelling
#print axioms FTCheck.isVertexTransitive_of_hasAbelianLabelling
#print axioms FTCheck.theorem1
#print axioms FTCheck.cycle5_fair
#print axioms FTAbelian.main_abelian_cayley
#print axioms FTAbelian.fair_traversal_cayley
#print axioms FTAbelian.weber
#print axioms FTCheck.theorem2
#print axioms FTCheck.main_334_boxProd
#print axioms FTCheck.rook33_geodesicDeletion
#print axioms FTCheck.theorem3
#print axioms FTCheck.main_339_boxProd
#print axioms FTCheck.cycle5_box_cycle5_fair
#print axioms GDProduct.gdPlus_boxProd
#print axioms GDProduct.geodesicDeletion_boxProd
#print axioms GDProduct.gd_boxProd
#print axioms GDProduct.gdPlus_hamming
#print axioms GDProduct.gdPlus_hypercube
#print axioms FTProduct.ft_boxProd

===== FILE BUILD-LOG.txt =====
Build log: Lean v4.33.1 / Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 (the Left to Solve CI pin), from-scratch build
of this package's four modules (.lake/build removed first; Mathlib already compiled), 2026-11-27T23:13:41Z. Exit code 0.
The lake output below is unedited. The 33 warnings are linter notices (unused simp arguments, section variables included
but unused, deprecated lemma names); none is a proof warning. There is no `declaration uses 'sorry'` line.

$ rm -rf .lake/build && lake build
⚠ [8706/8713] Built GDProduct (10s)
warning: GDProduct.lean:544:12: This simp argument is unused:
  Walk.cons_isPath_iff

Hint: Omit it from the simp argument list.
  [apply] simp at hpath

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
info: GDProduct.lean:572:0: 'GDProduct.gdPlus_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:573:0: 'GDProduct.geodesicDeletion_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:574:0: 'GDProduct.gd_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:575:0: 'GDProduct.gdPlus_hamming' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:576:0: 'GDProduct.gdPlus_hypercube' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8708/8713] Built FTProduct (12s)
warning: FTProduct.lean:369:0: automatically included section variable(s) unused in theorem `FTProduct.IsHamList.ne_nil`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:452:17: `List.head?_eq_head` has been deprecated: Use `List.head?_eq_some_head` instead
warning: FTProduct.lean:490:0: automatically included section variable(s) unused in theorem `FTProduct.card_edges_le`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:500:51: Variable name `hn₁` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hn₁

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: FTProduct.lean:527:0: automatically included section variable(s) unused in theorem `FTProduct.mem_ledges_map_swap`:
  [DecidableEq V₁]
  [DecidableEq V₂]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V₁] [DecidableEq V₂] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:542:0: automatically included section variable(s) unused in theorem `FTProduct.mixed_ham`:
  [Fintype ι₁]
  [Fintype ι₂]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype ι₁] [Fintype ι₂] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:614:0: automatically included section variable(s) unused in theorem `FTProduct.aut_symm`:
  [Fintype V]
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:665:0: automatically included section variable(s) unused in theorem `FTProduct.balancedFam_ham`:
  [Fintype V]
  [DecidableEq V]
  [Fintype ι]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] [DecidableEq V] [Fintype ι] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:706:41: `List.head?_eq_head` has been deprecated: Use `List.head?_eq_some_head` instead
warning: FTProduct.lean:720:44: `List.getLast?_eq_getLast` has been deprecated: Use `List.getLast?_eq_some_getLast` instead
warning: FTProduct.lean:739:8: `SimpleGraph.Walk.support_eq_cons` has been deprecated: Use `SimpleGraph.Walk.cons_tail_support` instead

Note: The updated constant has a different type:
  ∀ {V : Type u} {G : SimpleGraph V} {u v : V} (p : G.Walk u v), u :: p.support.tail = p.support
instead of
  ∀ {V : Type u} {G : SimpleGraph V} {u v : V} (p : G.Walk u v), p.support = u :: p.support.tail
warning: FTProduct.lean:734:0: automatically included section variable(s) unused in theorem `FTProduct.mem_edges_iff_ledges`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:741:0: automatically included section variable(s) unused in theorem `FTProduct.support_ofSupport`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:762:0: automatically included section variable(s) unused in theorem `FTProduct.toLists`:
  [Fintype V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:780:0: automatically included section variable(s) unused in theorem `FTProduct.ofLists`:
  [Fintype V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
info: FTProduct.lean:871:0: 'FTProduct.ft_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8710/8713] Built FTAbelian (13s)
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
ℹ [8712/8713] Built Check (12s)
info: Check.lean:245:0: 'FTCheck.main_339_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:246:0: 'FTCheck.isVertexTransitive_of_hasAbelianLabelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:247:0: 'FTCheck.theorem1' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:248:0: 'FTCheck.cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:249:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:250:0: 'FTAbelian.fair_traversal_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:251:0: 'FTAbelian.weber' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:252:0: 'FTCheck.theorem2' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:253:0: 'FTCheck.main_334_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:254:0: 'FTCheck.rook33_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:255:0: 'FTCheck.theorem3' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:256:0: 'FTCheck.main_339_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:257:0: 'FTCheck.cycle5_box_cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:258:0: 'GDProduct.gdPlus_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:259:0: 'GDProduct.geodesicDeletion_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:260:0: 'GDProduct.gd_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:261:0: 'GDProduct.gdPlus_hamming' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:262:0: 'GDProduct.gdPlus_hypercube' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:263:0: 'FTProduct.ft_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (8713 jobs).

$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTAbelian.lean
907:restricted to graphs that admit a regular abelian group of automorphisms** (equivalently, Cayley
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" GDProduct.lean
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTProduct.lean
8:for word as `FTConcl`, then so does `G □ H`. (Connectivity is not needed.) No sorry; axioms propext,
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" Check.lean
36:  sorry
54:  sorry
(every match is inside a comment or docstring: FTAbelian.lean:907 is the English word 'admit'; FTProduct.lean:8 is
 the phrase 'No sorry' in the module docstring; the Check.lean matches are in the module docstring quoting the
 upstream Left to Solve statements #339 and #334, whose proofs are 'sorry' because the conjectures are open)

$ wc -l FTAbelian.lean GDProduct.lean FTProduct.lean Check.lean
     928 FTAbelian.lean
     576 GDProduct.lean
     871 FTProduct.lean
     263 Check.lean
    2638 total

$ shasum -a 256 FTAbelian.lean GDProduct.lean FTProduct.lean Check.lean
d4773d490f9a9dc6282b610097ad1a32c4091dcacf69554616f32b19ca883980  FTAbelian.lean
33f511a854188540f36a89e746550b4eb0ec87fa3a6fecdcc2f1c7941fd9e84d  GDProduct.lean
d91c7a466f089eb8ef2f511603a82adac0314d5d1112cca6ba9c0e5543462ff4  FTProduct.lean
4fd7591de8ee4ba94cbcef67169867eb043dfaf16d3610efcb8997c131302e20  Check.lean

$ lake env lean --version
Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)

$ git -C .lake/packages/mathlib rev-parse HEAD
0df444a360eaa60ab8c11dca51a86af692955474

===== FILE lakefile.toml =====
name = "ftabelian"
defaultTargets = ["FTAbelian", "GDProduct", "FTProduct", "Check"]

# Mathlib is pinned to one commit (the v4.33.1 release, the version used by Left to Solve CI);
# lean-toolchain names the matching Lean.
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "0df444a360eaa60ab8c11dca51a86af692955474"

[[lean_lib]]
name = "FTAbelian"

[[lean_lib]]
name = "GDProduct"

[[lean_lib]]
name = "FTProduct"

[[lean_lib]]
name = "Check"

===== FILE lean-toolchain =====
leanprover/lean4:v4.33.1

===== FILE CITATION.cff =====
cff-version: 1.2.0
message: "If you use these results, please cite them as below."
title: "Fair Traversal for abelian Cayley graphs, product theorems, and degree-4 Geodesic Deletion: partial results on Gillibert's vertex-transitive graph conjectures (partly Lean-checked)"
authors:
  - family-names: Kao
    given-names: Ming-Chih
    affiliation: Stanford University
type: software
abstract: >-
  Partial results on two open conjectures of Luc Gillibert about finite connected vertex-transitive graphs. Fair
  Traversal: the graph has a nonempty finite multiset of Hamiltonian paths covering every edge equally often.
  Geodesic Deletion: deleting the vertices of any geodesic leaves a connected graph. Lean-checked (Lean 4 / Mathlib,
  Lean v4.33.1): Theorem 1, Fair Traversal holds for every connected Cayley graph of a finite abelian group with at
  least two vertices (equivalently, every such graph that admits a transitive abelian subgroup of automorphisms); the
  Lean theorem is the Left to Solve statement (PR #339) with an abelian-labelling hypothesis in place of
  vertex-transitivity and the same conclusion. Theorem 2 (Lean-checked since v1.1): if G2 is connected and deleting
  any geodesic of G2 leaves a connected nonempty graph (GD+), then the same holds for G1 box G2 for every connected
  G1; hence Geodesic Deletion holds for Hamming graphs and hypercubes (Lean-checked), tori, rook graphs and prisms, and
  a smallest vertex-transitive counterexample is Cartesian-prime (paper). Theorem 3 (Lean-checked since v1.1): Fair
  Traversal is closed under Cartesian products of finite vertex-transitive graphs. The Lean statements of Theorems 2
  and 3 use Gillibert's Left to Solve definitions (#334, #339) verbatim. Paper only: Theorem 1' (the same as Theorem 1
  when every cyclic subgroup generated by a generator is normal, e.g. Dedekind groups) and, new in v1.1, Theorem 4:
  Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group (lattice model of the
  graph, monotone lifts of geodesics, a contact analysis and a collar rerouting argument; the cases with involutions
  reduce to Theorem 2). Both conjectures remain open. Known ingredients are credited (Weber 1988; Edmonds 1970;
  Shapley 1971; Mader 1971; Bermond-Favaron-Maheo 1989; Esfahanian 1989; for Theorem 4 Wong-Coppersmith 1974, Fiol et
  al. 1987, Zerovnik-Pisanski 1993, Rosenfeld 1974, Kong-Rosenfeld 1989, Watkins 1970, Boesch-Tindell 1984).
  Gillibert's own notes contain the cases of cycles and complete graphs. Written by Claude Code agents directed by
  the author, who is responsible for the work.
version: 1.1.0
date-released: 2026-11-27
license: Apache-2.0
repository-code: "https://github.com/koolkao/gillibert-fair-traversal-abelian"
keywords: [vertex-transitive graphs, Cayley graphs, circulant graphs, Hamiltonian paths, Lovász conjecture, geodesics, Cartesian product, Weber set, Lean 4]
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
  - type: article
    title: "A combinatorial problem related to multimodule memory organizations"
    authors: [{family-names: Wong, given-names: C. K.}, {family-names: Coppersmith, given-names: Don}]
    journal: "Journal of the ACM"
    volume: 21
    start: 392
    end: 402
    year: 1974
    doi: 10.1145/321832.321838
  - type: article
    title: "Discrete optimization problem in local networks and data alignment"
    authors: [{family-names: Fiol, given-names: M. A.}, {family-names: Yebra, given-names: J. L. A.}, {family-names: Alegre, given-names: I.}, {family-names: Valero, given-names: M.}]
    journal: "IEEE Transactions on Computers"
    volume: C-36
    start: 702
    end: 713
    year: 1987
    doi: 10.1109/TC.1987.1676963
  - type: article
    title: "Computing the diameter in multiple-loop networks"
    authors: [{family-names: Žerovnik, given-names: J.}, {family-names: Pisanski, given-names: T.}]
    journal: "Journal of Algorithms"
    volume: 14
    start: 226
    end: 243
    year: 1993
    doi: 10.1006/jagm.1993.1011
  - type: article
    title: "Digital topology: introduction and survey"
    authors: [{family-names: Kong, given-names: T. Y.}, {family-names: Rosenfeld, given-names: A.}]
    journal: "Computer Vision, Graphics, and Image Processing"
    volume: 48
    start: 357
    end: 393
    year: 1989
    doi: 10.1016/0734-189X(89)90147-3
  - type: article
    title: "Connectivity of transitive graphs"
    authors: [{family-names: Watkins, given-names: Mark E.}]
    journal: "Journal of Combinatorial Theory"
    volume: 8
    start: 23
    end: 29
    year: 1970
    doi: 10.1016/S0021-9800(70)80005-9
  - type: article
    title: "Circulants and their connectivities"
    authors: [{family-names: Boesch, given-names: F.}, {family-names: Tindell, given-names: R.}]
    journal: "Journal of Graph Theory"
    volume: 8
    start: 487
    end: 499
    year: 1984
    doi: 10.1002/jgt.3190080406

===== FILE .zenodo.json =====
{
  "title": "Fair Traversal for abelian Cayley graphs, product theorems, and degree-4 Geodesic Deletion: partial results on Gillibert's vertex-transitive graph conjectures (partly Lean-checked)",
  "upload_type": "software",
  "version": "1.1.0",
  "creators": [
    {
      "name": "Kao, Ming-Chih",
      "affiliation": "Stanford University"
    }
  ],
  "description": "Partial results on two open conjectures of Luc Gillibert (with GPT 6 Astra, notes of 17 November 2026, github.com/Gillibert/ConjecturesGillibert) about finite connected vertex-transitive graphs. Fair Traversal: every such graph with at least two vertices has a nonempty finite multiset of Hamiltonian paths in which every edge occurs equally often. Geodesic Deletion: for such a graph with at least three vertices, deleting the vertex set of any geodesic leaves a connected graph. Version 1.1.0 adds Lean proofs of Theorems 2 and 3 and a paper proof of Theorem 4. Machine-checked in Lean 4 / Mathlib (Lean v4.33.1, Mathlib 0df444a; axioms propext, Classical.choice and Quot.sound only): Theorem 1: Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently for every such graph that admits a transitive abelian subgroup of automorphisms; the Lean theorem is the Left to Solve statement of Fair Traversal (PR #339, by Gillibert) with the vertex-transitivity hypothesis replaced by an abelian labelling of the vertices, with the same conclusion word for word. Theorem 2: if G2 is connected and has property GD+ (deleting the vertices of any geodesic leaves a connected nonempty graph; for vertex-transitive graphs on at least three vertices this is Geodesic Deletion), then G1 box G2 has GD+ for every connected G1, with no finiteness or vertex-transitivity assumed; Corollary: Geodesic Deletion for Hamming graphs and hypercubes (also Lean-checked), discrete tori, rook graphs and prisms over GD graphs, and a smallest vertex-transitive counterexample is Cartesian-prime (paper). Theorem 3: Fair Traversal is closed under Cartesian products of finite vertex-transitive graphs with at least two vertices. The Lean statements of Theorems 2 and 3 are restated in an independent check file against Gillibert's Left to Solve definitions (#334, #339), copied verbatim, with non-vacuity examples. Paper only: Theorem 1' (the same as Theorem 1 for Cay(G, S) when every cyclic subgroup generated by an element of S is normal, e.g. Dedekind groups) and Theorem 4 (new in v1.1): Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group. Its proof models the graph without involutions as Z^2 modulo a lattice with the grid adjacency, lifts a geodesic to a monotone staircase, classifies the 'contacts' between its lattice translates, and reroutes paths along the 8-neighbour collar of each translate; contacts force short geodesics or the circulants C_n(1,2), C_n(1,3), handled directly; generating sets with involutions reduce to Theorem 2, a second lattice graph, or K_{4,4}. Exhaustive computer checks up to 200 vertices (sanity only; 90 graphs with more than 10^9 geodesics skipped) found no violation. Both conjectures remain open. Theorems 1, 1', 2, 3 and 4 are new as far as we searched; Gillibert's notes contain the cases of cycles and complete graphs. Known ingredients are credited: Weber 1988 (Lemma 4; also Edmonds 1970 and Shapley 1971), Mader 1971 (Lemma 3 in substance), Bermond, Favaron and Maheo 1989 (the 4-valent case of Theorem 1 follows from their Hamilton decompositions), Esfahanian 1989 (the hypercube case of Theorem 2 in dimension at least 4 follows); for Theorem 4, the lattice (L-shaped tile) model of double-loop networks (Wong and Coppersmith 1974; Fiol, Yebra, Alegre and Valero 1987) and its distance formula (Zerovnik and Pisanski 1993), Rosenfeld's border-connectedness theorem (1974; Kong and Rosenfeld 1989), of which the collar lemma is a special case, and the connectivity bounds of Watkins 1970 and Boesch and Tindell 1984. The related counterexamples to Gillibert's Equal Halves conjecture are doi:10.5281/zenodo.24598314. The text, Lean code and scripts were written by Claude Code agents directed by the author; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and Astra 6.2 and Gemini 4 Neon reviewed the mathematics and each release independently. The author is responsible for the work.",
  "license": "Apache-2.0",
  "keywords": [
    "vertex-transitive graphs",
    "Cayley graphs",
    "circulant graphs",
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
    },
    {
      "identifier": "10.1145/321832.321838",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1109/TC.1987.1676963",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1006/jagm.1993.1011",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0734-189X(89)90147-3",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/S0021-9800(70)80005-9",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1002/jgt.3190080406",
      "relation": "references",
      "scheme": "doi"
    }
  ],
  "publication_date": "2026-11-27"
}

===== FILE REVIEW-RESPONSES.md =====
# Review responses

Rounds 1 and 2 reviewed v1.0.0; rounds 3 and 4 review the v1.1.0 additions. Every finding is listed with what we
did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited. Section numbers of `NOTE.md`
in rounds 1 and 2 refer to v1.0.0 (v1.1.0 inserted §5, so old §5–§7 are now §6–§8).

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
| 1.4 | Astra | "It fails as stated when some ⟨s⟩ is not normal" is too strong: failure to realise a greedy vector disproves only the extension of Lemma 2, not Fair Traversal (two reflections generating a dihedral group give a cycle, which is fair). The D_24 parity obstruction is reported without an instance. | Agreed. NOTE.md §2 now says only that the proof does not extend, gives Astra's cycle example, and drops the unverified D_24 claim. In round 2 the claim that Lemma 2 can fail was given two explicit witnesses, checked by exhaustive search (P1.2). |
| 1.5 | Astra | The parenthetical "non-Cayley, non-edge-transitive families" after Theorem 3 is too broad: K_2 □ K_2 = C_4 is in the stated product class and is both Cayley and edge-transitive. | Agreed. NOTE.md §4 now names one specific family, Petersen □ C_m (m ≥ 3), as neither edge-transitive nor Cayley, with a proof (completed in round 2, P1.3), and says explicitly that C_4 = K_2 □ K_2 is both. |
| 1.6 | Gemini | Z_9 ⋊ Z_3 example: a, b and the action are not defined. | Fixed: NOTE.md gives the presentation ⟨a, b \| a^9 = b^3 = 1, bab^{−1} = a^4⟩, the computation (ab)^3 = a^3, and why ⟨a⟩, ⟨ab⟩ are normal and ⟨b⟩ is not. |
| 1.7 | Gemini | Remark on the trivial range: κ ≥ 2(d+1)/3 needs d ≥ 2 (n ≥ 3); attribution to Watkins vs Mader. | Fixed: the remark now says "degree d ≥ 2" and cites both Watkins (1970) and Mader (1970), with DOIs. |
| 1.8 | Astra | Verification scope: the review excerpt ends at `:= by`, so the axiom report could not be checked from it. | Answered by this package: `BUILD-LOG.txt` is a from-scratch build with the `#print axioms` output, and the full proof is included. |
| 1.9 | Gemini | (Observation) v is submodular for every finite group, not only abelian ones. | Noted; not needed. NOTE.md says v is a graphic-matroid rank, which gives submodularity directly. |
| 1.10 | Astra | Leave priority of the three graph results open; Lemma 4 is classical. | Agreed: NOTE.md §7 says "new as far as we searched" for Theorems 1–3 and credits Weber, Edmonds, Shapley and Derks for Lemma 4. |

## Round 2: pre-publication reviews of the whole package (27 November 2026)

Reviewers: Astra 6.2 (`codex exec -m gpt-6.2-astra … -s read-only`) and Gemini 4 Neon (`agy --mode plan`), run
separately with `tools/triad_review.py --only astra,gemini`; neither saw the other's report.

- **What they received**, in full and unshortened: README.md, NOTE.md, FTAbelian.lean, Check.lean, BUILD-LOG.txt,
  lakefile.toml, lean-toolchain, lake-manifest.json, CITATION.cff, .zenodo.json, REVIEW-RESPONSES.md (round 1 only),
  code/ftab.py, code/exhaust.py, code/ftab.out, code/exhaust.out, code/run_all.sh, the upstream Left to Solve
  statements #339 and #334, and Gillibert's two source notes (`reviews/prepub-review-prompt.md`). LICENSE and the
  `reviews/` folder were not attached.
- **Verdicts.** Both: **PUBLISH AFTER FIXES**. Both found every theorem correct, the Lean statement faithful
  (conclusion word for word, hypothesis exactly the connected abelian Cayley graphs), and the axioms acceptable.
- **Raw reviews:** `reviews/prepub-astra-6.2.md`, `reviews/prepub-gemini-4-neon.md`.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P1.1 | Astra, Gemini | v is not literally a matroid rank on S (v({s}) can exceed 1); it is the graphic-matroid rank evaluated on the edge classes, a polymatroid rank. | **Fixed** in NOTE.md §2 (Notation and Lemma 4 credit). |
| P1.2 | Astra, Gemini | "A greedy vector need not be realised" without normality had no witness, and the dihedral example did not exhibit one (Gemini: D_3, D_4, D_5 may have no failing vector). | **Fixed.** NOTE.md §2 now gives Astra's S_4 witness with its proof and Gemini's D_6 witness, both confirmed by exhaustive search (`code/nonnormal_witness.py`, `.out`: 344 and 38 Hamiltonian paths from the identity, none with the required counts). The text no longer says anything about general D_m. Gemini's claims about D_3–D_5 were not checked and are not made. |
| P1.3 | Astra (Gemini: optional) | The Petersen □ C_m non-Cayley sketch omitted the decisive step. | **Fixed.** NOTE.md §4 now has the full argument (Astra's, consistent with Gemini's): primeness, Aut = S_5 × D_m, a free kernel of order 5, A ≤ C_5 ⋊ C_4 with A/K ≅ C_4, and no C_4 quotient of D_m. |
| P1.4 | Astra | "Cayley graphs of abelian groups are Hamiltonian" asserts cycles; the snake gives paths. | **Fixed** (NOTE.md §7 table: "construction of Hamiltonian paths"). |
| P1.5 | Astra | The summaries say the snakes realise every greedy vector, losing the pairing qualification. | **Fixed** in NOTE.md (Lemma 2 title, §7), README.md, CITATION.cff and .zenodo.json: "after pairing each generator with its inverse". |
| P1.6 | Astra | Add finiteness and \|V\| ≥ 2 to the short statements. | **Fixed** in README.md §1–2, NOTE.md status table, CITATION.cff and .zenodo.json. |
| P1.7 | Astra | "Vertex-transitive abelian automorphism group" should say "transitive abelian **subgroup** of automorphisms" (Aut(C_5) is not abelian). | **Fixed** in NOTE.md §1, README.md, CITATION.cff and .zenodo.json. (The docstrings inside the Lean files are unchanged, so that the built files are byte-identical to `BUILD-LOG.txt`.) |
| P2.1 | Astra | `cycle5_fair` exercises `theorem1`, not the #339-shaped wrapper. Gemini (optional): add a direct instance of `main_339_with_abelian_labelling`. | **Answered.** `cycle5_fair` shows the Cayley-form hypotheses are satisfiable; the wrapper's hypotheses are equivalent to them (`closure_eq_top_of_connected`, `isVertexTransitive_of_labelling`, and the identity labelling), as both reviewers confirmed. We did not add another Lean instance in this release, to avoid a rebuild under the shared machine's compile gate. |
| P3.1 | Astra | BUILD-LOG footer: the grep output order did not match the command. | **Fixed:** the scan is now one grep per file, regenerated, followed by `wc` and `shasum` of exactly the built files. `lake env lean --version` and the Mathlib checkout revision were appended, as Astra asked for evidence of the runtime version. |
| P3.2 | Astra | README should say "no active occurrence in either build target". | **Fixed** (README §3). |
| P3.3 | Gemini (optional) | 17 linter warnings in FTAbelian.lean. | **Not changed.** They are unused-simp-argument and unused-section-variable notices. `FTAbelian.lean` is kept byte-identical to the development copy that was reviewed. |
| P4.1 | Astra | `ftab.py` builds snakes only for the orderings used by the decomposition, not "for each ordering"; the 231 are accepted trials, not distinct graphs; Z_2 × Z_6 ≅ Z_2² × Z_3 are both counted. | **Fixed** in NOTE.md §5, README.md §3, .zenodo.json and the `ftab.py` docstring and output line (re-run; counts unchanged: 1605 and 231). |
| P4.2 | Astra, Gemini | `run_all.sh` hides a failure of the first script; `math.lcm` needs Python 3.9+; assertions vanish under `-O`. | **Fixed:** `set -e`; README and `run_all.sh` say Python 3.9 or later and not to use `-O`; `ftab.py` docstring says so too. |
| P4.3 | Gemini | `ftab.py`: internal "Lane D" label, a duplicated if/else branch, unused `sys` imports. | **Fixed** (re-run; outputs unchanged except the reworded summary line). |
| P5.1 | Astra | "Gillibert's notes contain … no partial results" is wrong: his GD note proves cycles and complete graphs, gives K_{2,3} and Q_3 examples; his FT note gives a fair family for cycles. | **Fixed.** NOTE.md §1 lists his cases, §3 (Corollary 2.1) credits his base cases, §7 now says we found no prior statement of the general results claimed here, and CITATION.cff / .zenodo.json mention his cases. |
| P5.2 | Astra | Some "is new" wording lacked the "as far as we searched" qualification. | **Fixed** throughout NOTE.md §7. |
| P5.3 | Gemini | NOTE.md §7 omitted Claude Code's primary role. | **Fixed:** NOTE.md §7 now carries the full authorship and AI disclosure, matching README §7, including the round-2 contributions. |
| P5.4 | Gemini | Verify that #334 is merged and that @Gillibert authored #334 and #339. | **Checked** with `gh pr view`: both opened by Gillibert, merged 2026-11-27 10:42 UTC. README §1 says so. |
| P6.1 | Astra, Gemini | REVIEW-RESPONSES had only round 1; `reviews/` and LICENSE not seen. | **Fixed/answered:** this section added; `reviews/` holds the five review texts (Fable's as notes) and both prompts; `LICENSE` (Apache 2.0 full text) is at the root (it was not attached to the review). |
| P6.2 | Astra, Gemini | The license carve-out should also cover the #339 text copied into FTAbelian.lean; provenance of `upstream/`. | **Fixed** (README §7 names both Lean files). The `upstream/` files were attached to the review only and are not shipped. |
| P6.3 | Gemini | Titles differ between README, NOTE, CITATION and Zenodo. | **Fixed:** one title everywhere. |
| P6.4 | Astra | Zenodo record has no `publication_date`. | **Fixed:** `"publication_date": "2026-11-27"`. |
| P6.5 | Gemini | Zenodo license id case ("apache-2.0"). | **Not changed:** our earlier Zenodo records used "Apache-2.0" and were accepted. |
| P7.1 | Gemini | "The same repository (v1.2)" pointed to Gillibert's repository. | **Fixed:** "Our Equal Halves repository (v1.2.0)". |

## Round 3: referee reviews of Theorem 4 and of the Lean statements of Theorems 2 and 3 (27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, separately (`tools/triad_review.py --only astra,gemini`); neither saw the
other's report. They received the draft proof of Theorem 4 (`GD-DEG4.md`), the statements (proofs omitted) of the
Lean theorems of Theorems 2 and 3, and the upstream statements #334 and #339 (`reviews/gd4-review-prompt.md`).
Raw reviews: `reviews/gd4-astra-6.2.md`, `reviews/gd4-gemini-4-neon.md`.

**Verdicts.** Both: Theorem 4 **CORRECT** (Gemini: "only minor expository compressions; the proof does not rely on
the computer checks for any finite step"). Both: `gdPlus_boxProd` is the faithful one-sided theorem;
`geodesicDeletion_boxProd` and `gd_boxProd` are weaker corollaries (FIXABLE GAP; Gemini: `gd_boxProd` WRONG *as a
statement of the one-sided claim*); `ft_boxProd`: FIXABLE GAP because the excerpt omitted the definition of `FTConcl`
and the section variables.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 3.1 | Astra, Gemini | `geodesicDeletion_boxProd` adds hypotheses (both factors finite and vertex-transitive, \|W\| ≥ 3) to the one-sided claim; `gdPlus_boxProd` is the faithful statement. | **Fixed by labelling.** The docstrings in `GDProduct.lean`, NOTE.md §3 and §7, and README §2 call `gdPlus_boxProd` the one-sided theorem and the other two "corollaries with extra hypotheses". `Check.lean` restates the one-sided theorem as `theorem2` with #334's conclusion copied verbatim, and the corollary as `main_334_boxProd`. |
| 3.2 | Gemini, Astra | `gd_boxProd` assumes `GD` for both factors; the conditional `GD` is vacuous for K_2, whereas GD+ fails for K_2. | **Fixed by labelling,** as in 3.1; the `gd_boxProd` docstring and NOTE.md §3 state the vacuity and that Theorem 2 needs GD+ itself for the second factor. |
| 3.3 | Astra, Gemini | `ft_boxProd`: `FTConcl` and the section variables for V were not shown, so faithfulness to #339 could not be certified. | **Fixed.** `Check.lean` §5 displays the definition of `FTConcl`, checks `FTProduct.FTConcl G ↔ FairFamily G` by `Iff.rfl` (`FairFamily` is #339's conclusion copied verbatim), and states `theorem3` with all binders explicit, plus `main_339_boxProd`. NOTE.md §7 gives the full signature. Both reviewers agreed that omitting connectedness strengthens the theorem (the conclusion of #339 implies it). |
| 3.4 | Gemini | `hW : 3 ≤ card W` in `geodesicDeletion_boxProd` is redundant. | **Noted** in its docstring; kept (harmless). |
| 3.5 | Gemini | Case I: the claim that t_i + (1, 1) lies in T, a diagonal translate or a cap is compressed. | **Fixed:** NOTE.md §5 now checks every collar direction (by the next one or two steps), and shows that the four pieces avoid T and form a closed grid walk. |
| 3.6 | Gemini, Astra | "The finite lemmas were checked by computer" is misleading: the checks are bounded corroboration, not proof, and do not cover the 90 skipped graphs. | **Fixed:** NOTE.md §5 says the case analysis is complete, the checks are a sanity check only and no step relies on them, and reports the ranges and the skipped graphs. |
| 3.7 | Gemini | The letter S is overloaded (generating set, lifted vertex set, step word). | **Fixed:** the lift is z_0, …, z_L with vertex set Z, the step word is w, translates are T. |
| 3.8 | Gemini | Type (iii) mixes projective ("line") and affine ("plane") terms. | **Fixed:** now "a subgroup W of order 4 with S its nontrivial coset" versus "the three missing vectors form a basis". |
| 3.9 | Gemini | The bound ‖z_L − z_0‖₁ ≤ L is implicit. | **Fixed** (triangle inequality stated). |
| 3.10 | Gemini | Möbius ladder: the reduction to a geodesic starting at 0 with rim steps +1 is implicit. | **Fixed** (translation and the automorphism x ↦ −x stated). |
| 3.11 | Gemini | Type (ii): b, c ∉ {±a} and \|A\| ≥ 5 are implicit. | **Fixed** (both stated). |
| 3.12 | Astra | Type (ii), I = {0, b + c}: surjectivity of f follows from the local neighbour images and generation. | **Fixed** (stated). |
| 3.13 | Gemini | Case II, L ≥ 3: edge cases m = n − 2 and k ≢ 0 (mod n). | **Fixed:** k ≢ 0 (mod n) is stated; m = n − 2 is covered (J = {n − 1} is nonempty). |
| 3.14 | Astra, Gemini | Neither knows a reference for the degree-4 result; no priority claim from the reviews. | **Answered:** novelty rests on our full-text search (NOTE.md §8: "new as far as we searched"), which credits the lattice model, the distance formula, the border theorem and the connectivity bounds. |
| 3.15 | Astra | The excerpts do not certify compilation or axioms. | **Answered:** `BUILD-LOG.txt` is a from-scratch build of all four modules with the `#print axioms` output. |
| 3.16 | Gemini (optional) | 4-connectivity has a short atom proof for d = 4. | **Not needed:** we cite Watkins (1970) and, for circulants, Boesch–Tindell (1984). |


===== FILE code/deg4/run_small.sh =====
#!/bin/sh
# Reproduces geobig_5_60.out, geobig_5_60.summary and lemmas_5_40.out in a few minutes (Python 3.9 or later, standard
# library only, and a C compiler). These are sanity checks of Theorem 4 (NOTE.md section 5), not part of its proof.
# The larger runs (hours): python3 gen4.py 61 200 | FMT=adj ./geobig 1e9   and   python3 check_lemmas.py 41 64
set -e
cd "$(dirname "$0")"
cc -O2 -o geobig geobig.c
python3 gen4.py 5 60 2>/dev/null | FMT=adj ./geobig 1e9 > geobig_5_60.out 2> geobig_5_60.summary
python3 check_lemmas.py 5 40 > lemmas_5_40.out

===== FILE code/deg4/gen4.py =====
#!/usr/bin/env python3
"""Generate every connected 4-regular Cayley graph of a finite abelian group with n in [N0, N1] (Lane D, 27 Nov 2026).
Output lines for geobig FMT=adj: "id n 4 nbrs(0) nbrs(1) ...".
Types (S generates A):
 (i)  S = {±a, ±b}, 4 distinct nonzero: A = Z^2/L, a = e1, b = e2; L runs over all index-n sublattices of Z^2 in
      Hermite normal form span{(p,0),(q,r)}, pr = n, 0 <= q < p; one lattice per orbit of the 8 symmetries of Z^2.
 (ii) S = {±a, b, c}, b != c involutions, 2a != 0. Classification (see NOTES): either A = Z_m x Z_2^2 (= C_m box C_4,
      a product) or A = Z_m x Z_2 (m even) with (ii-a) c = (m/2, 0) or (ii-b) c = (m/2, 1), b = (0,1). We emit
      all three for completeness.
 (iii) four involutions: Q_4, K_4 box K_2, K_{4,4} (n <= 16).
"""
import sys
SYM = [lambda x, y: (x, y), lambda x, y: (y, x), lambda x, y: (-x, y), lambda x, y: (x, -y),
       lambda x, y: (-x, -y), lambda x, y: (-y, x), lambda x, y: (y, -x), lambda x, y: (-y, -x)]

def hnf(v1, v2):
    # HNF (p,q,r) of lattice spanned by integer vectors v1, v2 (full rank): basis (p,0),(q,r)
    import math
    (a, b), (c, d) = v1, v2
    # column-2 gcd via extended Euclid on (b, d)
    def eg(x, y):
        if y == 0: return (abs(x), (1 if x >= 0 else -1), 0)
        g, s, t = eg(y, x % y); return (g, t, s - (x // y) * t)
    r, s, t = eg(b, d)          # s*b + t*d = r
    w = (s * a + t * c, r)      # vector with second coord r
    # vector with second coord 0: (b/r)*v2 - (d/r)*v1
    z = ((b // r) * c - (d // r) * a, 0)
    p = abs(z[0]); q = w[0] % p
    return (p, q, r)

def contains(L, x, y):
    p, q, r = L
    if y % r: return False
    k = y // r
    return (x - k * q) % p == 0

def emit_lattice(p, q, r, out):
    n = p * r
    def idx(x, y):
        k = y // r; x -= k * q; y -= k * r
        return (x % p) + p * y
    L = (p, q, r)
    for (x, y) in [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]:
        if contains(L, x, y): return False  # degree < 4
    nb = []
    for v in range(n):
        x, y = v % p, v // p
        nb += [idx(x + 1, y), idx(x - 1, y), idx(x, y + 1), idx(x, y - 1)]
    out.write(f"L{p}_{q}_{r} {n} 4 " + " ".join(map(str, nb)) + "\n")
    return True

def lattices(n):
    for p in range(1, n + 1):
        if n % p: continue
        r = n // p
        for q in range(p):
            yield (p, q, r)

def canon(L):
    p, q, r = L
    best = None
    for f in SYM:
        H = hnf(f(p, 0), f(q, r))
        if best is None or H < best: best = H
    return best

def emit_group(name, mods, gens, out):
    # A = prod Z_mods, S = gens (list of tuples, closed under negation assumed), check generation & connectivity later
    import itertools
    elems = list(itertools.product(*[range(m) for m in mods])); n = len(elems)
    ix = {e: i for i, e in enumerate(elems)}
    S = gens
    nb = []
    for e in elems:
        for s in S:
            nb.append(ix[tuple((e[i] + s[i]) % mods[i] for i in range(len(mods)))])
    out.write(f"{name} {n} {len(S)} " + " ".join(map(str, nb)) + "\n")

def main():
  N0, N1 = int(sys.argv[1]), int(sys.argv[2])
  out = sys.stdout
  cnt = 0
  for n in range(N0, N1 + 1):
      for L in lattices(n):
          if canon(L) != L: continue
          if emit_lattice(*L, out): cnt += 1
      if n % 4 == 0 and n // 4 >= 3:
          m = n // 4
          emit_group(f"P{m}x4", (m, 2, 2), [(1, 0, 0), (m - 1, 0, 0), (0, 1, 0), (0, 0, 1)], out); cnt += 1
      if n % 2 == 0 and (n // 2) % 2 == 0 and n // 2 >= 4:
          m = n // 2
          emit_group(f"A{m}", (m, 2), [(1, 0), (m - 1, 0), (0, 1), (m // 2, 0)], out)
          emit_group(f"B{m}", (m, 2), [(1, 0), (m - 1, 0), (0, 1), (m // 2, 1)], out); cnt += 2
  if N0 <= 16 <= N1 or N0 <= 8 <= N1:
      pass
  if N0 <= 8:
      emit_group("K4xK2", (2, 2, 2), [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)], out)
      emit_group("K44", (2, 2, 2), [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)], out)
  if N0 <= 16 <= N1:
      emit_group("Q4", (2, 2, 2, 2), [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)], out)
  sys.stderr.write(f"graphs {cnt}\n")

if __name__ == "__main__":
  main()

===== FILE code/deg4/check_lemmas.py =====
#!/usr/bin/env python3
r"""Check the lemmas of the degree-4 abelian GD proof (type (i), Fable's contact argument) on every lattice
quotient Z^2/L of index n in [N0,N1] (degree 4) and every geodesic from 0 (Lane D, 27 Nov 2026).
For each geodesic P (lifted to a staircase S, normalised to north-east by reflecting coordinates):
 (1) S is monotone (lift of a geodesic);
 (2) every contact (s_i + d = s_j + lam, lam in L \ 0, |d|_inf = 1) has diagonal d and |i - j| <= 2;
 (3) if a contact exists and L >= 3, then every contact lam is in {±(1,-2), ±(1,-3), ±(2,-1), ±(3,-1)}, and
     S = H^p V H^q (lam = ±(1,-2)), H^p VV H^q (±(1,-3)), V^p H V^q (±(2,-1)), V^p HH V^q (±(3,-1));
 (4) with no contact, the collar N(S) = {x : dist_inf(x, S) = 1} is grid-connected and misses S + L.
"""
import sys
from gen4 import lattices, canon, contains  # noqa
N0, N1 = int(sys.argv[1]), int(sys.argv[2])
D8 = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
bad = 0; ngeo = 0; ncontact = 0
def shape_ok(steps, kind):
    # steps: list of 'H'/'V'; kind: ('V',1) means exactly one maximal V-run of length 1 etc.
    s = "".join(steps); letter, k = kind
    other = 'H' if letter == 'V' else 'V'
    runs = [r for r in s.split(other) if r]
    return s.count(letter) == k and len(runs) == 1
for n in range(N0, N1 + 1):
    for Lt in lattices(n):
        if canon(Lt) != Lt: continue
        if any(contains(Lt, x, y) for (x, y) in [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]): continue
        p, q, r = Lt
        def idx(x, y):
            k = y // r; x -= k * q; y -= k * r
            return (x % p) + p * y
        # BFS from 0
        dist = {0: 0}; frontier = [(0, 0)]; pos = {0: (0, 0)}
        while frontier:
            nf = []
            for (x, y) in frontier:
                for (dx, dy) in STEPS:
                    v = idx(x + dx, y + dy)
                    if v not in dist:
                        dist[v] = dist[idx(x, y)] + 1; pos[v] = (x + dx, y + dy); nf.append((x + dx, y + dy))
            frontier = nf
        assert len(dist) == n
        def check(S):
            global bad, ngeo, ncontact
            ngeo += 1
            L = len(S) - 1
            st = [(S[i+1][0]-S[i][0], S[i+1][1]-S[i][1]) for i in range(L)]
            sx = 1 if all(dx >= 0 for dx, dy in st) else (-1 if all(dx <= 0 for dx, dy in st) else 0)
            sy = 1 if all(dy >= 0 for dx, dy in st) else (-1 if all(dy <= 0 for dx, dy in st) else 0)
            if sx == 0 or sy == 0: bad += 1; print("NONMONO", Lt, S); return
            T = [(sx * x, sy * y) for (x, y) in S]
            inL = lambda x, y: contains(Lt, sx * x, sy * y)
            contacts = []
            for i in range(L + 1):
                for d in D8:
                    rx, ry = T[i][0] + d[0], T[i][1] + d[1]
                    for j in range(L + 1):
                        lx, ly = rx - T[j][0], ry - T[j][1]
                        if (lx, ly) != (0, 0) and inL(lx, ly):
                            contacts.append((i, j, d, (lx, ly)))
            for (i, j, d, lam) in contacts:
                if abs(d[0]) + abs(d[1]) == 1 or abs(i - j) > 2:
                    bad += 1; print("CONTACT2", Lt, T, i, j, d, lam); return
            steps = ['H' if dy == 0 else 'V' for dx, dy in [(T[i+1][0]-T[i][0], T[i+1][1]-T[i][1]) for i in range(L)]]
            if contacts:
                ncontact += 1
                if L >= 3:
                    lams = set(c[3] for c in contacts)
                    allowed = {(1, -2): ('V', 1), (-1, 2): ('V', 1), (1, -3): ('V', 2), (-1, 3): ('V', 2),
                               (2, -1): ('H', 1), (-2, 1): ('H', 1), (3, -1): ('H', 2), (-3, 1): ('H', 2)}
                    for lam in lams:
                        if lam not in allowed or not shape_ok(steps, allowed[lam]):
                            bad += 1; print("CONTACT3", Lt, T, steps, sorted(lams)); return
            else:
                Sset = set(T)
                coll = set((x + d[0], y + d[1]) for (x, y) in T for d in D8) - Sset
                for (x, y) in coll:
                    for (sx2, sy2) in T:
                        if inL(x - sx2, y - sy2): bad += 1; print("COLLAR", Lt, T); return
                # grid-connected
                start = next(iter(coll)); seen = {start}; stack = [start]
                while stack:
                    (x, y) = stack.pop()
                    for (dx, dy) in STEPS:
                        w = (x + dx, y + dy)
                        if w in coll and w not in seen: seen.add(w); stack.append(w)
                if len(seen) != len(coll): bad += 1; print("COLLARCONN", Lt, T); return
        def dfs(v, S):
            check(S)
            x, y = S[-1]
            for (dx, dy) in STEPS:
                w = idx(x + dx, y + dy)
                if dist[w] == dist[v] + 1: dfs(w, S + [(x + dx, y + dy)])
        dfs(0, [(0, 0)])
    print(n, "geodesics", ngeo, "with contact", ncontact, "bad", bad, flush=True)

===== FILE code/deg4/geobig.c =====
// Geodesic Deletion check for large sparse VT graphs (Lane D, 27 Nov 2026). Input: cvt lines (see ftbig.c), or
// FMT=adj "id n d nbrs...". Every geodesic is the image of one starting at vertex 0 (vertex-transitivity), so DFS over
// all geodesics from 0 (each prefix is a geodesic) and test that G - V(P) is connected (BFS). Graphs whose geodesic
// count from 0 (sum of shortest-path counts sigma(0,v)) exceeds CAP are reported as SKIP (not checked).
// Output: "VIOLATION id path..." / "SKIP id count"; summary on stderr. Usage: geobig [CAP]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, d, *nb, *dist, *rem, *mark, *q, *path, stamp; static long ngeo; static int viol, vlen, *vpath;
static int connected_rest(int len){
  int start=-1; for(int k=0;k<len&&start<0;k++) for(int j=0;j<d;j++){ int w=nb[path[k]*d+j]; if(!rem[w]){ start=w; break; } }
  if(start<0) return (n-len)==0 ? 2 : 0;
  stamp++; int h=0,t=0; q[t++]=start; mark[start]=stamp;
  while(h<t){ int v=q[h++]; for(int j=0;j<d;j++){ int w=nb[v*d+j]; if(!rem[w] && mark[w]!=stamp){ mark[w]=stamp; q[t++]=w; } } }
  return t==n-len;
}
static void dfs(int last,int len){
  ngeo++;
  int c=connected_rest(len);
  if(c!=1 && !viol){ viol=c==2?2:1; vlen=len; memcpy(vpath,path,sizeof(int)*len); return; }
  for(int j=0;j<d;j++){ int w=nb[last*d+j]; if(dist[w]==dist[last]+1){ path[len]=w; rem[w]=1; dfs(w,len+1); rem[w]=0; if(viol) return; } }
}
int main(int argc,char**argv){
  double CAP=argc>1?atof(argv[1]):2e6; int adjfmt=getenv("FMT")&&!strcmp(getenv("FMT"),"adj");
  char*line=0; size_t cap=0; char id[64]; long ngr=0, nskip=0, nviol=0; double tot=0;
  while(getline(&line,&cap,stdin)>0){
    char*s=line; int off;
    if(adjfmt){ if(sscanf(s,"%63s %d %d%n",id,&n,&d,&off)<3) continue; s+=off; }
    else { if(sscanf(s,"%63s %d%n",id,&n,&off)<2) continue; char*colon=strchr(s,':'); if(!colon) continue; s=colon+1; d=3; }
    nb=realloc(nb,sizeof(int)*n*d); dist=realloc(dist,sizeof(int)*n); rem=realloc(rem,sizeof(int)*n); mark=realloc(mark,sizeof(int)*n);
    q=realloc(q,sizeof(int)*n); path=realloc(path,sizeof(int)*n); vpath=realloc(vpath,sizeof(int)*n);
    int bad=0; for(int i=0;i<n*d;i++){ if(sscanf(s,"%d%n",&nb[i],&off)<1){ bad=1; break; } s+=off; }
    if(bad){ fprintf(stderr,"bad line %s\n",id); continue; }
    ngr++;
    double *sig=malloc(sizeof(double)*n); for(int i=0;i<n;i++){ dist[i]=-1; sig[i]=0; rem[i]=0; mark[i]=0; }
    int h=0,t=0; q[t++]=0; dist[0]=0; sig[0]=1;
    while(h<t){ int v=q[h++]; for(int j=0;j<d;j++){ int w=nb[v*d+j]; if(dist[w]<0){ dist[w]=dist[v]+1; q[t++]=w; } if(dist[w]==dist[v]+1) sig[w]+=sig[v]; } }
    double cnt=0; for(int i=0;i<n;i++) cnt+=sig[i]; free(sig);
    if(t!=n){ fprintf(stderr,"disconnected %s\n",id); continue; }
    if(cnt>CAP){ nskip++; printf("SKIP %s %.3g\n",id,cnt); fflush(stdout); continue; }
    ngeo=0; viol=0; stamp=0; path[0]=0; rem[0]=1; dfs(0,1); rem[0]=0; tot+=ngeo;
    if(viol){ nviol++; printf("VIOLATION %s type=%d path=",id,viol); for(int i=0;i<vlen;i++) printf("%d ",vpath[i]); printf("\n"); fflush(stdout); }
  }
  fprintf(stderr,"graphs=%ld checked=%ld skipped=%ld geodesics_from_0=%.0f violations=%ld\n",ngr,ngr-nskip,nskip,tot,nviol);
}

===== FILE code/deg4/geobig_5_60.summary =====
graphs=785 checked=785 skipped=0 geodesics_from_0=839149 violations=0

===== FILE code/deg4/geobig_61_200.summary =====
graphs=7720 checked=7630 skipped=90 geodesics_from_0=8693512938 violations=0

===== FILE code/deg4/lemmas_5_40.out =====
5 geodesics 5 with contact 4 bad 0
6 geodesics 14 with contact 10 bad 0
7 geodesics 25 with contact 18 bad 0
8 geodesics 70 with contact 40 bad 0
9 geodesics 109 with contact 48 bad 0
10 geodesics 172 with contact 76 bad 0
11 geodesics 208 with contact 90 bad 0
12 geodesics 393 with contact 116 bad 0
13 geodesics 458 with contact 134 bad 0
14 geodesics 578 with contact 164 bad 0
15 geodesics 756 with contact 190 bad 0
16 geodesics 1146 with contact 230 bad 0
17 geodesics 1272 with contact 256 bad 0
18 geodesics 1681 with contact 302 bad 0
19 geodesics 1847 with contact 344 bad 0
20 geodesics 2590 with contact 394 bad 0
21 geodesics 2986 with contact 436 bad 0
22 geodesics 3481 with contact 502 bad 0
23 geodesics 3758 with contact 556 bad 0
24 geodesics 5385 with contact 626 bad 0
25 geodesics 5895 with contact 688 bad 0
26 geodesics 6804 with contact 768 bad 0
27 geodesics 7560 with contact 844 bad 0
28 geodesics 9756 with contact 938 bad 0
29 geodesics 10339 with contact 1014 bad 0
30 geodesics 12651 with contact 1120 bad 0
31 geodesics 13356 with contact 1222 bad 0
32 geodesics 17253 with contact 1332 bad 0
33 geodesics 18547 with contact 1434 bad 0
34 geodesics 21009 with contact 1570 bad 0
35 geodesics 22511 with contact 1690 bad 0
36 geodesics 30398 with contact 1830 bad 0
37 geodesics 31643 with contact 1962 bad 0
38 geodesics 35574 with contact 2118 bad 0
39 geodesics 37822 with contact 2270 bad 0
40 geodesics 50413 with contact 2444 bad 0

===== FILE code/deg4/lemmas_41_64.out =====
41 geodesics 1628 with contact 152 bad 0
42 geodesics 10868 with contact 344 bad 0
43 geodesics 12738 with contact 532 bad 0
44 geodesics 33561 with contact 728 bad 0
45 geodesics 38336 with contact 916 bad 0
46 geodesics 50172 with contact 1148 bad 0
47 geodesics 52623 with contact 1360 bad 0
48 geodesics 96166 with contact 1596 bad 0
49 geodesics 99576 with contact 1824 bad 0
50 geodesics 122287 with contact 2082 bad 0
51 geodesics 128511 with contact 2336 bad 0
52 geodesics 201792 with contact 2616 bad 0
53 geodesics 205457 with contact 2870 bad 0
54 geodesics 251497 with contact 3174 bad 0
55 geodesics 257307 with contact 3474 bad 0
56 geodesics 400997 with contact 3782 bad 0
57 geodesics 410945 with contact 4082 bad 0
58 geodesics 484682 with contact 4436 bad 0
59 geodesics 489882 with contact 4766 bad 0
60 geodesics 779080 with contact 5124 bad 0
61 geodesics 785169 with contact 5474 bad 0
62 geodesics 926231 with contact 5860 bad 0
63 geodesics 945208 with contact 6242 bad 0
64 geodesics 1489516 with contact 6654 bad 0

===== FILE attach/upstream-stmt-334-gillibert-geodesic-deletion.lean =====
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

===== FILE attach/upstream-stmt-339-gillibert-fair-traversal.lean =====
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

===== FILE attach/novelty-search-notes-theorem4.md =====
## 6. Degree-4 Geodesic Deletion (`GD-DEG4.md`, Theorem 4), checked 27 Nov 2026, about 21:20 UTC

Claim: Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group (circulants C_n(a, b),
2-generated tori Z²/Λ, C_m □ C_4, Möbius ladder □ K_2, K_{4,4}, K_4 □ K_2, Q_4). Sections 1–5 above were not repeated.
Load was 14–40 during the search, so one Aside session was run (rule 20) after the direct routes failed.

### Recency (since section 1–2)

- **Gillibert repo**: unchanged since 2026-11-27 14:55 UTC (same 7 commits, PRs #1 and #2 only, 0 issues, no forks).
- **Left to Solve**: the only Gillibert-related PRs are the statements #334, #337 and #339 (all merged) and our #5576. No
  proof or partial-result PR for `gillibert-geodesic-deletion`.
- **Zenodo** ("geodesic deletion", Gillibert, VT + geodesic, circulant + geodesic): only our records 10.5281/zenodo.24598314
  and 10.5281/zenodo.24605478 (Kao, 27 Nov, FT-abelian and products, v1.0.0). Neither mentions degree 4 for GD.
- **GitHub** (repos, code, PRs): only our koolkao/gillibert-fair-traversal-abelian.
- **ProofAtlas**: the sitemap still has 752 URLs; nothing on Gillibert, circulants or geodesic deletion.
- **arXiv** (API, 14 queries: "geodesic deletion"; circulant + geodesic + connected; double loop + shortest path;
  geodesic-transitive circulant; path separable + torus; shortest path separator; non-separating + shortest path; isometric
  path + separator; 4-regular circulant + connectivity; Gillibert; and others): nothing on deleting a geodesic. 2026 hits
  are unrelated (e.g. arXiv:2610.41820, Alon–Tarsi number of 4-regular circulants).

### Literature on the ingredients

| Ingredient of Theorem 4 | Status | Credit |
|---|---|---|
| C_n(a, b) ≅ Z²/Λ with the grid adjacency, d(0, π v) = min_{λ∈Λ} ‖v − λ‖₁ | **known, standard** | Plane tessellation / L-shaped tile model: Wong–Coppersmith, J. ACM 21 (1974) 392–402, doi:10.1145/321832.321838; Fiol–Yebra–Alegre–Valero, IEEE Trans. Comput. C-36 (1987) 702–713, doi:10.1109/TC.1987.1676963 (both as described in the Bermond–Comellas–Hsu survey, held and read, §3 and Fig. 2). The distance formula as stated is eq. (17) of Gan–Mokhtar–Zhou (held, read), attributed to Žerovnik–Pisanski, J. Algorithms 14 (1993) 226–243, doi:10.1006/jagm.1993.1011. For non-cyclic 2-generated groups (Smith normal form of Λ): Fiol, Discrete Math. 141 (1995) 123–134, doi:10.1016/0012-365x(94)00361-l (not read). |
| Lifts of geodesics are monotone staircases; a geodesic word has no generator with its inverse | folklore | Implicit in minimum distance diagrams (Sabariego–Santos 2009, held, read §1–2, and the survey). |
| Case I collar lemma: the 8-neighbour collar N(T) of a staircase T is grid-connected | **known in substance** | Special case of the border-connectedness theorem of digital topology (Kong–Rosenfeld, CVGIP 48 (1989) 357–393, doi:10.1016/0734-189x(89)90147-3, Thm 6.1, held, read): in the (4,8) picture with black = Z² ∖ T (one 4-component, since a staircase has no holes) and white = T, N(T) is the border of the black component with respect to T, hence connected. Original: Rosenfeld, Inform. Control 26 (1974) 24–33, doi:10.1016/s0019-9958(74)90696-2 (not read). Our direct proof is self-contained; cite Rosenfeld as the known form. |
| Case I rerouting (Z² ∖ (S + Λ) connected) and the contact table; Case II (contacts force C_n(1, 2) or C_n(1, 3), explicit check) | **new as far as searched** | Nothing found on removing a lifted path's periodic translates, or on "contacts". It is a discrete form of "an arc does not separate the torus"; no combinatorial statement of that for grid tori was found. |
| 4-connectivity for L ≤ 2 | known | Watkins 1970 (in section 3 above); for circulants also Boesch–Tindell, J. Graph Theory 8 (1984) 487–499, doi:10.1002/jgt.3190080406 (not read; cited by the survey). |
| Types (ii), (iii) via Theorem 2 (products) and Möbius-ladder geodesics | ours (Theorem 2) + elementary | Theorem 2 is ours (sections 3–4). K_{4,4}: diameter 2. |

Related topics that do **not** contain the result:

- **Fault tolerance of double-loop networks** (Bermond–Comellas–Hsu §3: Escudero–Fàbrega–Morillo, Ars Combin. 25A (1988)
  187–198; Hu et al.; Erdős–Hsu) treats one failed node (diameter grows by ≤ 1) and fault-tolerant routings. Restricted,
  super and extra connectivity results for circulants concern deleting a bounded number of vertices. A geodesic of
  C_n(a, b) can have about √(n/2) vertices, so none of these cover it beyond short geodesics.
- **Edge-forwarding and optical indices of 4-regular circulants** (Gan–Mokhtar–Zhou, J. Discrete Algorithms 35 (2015)
  27–39, doi:10.1016/j.jda.2015.09.002, arXiv:1405.6848) use the same lattice and shortest-path routings, but study edge
  load, not deletion.
- **Geodesic-transitive circulants** (e.g. Jin–Liu–Wang, Finite 2-geodesic transitive abelian Cayley graphs, Graphs
  Combin. 32 (2016) 713–720, doi:10.1007/s00373-015-1601-y): a symmetry condition on geodesics. Unrelated to deletion.
- **Path separators** (Diot–Gavoille, Path separability of graphs, FAW 2010, LNCS 6213, 262–273,
  doi:10.1007/978-3-642-14553-7_25; Thorup's planar 3-path separators): GD says that no single geodesic is a vertex
  separator. These papers ask for *balanced* separators made of k geodesics and do not treat tori or circulants. No
  statement was found that a grid torus or circulant has no 1-geodesic separator.
- **Lovász path-removal and non-separating paths** (section 3) ask for the existence of one good path, not every geodesic.

### Verdict

**NOVEL AS FAR AS SEARCHED.** Known ingredients to credit: the lattice / L-shaped-tile model of double-loop networks
(Wong–Coppersmith 1974; Fiol et al. 1987; distance formula as in Žerovnik–Pisanski 1993), Rosenfeld's border theorem for the
Case I collar (Kong–Rosenfeld 1989, Thm 6.1), Watkins 1970 / Boesch–Tindell 1984 for 4-connectivity, and our own
Theorem 2 for types (ii) and (iii). The contact analysis, Case II, and the complete degree-4 classification argument
were not found anywhere. The tori C_m □ C_n part was already covered by our Theorem 2 (section 4).

Caveat: Wong–Coppersmith, Fiol et al. 1987, Hwang's 2001 survey, Žerovnik–Pisanski, Boesch–Tindell, Fiol 1995 and
Rosenfeld 1974 were not read; their content above comes from the Bermond–Comellas–Hsu survey, Gan–Mokhtar–Zhou and
Crossref. They are listed in `PAPERS-REQUESTED.md` and `papers-wanted.html` (section `gd-deg4-2026-11-27`).

### Files read and held (anatomy-research commit 7c81c08)

- `papers/cayley-graphs/bermond1995-distributed-loop-computer-networks-survey.pdf`: HAL hal-03013440 (via Aside), scanned; OCR'd.
- `papers/cayley-graphs/gan2015-forwarding-optical-indices-4-regular-circulant.pdf`: arXiv:1405.6848v2.
- `papers/cayley-graphs/sabariego2009-triple-loop-networks-minimum-distance-diagrams.pdf`: arXiv:0705.3631v1.
- Already held: `papers/digital-topology/kong1989-digital-topology-introduction-survey.pdf` (Thm 6.1).

