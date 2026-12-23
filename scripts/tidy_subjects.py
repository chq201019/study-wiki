import os, re, shutil, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SUBJ = os.path.join(ROOT, 'docs', 'subjects')
NAME = {
    'biology': '生物', 'chemistry': '化学', 'chinese': '语文', 'english': '英语',
    'geography': '地理', 'history': '历史', 'math': '数学', 'physics': '物理', 'politics': '思想政治',
}
ORDER = ['必修一', '必修二', '必修上册', '必修下册', '中外历史纲要上', '中外历史纲要下',
         '选择性必修一', '选择性必修二', '选择性必修三',
         '选择性必修上册', '选择性必修中册', '选择性必修下册']

def fm(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'^---\n(.*?)\n---', s, re.S)
    d = {}
    if m:
        for line in m.group(1).split('\n'):
            mm = re.match(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$', line)
            if mm:
                d[mm.group(1)] = mm.group(2)
    return d, s

removed = 0
for subj in sorted(NAME):
    base = os.path.join(SUBJ, subj)
    # 1) collect chapter files & delete R10-R20
    kept = []
    for r, ds, fs in os.walk(base):
        for f in fs:
            if not f.endswith('.md'):
                continue
            p = os.path.join(r, f)
            d, s = fm(p)
            if 'round' not in d:
                continue
            rn = int(re.sub(r'\D', '', d['round']) or 0)
            if rn >= 10:
                os.remove(p); removed += 1
            else:
                kept.append((p, d))
    # 2) remove empty dirs
    for r, ds, fs in os.walk(base, topdown=False):
        if r != base and not os.listdir(r):
            os.rmdir(r)
    # 3) build index content
    stages = {}
    for p, d in kept:
        st = d.get('stage') or os.path.relpath(os.path.dirname(p), base).split(os.sep)[0]
        stages.setdefault(st, []).append((p, d))
    def stage_key(st):
        return (ORDER.index(st) if st in ORDER else 99, min(int(re.sub(r'\D', '', d.get('round', '0')) or 0) for _, d in stages[st]), st)
    lines = []
    total_kp = 0
    total = len(kept)
    for st in sorted(stages, key=stage_key):
        items = sorted(stages[st], key=lambda x: (int(re.sub(r'\D', '', x[1].get('round', '0')) or 0), x[1].get('title', '')))
        lines.append(f'\n## {st}（{len(items)} 章）\n')
        for p, d in items:
            rel = os.path.relpath(p, base).replace(os.sep, '/')
            title = d.get('title') or os.path.splitext(os.path.basename(p))[0]
            kp = int(d.get('knowledge_points') or 0)
            total_kp += kp
            lines.append(f'- [{title}](./{rel})（{kp} 知识点）')
    body = '\n'.join(lines)

    # math/physics/chemistry: keep hand-written index.mdx, regenerate wiki-index.md
    if os.path.exists(os.path.join(base, 'wiki-index.md')):
        head = f'''---
title: {NAME[subj]} · 教材同步章节索引
sidebar_label: 章节索引
sidebar_position: 99
description: {NAME[subj]}教材同步章节（必修 + 选择性必修）索引，共 {total} 章。
---

# {NAME[subj]} · 章节索引

> 按教材学段组织，共 **{total} 章** / **{total_kp} 个知识点**。每章按「定义/原理 → 公式与结论 → 典型例题 → 易错点」整理 5 个知识点。
'''
        open(os.path.join(base, 'wiki-index.md'), 'w', encoding='utf-8').write(head + body + '\n')
        # tweak hand-written index.mdx last note
        idx = os.path.join(base, 'index.mdx')
        s = open(idx, encoding='utf-8').read()
        s = re.sub(r'> 完整 R01–R20 章节与速查表已并入本站：见 \[[^\]]*\]\(\./wiki-index\.md\)。',
                   f'> 教材同步的 {total} 章完整章节见 [{"%s · 章节索引" % NAME[subj]}](./wiki-index.md)。', s)
        open(idx, 'w', encoding='utf-8').write(s)
    else:
        # 6 subjects whose index.md itself is the generated wiki index
        head = f'''---
title: {NAME[subj]} · 教材同步章节索引
sidebar_label: {NAME[subj]}
sidebar_position: 1
description: {NAME[subj]}教材同步章节（必修 + 选择性必修）索引，共 {total} 章。
---

# {NAME[subj]} · 章节索引

> 按教材学段组织，共 **{total} 章** / **{total_kp} 个知识点**。每章按「定义/原理 → 公式与结论 → 典型例题 → 易错点」整理 5 个知识点。
'''
        open(os.path.join(base, 'index.md'), 'w', encoding='utf-8').write(head + body + '\n')
    print(subj, 'kept', len(kept), 'stages', {k: len(v) for k, v in sorted(stages.items(), key=lambda kv: stage_key(kv[0]))})
print('removed', removed)
