import io,glob,re
files=glob.glob('docs/**/*.mdx',recursive=True)
hits=[]
for f in files:
    lines=io.open(f,encoding='utf-8').read().split('\n')
    fence=False
    for i,l in enumerate(lines,1):
        s=l.strip()
        if s.startswith('```') or s.startswith('~~~'):
            fence=not fence; continue
        if fence: continue
        # strip inline code
        t=re.sub(r'`[^`]*`','',l)
        if '$' in t:
            hits.append((f,i,l.strip()[:100]))
print('hits',len(hits))
for h in hits[:40]: print(h[0],h[1],h[2])
