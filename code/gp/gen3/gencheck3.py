"""Check.lean theorems family_b{b}_core / family_b{b} (both signs) for the gen3 classes, from famdrv outputs.
usage: gencheck3.py VERSION b1,b2,... famdrv-out files..."""
import sys, math, sympy as sp
sys.path.insert(0,'../lean-gen')
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import gencheck  # genb2 prints a stray 'written' line on import (v1.17.0 fix)
ver=sys.argv[1]; bs=[int(x) for x in sys.argv[2].split(',')]; M=gencheck.meta(sys.argv[3:])
out=[]
for b in bs:
    ps=[p for p in sp.primefactors(b) if p!=2]
    cl=[c for c in range(1,2*b,2) if math.gcd(c,b)==1]
    txt,ex=gencheck.gen_b(b,cl,M,f"family_b{b}_core")
    hyp=" ".join(f"(h{p} : a % {p} ≠ 0)" for p in ps)
    txt=txt.replace("(hodd : a % 2 = 1) ",f"(hodd : a % 2 = 1) {hyp} " if ps else "(hodd : a % 2 = 1) ",1)
    txt=txt.replace("(new in v1.11.0)",f"(new in {ver})").replace("for every odd a",
        "for every odd a"+(" with "+", ".join(f"{p} ∤ a" for p in ps) if ps else ""),1)
    args=" ".join(["hodd"]+[f"h{p}" for p in ps]+(["hex"] if ex else []))
    hx=(f"(hex : {' ∧ '.join(f'a ≠ {x}' for x in ex)}) " if ex else "")
    out.append(txt)
    out.append(f"""/-- **b = {b}, both signs** ({ver}): Fair Traversal for GP(a² + {b*b}, k) whenever {b}k ≡ ±a (mod m). -/
theorem family_b{b} (m : ℕ) [NeZero m] (a : ℕ) (k : ℤ) (hodd : a % 2 = 1) {hyp+' ' if ps else ''}{hx}(hm : m = a ^ 2 + {b*b})
    (hk : (m : ℤ) ∣ {b} * k + a ∨ (m : ℤ) ∣ {b} * k - a) : FairFamily (gpGraph m k) := by
  rcases hk with hk | hk
  · exact family_b{b}_core m a k {args} hm hk
  · have h := family_b{b}_core m a (-k) {args} hm (by
      rw [show ({b} : ℤ) * -k + a = -({b} * k - a) by ring]; exact (dvd_neg).2 hk)
    rw [gpGraph_eq] at h ⊢
    rwa [FTGP102.gp_neg m k (-k) (by push_cast; ring)] at h""")
    print("b",b,"excluded",ex,file=sys.stderr)
print("\n\n".join(out))
