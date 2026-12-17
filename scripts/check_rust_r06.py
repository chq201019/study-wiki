#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R06 分支 B 全量校验：数量/结构/frontmatter/索引/链接/MDX/去重/反模板/骨架/相似度/事实密度/
错误码/全量 Rust 编译运行与预期输出核对。"""
import os
import re
import sys
import json
import hashlib
import tempfile
import subprocess
import shutil
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import yaml

ROOT = '/opt/study-wiki/app/docs/software/rust'
DOCS = '/opt/study-wiki/app/docs'
RUSTC = '/tmp/opencode/rustup/toolchains/1.85.0-x86_64-unknown-linux-gnu/bin/rustc'
CJK_RE = re.compile(r'[\u4e00-\u9fff]')
FM_RE = re.compile(r'^---\s*\n(.*?)\n---\s*\n', re.S)
FENCE_RE = re.compile(r'(?ms)^```([^\n`]*)\n(.*?)^```\s*$')
REQUIRED_FM = ['title', 'description', 'tags', 'category', 'round', 'updated', 'edition', 'toolchain',
               'chapter', 'section', 'sources', 'verified_at']
HEADINGS_SEMANTIC = ['学习目标']
STATS_OUT = '/tmp/opencode/check_rust_r06.json'


def list_r06_pages():
    out = []
    for dp, dns, fns in os.walk(ROOT):
        for f in sorted(fns):
            if f.startswith('r06-') and f.endswith('.md'):
                out.append(os.path.join(dp, f))
    return sorted(out)


def split_fm(text):
    m = FM_RE.match(text)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)), text[m.end():]


def strip_code(body):
    return FENCE_RE.sub('', body)


def relative_links(text):
    body = strip_code(text)
    return re.findall(r'\]\(([^)\s]+)\)', body)


def main():
    errors = []
    warnings = []
    pages = list_r06_pages()
    by_kind = {}
    stats = {'pages': len(pages), 'min_cjk': 10 ** 9, 'max_cjk': 0, 'total_cjk': 0,
             'min_fences': 10 ** 9, 'min_rust_fences': 10 ** 9, 'rust_fences': 0,
             'points_min': 10 ** 9, 'links': 0, 'facts_min': 10 ** 9, 'fact_tokens_min': 10 ** 9}
    content_sha = {}
    title_map = {}
    old_sha = {}
    # 全局标题唯一（Rust 教程全部 md/mdx）
    for dp, dns, fns in os.walk(ROOT):
        for f in fns:
            if f.endswith(('.md', '.mdx')):
                t = open(os.path.join(dp, f), encoding='utf-8', errors='replace').read()
                m = re.search(r'^title:\s*"(.*?)"\s*$', t, re.M)
                if m:
                    if m.group(1) in title_map:
                        errors.append('TITLE DUP: {} ({}, {})'.format(m.group(1), title_map[m.group(1)], os.path.join(dp, f)))
                    title_map[m.group(1)] = os.path.join(dp, f)
    # R01–R03 内容页留存计数与摘要
    for dp, dns, fns in os.walk(ROOT):
        for f in fns:
            if (f.startswith('r01-') or f.startswith('r02-') or f.startswith('r03-') or f.startswith('r04-') or f.startswith('r05-')) and f.endswith('.md'):
                p = os.path.join(dp, f)
                txt = open(p, encoding='utf-8').read()
                fm, body = split_fm(txt)
                if fm:
                    old_sha[os.path.relpath(p, ROOT)] = hashlib.sha256(body.encode('utf-8')).hexdigest()
    stats['r01_r02_r03_r04_r05_pages'] = len(old_sha)
    if len(old_sha) != 4100:
        errors.append('R01-R05 content pages {} != 4100'.format(len(old_sha)))
    expected = {}
    for i in (11, 12):
        expected[('C%02d' % i, 'main')] = 40
    for i in range(13, 25):
        expected[('C%02d' % i, 'lab')] = 12
        expected[('C%02d' % i, 'err')] = 6
        expected[('C%02d' % i, 'api')] = 4
        expected[('C%02d' % i, 'ex')] = 3
    expected[('X-01', 'lab')] = 130
    expected[('X-02', 'err')] = 100
    expected[('X-03', 'api')] = 80
    expected[('X-04', 'ex')] = 70
    expected[('X-05', 'tc')] = 60
    actual = {}
    pages_data = []
    for path in pages:
        text = open(path, encoding='utf-8').read()
        fm, body = split_fm(text)
        rel = os.path.relpath(path, ROOT)
        if fm is None:
            errors.append('{}: missing frontmatter'.format(rel))
            continue
        for k in REQUIRED_FM:
            if fm.get(k) in (None, '', []):
                errors.append('{}: missing fm {}'.format(rel, k))
        if str(fm.get('round')) != 'R06':
            errors.append('{}: round != R06'.format(rel))
        if str(fm.get('verified_at')) != '2026-12-17' or str(fm.get('updated')) != '2026-12-17':
            errors.append('{}: date mismatch'.format(rel))
        if str(fm.get('edition')) != '2024':
            errors.append('{}: edition != 2024'.format(rel))
        if fm.get('category') != 'Rust 教程':
            errors.append('{}: category mismatch'.format(rel))
        tags = fm.get('tags') or []
        for need in ('round/r06', 'branch/b', 'rust', 'rust-tutorial', 'r06'):
            if need not in tags:
                errors.append('{}: tags missing {}'.format(rel, need))
        if len(tags) != len(set(tags)):
            errors.append('{}: duplicate tags'.format(rel))
        code = str(fm.get('chapter'))
        section = str(fm.get('section'))
        fn = os.path.basename(path)
        if code in ('C11', 'C12'):
            kind = 'main'
            if not (re.match(r'r06-s\d{2}-[a-z0-9-]+\.md$', fn) and re.match(r'r06-s\d{2}$', section)):
                errors.append('{}: bad main filename/section'.format(rel))
            if not fn.startswith(section + '-'):
                errors.append('{}: section/filename mismatch'.format(rel))
        elif code in ('X-01', 'X-02', 'X-03', 'X-04', 'X-05'):
            m = re.match(r'(r06-(?:lab|err|api|ex|tc))-\d{2,3}\.md$', fn)
            if not m:
                errors.append('{}: bad special filename'.format(rel))
                continue
            kind = {'r06-lab': 'lab', 'r06-err': 'err', 'r06-api': 'api', 'r06-ex': 'ex', 'r06-tc': 'tc'}[m.group(1)]
            if not fn.startswith(section):
                errors.append('{}: section/filename mismatch'.format(rel))
        else:
            m = re.match(r'r06-(lab|err|api|ex)-\d{2}\.md$', fn)
            if not m:
                errors.append('{}: bad chapter support filename'.format(rel))
                continue
            kind = m.group(1)
            if not fn.startswith(section):
                errors.append('{}: section/filename mismatch'.format(rel))
        actual[(code, kind)] = actual.get((code, kind), 0) + 1
        ccjk = len(CJK_RE.findall(body))
        stats['min_cjk'] = min(stats['min_cjk'], ccjk)
        stats['max_cjk'] = max(stats['max_cjk'], ccjk)
        stats['total_cjk'] += ccjk
        if ccjk < 2500:
            errors.append('{}: CJK {} < 2500'.format(rel, ccjk))
        for h in HEADINGS_SEMANTIC:
            if h not in body:
                errors.append('{}: missing heading keyword {}'.format(rel, h))
        if '练习' not in body:
            errors.append('{}: missing exercises'.format(rel))
        h1 = re.search(r'(?m)^# (.+)$', body)
        h1_text = h1.group(1).strip() if h1 else ''
        h1_text = h1_text.replace('&lt;', '<').replace('&gt;', '>').replace('&#123;', '{').replace('&#125;', '}')
        if not h1 or h1_text != str(fm.get('title')).strip():
            errors.append('{}: H1 does not match title'.format(rel))
        points = len(re.findall(r'(?m)^###\s*要点\s*\d+', body))
        stats['points_min'] = min(stats['points_min'], points)
        if points != 6:
            errors.append('{}: points {} != 6'.format(rel, points))
        # 事实核对：6 个要点 + 4 条事实清单，统计 10 条事实语句
        fm_fact = re.search(r'(?ms)^###\s*本节关键事实核对（[^\n]+）\n(.*?)(?=^##\s)', body)
        fact_lines = len(re.findall(r'(?m)^\d+\.\s+', fm_fact.group(1))) if fm_fact else 0
        stats['facts_min'] = min(stats['facts_min'], fact_lines + 6)
        if fact_lines != 4:
            errors.append('{}: fact checklist lines {} != 4'.format(rel, fact_lines))
        # 事实密度代理：具体标识符/数字/错误码/版本号 token 数
        prose = strip_code(body)
        fact_tokens = len(re.findall(r'\b(?:E\d{4}|[A-Z][A-Za-z0-9_]{2,}|[a-z_]+::[a-z_]+|\d+(?:\.\d+)?)\b', prose))
        stats['fact_tokens_min'] = min(stats['fact_tokens_min'], fact_tokens)
        if fact_tokens < 80:
            errors.append('{}: fact tokens {} < 80'.format(rel, fact_tokens))
        fences = re.findall(r'(?m)^```', body)
        if len(fences) % 2 != 0:
            errors.append('{}: unbalanced code fences'.format(rel))
        nb = len(fences) // 2
        stats['min_fences'] = min(stats['min_fences'], nb)
        if nb < 2:
            errors.append('{}: fences {} < 2'.format(rel, nb))
        rfs = len(re.findall(r'(?m)^```rust\s*$', body))
        stats['rust_fences'] += rfs
        stats['min_rust_fences'] = min(stats['min_rust_fences'], rfs)
        if rfs < 2:
            errors.append('{}: rust fences {} < 2'.format(rel, rfs))
        ex_concept = len(re.findall(r'(?m)^### 练习 \d+（概念）', body))
        ex_code = len(re.findall(r'(?m)^### 练习 \d+（代码阅读与找错）', body))
        ex_prog = len(re.findall(r'(?m)^### 练习 \d+（编程与调试）', body))
        if ex_concept != 3 or ex_code != 1 or ex_prog != 1:
            errors.append('{}: exercises mismatch concept={} code={} prog={}'.format(rel, ex_concept, ex_code, ex_prog))
        if '**自检清单**' not in body:
            errors.append('{}: no self-check'.format(rel))
        in_fence = False
        for line in body.split('\n'):
            if line.strip().startswith('```'):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            parts = line.split('`')
            for i in range(0, len(parts), 2):
                if re.search(r'[<{}]', parts[i]):
                    errors.append('{}: MDX bare char in line: {}'.format(rel, line[:80]))
                    break
        for link in relative_links(body):
            if link.startswith(('http://', 'https://', '#', 'mailto:')):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(path), link.split('#')[0]))
            stats['links'] += 1
            if not os.path.isfile(target) and not os.path.isdir(target):
                errors.append('{}: broken link {}'.format(rel, link))
        h = hashlib.sha256(body.encode('utf-8')).hexdigest()
        if h in content_sha:
            errors.append('{}: duplicate body sha with {}'.format(rel, content_sha[h]))
        if h in old_sha.values():
            errors.append('{}: body sha duplicates R01-R06 content'.format(rel))
        content_sha[h] = rel
        if not isinstance(fm.get('sources'), list) or len(fm['sources']) < 1:
            errors.append('{}: sources empty'.format(rel))
        else:
            for s in fm['sources']:
                if '2026-12-17' not in str(s):
                    errors.append('{}: source missing verify date {}'.format(rel, s))
        pages_data.append((rel, path, fm, body))
    if stats['pages'] != 820:
        errors.append('page count {} != 820'.format(stats['pages']))
    for k, v in expected.items():
        if actual.get(k) != v:
            errors.append('count mismatch {}: actual {} expected {}'.format(k, actual.get(k, 0), v))
    extra = set(actual) - set(expected)
    if extra:
        errors.append('unexpected categories {}'.format(extra))
    chap = {}
    for rel, path, fm, body in pages_data:
        code = str(fm.get('chapter'))
        chap.setdefault(code, []).append((rel, fm, body))
    stats['chapters'] = {}
    for code, rows in sorted(chap.items()):
        cjk = sum(len(CJK_RE.findall(b)) for _, _, b in rows)
        ex_total = sum(len(re.findall(r'(?m)^### 练习 \d+（(?:概念|代码阅读与找错|编程与调试)）', b)) for _, _, b in rows)
        stats['chapters'][code] = {'pages': len(rows), 'cjk': cjk, 'exercises': ex_total}
        if code in ('C11', 'C12'):
            if len(rows) != 40:
                errors.append('{}: pages {} != 40'.format(code, len(rows)))
            if cjk < 75000:
                errors.append('{}: CJK {} < 75000'.format(code, cjk))
            if ex_total < 60:
                errors.append('{}: exercises {} < 60'.format(code, ex_total))
            errp = sum(1 for _, fm, b in rows if re.search(r'调试案例|错误案例|E0\d{3}|报错', str(fm.get('title'))))
            if errp < 3:
                errors.append('{}: debug/error pages {} < 3'.format(code, errp))
            proj = sum(1 for _, fm, _ in rows if '章末项目' in str(fm.get('title')))
            if proj < 1:
                errors.append('{}: missing project pages'.format(code))
            host_pages = 0
            for _, _, b in rows:
                if any(m.group(1).strip().lower() == 'rust' and 'fn main' in m.group(2) for m in FENCE_RE.finditer(b)):
                    host_pages += 1
            if host_pages < 6:
                errors.append('{}: host runnable pages {} < 6'.format(code, host_pages))
            stats['chapters'][code].update({'error_pages': errp, 'project_pages': proj, 'host_pages': host_pages})
    # 反模板：重复句 / 重复段 / 骨架 / 相似度
    FENCE_ANY = re.compile(r'(?ms)^```.*?^```')
    INLINE_RE = re.compile(r'`[^`\n]*`')
    SENT_RE = re.compile(r'[。！？!?]+')
    SENT_STRICT = re.compile(r'[。！？；!?]+')
    WS_RE = re.compile(r'\s+')

    def clean(text):
        text = FENCE_ANY.sub('\n', text)
        text = INLINE_RE.sub('', text)
        out = []
        for line in text.splitlines():
            s = line.strip()
            if not s:
                out.append('')
                continue
            if s.startswith('|') or s.startswith('#'):
                continue
            if re.match(r'^([-*+]\s|\d+[.、)]\s|>\s?)', s):
                continue
            out.append(s)
        return '\n'.join(out)

    sent_map = defaultdict(list)
    para_map = defaultdict(list)
    strict_sent_map = defaultdict(list)
    skeletons = defaultdict(list)
    body_cache = {}
    for rel, path, fm, body in pages_data:
        cleaned = clean(body)
        body_cache[rel] = cleaned
        seen = set()
        seen_para = set()
        for block in re.split(r'\n\s*\n', cleaned):
            block = WS_RE.sub(' ', block).strip()
            if not block:
                continue
            if len(block) >= 60 and block not in seen_para:
                seen_para.add(block)
                para_map[block].append(rel)
            for s in SENT_RE.split(block):
                s = s.strip()
                if len(s) >= 18 and s not in seen:
                    seen.add(s)
                    sent_map[s].append(rel)
        raw_clean = INLINE_RE.sub('', FENCE_ANY.sub('\n', body))
        seen2 = set()
        for line in raw_clean.splitlines():
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('|') or line.startswith('---'):
                continue
            for s in SENT_STRICT.split(line):
                s = s.strip()
                if len(s) >= 14 and s not in seen2:
                    seen2.add(s)
                    strict_sent_map[s].append(rel)
        headings = tuple(re.sub(r'\d+', 'N', h.strip()) for h in re.findall(r'(?m)^#{2,4}\s+(.+?)\s*$', body))
        skeletons[headings].append(rel)
    dup_para = {k: v for k, v in para_map.items() if len(v) > 1}
    dup_sent = {k: v for k, v in sent_map.items() if len(v) > 1}
    dup_sent_strict = {k: v for k, v in strict_sent_map.items() if len(v) > 1}
    stats['dup_sentences'] = len(dup_sent)
    stats['dup_sentences_strict'] = len(dup_sent_strict)
    stats['dup_paragraphs'] = len(dup_para)
    stats['unique_sentences'] = len(sent_map)
    stats['unique_paragraphs'] = len(para_map)
    stats['skeleton_distinct'] = len(skeletons)
    top_skel = max(skeletons.values(), key=len)
    stats['skeleton_top_share'] = round(len(top_skel) / len(pages_data), 4)
    stats['skeleton_top_count'] = len(top_skel)
    if dup_para:
        errors.append('duplicate paragraphs {} e.g. {}'.format(len(dup_para), list(dup_para.items())[0][0][:100]))
    if dup_sent:
        errors.append('duplicate sentences {} e.g. {}'.format(len(dup_sent), list(dup_sent.items())[0][0][:100]))
    if dup_sent_strict:
        errors.append('duplicate strict sentences {} e.g. {}'.format(len(dup_sent_strict), list(dup_sent_strict.items())[0][0][:100]))
    if stats['skeleton_top_share'] > 0.05:
        errors.append('skeleton top share {} > 0.05'.format(stats['skeleton_top_share']))
    sample_files = sorted(body_cache)[::max(1, len(body_cache) // 60)][:60]
    grams = {}
    for rel in sample_files:
        txt = WS_RE.sub(' ', re.sub(r'R0[1234][-A-Z0-9_]*|《[^》]*》', '', body_cache[rel]))
        grams[rel] = {txt[i:i + 5] for i in range(max(0, len(txt) - 4))}
    sims = []
    for i in range(len(sample_files)):
        a = grams[sample_files[i]]
        if not a:
            continue
        for j in range(i + 1, len(sample_files)):
            b = grams[sample_files[j]]
            if not b:
                continue
            sims.append(len(a & b) / len(a | b))
    sims.sort()
    sim_mean = round(sum(sims) / len(sims), 4) if sims else 0
    sim_max = round(sims[-1], 4) if sims else 0
    stats['similarity'] = {'pairs': len(sims), 'mean': sim_mean,
                           'median': round(sims[len(sims) // 2], 4) if sims else 0, 'max': sim_max,
                           'r05_baseline': {'mean': 0.1393, 'max': 0.2824},
                           'delta_mean': round(sim_mean - 0.1393, 4), 'delta_max': round(sim_max - 0.2824, 4)}
    if sim_mean >= 0.1393:
        errors.append('5-gram mean {} not lower than R05 0.1393'.format(sim_mean))
    if sim_max >= 0.2824:
        errors.append('5-gram max {} not lower than R05 0.2824'.format(sim_max))
    # 索引与链接
    nav_files = []
    for rel in ['rust/index.mdx', 'rust-embedded/index.mdx']:
        p = os.path.join(DOCS, 'software', rel)
        if os.path.isfile(p):
            nav_files.append(p)
    dirs = ['c%02d-%s' % (i, n) for i, n in [
        (1, 'install-cargo'), (2, 'syntax'), (3, 'ownership-move'), (4, 'borrowing-references'),
        (5, 'lifetimes'), (6, 'structs-enums-patterns'), (7, 'traits-generics'), (8, 'collections-iterators'),
        (9, 'smart-pointers'), (10, 'error-handling'), (11, 'modules-crates'), (12, 'testing-quality'),
        (13, 'concurrency'), (14, 'async'), (15, 'macros-metaprogramming'), (16, 'unsafe-ffi'),
        (17, 'no-std-embedded'), (18, 'embassy-async-embedded'), (19, 'embedded-drivers-hal'),
        (20, 'network-systems'), (21, 'testing-debug-perf'), (22, 'projects'), (23, 'cross-platform-deploy'),
        (24, 'review-migration')]]
    dirs += ['r01-' + x for x in ('labs', 'errors', 'api', 'exercises', 'toolchain')]
    dirs += ['r02-' + x for x in ('labs', 'errors', 'api', 'exercises', 'toolchain')]
    dirs += ['r03-' + x for x in ('labs', 'errors', 'api', 'exercises', 'toolchain')]
    dirs += ['r04-' + x for x in ('labs', 'errors', 'api', 'exercises', 'toolchain')]
    dirs += ['r05-' + x for x in ('labs', 'errors', 'api', 'exercises', 'toolchain')]
    dirs += ['r06-' + x for x in ('labs', 'errors', 'api', 'exercises', 'toolchain')]
    for d in dirs:
        p = os.path.join(ROOT, d, 'index.mdx')
        if os.path.isfile(p):
            nav_files.append(p)
        else:
            errors.append('missing index {}'.format(d))
    nav_links = 0
    for p in nav_files:
        t = open(p, encoding='utf-8').read()
        for link in relative_links(t):
            if link.startswith(('http://', 'https://', '#', 'mailto:')):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(p), link.split('#')[0]))
            nav_links += 1
            candidates = [target, target + '.md', target + '.mdx', os.path.join(target, 'index.md'), os.path.join(target, 'index.mdx')]
            if not any(os.path.isfile(c) or os.path.isdir(c) for c in candidates):
                errors.append('NAV broken link {} -> {}'.format(os.path.relpath(p, DOCS), link))
        if any(x in p for x in ['/r06-', 'rust/index.mdx', 'rust-embedded/index.mdx']) or ('/c' in p and p.endswith('index.mdx')):
            fm, body = split_fm(t)
            in_fence = False
            for line in body.split('\n'):
                if line.strip().startswith('```'):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                parts = line.split('`')
                for i in range(0, len(parts), 2):
                    if re.search(r'[<{}]', parts[i]):
                        errors.append('NAV MDX bare char {}: {}'.format(os.path.relpath(p, DOCS), line[:90]))
                        break
    stats['nav_links'] = nav_links
    counts = {}
    for d in dirs:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        c = {}
        for pre in ('r01-', 'r02-', 'r03-', 'r04-', 'r05-', 'r06-'):
            c[pre[:-1]] = len([f for f in os.listdir(base) if f.startswith(pre) and f.endswith('.md')])
        counts[d] = c
    stats['dir_counts'] = counts
    chap_dirs = [d for d in dirs if d.startswith('c')]
    idx_root = open(os.path.join(ROOT, 'index.mdx'), encoding='utf-8').read()
    total_r06 = sum(counts[d]['r06'] for d in dirs)
    total_all = sum(counts[d][k] for d in dirs for k in ('r01', 'r02', 'r03', 'r04', 'r05', 'r06'))
    stats['total_counts'] = {'r01': sum(counts[d]['r01'] for d in dirs), 'r02': sum(counts[d]['r02'] for d in dirs),
                             'r03': sum(counts[d]['r03'] for d in dirs), 'r04': sum(counts[d]['r04'] for d in dirs),
                             'r05': sum(counts[d]['r05'] for d in dirs), 'r06': total_r06, 'all': total_all}
    if total_r06 != 820:
        errors.append('dir r06 total {} != 820'.format(total_r06))
    if total_all != 4920:
        errors.append('dir all total {} != 4920'.format(total_all))
    if 'R06 新增内容（820 节）' not in idx_root or '4,920' not in idx_root:
        errors.append('root index missing R06 counts')
    for idx_name in dirs[:24]:
        txt = open(os.path.join(ROOT, idx_name, 'index.mdx'), encoding='utf-8').read()
        expect = sum(counts[idx_name][k] for k in ('r01', 'r02', 'r03', 'r04', 'r05', 'r06'))
        if 'R06_CHAPTER_START' not in txt or 'R06' not in txt:
            errors.append('{} index missing R06 block'.format(idx_name))
        if '累计 **{}** 节'.format(expect) not in txt:
            errors.append('{} index missing phrase 累计 **{}** 节'.format(idx_name, expect))
    for idx_name in dirs[24:]:
        txt = open(os.path.join(ROOT, idx_name, 'index.mdx'), encoding='utf-8').read()
        if 'R06' not in txt:
            errors.append('{} index missing R06 entry'.format(idx_name))
    for old_dir in [d for d in dirs if d.startswith('r0') and not d.startswith('r06-')]:
        txt = open(os.path.join(ROOT, old_dir, 'index.mdx'), encoding='utf-8').read()
        if 'R06_TOPIC_LINK_START' not in txt or 'R06 新增入口' not in txt:
            errors.append('{} index missing R06 topic entry'.format(old_dir))
    embed = open(os.path.join(DOCS, 'software', 'rust-embedded', 'index.mdx'), encoding='utf-8').read()
    if 'RUST_R06_EMBED_LINK_START' not in embed or 'r06-labs/index.mdx' not in embed:
        errors.append('rust-embedded index missing R06 block')
    # 错误码核验
    all_text = '\n'.join(open(p, encoding='utf-8').read() for p in pages)
    codes = sorted(set(re.findall(r'E\d{4}', all_text)))
    invalid = []
    for c in codes:
        r = subprocess.run([RUSTC, '--explain', c], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode != 0:
            invalid.append(c)
    stats['ecodes'] = codes
    if invalid:
        errors.append('invalid E codes: {}'.format(invalid))
    # 全量 Rust 块编译 + 运行 + 预期输出核对
    blocks = []
    for rel, path, fm, body in pages_data:
        for m in FENCE_RE.finditer(body):
            lang = m.group(1).strip().split()[0].lower() if m.group(1).strip() else ''
            if lang != 'rust':
                continue
            code = m.group(2)
            tail = body[m.end():m.end() + 1600]
            om = re.search(r'[:：]`([^`]*)`。', tail)
            expected_out = om.group(1) if om else None
            blocks.append((rel, code, expected_out))
            if 'fn main' not in code:
                errors.append('{}: rust block without fn main'.format(rel))
            if expected_out is None:
                errors.append('{}: rust block missing expected output sentence'.format(rel))
    stats['rust_blocks'] = len(blocks)
    tmp = tempfile.mkdtemp(prefix='rust_r06_verify_', dir='/tmp/opencode')
    fail = []

    def one(item):
        idx, (rel, code, expected_out) = item
        src = os.path.join(tmp, 'm{:04d}.rs'.format(idx))
        exe = os.path.join(tmp, 'm{:04d}'.format(idx))
        with open(src, 'w', encoding='utf-8') as f:
            f.write(code)
        r = subprocess.run([RUSTC, '--edition', '2024', '-A', 'warnings', '-o', exe, src], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if r.returncode != 0:
            try:
                os.remove(src)
            except OSError:
                pass
            return (rel, 'COMPILE', r.stderr.decode('utf-8', 'replace')[:600])
        try:
            rr = subprocess.run([exe], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15)
            if rr.returncode != 0:
                return (rel, 'RUN', rr.stderr.decode('utf-8', 'replace')[:300])
            actual = ' | '.join(rr.stdout.decode('utf-8', 'replace').strip().split('\n'))
            if actual != expected_out:
                return (rel, 'OUTPUT', 'actual={!r} expected={!r}'.format(actual, expected_out))
            return None
        finally:
            for p in (src, exe):
                try:
                    os.remove(p)
                except OSError:
                    pass

    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(one, (i, b)) for i, b in enumerate(blocks)]
        for fu in as_completed(futs):
            res = fu.result()
            if res:
                fail.append(res)
    shutil.rmtree(tmp, ignore_errors=True)
    stats['compiled_run'] = {'ok': len(blocks) - len(fail), 'fail': len(fail)}
    if fail:
        errors.append('rust compile/run failures {} first={}'.format(len(fail), str(fail[0])[:500]))
    result = {'ok': not errors, 'stats': stats, 'errors': errors[:80], 'warnings': warnings, 'error_count': len(errors)}
    print(json.dumps(result, ensure_ascii=False, indent=1))
    with open(STATS_OUT, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
