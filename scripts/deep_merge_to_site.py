#!/usr/bin/env python3
"""深度合并 study-wiki 内容进原站 Docusaurus docs（可直接对 app 副本运行测试）"""
import glob
import json
import os
import re
import shutil
import sys

WS = "/root/project/study-wiki"
APP = sys.argv[1] if len(sys.argv) > 1 else "/opt/study-wiki/app"

MAP = {
    "yuwen": "chinese",
    "shuxue": "math",
    "yingyu": "english",
    "wuli": "physics",
    "huaxue": "chemistry",
    "shengwu": "biology",
    "lishi": "history",
    "dili": "geography",
    "zhengzhi": "politics",
}
CN = {
    "yuwen": "语文",
    "shuxue": "数学",
    "yingyu": "英语",
    "wuli": "物理",
    "huaxue": "化学",
    "shengwu": "生物",
    "lishi": "历史",
    "dili": "地理",
    "zhengzhi": "思想政治",
}
EXISTING3 = {"math", "physics", "chemistry"}

def rewrite_links(s, is_readme=False):
    def repl(m):
        target = m.group(1)
        if not target.startswith(("./", "../", "http", "#")) and not target.endswith(".md"):
            return m.group(0)
        t = target
        for old, new in MAP.items():
            if t.startswith(f"../../{old}/"):
                t = f"../../{new}/" + t[len(f"../../{old}/"):]
            if t.startswith(f"../../cheatsheets/{old}/"):
                t = f"../../cheatsheets/{new}/" + t[len(f"../../cheatsheets/{old}/"):]
        if is_readme:
            for old, new in MAP.items():
                if t == f"../{old}/README.md":
                    tail = "wiki-index.md" if new in EXISTING3 else "index.md"
                    t = f"../{new}/{tail}"
            if t == "../../README.md":
                t = "/"
            if t == "../../build/search/index.html":
                t = "/search"
            if t == "../../build/cheatsheets/index.html":
                t = "../../cheatsheets/index.md"
            if t in ("../../data/nav.json", "../../data/index.json"):
                t = "/"
        return f"]({t})"

    s = re.sub(r"\]\(([^)]+)\)", repl, s)
    if is_readme:
        # 去掉依赖原静态站构建产物的全站导航行，换成站内导航
        s = re.sub(
            r"- \[全站首页\]\(/\)(?: · \[全站搜索\]\(/search\))?(?: · \[速查表索引\]\(\.\./\.\./cheatsheets/index\.md\))?(?: · \[导航数据\]\([^)]*\))?(?: · \[全站索引\]\([^)]*\))?",
            "- [全站首页](/) · [全站搜索](/search) · [速查表目录](../../cheatsheets/index.md)",
            s,
            count=1,
        )
    return s

