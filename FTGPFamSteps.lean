import FTGPFam

/-! Spoke steps between syntactically different but equal coordinates (used by the generated family modules). -/

namespace FTGPF
open FTGP FTGPN FTGPC

lemma zOIe {m : ℕ} {k : ℤ} {q : ZMod m} {a b : ℤ} (h : a = b) :
    stepB m k (embZ q (a, false)) (embZ q (b, true)) = true := by subst h; exact zOI a
lemma zIOe {m : ℕ} {k : ℤ} {q : ZMod m} {a b : ℤ} (h : a = b) :
    stepB m k (embZ q (a, true)) (embZ q (b, false)) = true := by subst h; exact zIO a

end FTGPF
