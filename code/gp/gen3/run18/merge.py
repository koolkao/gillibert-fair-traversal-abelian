"""merge.py b : replace 'c=<c> NONE' lines of rules_b<b>.txt by the converted (units2dom) first FOUND line of run18/found3_b<b>.txt"""
import sys,subprocess
b=sys.argv[1]
new={}
for l in subprocess.run(['python3','run18/units2dom.py','run18/found3_b%s.txt'%b],capture_output=True,text=True).stdout.splitlines():
    c=l.split()[0]; new.setdefault(c,l)
out=[]; n=0
for l in open('rules_b%s.txt'%b):
    c=l.split()[0]
    if 'NONE' in l and c in new: out.append(new[c]+'\n'); n+=1
    else: out.append(l)
open('rules_b%s.txt'%b,'w').writelines(out); print("merged",n)
