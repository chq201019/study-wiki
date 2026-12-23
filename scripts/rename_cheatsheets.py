# -*- coding: utf-8 -*-
import os,re,collections
root=r"E:\study-wiki"; base=os.path.join(root,"docs","cheatsheets")
def clean(n):
    stem,ext=os.path.splitext(n)
    stem=re.sub(r"（R\d{1,2}）","",stem)
    for a,b in [("一轮深化补充专题42","专题补充"),("二轮专题突破补充42","专题突破"),("三轮模拟强化补充42","模拟强化"),("三轮深化补充专题42","专题深化"),("二轮深化补充专题42","专题深化"),("一轮深化",""),("三轮模拟","模拟"),("三轮深化","深化"),("二轮专题","专题"),("二轮深化","深化")]:
        if stem.startswith(a): stem=b+stem[len(a):]; break
    stem=re.sub(r"(专题|补充)42","",stem).strip()
    return stem+ext
old_files=[]; untouched=set()
for r,ds,fs in os.walk(base):
    for f in fs:
        if not f.endswith((".md",".mdx")): continue
        nn=clean(f)
        if nn==f: untouched.add((r,f))
        else: old_files.append((r,f,nn))
groups=collections.defaultdict(list)
for r,f,nn in old_files: groups[nn].append((r,f))
mapping={}
for nn,items in groups.items():
    stem,ext=os.path.splitext(nn); oldnames=sorted(set(f for _,f in items))
    for rank,on in enumerate(oldnames):
        for r,f in items:
            if f!=on: continue
            cand=nn if rank==0 else f"{stem}-{rank+1}{ext}"
            i=rank+2
            while (r,cand) in untouched:
                cand=f"{stem}-{i}{ext}"; i+=1
            mapping[os.path.join(r,f)]=os.path.join(r,cand)
tg=collections.Counter(os.path.dirname(v)+"/"+os.path.basename(v) for v in mapping.values())
assert all(v==1 for v in tg.values())
repl={}; replacement={}
for o,n in mapping.items():
    on=os.path.basename(o); nn=os.path.basename(n)
    repl[on]=nn; replacement[on]=nn
    ost=os.path.splitext(on)[0]; nst=os.path.splitext(nn)[0]
    repl.setdefault(ost,nst); replacement[ost]=nst
toks=sorted(repl.keys(), key=len, reverse=True)
pat=re.compile("|".join(re.escape(t) for t in toks))
print("renames",len(mapping),"tokens",len(toks))
# content update only candidate files
changed=0; cand=0
for r,ds,fs in os.walk(os.path.join(root,"docs")):
    for f in fs:
        if not f.endswith((".md",".mdx")): continue
        p=os.path.join(r,f); s=open(p,encoding="utf-8").read()
        if "（R" not in s and "轮深化" not in s and "轮模拟" not in s and "轮专题" not in s: continue
        cand+=1
        n=pat.sub(lambda m: repl[m.group(0)], s)
        if n!=s:
            open(p,"w",encoding="utf-8",newline="\n").write(n); changed+=1
print("candidates",cand,"content updated",changed,flush=True)
for o,n in mapping.items():
    if o!=n: os.rename(o,n)
print("renamed done")
