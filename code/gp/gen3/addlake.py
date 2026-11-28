"""Add FTGPB{b}c{c} modules to lakefile.toml (lean_lib entries + defaultTargets before Check). usage: addlake.py lakefile names..."""
import sys
f=sys.argv[1]; s=open(f).read()
for n in sys.argv[2:]:
    if f'name = "{n}"' in s: continue
    s=s.replace('"Check"]',f'"{n}", "Check"]',1)
    s=s.rstrip('\n')+f'\n\n[[lean_lib]]\nname = "{n}"\n'
open(f,'w').write(s)
