Independent pre-publication review of the `v1.3.0 -> v1.3.1` delta, based solely on the attached text (internal proof bodies in `FTPower.lean` lines 126–1189 are not attached and are assessed via the declaration list, `Check.lean`, and `BUILD-LOG.txt`).

---

### Findings

1. **[ok] Faithfulness of `FTDih.main_pow_cayley`, `Pw A k z`, condition (O), `Dic(A, z)`, models, and #339 conclusion** (`FTPower.lean` L45–122, L1198–1246, L1409–1520; `Check.lean` L416–515)
   - **Group model `Pw A k z`:** Multiplication `⟨a, i⟩ * ⟨b, j⟩ = ⟨a + tw k i b + zc z i j, xor i j⟩`, identity `⟨0, false⟩`, and inverse `⟨-a, false⟩` / `⟨-(k • a) - z, true⟩` faithfully implement $\Gamma(A, k, z) = A \cup A\tau$ with $\tau a \tau^{-1} = ka$ and $\tau^2 = z$. Under `∀ a, k • k • a = a` ($k^2 \equiv 1 \pmod{\exp A}$) and `k • z = z`, the group axioms hold (`Group (Pw A k z)`), and `Mul`/`One`/`Inv` are defined independently of `Fact` and reused directly by `Group`, avoiding any typeclass diamond between theorem statements and proofs.
   - **Equivalence of condition (O):** For finite abelian $A$, write $\exp(A) = 2^r m$ with $m$ odd. If $m \mid (k - \varepsilon)$, any $a \in A$ of odd order has $\operatorname{addOrderOf}(a) \mid m \mid (k - \varepsilon)$, so $k \cdot a = \varepsilon \cdot a$. Conversely, a finite abelian group contains an element $a_0$ of order $\exp(A) = 2^r m$, so $2^r a_0$ has odd order $m$; thus `(∀ a, Odd (addOrderOf a) → k • a = ε • a)` forces $m \mid (k - \varepsilon)$. The Lean condition is strictly equivalent to $k \equiv \pm 1 \pmod{\text{odd part of } \exp(A)}$.
   - **Generalized dicyclic groups `Dic(A, z)` (`Check.lean` L483–493):** `Pw A (-1) z` with `z + z = 0` satisfies `(-1) • (-1) • a = a`, `(-1) • z = z`, and (O) with `ε = -1`. This faithfully models $\operatorname{Dic}(A, z) = \langle A, \tau \mid \tau^2 = z,\ \tau a \tau^{-1} = -a\rangle$ for every element $z \in A$ of order $2$ (and $\operatorname{Dih}(A)$ when $z = 0$).
   - **Semidihedral and modular models (`FTPower.lean` L1453–1520; `Check.lean` L460–479):** Over `ZMod (2 ^ (n + 2))` with `z = 0`, `kSD n = 2^(n+1) - 1` and `kM n = 2^(n+1) + 1` both satisfy $k^2 \equiv 1 \pmod{2^{n+2}}$. For $n \ge 1$ these are faithfully $SD_{2^{n+3}}$ and $M_{2^{n+3}}$; for $n = 0$ they degenerate to $C_4 \times C_2$ and $D_8$.
   - **#339 conclusion:** `Check.lean` L446–456 verifies by elaboration that `@FTDih.main_pow_cayley` has conclusion `FairFamily G`, matching #339 word for word (`ft_pow` uses `k'` for alpha-renaming against the outer `k : ℤ`, accurately noted in `FTPower.lean` L10).

