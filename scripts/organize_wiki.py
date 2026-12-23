#!/usr/bin/env python3
"""全站内容整理：为缺失索引的目录生成 index 页、为文档追加上一篇/下一篇导航。
用法：python3 scripts/organize_wiki.py [index|nav|all]
"""
import os, re, sys, json, posixpath

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DOCS = os.path.join(ROOT, 'docs')

CN_NUM = '一二三四五六七八九十'

def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]

def is_doc(f):
    return f.endswith(('.md', '.mdx'))

def read(p):
    return open(p, encoding='utf-8').read()

def write(p, s):
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

def parse_meta(p):
    """返回 (title, description)；没有 frontmatter 时取第一个 H1。"""
    try:
        s = read(p)
    except Exception:
        return os.path.splitext(os.path.basename(p))[0], ''
    title = desc = ''
    m = re.match(r'^---\n(.*?)\n---', s, re.S)
    body = s
    if m:
        fm = m.group(1)
        mm = re.search(r'^title:\s*"?(.*?)"?\s*$', fm, re.M)
        if mm: title = mm.group(1).strip()
        mm = re.search(r'^sidebar_label:\s*"?(.*?)"?\s*$', fm, re.M)
        if mm and not title: title = mm.group(1).strip()
        mm = re.search(r'^description:\s*"?(.*?)"?\s*$', fm, re.M)
        if mm: desc = mm.group(1).strip()
        body = s[m.end():]
    if not title:
        mm = re.search(r'^#\s+(.+)$', body, re.M)
        if mm: title = mm.group(1).strip()
    title = title or os.path.splitext(os.path.basename(p))[0]
    return title, desc

def load_labels():
    labels = {}
    for fn in os.listdir(os.path.join(ROOT, 'scripts')):
        if not re.match(r'r0\d_structure\.js$', fn):
            continue
        txt = read(os.path.join(ROOT, 'scripts', fn))
        for m in re.finditer(r"'([A-Z]{2})-?(\d{2})'\s*:\s*'([^']+)'", txt):
            code = (m.group(1) + m.group(2)).lower()
            if len(m.group(3)) > 3:
                labels.setdefault(code, m.group(3))
    # AI 模块
    txt = read(os.path.join(ROOT, 'scripts', 'r08_structure.js'))
    for m in re.finditer(r"\['(d\d{2})',\s*'([^']+)'\]", txt):
        labels[m.group(1)] = m.group(2)
    return labels

LABELS = load_labels()
SUBJ_NAME = {'biology':'生物','chemistry':'化学','chinese':'语文','english':'英语','geography':'地理','history':'历史','math':'数学','physics':'物理','politics':'思想政治'}
STAGE_ORDER = ['必修一','必修二','必修上册','必修下册','中外历史纲要上','中外历史纲要下',
               '选择性必修一','选择性必修二','选择性必修三','选择性必修上册','选择性必修中册','选择性必修下册']

def dir_title(rel):
    parts = rel.split('/')
    top = parts[0]
    slug = parts[-1]
    if top == 'subjects' and len(parts) == 3:
        return f'{SUBJ_NAME.get(parts[1], parts[1])} · {slug}'
    if top == 'subjects' and len(parts) == 2:
        return SUBJ_NAME.get(slug, slug)
    if top == 'cheatsheets':
        if len(parts) >= 3 and parts[1] == 'platforms':
            code = slug
            return LABELS.get(code, f'多平台速查表 · {slug}')
        if len(parts) >= 3 and parts[1] in SUBJ_NAME:
            return f'{SUBJ_NAME[parts[1]]} · 速查表'
        if slug == 'topics':
            return '跨学科专题速查表'
        return f'速查表 · {slug}'
    m = re.match(r'^r\d+-(.+)$', slug) or re.match(r'^r\d+([a-z]+\d+.*)$', slug)
    if m:
        rest = m.group(1)
        code_m = re.match(r'^([a-z]+)-?(\d{2})', rest)
        if code_m:
            code = code_m.group(1) + code_m.group(2)
            if code in LABELS:
                return LABELS[code]
            if re.match(r'd\d{2}', code) and code in LABELS:
                return LABELS[code]
    code_m = re.match(r'^([a-z]{2})-?(\d{2})', slug)
    if code_m:
        code = code_m.group(1) + code_m.group(2)
        if code in LABELS: return LABELS[code]
    if slug in LABELS: return LABELS[slug]
    return slug.replace('-', ' ')

