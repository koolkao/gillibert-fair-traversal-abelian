import sympy as sp, sys
from inv import intsol
from inv import SUB
from gen import nS, sS
kS = sp.symbols('k')
def zs(e):
    s = str(sp.expand(e)).replace('**', '^')
    import re
    s = re.sub(r'\bn\b', '(n : ZMod m)', s); s = re.sub(r'\bs\b', '(s : ZMod m)', s); s = re.sub(r'\bk\b', '(k : ZMod m)', s)
    return s
out = []
R = {'K16': 16, 'K10': 10, 'K8': 8, 'K14': 14}
for tag in ('K8', 'K10', 'K14', 'K16'):
    S = SUB(tag); r = R[tag]
    b = S.b; a = S.a; m = S.m; kX = sp.expand(S.sym(S.kLin))
    A, B = intsol(tag); P = sp.expand(A + B * kX)
    Q, rem = sp.div(sp.expand(P * b - 1), m, nS, sS); assert rem == 0
    c0, rem = sp.div(sp.expand(b * kX + a), m, nS, sS); assert rem == 0
    # k - kX = P (b k + a) - P c0 m - Q m (k - kX)
    chk = sp.expand(P * (b * kS + a) + (-P * c0 - Q * (kS - kX)) * m - (kS - kX)); assert chk == 0
    bs = "%d * n + %d" % (12, r); as_ = "2 * (s + 1) * (%s) + 3" % bs
    assert sp.expand(sp.sympify(as_.replace('^','**')) - a) == 0
    X = tag
    out.append('''/-- **Family (K), b = 12n + %d**: a = 2(s + 1)b + 3, bk ≡ −a (mod m) (`FTGPU.ft_unif%s`). -/
theorem family_unif%s_core (m : ℕ) [NeZero m] (n s : ℕ) (k : ℤ)
    (hm : m = (%s) ^ 2 + (%s) ^ 2)
    (hk : (m : ℤ) ∣ (%s : ℕ) * k + ((%s : ℕ) : ℤ)) : FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]
  have hk' : ((((%s : ℕ) : ℤ) * k + (((%s : ℕ) : ℤ)) : ℤ) : ZMod m) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).2 hk
  have h0 : (((%s) ^ 2 + (%s) ^ 2 : ℕ) : ZMod m) = 0 := by
    rw [← hm]; exact ZMod.natCast_self m
  have hkm : ((k : ℤ) : ZMod m) = (((FTGPU.k%s n s : ℕ) : ℤ) : ZMod m) := by
    simp only [FTGPU.k%s, FTGPU.K%s, FTGPU.N%s, FTGPU.h%s, FTGPU.L%s, FTGPU.a%s, FTGPU.Gp%s, FTGPU.Ap%s]
    push_cast at hk' h0 ⊢
    linear_combination (%s) * hk' + (%s) * h0
  rw [gp_cast m k _ hkm]
  exact FTGPU.ft_unif%s n s (by rw [hm]; simp only [FTGPU.m%s, FTGPU.a%s, FTGPU.Ap%s, FTGPU.b%s]; ring)
''' % (r, X, X, as_, bs, bs, as_, bs, as_, as_, bs, X, X, X, X, X, X, X, X, X, zs(P), zs(-P * c0 - Q * (kS - kX)), X, X, X, X, X))
body = "\n".join(out)
# Output: the section "Family (K) against the #339 statement" of Check.lean (replace that section; Check.lean
# must import FTGPUnifK8, FTGPUnifK10, FTGPUnifK14, FTGPUnifK16 at the top). No import lines are emitted.
txt = '''/-!
# Family (K) against the #339 statement (new in v1.18.0)

b even, 3 ∤ b, b ≥ 8, a ≡ 3 (mod 2b), a > 3, m = a² + b², bk ≡ ±a (mod m): GP(m, k) has Fair Traversal
(`FTGPU.ft_unifK8`, `ft_unifK10`, `ft_unifK14`, `ft_unifK16` for b ≡ 8, 10, 2, 4 (mod 12)). The case a = 3 is not
covered here: for b ≡ 8 (mod 12) the prescribed (K) ends fail at a = 3 (not a counterexample to Fair
Traversal: GP(73, 27), a = 3, b = 8, is `family_unifT1` above); for the other residues a = 3 is a paper proof.
-/

namespace FTCheck
open SimpleGraph

''' + body + '''
/-- **Family (K) in Lean**: for every even b ≥ 8 with 3 ∤ b, every a ≡ 3 (mod 2b) with a > 3, m = a² + b² and
every k with bk ≡ −a (mod m), GP(m, k) has Fair Traversal. -/
theorem family_unifK_core (m : ℕ) [NeZero m] (a b : ℕ) (k : ℤ) (hbe : b % 2 = 0) (hb3 : b % 3 ≠ 0)
    (hb8 : 8 ≤ b) (ha : a % (2 * b) = 3) (ha3 : 3 < a) (hm : m = a ^ 2 + b ^ 2) (hk : (m : ℤ) ∣ b * k + a) :
    FairFamily (gpGraph m k) := by
  have hq : a / (2 * b) ≠ 0 := by
    intro h0; have := Nat.div_add_mod a (2 * b); rw [h0, ha] at this; omega
  obtain ⟨s, hs'⟩ := Nat.exists_eq_add_one_of_ne_zero hq
  have h := Nat.div_add_mod a (2 * b)
  rw [ha, hs'] at h
  obtain rfl : a = 2 * (s + 1) * b + 3 := by rw [← h]; ring
  rcases (by omega : b % 12 = 8 ∨ b % 12 = 10 ∨ b % 12 = 2 ∨ b % 12 = 4) with h | h | h | h
  · obtain ⟨n, rfl⟩ : ∃ n, b = 12 * n + 8 := ⟨(b - 8) / 12, by omega⟩
    exact family_unifK8_core m n s k (by rw [hm] <;> ring) (by convert hk using 2 <;> push_cast <;> ring)
  · obtain ⟨n, rfl⟩ : ∃ n, b = 12 * n + 10 := ⟨(b - 10) / 12, by omega⟩
    exact family_unifK10_core m n s k (by rw [hm] <;> ring) (by convert hk using 2 <;> push_cast <;> ring)
  · obtain ⟨n, rfl⟩ : ∃ n, b = 12 * n + 14 := ⟨(b - 14) / 12, by omega⟩
    exact family_unifK14_core m n s k (by rw [hm] <;> ring) (by convert hk using 2 <;> push_cast <;> ring)
  · obtain ⟨n, rfl⟩ : ∃ n, b = 12 * n + 16 := ⟨(b - 16) / 12, by omega⟩
    exact family_unifK16_core m n s k (by rw [hm] <;> ring) (by convert hk using 2 <;> push_cast <;> ring)

/-- **Family (K), both signs**: Fair Traversal for GP(a² + b², k) whenever b ≥ 8 is even, 3 ∤ b,
a ≡ 3 (mod 2b), a > 3 and bk ≡ ±a (mod m). -/
theorem family_unifK (m : ℕ) [NeZero m] (a b : ℕ) (k : ℤ) (hbe : b % 2 = 0) (hb3 : b % 3 ≠ 0)
    (hb8 : 8 ≤ b) (ha : a % (2 * b) = 3) (ha3 : 3 < a) (hm : m = a ^ 2 + b ^ 2)
    (hk : (m : ℤ) ∣ b * k + a ∨ (m : ℤ) ∣ b * k - a) : FairFamily (gpGraph m k) := by
  rcases hk with hk | hk
  · exact family_unifK_core m a b k hbe hb3 hb8 ha ha3 hm hk
  · have h := family_unifK_core m a b (-k) hbe hb3 hb8 ha ha3 hm (by
      rw [show (b : ℤ) * -k + a = -(b * k - a) by ring]; exact (dvd_neg).2 hk)
    rw [gpGraph_eq] at h ⊢
    rwa [FTGP102.gp_neg m k (-k) (by push_cast; ring)] at h

EXAMPLES
end FTCheck

#print axioms FTCheck.family_unifK8_core
#print axioms FTCheck.family_unifK10_core
#print axioms FTCheck.family_unifK14_core
#print axioms FTCheck.family_unifK16_core
#print axioms FTCheck.family_unifK
'''
# examples: (a,b) small: b=8 a=13, b=10 a=17 (other sign), b=16 a=29
ex = []
for (a, b, sign) in ((35, 8, 1), (43, 10, -1), (59, 14, 1), (67, 16, 1)):
    m = a * a + b * b; k = (-sign * a * pow(b, -1, m)) % m
    ex.append("example : FairFamily (gpGraph %d %d) := family_unifK %d %d %d %d (by norm_num) (by norm_num) (by norm_num)\n"
              "  (by norm_num) (by norm_num) (by norm_num) (%s (by norm_num))" % (m, k, m, a, b, k, "Or.inl" if sign == 1 else "Or.inr"))
txt = txt.replace("EXAMPLES", "/-- non-vacuity -/\n" + "\n".join(ex) + "\n")
open(sys.argv[1], 'w').write(txt)
