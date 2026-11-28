### Independent Review: `gillibert-fair-traversal-abelian` v1.7.1 → v1.8.0

#### 1. Faithfulness / soundness

1. **[ok] `FTGPC.ft_of_path`, `low_path`, `step_adj`, and `count_sc` are sound (`FTGPCert.lean:22-186`, `FTGPNeg.lean:345-360`).**
   - `stepB` and `step_adj` (`FTGPCert.lean:22-39`) soundly lift Boolean edge checks to `(gp m k).Adj` under `3 ≤ m` and `(k : ZMod m) ≠ 0` (the latter derived from `k^2 ≡ -1 (mod m)` via `k_ne`).
   - `adj_side` and `count_sc` (`FTGPCert.lean:53-85`) correctly prove that along any valid adjacency chain, side changes (`a.2 ≠ b.2`) are in 1-to-1 correspondence with spoke edges (`spk m k`), because every edge between opposite sides has `u.1 = v.1` (`adj_side`), while same-side edges are never spokes (`spk_OO`, `spk_II`).
   - `low_path` (`FTGPCert.lean:88-129`) constructs a valid Hamiltonian path of length `2m` with `sc = 1` for any `m ≥ 3` with `(k : ZMod m) * k = -1` (outer rim `oL` of length `m`, spoke at `m - 1`, inner rim `iL` of length `m`, valid since `k` is a unit mod `m`).
   - In `ft_of_path` (`FTGPCert.lean:142-185`), `P1` has `s` spokes and `r₁ = 2m - 1 - s` rim edges, `P2` has `s₂ = 1` spoke and `r₂ = 2m - 2` rim edges. With `A = 2(m - 2)` and `B = 3s + 1 - 2m`:
     - No `ℕ` underflow occurs because `m ≥ 3` (`2 ≤ m`), `hs : 2m ≤ 3s + 1`, and `s ≤ 2m - 1` (`hs'`).
     - Balance check: `A(r₁ - 2s₁) + B(r₂ - 2s₂) = 2(m - 2)(2m - 1 - 3s) + (3s + 1 - 2m)(2m - 4) = 0`, so `2(A r₁ + B r₂) = 4(A s₁ + B s₂)` holds identically.
     - Positivity: `m ≥ 3` and `3s + 1 ≥ 2m ≥ 6` force `s ≥ 2 > 0` and `A ≥ 2 > 0`, so `A s₁ + B s₂ ≥ 2(m - 2)s > 0` even in the boundary case `B = 0` (which actually occurs for `GP(17, 4)`, where `m = 17, s = 11, 3s + 1 = 34 = 2m`).
     - `FTGPN.assemble2` (`FTGPNeg.lean:345-360`) requires only `hkk` and `hm` (not `Even m`), because the `4m`-element automorphism group of `GP(m, k)` for `k^2 ≡ -1 (mod m)` works for every `m ≥ 3`, odd or even. The conclusion matches PR #339 word for word.

2. **[ok] `gp_5_2_fair` and `k_used` vs `k` handling (`Check.lean:699-703`, `FTGPCert.lean:8-10, 191-201, 483-506`, `code/gp/gp_open_certs_lt400.md:3-4`).**
   - `Check.lean:702-703` proves `FairFamily (gpGraph 5 2)` via `rw [gpGraph_eq, FTGP102.gp_neg 5 3 2 (by decide)]; exact FTGPC.ft_gp_5_3`. With `FTGP102.gp_neg` (`FTGP102.lean:98`), `(2 : ZMod 5) = -(3 : ZMod 5)` rewrites `FTGP.gp 5 2` to `FTGP.gp 5 3`, matching `FTGPC.ft_gp_5_3`.
   - Across the 24 Lean certificates (`FTGPCert.lean:483-506`), 22 use the canonical `2 ≤ k < m/2` representative from the table and 2 use `k_used = m - k` (`ft_gp_5_3` for `(5, 2)` and `ft_gp_97_75` for `(97, 22)`). Since `GP(m, k) = GP(m, m - k)` as graphs on `ZMod m × Bool` and both `FTGPCert.lean:8-9` ("one k per graph up to k ↔ −k") and `code/gp/gp_open_certs_lt400.md:3-4` ("`k_used ∈ {k, m − k}`, the same graph") state this explicitly, the handling is honest. (Minor polish: `gp_open_certs_lt400.md` could note which entries use `m - k`, or `FTGPCert.lean` could note `ft_gp_5_3`/`ft_gp_97_75`.)

---

#### 2. Certified table & `verify_certs.py`