def rel_link(from_dir, target):
    """from_dir 与 target 都是绝对路径；返回相对于 from_dir 的 posix 路径，带 ./ 前缀。"""
    r = os.path.relpath(target, from_dir).replace(os.sep, '/')
    if not r.startswith('.'):
        r = './' + r
    if any(ch in r for ch in ' ()<>'):
        r = '<' + r + '>'
    return r

def index_path_for(d, prefer_mdx=None):
    for ext in ('.md', '.mdx'):
        p = os.path.join(d, 'index' + ext)
        if os.path.isfile(p): return p
    return None

# ---------------------------------------------------------------- index
def gen_indexes():
    created = []
    all_dirs = []
    for r, ds, fs in os.walk(DOCS):
        if os.path.abspath(r) == os.path.abspath(DOCS):
            continue
        mds = [f for f in fs if is_doc(f)]
        if not mds: continue
        all_dirs.append(r)
    dir_set = set(all_dirs)
    for d in sorted(all_dirs):
        if index_path_for(d): continue
        rel = os.path.relpath(d, DOCS).replace(os.sep, '/')
        fs = sorted([f for f in os.listdir(d) if is_doc(f)], key=natural_key)
        has_mdx = any(f.endswith('.mdx') for f in fs)
        ext = '.mdx' if has_mdx else '.md'
        idx = os.path.join(d, 'index' + ext)
        title = dir_title(rel)
        # 子目录
        subdirs = sorted([x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x))], key=natural_key)
        # 上级索引
        up = None
        cur = d
        while os.path.abspath(cur) != os.path.abspath(DOCS):
            parent = os.path.dirname(cur)
            up = index_path_for(parent)
            if up: break
            cur = parent
        # 同级目录上一/下一个
        parent = os.path.dirname(d)
        sibs = [x for x in sorted(os.listdir(parent), key=natural_key)
                if os.path.isdir(os.path.join(parent, x)) and os.path.abspath(os.path.join(parent, x)) != os.path.abspath(d)
                and any(is_doc(f) for f in os.listdir(os.path.join(parent, x)) if os.path.isfile(os.path.join(parent, x, f)))]
        adj = [x for x in sibs if index_path_for(os.path.join(parent, x))]
        prev_d = next_d = None
        for x in adj:
            if natural_key(x) < natural_key(os.path.basename(d)): prev_d = x
            if natural_key(x) > natural_key(os.path.basename(d)) and next_d is None: next_d = x
        lines = ['---', f'title: "{title}"', f'description: "{title}：共 {len(fs)} 篇文档"', 'sidebar_label: "目录"', '---', '', f'# {title}', '',
                 f'> 本目录共 **{len(fs)} 篇**。']
        nav = []
        if prev_d:
            nav.append(f'[← 上一目录：{dir_title(os.path.relpath(os.path.join(parent, prev_d), DOCS).replace(os.sep, "/"))}]({rel_link(d, index_path_for(os.path.join(parent, prev_d)))})')
        if up:
            nav.append(f'[↑ 上级目录]({rel_link(d, up)})')
        if next_d:
            nav.append(f'[下一目录：{dir_title(os.path.relpath(os.path.join(parent, next_d), DOCS).replace(os.sep, "/"))} →]({rel_link(d, index_path_for(os.path.join(parent, next_d)))})')
        if nav:
            lines += ['', ' ｜ '.join(nav)]
        lines += ['', '## 目录', '']
        for sd in subdirs:
            sp = index_path_for(os.path.join(d, sd))
            if sp:
                lines.append(f'- [{sd}]({rel_link(d, sp)})')
        n = 0
        for f in fs:
            tp, desc = parse_meta(os.path.join(d, f))
            n += 1
            lines.append(f'{n}. [{tp}]({rel_link(d, os.path.join(d, f))})')
        write(idx, '\n'.join(lines) + '\n')
        created.append(idx)
    print('created indexes:', len(created))
    return created

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('index', 'all'):
        gen_indexes()

