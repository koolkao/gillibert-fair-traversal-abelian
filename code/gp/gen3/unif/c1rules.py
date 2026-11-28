"""Uniform (b-independent) row+domino rules for the four classes a = 1, b-1, b+1, 2b-1 (mod 2b), i.e. a^{-1} = +-1 mod b,
even b (checked for 4 <= b <= 100; from a staggering calculus proposed by Fable in a brainstorm (NOTE Theorem 9.12, Remark 9.12 before v1.14.0); ends found by unif/ends.c, then fixed by formula).
Units U(t) = {v(0,t), v(-1,t+1)} (t = 2 mod 4) and U'(t) = {v(-1,t), v(0,t+1)} (t = 3 mod 4).
usage: c1rules.py b   -> lines in rules_b<b>.txt format for the classes it covers."""
import sys
def rule(b, cl):
    if cl == b+1: return [], [(1,b+1),(-2,b)]
    if cl == b-1: return [], [(-2,b-2),(-1,2)]
    if cl == 1:
        D=[d for t in range(2,b-1,4) for d in ((0,t),(-1,t+1))]
        return D, ([(-2,1),(1,0)] if b%4==0 else [(-2,-1),(1,-1)])
    if cl == 2*b-1:
        D=[d for t in range(3,b-2,4) for d in ((-1,t),(0,t+1))]
        return D, ([(-2,b-1),(-1,1)] if b%4==0 else [(-2,b+1),(1,0)])
    return None
def line(b, cl):
    D,E=rule(b,cl); a0=cl if cl>=3 else cl+2*b
    return "c=%d FOUND b=%d a0=%d ninst=0 it=0 D=%s E=%s"%(cl,b,a0,";".join("%d,%d"%d for d in D),";".join("%d,%d"%e for e in E))
if __name__=="__main__":
    b=int(sys.argv[1])
    for cl in (1,b-1,b+1,2*b-1): print(line(b,cl))
