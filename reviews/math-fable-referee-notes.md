# Fable referee (claude-fable-5-2): notes

Fable's referee pass on the draft was run inside the Lane D agent session; no separate report file was saved. The
following lines are copied verbatim from that agent's working notes (27 November 2026). They record Fable's verdicts and
the fixes it asked for, all of which were applied to the draft before the Astra and Gemini reviews.

```
- **Theorem 1 (FT for Cayley graphs of finite abelian groups; = graphs with a vertex-transitive abelian automorphism
  group).** Snake (boustrophedon) Hamiltonian paths for every ordering of S realise the greedy vectors of
  v(T) = n − n/|<T>|; the target x_s = (n−1)/|S| satisfies x(T) ≤ v(T) (|T| ≤ |<T>|−1, |S| ≥ |T|+1); Weber-type
  lemma (anticore ⊆ conv greedy vectors, constructive tight-set/perturbation induction, rational); translation
  averaging. Write-up work/vt-check/ftab/FT-ABELIAN.md. Theorem 1': same for <s> ⊴ Γ for all s ∈ S (Dedekind groups).
  Exact-rational check ftab/ftab.py + exhaust.py: 1605 connected abelian Cayley graphs (all symmetric generating sets,
  groups Z_2..Z_14, Z_2^2, Z_2×Z_4, Z_3^2, Z_2×Z_6, Z_2^3, Z_2^2×Z_3, Z_2×Z_8, Z_3×Z_6) + 231 random to order 30.
  Fable (claude-fable-5-2) referee: CORRECT (Theorem 1' needed g_t defined: fixed). Lemma 4 = Weber 1988 (credit).
- **LEAN: Theorem 1 PROVED** (ftab/lean/FTAbelian.lean = Weber + Snake + Main + Extra, 928 lines, no sorry, axioms
  propext/Classical.choice/Quot.sound, fc-pinned Mathlib v4.33.1; build: ftab/lean/build.sh).
  `main_abelian_cayley`: the #339 statement with the extra hypothesis "∃ abelian labelling e : V ≃ A, S with
  G.Adj u v ↔ e v − e u ∈ S"; conclusion word for word. `isVertexTransitive_of_labelling` shows the class is VT.
  Not a Left to Solve PR (statement is the full conjecture).
- **Theorem 2 (GD closed under Cartesian products):** G_2 with GD+ ⇒ G_1 □ G_2 GD+ for any connected G_1 ⇒ GD for
  Hamming graphs, hypercubes, tori, rook graphs, prisms over VT GD graphs; a minimal VT counterexample is
  Cartesian-prime. (Gemini idea; proof checked; Fable CORRECT with small fixes, applied.) Not in Lean.
- **Theorem 3 (FT closed under Cartesian products of VT graphs):** two snakes + Aut averaging + mixing λ (Gemini
  sketch; Fable wrote it out, CORRECT). Not in Lean.
- Gemini also: GD trivial when diam+1 < κ (Johnson); degree-4 abelian GD border-walk sketch (unchecked);
  greedy vectors unrealisable in D_24 (parity), so non-normal groups need the Farkas form.
```