# ---------------------------------------------------------------- nav
FOOT_MARK = '返回目录：'

def head_title(p, limit=1400):
    try:
        with open(p, encoding='utf-8') as f:
            s = f.read(limit)
    except Exception:
        return os.path.splitext(os.path.basename(p))[0]
    title = ''
    m = re.match(r'^---\n(.*?)\n---', s, re.S)
    if m:
        mm = re.search(r'^title:\s*"?(.*?)"?\s*$', m.group(1), re.M)
        if mm: title = mm.group(1).strip()
        body = s[m.end():]
    else:
        body = s
    if not title:
        mm = re.search(r'^#\s+(.+)$', body, re.M)
        if mm: title = mm.group(1).strip()
    title = (title or os.path.splitext(os.path.basename(p))[0]).replace('[', '【').replace(']', '】')
    return title[:48]

def link(d, target, text=None):
    return f'[{text if text is not None else head_title(target)}]({rel_link(d, target)})'

def append_footer(p, text):
    s = read(p)
    if FOOT_MARK in s[-1200:]:
        return False
    if not s.endswith('\n'): s += '\n'
    s += '\n---\n\n' + text.rstrip() + '\n'
    write(p, s)
    return True

def footer_line(items):
    return ' ｜ '.join(items)

def nav_subjects():
    base = os.path.join(DOCS, 'subjects')
    n = 0
    for subj in sorted(SUBJ_NAME):
        sd = os.path.join(base, subj)
        if not os.path.isdir(sd): continue
        wiki = os.path.join(sd, 'wiki-index.md')
        top_idx = wiki if os.path.isfile(wiki) else index_path_for(sd)
        if not top_idx: continue
        txt = read(wiki if os.path.isfile(wiki) else top_idx)
        order = []
        for m in re.finditer(r'\]\((\./[^)]+\.md)\)', txt):
            fp = os.path.normpath(os.path.join(sd, m.group(1)))
            if os.path.isfile(fp) and fp not in order:
                order.append(fp)
        for i, fp in enumerate(order):
            d = os.path.dirname(fp)
            items = []
            if i > 0:
                items.append('**上一章**：' + link(d, order[i-1]))
            items.append(f'**章节目录**：[{SUBJ_NAME[subj]} · 章节索引]({rel_link(d, top_idx)})')
            if i+1 < len(order):
                items.append('**下一章**：' + link(d, order[i+1]))
            if append_footer(fp, footer_line(items)): n += 1
    print('subjects nav:', n)
    return n