2. **[ok] Vacuity and junk values** (`FTPower.lean` L1198–1520; `Check.lean` L435–515)
   - No unsatisfiable or trivialising hypotheses. `[Fintype A]` ensures `addOrderOf` is always positive (never the junk value `0`), `neZero_two_pow` ensures `ZMod (2^(n+2))` is finite of order $2^{n+2} \ge 4$, and `kSD`/`kM` use `ℤ` subtraction (no `ℕ` truncation).
   - `2 ≤ Fintype.card V` and `IsVertexTransitive G` (kept in `Check.lean` to mirror #339) are both implied by the `Pw A k z` labelling (`|Pw A k z| = 2|A| ≥ 2` and `isVertexTransitive_of_pow_labelling`), so neither restricts or vacuifies the statement. `G.Connected` with $|V| \ge 2$ rules out $S = \emptyset$; `SimpleGraph` rules out $1 \in S$ and forces $S = S^{-1}$.

3. **[ok] Soundness hygiene (within the attached evidence)** (`FTPower.lean` L1–125, L1190–1524; `Check.lean` L413–568; `BUILD-LOG.txt`)
   - `BUILD-LOG.txt` shows a clean from-scratch build (exit code 0) of all 7 modules with no active `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `partial`, `opaque`, or `csimp` (the two `sorry` matches are inside docstrings in `Check.lean` L43, L61).
   - Every main theorem in `FTPower.lean` and `Check.lean` §8 reports only `[propext, Classical.choice, Quot.sound]` (`pw_relations` and `isVertexTransitive_of_pow_labelling`: `[propext, Quot.sound]`).
   - `set_option maxHeartbeats 1000000` (`FTPower.lean` L391) is purely an elaboration-budget increase. `hH_of_O`, `O_of_two_group`, `pt_closedP`, and `ft_pow` (L1198–1404) are mathematically sound; the pullback of `x` along `toD` works cleanly even when `Pw` reflections have order $> 2$ because `x` is constant (`tgt SS`) on `SD S`.
   - *Scope note:* lines 126–1189 of `FTPower.lean` were not attached, so soundness of those internal lemmas rests on the Lean kernel output in `BUILD-LOG.txt`.

4. **[should-fix] Incomplete Round 9 docstring fixes in `FTPower.lean` (contradicting `REVIEW-RESPONSES.md` 9.4 and 9.6)** (`FTPower.lean` L1446–1449, L1455–1457, L1473, L1486–1487, L1503–1504; `REVIEW-RESPONSES.md` L274–275)
   - `REVIEW-RESPONSES.md` item 9.4 states the `n ≥ 1` caveat (`n = 0` gives $C_4 \times C_2$ and $D_8$) was `**Fixed** in FTPower.lean and Check.lean docstrings`. The file header (`FTPower.lean` L14–16) and `Check.lean` L460–475 were updated, **but the actual `FTPowerExtra` section in `FTPower.lean` was missed**:
     - L1446–1449 (`FTPowerExtra.lean` header comment) still writes `SD_{2^(n+3)} = Γ(Z_{2^(n+2)}, 2^(n+1) - 1, 0)` and `M_{2^(n+3)} = ...` without restricting to `n ≥ 1`.
     - L1455, L1457 (`kSD`, `kM`) and L1486–1487, L1503–1504 (`main_semidihedral_cayley`, `main_modular_cayley`) still call them the semidihedral/modular groups of order `2^(n+3)` with no `n ≥ 1` / `n = 0` caveat.
   - `REVIEW-RESPONSES.md` item 9.6 states `"presentation"` was replaced by `"defining relations" throughout`, **but `FTPower.lean` L1473** (`pw_relations` docstring) still reads `/-- the presentation of Γ(Z_{2^(n+2)}, k, 0) -/` (and `pw_relations` only proves the three defining relations, not exact order $2^{n+2}$ or generation). Minor echoes also remain in `Check.lean` L504 (`satisfy the presentations`) and `NOTE.md` §8.8 L1369 (`the presentation of the model ...: the defining relations`).

5. **[should-fix] Verify `.zenodo.json` is not truncated on disk and includes Round 9.12 fixes** (`.zenodo.json` `"description"`)
   - In the attached `.zenodo.json`, the `"description"` string cuts off mid-sentence (`... the Lean theorem is the Left to Solve statement of`) with no closing quote or comma before `"license": "Apache-2.0"`.
   - This is likely an artifact of excerpting a long single-line JSON field for this review, **but** because the tail of `"description"` is missing from the attached text, I could neither verify JSON validity nor confirm that the Round 9.12 fixes (`v1.2.0` wording and review-history dating) were applied inside `.zenodo.json`. If the file is actually truncated on disk, that is a blocker for Zenodo upload; validate `.zenodo.json` with a JSON parser and inspect the tail of `"description"` before publishing.

6. **[minor] `.zenodo.json` `related_identifiers` drops v1.2.0 DOI** (`.zenodo.json` `related_identifiers`; `CHANGELOG.md` L26; `REVIEW-RESPONSES.md` L279)
   - After item 9.11 changed `isNewVersionOf` from v1.2.0 (`10.5281/zenodo.24613935`) to v1.3.0 (`10.5281/zenodo.24614389`), v1.2.0 (`10.5281/zenodo.24613935`) no longer appears anywhere in `related_identifiers`, whereas v1.0.0 (`24605478`) and v1.1.0 (`24612979`) are both listed under `references`. Adding `10.5281/zenodo.24613935` under `references` restores consistency across all prior versions.

7. **[minor] Documentation precision and staleness items**
   - **`README.md` L110:** Directly below the Results table, the sentence `The Lean theorems of Theorems 1–3, 5 and 6 are restated in Check.lean with Gillibert's own Left to Solve definitions (#334 and #339)` was not updated for Theorems 7 and 8 (should be `Theorems 1–3 and 5–8`).
   - **Corollary 8′ `preliminary` label consistency:** `NOTE.md` L9–10, `NOTE.md` L1103–1104, and `README.md` L87 label Corollary 8′ for abstract groups as **preliminary** (paper only), whereas `NOTE.md` status table L48 and `README.md` Results table L106 say `paper only` / `Not formalised` without repeating `preliminary` for Corollary 8′.
   - **Theorem 9 status:** Checked across `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json`, `NOTE.md` (L10, L49, L1098, L1380, L1622, L1662), and `README.md` (L14, L88, L107, L334): consistently labelled **preliminary** and **paper only** throughout.
   - **Historical v1.3.0 paragraphs (`CITATION.cff` L15, `.zenodo.json`, `NOTE.md` L12–14):** Saying `Version 1.3.0 added: Theorem 7 is now Lean-checked ... Dic(A, z) with A not cyclic remain paper only` in present tense immediately below the v1.3.1 paragraph saying `Dic(A, z)` is Lean-checked reads slightly awkwardly (past tense `remained` would avoid confusion).
   - **No end-to-end graph instantiation in `Check.lean` §8:** Unlike §7 (`dihedral3_complete_fair`, `quaternion8_complete_fair`), §8 has no concrete graph non-vacuity lemma (e.g., $K_{16}$ on $SD_{16}$ or $\operatorname{Dic}(\mathbb{Z}_4 \times \mathbb{Z}_2, (2,0))$). This is already transparently disclosed in `NOTE.md` §8.8 L1370 and is non-blocking.
   - **Review attribution:** `REVIEW-RESPONSES.md` L270 (`A Gemini 4 Neon review of v1.3.1 was not run.`) and the corresponding lines in `NOTE.md`, `README.md`, `CHANGELOG.md`, and `CITATION.cff` should be updated if this review is included in the release.

---

OK after fixes