def main():
    docs = os.path.join(APP, "docs")
    assert os.path.isdir(docs), docs
    # 清理任何旧的静态 wiki 子路径
    st = os.path.join(APP, "static", "wiki")
    if os.path.exists(st):
        shutil.rmtree(st)

    # ---------- 1. chapters + subject README ----------
    copied = 0
    for f in sorted(glob.glob(os.path.join(WS, "subjects", "**", "*.md"), recursive=True)):
        relws = os.path.relpath(f, os.path.join(WS, "subjects"))
        parts = relws.split(os.sep)
        code = parts[0]
        if code not in MAP:
            continue
        mapped = MAP[code]
        rest = os.sep.join(parts[1:])
        s = open(f, encoding="utf-8").read()
        if rest == "README.md":
            is_readme = True
            s2 = rewrite_links(s, is_readme=True)
            if mapped in EXISTING3:
                dest = os.path.join(docs, "subjects", mapped, "wiki-index.md")
                fm = (
                    "---\n"
                    f"title: {CN[code]} · 九科 Wiki 全轮次索引\n"
                    f"sidebar_label: 九科 Wiki 索引\n"
                    "---\n\n"
                )
            else:
                dest = os.path.join(docs, "subjects", mapped, "index.md")
                fm = (
                    "---\n"
                    f"title: {CN[code]} · 九科 Wiki\n"
                    f"sidebar_label: {CN[code]}\n"
                    "---\n\n"
                )
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as out:
                out.write(fm + s2)
        else:
            dest = os.path.join(docs, "subjects", mapped, rest)
            s2 = rewrite_links(s, is_readme=False)
            m = re.match(r"^---\n(.*?)\n---\n", s2, re.S)
            assert m, f"no frontmatter: {f}"
            chap = ""
            for line in m.group(1).splitlines():
                if line.startswith("chapter:"):
                    chap = line.split(":", 1)[1].strip()
            assert chap, f"no chapter: {f}"
            fm_block = m.group(0)
            new_fm = "---\n" + f"title: {json.dumps(chap, ensure_ascii=False)}\n" + fm_block[4:]
            s2 = new_fm + s2[m.end():]
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as out:
                out.write(s2)
        copied += 1
    print("chapters/readmes merged:", copied)

    # ---------- 2. cheatsheets ----------
    cs_docs = os.path.join(docs, "cheatsheets")
    if os.path.exists(cs_docs):
        shutil.rmtree(cs_docs)
    cs_list = {}
    cs_count = 0
    for f in sorted(glob.glob(os.path.join(WS, "cheatsheets", "**", "*.md"), recursive=True)):
        relws = os.path.relpath(f, os.path.join(WS, "cheatsheets"))
        parts = relws.split(os.sep)
        first = parts[0]
        if first in MAP:
            mapped = MAP[first]
            relout = os.path.join(mapped, *parts[1:])
        else:
            # topics
            mapped = first
            relout = relws
        s = open(f, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
        assert m, f"no frontmatter: {f}"
        lines = [ln for ln in m.group(1).splitlines() if not ln.startswith(("id:", "keywords:"))]
        title = ""
        for ln in lines:
            if ln.startswith("title:"):
                title = ln.split(":", 1)[1].strip().strip('"').strip("'")
        new_fm = "---\n" + "\n".join(lines) + "\n---\n"
        s2 = new_fm + s[m.end():]
        dest = os.path.join(cs_docs, relout)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as out:
            out.write(s2)
        cs_list.setdefault(mapped, []).append((title or os.path.splitext(os.path.basename(f))[0], relout))
        cs_count += 1
    print("cheatsheets merged:", cs_count)

    # cheatsheets index doc
    dirs = ["chinese", "math", "english", "physics", "chemistry", "biology", "history", "geography", "politics", "topics"]
    label = {
        "chinese": "语文", "math": "数学", "english": "英语", "physics": "物理",
        "chemistry": "化学", "biology": "生物", "history": "历史",
        "geography": "地理", "politics": "思想政治", "topics": "跨科专题",
    }
    idx = [
        "---",
        f"title: 九科速查表目录（{cs_count} 张）",
        "sidebar_label: 九科速查表目录",
        "---",
        "",
        f"# 九科速查表目录（{cs_count} 张）",
        "",
        "> 本目录由本层 R01–R20 的速查表内容直接并入原站点文档体系：每张 12 个要点，按学科与跨科专题分组，站内可搜索。",
        "",
    ]
    for d in dirs:
        items = cs_list.get(d, [])
        if not items:
            continue
        idx.append(f"## {label[d]}（{len(items)} 张）")
        idx.append("")
        for title, relout in items:
            relmd = relout.replace(os.sep, "/")
            idx.append(f"- [{title}](./{relmd})")
        idx.append("")
    with open(os.path.join(cs_docs, "index.md"), "w", encoding="utf-8") as out:
        out.write("\n".join(idx))
    print("cheatsheets index written")

    # ---------- 3. original subjects index.mdx ----------
    subj_idx = os.path.join(docs, "subjects", "index.mdx")
    s = open(subj_idx, encoding="utf-8").read()
    links = [
        ("语文", "./chinese/index.md"),
        ("数学", "./math/wiki-index.md"),
        ("英语", "./english/index.md"),
        ("物理", "./physics/wiki-index.md"),
        ("化学", "./chemistry/wiki-index.md"),
        ("生物", "./biology/index.md"),
        ("历史", "./history/index.md"),
        ("地理", "./geography/index.md"),
        ("思想政治", "./politics/index.md"),
    ]
    block = "## 九科 Wiki（已并入本学科专区）\n\n"
    block += (
        "九科（语文、数学、英语、物理、化学、生物、历史、地理、思想政治）R01–R20 共 5562 章 / 27810 知识点 / 2266 张速查表的全部内容已直接并入本站文档体系（不再单开子站）：按学科进入下列索引，或直接使用站内搜索。\n\n"
    )
    for i, (cn, path) in enumerate(links):
        block += f"- [{cn}]({path})\n"
    block += "\n"
    if "## 九科 Wiki 总站" in s:
        s = re.sub(r"## 九科 Wiki 总站.*?(?=## 下一步)", block, s, flags=re.S)
    elif "## 九科 Wiki（已并入本学科专区）" in s:
        s = re.sub(r"## 九科 Wiki（已并入本学科专区）.*?(?=## 下一步)", block, s, flags=re.S)
    else:
        s = s.replace("## 下一步", block + "## 下一步", 1)
    # 从「下一步」列表中移除旧的九科 Wiki 总站链接
    s = s.replace("- [九科 Wiki 总站](https://study.chennet.dpdns.org/wiki/index.html)\n", "")
    with open(subj_idx, "w", encoding="utf-8") as out:
        out.write(s)

    for mapped, cn in (("math", "数学"), ("physics", "物理"), ("chemistry", "化学")):
        p = os.path.join(docs, "subjects", mapped, "index.mdx")
        t = open(p, encoding="utf-8").read()
        add = f"\n\n> 完整 R01–R20 章节与速查表已并入本站：见 [{cn} · 九科 Wiki 全轮次索引](./wiki-index.md)。\n"
        if "九科 Wiki 全轮次索引" not in t:
            t = t.rstrip() + add
            with open(p, "w", encoding="utf-8") as out:
                out.write(t)

    # ---------- 4. sidebars.ts ----------
    sb = os.path.join(APP, "sidebars.ts")
    s = open(sb, encoding="utf-8").read()
    if "'subjects/math/wiki-index'" not in s:
        s = s.replace(
            "        'subjects/math/04-probability',\n      ],",
            "        'subjects/math/04-probability',\n        'subjects/math/wiki-index',\n      ],",
        )
        s = s.replace(
            "        'subjects/physics/03-circuits',\n      ],",
            "        'subjects/physics/03-circuits',\n        'subjects/physics/wiki-index',\n      ],",
        )
        s = s.replace(
            "        'subjects/chemistry/03-organic',\n      ],\n    },\n  ],",
            "        'subjects/chemistry/03-organic',\n        'subjects/chemistry/wiki-index',\n      ],\n    },\n"
            "    'subjects/chinese/index',\n"
            "    'subjects/english/index',\n"
            "    'subjects/biology/index',\n"
            "    'subjects/history/index',\n"
            "    'subjects/geography/index',\n"
            "    'subjects/politics/index',\n"
            "  ],",
        )
        # referenceSidebar 增加九科速查表目录入口
        if "cheatsheets/index" not in s:
            s = s.replace(
                "        'reference/libraries',\n      ],\n    },\n  ],",
                "        'reference/libraries',\n      ],\n    },\n"
                "    {type: 'doc', id: 'cheatsheets/index', label: '九科速查表目录'},\n"
                "  ],",
            )
    with open(sb, "w", encoding="utf-8") as out:
        out.write(s)

    # ---------- 5. docusaurus.config.ts ----------
    cfg = os.path.join(APP, "docusaurus.config.ts")
    s = open(cfg, encoding="utf-8").read()
    if "九科 Wiki" in s and "https://study.chennet.dpdns.org/wiki/index.html" in s:
        s = s.replace(
            "            {href: 'https://study.chennet.dpdns.org/wiki/index.html', label: '九科 Wiki'},\n",
            "",
        )
    if "subjects/chinese/index" not in s:
        s = s.replace(
            "            {type: 'doc', docId: 'subjects/chemistry/index', label: '化学'},\n",
            "            {type: 'doc', docId: 'subjects/chemistry/index', label: '化学'},\n"
            "            {type: 'doc', docId: 'subjects/chinese/index', label: '语文'},\n"
            "            {type: 'doc', docId: 'subjects/english/index', label: '英语'},\n"
            "            {type: 'doc', docId: 'subjects/biology/index', label: '生物'},\n"
            "            {type: 'doc', docId: 'subjects/history/index', label: '历史'},\n"
            "            {type: 'doc', docId: 'subjects/geography/index', label: '地理'},\n"
            "            {type: 'doc', docId: 'subjects/politics/index', label: '思想政治'},\n",
        )
    if "format: 'detect'" not in s:
        s = s.replace(
            "  markdown: {\n    mermaid: true,\n  },",
            "  markdown: {\n    mermaid: true,\n    format: 'detect',\n  },",
        )
    with open(cfg, "w", encoding="utf-8") as out:
        out.write(s)
    print("config/sidebars/index updated")

if __name__ == "__main__":
    main()
