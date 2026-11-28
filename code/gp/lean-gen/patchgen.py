"""Post-fix generated family files (and genfam output): spoke steps with non-syntactic equality, heartbeats, omega."""
import sys,re
LEM='''
omit [NeZero m] in
lemma zOIe {m : ℕ} {k : ℤ} {q : ZMod m} {a b : ℤ} (h : a = b) :
    stepB m k (embZ q (a, false)) (embZ q (b, true)) = true := by subst h; exact zOI a
lemma zIOe {m : ℕ} {k : ℤ} {q : ZMod m} {a b : ℤ} (h : a = b) :
    stepB m k (embZ q (a, true)) (embZ q (b, false)) = true := by subst h; exact zIO a
'''
for f in sys.argv[1:]:
    s=open(f).read()
    if 'lemma zOIe' not in s:
        s=s.replace("open FTGP FTGPN FTGPC\n","open FTGP FTGPN FTGPC\n"+LEM.replace("omit [NeZero m] in\n",""),1)
    s=re.sub(r"(  \| exact zIO _\n)(?!  \| \(apply zOIe)",r"\1  | (apply zOIe; push_cast; ring)\n  | (apply zIOe; push_cast; ring)\n",s)
    s=re.sub(r"\n(?<!in\n)lemma cover",r"\nset_option maxHeartbeats 4000000 in\nlemma cover",s)
    s=re.sub(r"\n(?<!in\n)lemma spokes",r"\nset_option maxHeartbeats 4000000 in\nlemma spokes",s)  # v1.12.0 (b14c15)
    s=s.replace("\nopen Classical in\n/-- **","\nset_option maxHeartbeats 4000000 in\nopen Classical in\n/-- **")
    s=s.replace("(by rw [hm]; nlinarith) (by push_cast; linear_combination","(by rw [hm]; omega) (by push_cast; linear_combination")
    s=s.replace("set_option maxHeartbeats 4000000 in\nset_option maxHeartbeats 4000000 in\n","set_option maxHeartbeats 4000000 in\n")
    open(f,'w').write(s)
    print(f, s.count('zOIe; push'), s.count('maxHeartbeats'))
