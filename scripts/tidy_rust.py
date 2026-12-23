import os, re, shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'docs', 'software', 'rust'))
CHAPTERS = [
 ('c01-install-cargo','C01 安装与 Cargo'),('c02-syntax','C02 基础语法与类型'),
 ('c03-ownership-move','C03 所有权与移动'),('c04-borrowing-references','C04 借用与引用'),
 ('c05-lifetimes','C05 生命周期'),('c06-structs-enums-patterns','C06 结构体、枚举与模式匹配'),
 ('c07-traits-generics','C07 Trait 与泛型'),('c08-collections-iterators','C08 集合与迭代器'),
 ('c09-smart-pointers','C09 智能指针'),('c10-error-handling','C10 错误处理'),
 ('c11-modules-crates','C11 模块与 Crate'),('c12-testing-quality','C12 测试与质量'),
 ('c13-concurrency','C13 并发编程'),('c14-async','C14 异步编程'),
 ('c15-macros-metaprogramming','C15 宏与元编程'),('c16-unsafe-ffi','C16 Unsafe 与 FFI'),
 ('c17-no-std-embedded','C17 no_std 与嵌入式基础'),('c18-embassy-async-embedded','C18 Embassy 与异步嵌入式'),
 ('c19-embedded-drivers-hal','C19 嵌入式驱动与 HAL'),('c20-network-systems','C20 网络与系统编程'),
 ('c21-testing-debug-perf','C21 测试、调试与性能'),('c22-projects','C22 实战项目'),
 ('c23-cross-platform-deploy','C23 跨平台与部署'),('c24-review-migration','C24 综合复习与迁移'),
]
KIND_ORDER = [('lab','实验'),('err','错误案例'),('api','API 与工具链'),('ex','习题讲解'),('tc','工具链')]
S_RE = re.compile(r'^(r\d+)-s(\d+)-(.+)\.md$')
X_RE = re.compile(r'^(r\d+)-([a-z]+)-(\d+)\.md$')