def nav_rust():
    base = os.path.join(DOCS, 'software', 'rust')
    n = 0
    chapters = sorted([x for x in os.listdir(base) if os.path.isdir(os.path.join(base, x)) and re.match(r'^c\d\d-', x)])
    root_idx = os.path.join(base, 'index.mdx')
    # chapters
    for ci, ch in enumerate(chapters):
        d = os.path.join(base, ch)
        idx = index_path_for(d)
        if not idx: continue
        txt = read(idx)
        order = []
        for m in re.finditer(r'\]\((\./[^)]+\.mdx?)\)', txt):
            fp = os.path.normpath(os.path.join(d, m.group(1)))
            if os.path.isfile(fp) and fp != idx and fp not in order:
                order.append(fp)
        for i, fp in enumerate(order):
            dd = os.path.dirname(fp)
            items = []
            if i > 0: items.append('**上一篇**：' + link(dd, order[i-1]))
            items.append(f'**返回目录**：[{os.path.splitext(os.path.basename(idx))[0]} 章节目录]({rel_link(dd, idx)})')
            if i+1 < len(order): items.append('**下一篇**：' + link(dd, order[i+1]))
            if append_footer(fp, footer_line(items)): n += 1
        # chapter index page
        items = []
        if ci > 0: items.append('**上一章**：' + link(d, index_path_for(os.path.join(base, chapters[ci-1]))))
        items.append(f'**返回目录**：[Rust 教程总入口]({rel_link(d, root_idx)})')
        if ci+1 < len(chapters): items.append('**下一章**：' + link(d, index_path_for(os.path.join(base, chapters[ci+1]))))
        if append_footer(idx, footer_line(items)): n += 1
    # topics
    topics = [x for x in sorted(os.listdir(base)) if os.path.isdir(os.path.join(base, x)) and x.startswith('r08-')]
    for ti, tp in enumerate(topics):
        d = os.path.join(base, tp); idx = index_path_for(d)
        if not idx: continue
        txt = read(idx); order = []
        for m in re.finditer(r'\]\((\./[^)]+\.mdx?)\)', txt):
            fp = os.path.normpath(os.path.join(d, m.group(1)))
            if os.path.isfile(fp) and fp != idx and fp not in order: order.append(fp)
        for i, fp in enumerate(order):
            dd = os.path.dirname(fp); items = []
            if i > 0: items.append('**上一篇**：' + link(dd, order[i-1]))
            items.append(f'**返回目录**：[{os.path.splitext(os.path.basename(idx))[0]} 专题目录]({rel_link(dd, idx)})')
            if i+1 < len(order): items.append('**下一篇**：' + link(dd, order[i+1]))
            if append_footer(fp, footer_line(items)): n += 1
        items = []
        if ti > 0: items.append('**上一专题**：' + link(d, index_path_for(os.path.join(base, topics[ti-1]))))
        items.append(f'**返回目录**：[Rust 教程总入口]({rel_link(d, root_idx)})')
        if ti+1 < len(topics): items.append('**下一专题**：' + link(d, index_path_for(os.path.join(base, topics[ti+1]))))
        if append_footer(idx, footer_line(items)): n += 1
    print('rust nav:', n)
    return n

def nav_generic():
    base = os.path.join(DOCS, 'subjects')
    rust = os.path.join(DOCS, 'software', 'rust')
    n = 0
    for top in sorted(os.listdir(DOCS)):
        td = os.path.join(DOCS, top)
        if not os.path.isdir(td): continue
        if top in ('subjects',): continue
        for r, ds, fs in os.walk(td):
            if os.path.abspath(r).startswith(os.path.abspath(rust)): continue
            docs = sorted([f for f in fs if is_doc(f) and not f.startswith('index.')], key=natural_key)
            if not docs: continue
            idx = index_path_for(r)
            # existing top-level index pages: leave them alone
            is_top_index = os.path.abspath(os.path.dirname(r)) == os.path.abspath(td)
            if os.path.abspath(r) == os.path.abspath(td):
                continue
            for i, f in enumerate(docs):
                fp = os.path.join(r, f)
                items = []
                if i > 0: items.append('**上一篇**：' + link(r, os.path.join(r, docs[i-1])))
                if idx: items.append(f'**返回目录**：[目录]({rel_link(r, idx)})')
                else: items.append('**返回目录**：' + link(r, r))
                if i+1 < len(docs): items.append('**下一篇**：' + link(r, os.path.join(r, docs[i+1])))
                if append_footer(fp, footer_line(items)): n += 1
            if idx and not is_top_index:
                # add up link to existing index docs that don't have nav yet
                s = read(idx)
                if '[↑ 上级目录]' not in s and '[↑ 回上级目录]' not in s:
                    up = None; cur = r
                    while os.path.abspath(cur) != os.path.abspath(DOCS):
                        cur = os.path.dirname(cur)
                        up = index_path_for(cur)
                        if up: break
                    if up:
                        if append_footer(idx, f'**返回目录**：[↑ 上级目录]({rel_link(r, up)})'): n += 1
    print('generic nav:', n)
    return n

def add_nav():
    nav_subjects(); nav_rust(); nav_generic()

if __name__ == '__main__':
    pass
