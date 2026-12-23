import os, re
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")
changed=0; n=0
for r,ds,fs in os.walk(root):
    for f in fs:
        if not f.endswith((".md",".mdx")): continue
        p=os.path.join(r,f); s=open(p,encoding="utf-8").read()
        if not re.search(r"深化说明|独立深化页|原位补强|原位深化", s): continue
        o=s
        s=s.replace("### 独立深化页互链","### 延伸阅读")
        # 删除含“深化说明”的整行（标题行、提示行）
        lines=s.split("\n"); out=[]
        for ln in lines:
            if "深化说明" in ln:
                continue
            out.append(ln)
        s="\n".join(out)
        s=s.replace("独立深化页","延伸阅读")
        s=s.replace("原位补强","补充").replace("原位深化","深化")
        if s!=o:
            open(p,"w",encoding="utf-8",newline="\n").write(s); changed+=1
        n+=1
print("checked",n,"changed",changed)