3. **[should-fix] `verify_certs.py` does not validate the vertex domain `{'O', 'I'} × {0, ..., m - 1}` (`code/gp/verify_certs.py:8-13`).**
   - Line 9 checks only `len(P) == 2*m and len(set(P)) == 2*m`. It never verifies that every `(s, x) ∈ P` satisfies `s in ('O', 'I')`, `isinstance(x, int)`, and `0 <= x < m` (nor `m >= 3` or `2 <= k < m/2`).
   - Because adjacency is checked modulo `m` and non-`'O'` labels fall through to the `else:` branch (line 13), a malformed path containing out-of-range coordinates (e.g. both `('O', -1)` and `('O', m - 1)`, or `x + m`) or a bogus side string (`s not in ('O', 'I')`) could pass all assertions in `verify_certs.py` without being a Hamiltonian path of `GP(m, k_used)`.
   - The 24 certificates with `m < 150` are unaffected because Lean enforces `ZMod m × Bool`, but the 23 computer-only certificates (`150 < m < 400`) rely on `verify_certs.py` as their independent check. Fix line 9 to check `len(P) == 2*m and set(P) == {(s, x) for s in ('O', 'I') for x in range(m)}` (plus `m >= 3` and `2 <= k < m // 2 + 1` / `2 <= k < m / 2`), and re-run it on `gp_open_certs_lt400.json`.

4. **[ok] Enumeration of the 63 pairs (`m < 400`), 24 Lean-checked pairs (`m < 150`), and 16 uncertified pairs is exact (`code/gp/gp_open_certs_lt400.md:7-73`).**
   - An odd `m ≥ 3` admits `k^2 ≡ -1 (mod m)` iff every prime factor of `m` is `≡ 1 (mod 4)`, giving `2^{r-1}` pairs with `2 ≤ k < m/2` where `r` is the number of distinct prime factors.
   - Exhaustive count for `m < 150`: 18 prime powers (`5, 13, 17, 25, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113, 125, 137, 149`) plus 3 two-prime composites (`65, 85, 145`) = `18 + 6 = 24` graphs; all 24 appear in `FTGPCert.lean:483-506` and in the table with `Lean = yes`.
   - Exhaustive count for `150 ≤ m < 400`: 23 prime powers (`157, 169, 173, 181, 193, 197, 229, 233, 241, 257, 269, 277, 281, 289, 293, 313, 317, 337, 349, 353, 373, 389, 397`) plus 8 two-prime composites (`185, 205, 221, 265, 305, 325, 365, 377`) = `23 + 16 = 39` graphs; total `24 + 39 = 63`.
   - Every `k` satisfies `2 ≤ k < m/2` and `k^2 ≡ -1 (mod m)`, every `needed = ⌈(2m - 1)/3⌉` value is exact, 47 rows are certified (including all 24 with `m < 157`), and the 16 uncertified rows match the summary list on line 73 with an explicit disclaimer that nothing is claimed for them.

---

#### 3. Hygiene / build

5. **[ok] No escape hatches; `maxRecDepth` usage is safe; 11-module layout and `Check.lean` axioms are consistent (`FTGPCert.lean:193, 205, 482-506`, `Check.lean:779-784`, `lakefile.toml:2`, `BUILD-LOG.txt`).**
   - No `sorry`, `admit`, `axiom`, or `native_decide` appears in `FTGPCert.lean` or `Check.lean`; certificates are proved in the kernel via `decide` and `norm_num`.
   - `set_option maxRecDepth 200000 in` (`FTGPCert.lean:193, 205, ...`) is purely a recursion-depth limit for kernel/elaborator reduction on lists up to length 298, scoped locally per theorem; it has no soundness impact and is acceptable.
   - `lakefile.toml:2` lists 11 targets (10 proof modules + `Check`), matching `README.md:279` and `BUILD-LOG.txt`.
   - All shown `#print axioms` lines (`Check.lean:746-784`, including `FTCheck.gp_17_4_fair`, `FTCheck.gp_5_2_fair`, `FTGPC.ft_of_path`) report only `[propext, Classical.choice, Quot.sound]` (or a subset). *Note:* the inline `BUILD-LOG` excerpt begins at `Check.lean:746`, so the 24 `#print axioms FTGPC.ft_gp_*` outputs from `FTGPCert.lean:482-506` were not directly visible in this review packet (only `ft_gp_5_3`, `ft_gp_17_4` indirectly via `Check.lean`, and `ft_gp_149_44` by source inspection); assuming the full `BUILD-LOG.txt` prints `[propext, Classical.choice, Quot.sound]` for all 24, this is clean.

