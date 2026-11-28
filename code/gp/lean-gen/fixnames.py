import re,sys
for f in sys.argv[1:]:
    s=open(f).read(); out=[]; pos=0
    for mm in re.finditer(r'section (b\d+c\d+)\n(.*?)\nend \1\n',s,re.S):
        T=mm.group(1)
        out.append(s[pos:mm.start(2)]); out.append(re.sub(r'z'+T+r'(\d+)',r'z'+T+r'_\1',mm.group(2))); pos=mm.end(2)
    out.append(s[pos:]); open(f,'w').write(''.join(out)); print(f,'ok')
