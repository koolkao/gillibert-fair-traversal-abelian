"""Generate Check.lean theorems: for each b, FairFamily (gpGraph m k) for every admissible a (all classes mod 2b,
minus small excluded a) and every k with m | b k + a, from the per-class family theorems FTGPF.ft_b{b}c{c}."""
import sys, re, sympy as sp
from genb2 import lean, leanN
s_=sp.symbols('s')
def meta(files):
    M={}
    for f in files:
        for line in open(f):
            mm=re.match(r'(\d+):(\d+) shift (\d+) a = (.*) k = (.*)$',line.strip())
            if mm: b,c,sh=map(int,mm.groups()[:3]); M[(b,c)]=dict(b=b,c=c,shift=sh,a=sp.sympify(mm.group(4)),k=sp.sympify(mm.group(5)))
    return M
def leanM(e): return '('+lean(e).replace('(s:ℤ)','(s : ZMod m)')+')'
def gen_b(b,classes,M,name):
    cl=sorted(c for (bb,c) in M if bb==b and c in classes)
    missing=[c for c in classes if c not in cl]
    assert not missing,("missing classes",b,missing)
    excl=[]; one=False
    for c in cl:
        a0=int(M[(b,c)]['a'].subs(s_,0)); xs=[x for x in range(c,a0,2*b)]
        if 1 in xs: one=True; xs.remove(1)
        excl+=xs
    extra={6:"(h3 : a % 3 ≠ 0)",10:"(h5 : a % 5 ≠ 0)"}.get(b,"")
    exh=" ∧ ".join(f"a ≠ {x}" for x in excl)
    hyps=f"(hodd : a % 2 = 1) {extra} " + (f"(hex : {exh}) " if excl else "")
    L=[f"""/-- **b = {b} in Lean** (new in v1.11.0): for every odd a{' with 3 ∤ a' if b==6 else ' with 5 ∤ a' if b==10 else ''}{', a ∉ {'+', '.join(map(str,excl))+'}' if excl else ''}, m = a² + {b*b} and every k with
{b}k ≡ −a (mod m), GP(m, k) has Fair Traversal (classes of a mod {2*b}: `FTGPF.ft_b{b}c*`). -/
theorem {name} (m : ℕ) [NeZero m] (a : ℕ) (k : ℤ) {hyps}(hm : m = a ^ 2 + {b*b})
    (hk : (m : ℤ) ∣ {b} * k + a) : FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]
  have hk' : (({b} * k + a : ℤ) : ZMod m) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).2 hk"""]
    alts=" ∨ ".join(f"a % {2*b} = {c}" for c in cl)
    pat=" | ".join("hc" for _ in cl)
    if one:
        L.append(f"""  by_cases h1 : a = 1
  · -- a = 1: m = {b}² + 1 and k ≡ {b} (mod m): Proposition 9.4 with k = {b}
    subst h1
    have h0 : (((1 : ℕ) ^ 2 + {b*b} : ℕ) : ZMod m) = 0 := by rw [← hm]; exact ZMod.natCast_self m
    have hkm : ((k : ℤ) : ZMod m) = ((({b} : ℕ) : ℤ) : ZMod m) := by
      push_cast at hk' h0 ⊢
      linear_combination (-{b} : ZMod m) * hk' + (k : ZMod m) * h0
    have h94 := prop9_4 m {b} (by norm_num) (by decide) (by rw [hm]; norm_num)
    rw [gpGraph_eq] at h94
    rw [gp_cast m k _ hkm]; exact h94""")
    L.append(f"  rcases (by omega : {alts}) with {pat}")
    for c in cl:
        d=M[(b,c)]; a0=int(d['a'].subs(s_,0)); kp=sp.expand(d['k']); Ms=sp.expand(d['a']**2+b*b)
        cc=(-pow(a0*a0,-1,b))%b; inv=sp.expand((1+cc*Ms)/b)
        assert all(x.is_Integer for x in sp.Poly(inv,s_).coeffs())
        nu=sp.div(sp.expand(-kp-inv*d['a']),Ms,s_); assert nu[1]==0
        nu=nu[0]
        L.append(f"""  · obtain ⟨s, rfl⟩ : ∃ s, a = {a0} + {2*b} * s := ⟨(a - {a0}) / {2*b}, by omega⟩
    have h0 : ((({a0} + {2*b} * s) ^ 2 + {b*b} : ℕ) : ZMod m) = 0 := by rw [← hm]; exact ZMod.natCast_self m
    have hkm : ((k : ℤ) : ZMod m) = (({leanN(kp)} : ℤ) : ZMod m) := by
      push_cast at hk' h0 ⊢
      linear_combination {leanM(inv)} * hk' + (-{cc} * (k : ZMod m) + {leanM(nu)}) * h0
    rw [gp_cast m k _ hkm]
    exact FTGPF.ft_b{b}c{c} s (by rw [hm]; ring)""")
    return "\n".join(L), excl
if __name__=="__main__":
    M=meta(sys.argv[1:])
    out=[]
    spec={4:[1,3,5,7],6:[1,5,7,11],8:[1,3,5,7,9,11,13,15],10:[1,3,7,9,11,13,17,19]}
    for b,cl in spec.items():
        try:
            txt,ex=gen_b(b,cl,M,f"family_b{b}"); out.append(txt); print("b",b,"excluded",ex,file=sys.stderr)
        except AssertionError as e: print("b",b,"SKIP",e,file=sys.stderr)
    print("\n\n".join(out))
