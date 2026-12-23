# -*- coding: utf-8 -*-
import os,re,collections
root=r"E:\study-wiki"; docs=os.path.join(root,"docs")
def clean(n):
    st,nx=os.path.splitext(n)
    st=re.sub(r"[一二三四五六七八九十]+轮(?=深化|梳理|模拟|专题)","",st)
    return st+nx
# 1) rename remaining files
mapping={}
for base in (os.path.join(docs,"cheatsheets"),os.path.join(docs,"subjects")):
    for r,ds,fs in os.walk(base):
        for f in sorted(fs):
            if not f.endswith((".md",".mdx")): continue
            nn=clean(f)
            if nn==f: continue
            st,nx=os.path.splitext(nn); cand=nn; i=2
            while os.path.exists(os.path.join(r,cand)) or cand in [os.path.basename(v) for v in mapping.values() if os.path.dirname(v)==r]:
                cand=f"{st}-{i}{nx}"; i+=1
            mapping[os.path.join(r,f)]=os.path.join(r,cand)
print("rename",len(mapping))
repl={}
for o,n in mapping.items():
    on=os.path.basename(o); nn=os.path.basename(n); repl[on]=nn; repl.setdefault(os.path.splitext(on)[0],os.path.splitext(nn)[0])
if repl:
    toks=sorted(repl,key=len,reverse=True); pat=re.compile("|".join(re.escape(t) for t in toks))
    ch=0
    for r,ds,fs in os.walk(docs):
        for f in fs:
            if not f.endswith((".md",".mdx")): continue
            p=os.path.join(r,f); s=open(p,encoding="utf-8").read()
            if "轮" not in s: continue
            n=pat.sub(lambda m: repl[m.group(0)],s)
            if n!=s: open(p,"w",encoding="utf-8",newline="\n").write(n); ch+=1
    print("links updated files",ch)
    for o,n in mapping.items(): os.rename(o,n)
# 2) strip generic N轮 prefixes in content
pat2=re.compile(r"[一二三四五六七八九十]+轮(?=深化|梳理|模拟|专题)")
ch=0; cnt=0
for r,ds,fs in os.walk(docs):
    for f in fs:
        if not f.endswith((".md",".mdx")): continue
        p=os.path.join(r,f); s=open(p,encoding="utf-8").read()
        if "轮" not in s: continue
        n,k=pat2.subn("",s)
        if k:
            cnt+=k; open(p,"w",encoding="utf-8",newline="\n").write(n); ch+=1
print("generic strip",cnt,"in",ch,"files")