---

#### 4. Paper claims vs code

6. **[should-fix] `**Certificates (new in v1.8.0).**` is inserted between Proposition 9.5's proof and Proposition 9.5's `*Status.*` paragraph (`NOTE.md:1613-1632`).**
   - Line 1614 ends Proposition 9.5's proof (`So Δ = 0. ∎`), and lines 1630–1632 are Proposition 9.5's `*Status.*` paragraph (`The sign rule was read off depth-first-search solutions (code/gp/gp_family2_dfs.py) ... code/gp/gp_family2.py 401 checks the sequence for every odd k ≤ 401`).
   - Inserting `**Certificates (new in v1.8.0).**` at lines 1616–1628 splits Proposition 9.5 from its own status block and makes `*Status.*` appear to describe the certificates paragraph. Move `**Certificates (new in v1.8.0).**` below Proposition 9.5's `*Status.*` paragraph.

7. **[minor] Potentially stale script path `code/gp/certify.py` (`FTGPCert.lean:9`).**
   - `FTGPCert.lean:9` attributes the paths to `code/gp/certify.py`, whereas `CHANGELOG.md:13-14` lists `code/gp/` as containing `gp_open_certs_lt400.{json,md}`, `verify_certs.py`, and `search/` (the search scripts). If `certify.py` lives under `code/gp/search/` (or has another name), update the docstring to match the actual file path.

8. **[minor] Stale line count for `FTGP102.lean` (`NOTE.md:1852`, `README.md:422`).**
   - Expanding the `ft_gp_all` docstring in `FTGP102.lean:101-103` added 1 line (`-98,8 +98,9`), so `FTGP102.lean` is now 123 lines, not 122 lines as still stated in `NOTE.md:1852` and `README.md:422`. (`FTGPCert.lean`'s 506 lines matches `NOTE.md:1623, 1854` and `README.md:425`.)

9. **[ok] No overstatements on Props 9.4/9.5, the open case, lattice correspondence, or DOIs (`NOTE.md:1626-1628, 1738-1739`, `Check.lean:543-545`, `README.md:12-13, 140-142`, `.zenodo.json:205-213`).**
   - Propositions 9.4 and 9.5 remain clearly marked as paper-only / preliminary as families (`Check.lean:543-544`, `NOTE.md:1738-1739`, `NOTE.md:1857`; minor: `NOTE.md:1857` could also add "as families" to match §9.7).
   - "The open case remains open in general" is clear across `README.md:12-13`, `Check.lean:544-545`, `NOTE.md:1628`, and `reviews/gp-general-fable-brainstorm.md:1`.
   - The lattice statement in `NOTE.md:1626-1628` is mathematically accurate: odd `m` with `k^2 ≡ -1 (mod m)` (up to `k ↔ -k`) correspond bijectively to primitive representations `m = a^2 + b^2` (`a > b ≥ 1`, `gcd(a, b) = 1`), with `b = 1` giving `a^2 + 1` (Prop 9.4 for even `a ≥ 4`, and `a = 2` is `m = 5`) and `a = b + 1` giving `(2b + 1)^2 + 1 = 2m` (Prop 9.5 for `k = 2b + 1 ≥ 3`).
   - DOIs are consistent across `.zenodo.json`, `CHANGELOG.md`, and `README.md` (`v1.7.0 = 10.5281/zenodo.24622208` as `references`, `v1.7.1 = 10.5281/zenodo.24622409` as `isNewVersionOf`, concept DOI `10.5281/zenodo.24605477`).

---

#### 5. Anything else

10. **[minor] Minor metadata/documentation polish (`.zenodo.json:11`, `CITATION.cff:14-15`, `FTGPCert.lean:180-181`, `README.md:527-530`).**
    - `.zenodo.json:11` and `CITATION.cff:14-15` leave the v1.7.1 entry stating in the present tense that `FTGP102.ft_gp_all`'s docstring overstates the classification without noting in the v1.8.0 summary that v1.8.0 corrected it (unlike `NOTE.md:11-12` and `README.md:14`).
    - `FTGPCert.lean:180-181` passes `hs` twice to `zify [...]` (`hs` and `show 2 * m ≤ 3 * s + 1 from hs`), which is harmless but redundant.
    - `README.md:527-530` inserts `For v1.8.0, ...` before `For v1.3.1, ...` (continuing a pre-existing chronological jump from v1.6.0/v1.7.0).

OK after fixes (v1.8.1)