def parse_fm(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'^---\n(.*?)\n---\n?', s, re.S)
    fm = m.group(1) if m else ''
    d = {}
    for line in fm.split('\n'):
        mm = re.match(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$', line)
        if mm: d[mm.group(1)] = mm.group(2)
    return d, s

def clean_title(t):
    return re.sub(r'\s+r\d+-(?:s\d+|[a-z]+-\d+)：', ' ', t)

def clean_heading(s):
    lines = s.split('\n')
    for i, ln in enumerate(lines):
        if ln.startswith('# '):
            lines[i] = re.sub(r'\s+r\d+-(?:s\d+|[a-z]+-\d+)：', ' ', ln)
            break
    s = '\n'.join(lines)
    s = re.sub(r'^title:\s*"(.*?)"', lambda m: 'title: "' + re.sub(r'\s+r\d+-(?:s\d+|[a-z]+-\d+)：', ' ', m.group(1)) + '"', s, count=1, flags=re.M)
    return s

removed = 0; kept_total = 0
for slug, ctitle in CHAPTERS:
    dpath = os.path.join(ROOT, slug)
    files = [f for f in os.listdir(dpath) if f.endswith('.md')]
    by_round = {}
    for f in files:
        ms, mx = S_RE.match(f), X_RE.match(f)
        if ms:
            rd, kind, num = ms.group(1), 's', int(ms.group(2))
        elif mx:
            rd, kind, num = mx.group(1), mx.group(2), int(mx.group(3))
        else:
            continue
        by_round.setdefault(rd, []).append((kind, num, f))
    s_rounds = [rd for rd, items in by_round.items() if any(k == 's' for k,_,_ in items)]
    s_round = max(s_rounds) if s_rounds else None
    x_rounds = [rd for rd, items in by_round.items() if any(k != 's' for k,_,_ in items)]
    x_round = max(x_rounds) if x_rounds else None
    keep = set()
    if s_round:
        keep |= {f for k,n,f in by_round[s_round] if k == 's'}
    if x_round:
        keep |= {f for k,n,f in by_round[x_round] if k != 's'}
    for f in files:
        if f not in keep:
            os.remove(os.path.join(dpath, f)); removed += 1
    for f in sorted(keep):
        p = os.path.join(dpath, f)
        s = open(p, encoding='utf-8').read(); s2 = clean_heading(s)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    secs = {k: [] for k, _ in KIND_ORDER}
    s_files = []
    for f in sorted(keep):
        ms, mx = S_RE.match(f), X_RE.match(f)
        d, _ = parse_fm(os.path.join(dpath, f))
        title = clean_title(d.get('title', f))
        topic = title.split('：', 1)[1].strip() if '：' in title else title
        if ms: s_files.append((int(ms.group(2)), f, topic))
        else: secs[mx.group(2)].append((int(mx.group(3)), f, topic))
    s_files.sort()
    for k in secs: secs[k].sort()
    old_idx_path = os.path.join(dpath, 'index.mdx')
    old = open(old_idx_path, encoding='utf-8').read() if os.path.exists(old_idx_path) else ''
    ds, _ = parse_fm(old_idx_path) if old else ({}, '')
    desc = ds.get('description', f'{ctitle} 章节索引')
    extras = ''
    mi = old.find('## 本章要点')
    if mi >= 0:
        rest = old[mi:]
        m2 = re.search(r'\n(?:## R0\d|\[//\]: # \(R0|## 第\s*2\s*层)', rest)
        extras = (rest[:m2.start()] if m2 else rest).rstrip() + '\n'
    n_total = len(keep)
    lines = ['---', f'title: "{ctitle} · 章节索引"', f'description: "{desc}"', 'sidebar_label: "章节索引"', 'sidebar_position: 1', '---', '', f'# {ctitle}', '']
    if s_files:
        lines.append(f'> 本章共 **{n_total} 节**：主线正文 {len(s_files)} 节 + 支撑页 {n_total-len(s_files)} 节（实验 / 错误案例 / API 与工具链 / 习题讲解）。适用 Rust edition 2024 · rustc 1.85+ stable。')
    else:
        lines.append(f'> 本章共 **{n_total} 节**支撑页（实验 / 错误案例 / API 与工具链 / 习题讲解；暂无主线正文）。适用 Rust edition 2024 · rustc 1.85+ stable。')
    lines += ['', '返回 [Rust 教程总入口](../index.mdx) ｜ [软件栏目首页](../../index.mdx)', '']
    if s_files:
        lines += [f'## 主线正文（{len(s_files)} 节）', '']
        for i,(num,f,topic) in enumerate(s_files,1): lines.append(f'{i}. [s{num:02d} · {topic}](./{f})')
        lines.append('')
    for k,label in KIND_ORDER:
        items = secs.get(k) or []
        if not items: continue
        lines += [f'## {label}（{len(items)} 节）', '']
        for i,(num,f,topic) in enumerate(items,1): lines.append(f'{i}. [{label} {num:02d} · {topic}](./{f})')
        lines.append('')
    if extras:
        lines += [extras.rstrip(), '']
    open(old_idx_path, 'w', encoding='utf-8').write('\n'.join(lines))
    kept_total += n_total
    print(slug, 's_round', s_round, 'x_round', x_round, 'kept', n_total)

for rd in range(1,8):
    for suf in ['labs','errors','api','exercises','toolchain']:
        p = os.path.join(ROOT, f'r0{rd}-{suf}')
        if os.path.isdir(p):
            removed += sum(1 for f in os.listdir(p) if f.endswith('.md'))
            shutil.rmtree(p)
topic_total = 0
for slug, ttitle in [('r08-labs','X-01 综合实验课'),('r08-errors','X-02 错误图鉴'),('r08-api','X-03 API 深挖'),('r08-exercises','X-04 习题讲解'),('r08-toolchain','X-05 版本与工具链')]:
    dpath = os.path.join(ROOT, slug)
    files = sorted([f for f in os.listdir(dpath) if re.match(r'^r08-[a-z]+-\d+\.md$', f)], key=lambda f: int(re.search(r'-(\d+)\.md$', f).group(1)))
    topic_total += len(files)
    for f in files:
        p = os.path.join(dpath, f); s = open(p, encoding='utf-8').read(); s2 = clean_heading(s)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    lines = ['---', f'title: "{ttitle}"', f'description: "{ttitle}：{len(files)} 篇专题文章"', 'sidebar_label: "专题索引"', '---', '', f'# {ttitle}', '',
             f'> 共 **{len(files)} 篇**。返回 [Rust 教程总入口](../index.mdx) ｜ [软件栏目首页](../../index.mdx)', '', f'## 专题目录（{len(files)} 篇）', '']
    for i,f in enumerate(files,1):
        d,_ = parse_fm(os.path.join(dpath,f)); title = clean_title(d.get('title', f))
        topic = title.split('：',1)[1].strip() if '：' in title else title
        num = int(re.search(r'-(\d+)\.md$', f).group(1))
        lines.append(f'{i}. [{num:02d} · {topic}](./{f})')
    open(os.path.join(dpath,'index.mdx'),'w',encoding='utf-8').write('\n'.join(lines)+'\n')
    print('topic', slug, len(files))

def count_dir(slug): return len([f for f in os.listdir(os.path.join(ROOT, slug)) if f.endswith('.md')])
total = sum(count_dir(s) for s,_ in CHAPTERS) + topic_total
lines = ['---', 'title: "完整 Rust 教程"', 'description: "从安装与 Cargo 到所有权、trait、并发、async、unsafe、no_std/Embassy 与实战项目的完整 Rust 教程"', 'sidebar_label: "教程总入口"', 'sidebar_position: 1', '---', '',
         '# 完整 Rust 教程', '',
         f'> 面向已经会至少一门编程语言的读者。按 **24 章 + 5 类专题** 组织，共 **{total} 节**。适用 Rust edition 2024 · rustc 1.85+ stable。每节按「学习目标 → 核心概念 → 可运行示例 → 常见坑 → 练习与验收」组织。', '',
         '## 章节（C01–C24）', '', '| 章 | 主题 | 节数 | 入口 |', '| --- | --- | ---: | --- |']
for slug, ctitle in CHAPTERS:
    parts = ctitle.split(' ', 1)
    lines.append(f'| {parts[0]} | {parts[1]} | {count_dir(slug)} | [{slug}](./{slug}/index.mdx) |')
lines += ['', '## 专题（X-01–X-05）', '', '| 编号 | 专题 | 篇数 | 入口 |', '| --- | --- | ---: | --- |']
for slug, code, name in [('r08-labs','X-01','综合实验课'),('r08-errors','X-02','错误图鉴'),('r08-api','X-03','API 深挖'),('r08-exercises','X-04','习题讲解'),('r08-toolchain','X-05','版本与工具链')]:
    lines.append(f'| {code} | {name} | {count_dir(slug)} | [{slug}](./{slug}/index.mdx) |')
lines += ['', '## 怎么读', '',
          '1. 先按 C01 → C16 顺序打基础：安装、语法、所有权、借用、生命周期、类型系统、集合、智能指针、错误处理、模块、测试、并发、异步、宏、unsafe。',
          '2. 再按目标选嵌入式章节 C17 → C19（no_std、Embassy、HAL 驱动），或系统方向 C20 → C24。',
          '3. 每章的「实验 / 错误案例 / API 与工具链 / 习题讲解」是配套支撑页；遇到编译报错先查【错误案例】。',
          '4. 五类专题 X-01–X-05 汇总跨章节的实验课、错误图鉴、API 深挖、习题讲解与工具链速查。', '']
open(os.path.join(ROOT,'index.mdx'),'w',encoding='utf-8').write('\n'.join(lines))
print('kept chapters', kept_total, 'topics', topic_total, 'total', total, 'removed', removed)
