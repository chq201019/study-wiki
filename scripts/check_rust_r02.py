#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R02 分支 B 全量校验：数量、结构、frontmatter、链接、MDX、去重、反模板、Rust 编译抽检。"""
import os
import re
import sys
import json
import hashlib
import tempfile
import subprocess
import shutil
import yaml
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = '/opt/study-wiki/app/docs/software/rust'
DOCS = '/opt/study-wiki/app/docs'
RUSTC = '/tmp/opencode/rustup/toolchains/1.85.0-x86_64-unknown-linux-gnu/bin/rustc'
CJK_RE = re.compile(r'[\u4e00-\u9fff]')
FM_RE = re.compile(r'^---\s*\n(.*?)\n---\s*\n', re.S)
FENCE_RE = re.compile(r'(?ms)^```([^\n`]*)\n(.*?)^```\s*$')
EXTERNAL_PAT = re.compile(
    r'#!\[no_std\]|use\s+(cortex_m|embassy|embedded_hal|stm32|nrf|rp_pico|panic_|heapless|defmt|rtic|probe_rs|nb::|embedded_)'
    r'|extern\s+crate\s+(cortex_m|embassy|stm32|nrf|rp_pico|panic_|heapless|defmt|rtic)'
)
REQUIRED_FM = ['title', 'description', 'tags', 'category', 'round', 'updated', 'edition', 'toolchain', 'chapter', 'section', 'sources', 'verified_at']
HEADINGS = ['## 学习目标', '## 一、核心概念与原理', '## 二、可复现示例', '## 三、常见坑与编译错误', '## 四、练习与验收', '## 五、工程复盘与检查', '## 六、小结与下一节']


def list_r02_pages():
    out = []
    for dp, dns, fns in os.walk(ROOT):
        for f in sorted(fns):
            if f.startswith('r02-') and f.endswith('.md'):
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
    pages = list_r02_pages()
    by_kind = {}
    by_code = {}
    stats = {'pages': len(pages), 'min_cjk': 10 ** 9, 'max_cjk': 0, 'total_cjk': 0, 'fences': 0, 'min_fences': 10 ** 9,
             'points_min': 10 ** 9, 'rust_blocks': 0, 'host_blocks': 0, 'skipped_blocks': 0, 'links': 0}
    content_sha = {}
    title_map = {}
    # all titles across rust docs
    for dp, dns, fns in os.walk(ROOT):
        for f in fns:
            if f.endswith(('.md', '.mdx')):
                t = open(os.path.join(dp, f), encoding='utf-8', errors='replace').read()
                m = re.search(r'^title:\s*"(.*?)"\s*$', t, re.M)
                if m:
                    if m.group(1) in title_map:
                        errors.append('TITLE DUP: {} ({}, {})'.format(m.group(1), title_map[m.group(1)], os.path.join(dp, f)))
                    title_map[m.group(1)] = os.path.join(dp, f)
    # expected counts
    expected = {}
    for i in range(3, 5):
        expected[('C%02d' % i, 'main')] = 40
    for i in range(5, 25):
        expected[('C%02d' % i, 'lab')] = 12
        expected[('C%02d' % i, 'err')] = 6
        expected[('C%02d' % i, 'api')] = 4
        expected[('C%02d' % i, 'ex')] = 3
    expected[('X-01', 'lab')] = 80
    expected[('X-02', 'err')] = 60
    expected[('X-03', 'api')] = 40
    expected[('X-04', 'ex')] = 30
    expected[('X-05', 'tc')] = 30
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
        if str(fm.get('round')) != 'R02':
            errors.append('{}: round != R02'.format(rel))
        if str(fm.get('verified_at')) != '2026-12-16' or str(fm.get('updated')) != '2026-12-16':
            errors.append('{}: date mismatch'.format(rel))
        if str(fm.get('edition')) != '2024':
            errors.append('{}: edition != 2024'.format(rel))
        if fm.get('category') != 'Rust 教程':
            errors.append('{}: category mismatch'.format(rel))
        tags = fm.get('tags') or []
        if 'round/r02' not in tags:
            errors.append('{}: tags missing round/r02'.format(rel))
        if len(tags) != len(set(tags)):
            errors.append('{}: duplicate tags'.format(rel))
        code = str(fm.get('chapter'))
        section = str(fm.get('section'))
        fn = os.path.basename(path)
        if code in ('C03', 'C04'):
            kind = 'main'
            if not (re.match(r'r02-s\d{2}-', fn) and section.startswith('r02-s')):
                errors.append('{}: bad main filename/section'.format(rel))
        elif code in ('X-01', 'X-02', 'X-03', 'X-04', 'X-05'):
            kind = {'r02-lab-': 'lab', 'r02-err-': 'err', 'r02-api-': 'api', 'r02-ex-': 'ex', 'r02-tc-': 'tc'}[re.match(r'(r02-(?:lab|err|api|ex|tc))-', fn).group(1) + '-']
            if not fn.startswith(section):
                errors.append('{}: section/filename mismatch'.format(rel))
        else:
            kind = re.match(r'r02-(lab|err|api|ex)-', fn).group(1)
            if not fn.startswith(section):
                errors.append('{}: section/filename mismatch'.format(rel))
        actual[(code, kind)] = actual.get((code, kind), 0) + 1
        ccjk = len(CJK_RE.findall(body))
        stats['min_cjk'] = min(stats['min_cjk'], ccjk)
        stats['max_cjk'] = max(stats['max_cjk'], ccjk)
        stats['total_cjk'] += ccjk
        if ccjk < 2500:
            errors.append('{}: CJK {} < 2500'.format(rel, ccjk))
        for h in HEADINGS:
            if h not in body:
                errors.append('{}: missing heading {}'.format(rel, h))
        h1 = re.search(r'(?m)^# (.+)$', body)
        h1_text = h1.group(1).strip() if h1 else ''
        h1_text = h1_text.replace('&lt;', '<').replace('&gt;', '>').replace('&#123;', '{').replace('&#125;', '}')
        if not h1 or h1_text != str(fm.get('title')).strip():
            errors.append('{}: H1 does not match title'.format(rel))
        points = len(re.findall(r'(?m)^###\s*要点\s*\d+', body))
        stats['points_min'] = min(stats['points_min'], points)
        if points != 6:
            errors.append('{}: points {} != 6'.format(rel, points))
        fences = re.findall(r'(?m)^```', body)
        if len(fences) % 2 != 0:
            errors.append('{}: unbalanced code fences'.format(rel))
        nb = len(fences) // 2
        stats['fences'] += nb
        stats['min_fences'] = min(stats['min_fences'], nb)
        if nb < 2:
            errors.append('{}: fences {} < 2'.format(rel, nb))
        exs = len(re.findall(r'(?m)^### 练习 \d+（概念）', body))
        if exs < 3 or '### 练习 4（编程与调试）' not in body:
            errors.append('{}: exercises incomplete'.format(rel))
        if '**自检清单**' not in body:
            errors.append('{}: no self-check'.format(rel))
        # MDX safety outside fences and inline code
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
        # links
        for link in relative_links(body):
            if link.startswith(('http://', 'https://', '#', 'mailto:')):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(path), link.split('#')[0]))
            stats['links'] += 1
            if not os.path.isfile(target):
                errors.append('{}: broken link {}'.format(rel, link))
        # body sha
        h = hashlib.sha256(body.encode('utf-8')).hexdigest()
        if h in content_sha:
            errors.append('{}: duplicate body sha with {}'.format(rel, content_sha[h]))
        content_sha[h] = rel
        # sources
        if not isinstance(fm.get('sources'), list) or len(fm['sources']) < 1:
            errors.append('{}: sources empty'.format(rel))
        else:
            for s in fm['sources']:
                if '2026-12-16' not in str(s):
                    errors.append('{}: source missing verify date {}'.format(rel, s))
        # rust blocks
        for m in FENCE_RE.finditer(body):
            lang = m.group(1).strip().split()[0].lower() if m.group(1).strip() else ''
            if lang == 'rust':
                stats['rust_blocks'] += 1
        pages_data.append((rel, path, fm, body))
    if stats['pages'] != 820:
        errors.append('page count {} != 820'.format(stats['pages']))
    for k, v in expected.items():
        if actual.get(k) != v:
            errors.append('count mismatch {}: actual {} expected {}'.format(k, actual.get(k, 0), v))
    extra = set(actual) - set(expected)
    if extra:
        errors.append('unexpected categories {}'.format(extra))
    # C03/C04 chapter requirements
    for ch in ('C03', 'C04'):
        rows = [x for x in pages_data if str(x[2].get('chapter')) == ch]
        total_ex = 0
        rust_pages = 0
        err_pages = 0
        project_pages = 0
        for rel, path, fm, body in rows:
            exs = len(re.findall(r'(?m)^### 练习 \d+（概念）', body)) + len(re.findall(r'(?m)^### 练习 4（编程与调试）', body))
            total_ex += exs
            host = [m for m in FENCE_RE.finditer(body) if m.group(1).strip().lower() == 'rust' and 'fn main' in m.group(2) and not EXTERNAL_PAT.search(m.group(2))]
            if host:
                rust_pages += 1
            if re.search(r'E0\d{3}|调试案例|错误|报错|悬垂|冲突|panic', body):
                err_pages += 1
            if any(k in str(fm.get('title')) for k in ['章末项目', '项目', '需求分析与类型设计', '复盘']):
                project_pages += 1
        if total_ex < 60:
            errors.append('{}: exercises {} < 60'.format(ch, total_ex))
        if rust_pages < 6:
            errors.append('{}: runnable example pages {} < 6'.format(ch, rust_pages))
        if err_pages < 3:
            errors.append('{}: error/debug pages {} < 3'.format(ch, err_pages))
        if project_pages < 1:
            errors.append('{}: missing chapter project'.format(ch))
    # Anti-template exact sentence/paragraph check
    from collections import defaultdict
    sents = defaultdict(list)
    paras = defaultdict(list)
    for rel, path, fm, body in pages_data:
        nb = strip_code(body)
        for para in re.split(r'\n\s*\n', nb):
            pa = para.strip()
            if not pa.startswith('#') and len(pa) >= 25:
                paras[pa].append(rel)
            for line in pa.split('\n'):
                if line.startswith('#') or line.startswith('|') or line.startswith('---'):
                    continue
                for s in re.split(r'(?<=[。！？；])', line):
                    s = s.strip()
                    if len(s) >= 10:
                        sents[s].append(rel)
    dup_s = {k: v for k, v in sents.items() if len(v) > 1}
    dup_p = {k: v for k, v in paras.items() if len(v) > 1}
    stats['dup_sentences'] = len(dup_s)
    stats['dup_paragraphs'] = len(dup_p)
    if dup_s:
        errors.append('duplicate sentences {} e.g. {}'.format(len(dup_s), list(dup_s.items())[0][0][:100]))
    if dup_p:
        errors.append('duplicate paragraphs {} e.g. {}'.format(len(dup_p), list(dup_p.items())[0][0][:100]))
    # pairwise char 6-gram Jaccard sample across same-chapter pages
    def shingles(txt, k=6):
        t = re.sub(r'\s+', '', strip_code(txt))
        return set(t[i:i + k] for i in range(0, max(0, len(t) - k + 1), 3))
    sets = [shingles(x[3]) for x in pages_data]
    import random
    random.seed(42)
    sample_idx = random.sample(range(len(pages_data)), 120)
    jac = []
    for i in range(0, len(sample_idx) - 1, 2):
        a, b = sets[sample_idx[i]], sets[sample_idx[i + 1]]
        jac.append(len(a & b) / max(1, len(a | b)))
    stats['pair_jaccard_avg'] = round(sum(jac) / len(jac), 4)
    stats['pair_jaccard_max'] = round(max(jac), 4)
    if stats['pair_jaccard_max'] > 0.6:
        warnings.append('high pairwise jaccard {}'.format(stats['pair_jaccard_max']))
    # Index / link checks on nav pages and modified indexes
    nav_files = []
    for rel in ['rust/index.mdx', 'rust-embedded/index.mdx']:
        p = os.path.join(DOCS, 'software', rel)
        if os.path.isfile(p):
            nav_files.append(p)
    for d in ['c03-ownership-move', 'c04-borrowing-references', 'c05-lifetimes', 'c06-structs-enums-patterns', 'c07-traits-generics',
              'c08-collections-iterators', 'c09-smart-pointers', 'c10-error-handling', 'c11-modules-crates', 'c12-testing-quality',
              'c13-concurrency', 'c14-async', 'c15-macros-metaprogramming', 'c16-unsafe-ffi', 'c17-no-std-embedded',
              'c18-embassy-async-embedded', 'c19-embedded-drivers-hal', 'c20-network-systems', 'c21-testing-debug-perf',
              'c22-projects', 'c23-cross-platform-deploy', 'c24-review-migration', 'r01-labs', 'r01-errors', 'r01-api',
              'r01-exercises', 'r01-toolchain', 'r02-labs', 'r02-errors', 'r02-api', 'r02-exercises', 'r02-toolchain']:
        p = os.path.join(ROOT, d, 'index.mdx')
        if os.path.isfile(p):
            nav_files.append(p)
    nav_links = 0
    for p in nav_files:
        t = open(p, encoding='utf-8').read()
        for link in relative_links(t):
            if link.startswith(('http://', 'https://', '#', 'mailto:')):
                continue
            raw = link.split('#')[0]
            if raw.startswith('/docs/'):
                target = os.path.normpath(os.path.join(DOCS, raw[len('/docs/'):]))
            else:
                target = os.path.normpath(os.path.join(os.path.dirname(p), raw))
            nav_links += 1
            candidates = [target, target + '.md', target + '.mdx', os.path.join(target, 'index.md'), os.path.join(target, 'index.mdx')]
            if raw.endswith('/'):
                candidates.append(target)
            if not any(os.path.isfile(c) or (raw.endswith('/') and os.path.isdir(c)) for c in candidates):
                errors.append('NAV broken link {} -> {}'.format(os.path.relpath(p, DOCS), link))
        # check MDX safety on new r02 indexes
        if '/r02-' in p:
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
    # R01 content preserved count check (non-index r01/r02)
    r01_content = 0
    r02_content = 0
    for dp, dns, fns in os.walk(ROOT):
        for f in fns:
            if f.startswith('r01-') and f.endswith('.md'):
                r01_content += 1
            if f.startswith('r02-') and f.endswith('.md'):
                r02_content += 1
    stats['r01_content'] = r01_content
    stats['r02_content'] = r02_content
    if r01_content != 820 or r02_content != 820:
        errors.append('content counts R01={} R02={}'.format(r01_content, r02_content))
    # E code validity in titles and error blocks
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
    # Compile all host rust blocks
    blocks = []
    external_skipped = 0
    for rel, path, fm, body in pages_data:
        for m in FENCE_RE.finditer(body):
            lang = m.group(1).strip().split()[0].lower() if m.group(1).strip() else ''
            if lang != 'rust':
                continue
            code = m.group(2)
            if not ('fn main' in code and not EXTERNAL_PAT.search(code)):
                external_skipped += 1
                continue
            blocks.append((rel, code))
    stats['host_blocks'] = len(blocks)
    stats['skipped_blocks'] = external_skipped
    tmp = tempfile.mkdtemp(prefix='rust_r02_compile_', dir='/tmp/opencode')
    compile_fail = []
    def compile_one(item):
        idx, (rel, code) = item
        src = os.path.join(tmp, 'm{:04d}.rs'.format(idx))
        out = os.path.join(tmp, 'm{:04d}.rmeta'.format(idx))
        with open(src, 'w', encoding='utf-8') as f:
            f.write(code)
        r = subprocess.run([RUSTC, '--edition', '2024', '-A', 'warnings', '--emit=metadata', '-o', out, src],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if r.returncode != 0:
            return (rel, r.stderr.decode('utf-8', 'replace')[:800])
        return None
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(compile_one, (i, b)) for i, b in enumerate(blocks)]
        for fu in as_completed(futs):
            res = fu.result()
            if res:
                compile_fail.append(res)
    stats['compiled_ok'] = len(blocks) - len(compile_fail)
    stats['compiled_fail'] = len(compile_fail)
    if compile_fail:
        errors.append('compile failures {} first={}'.format(len(compile_fail), compile_fail[0][0] + ': ' + compile_fail[0][1][:300]))
    shutil.rmtree(tmp, ignore_errors=True)
    result = {'ok': not errors, 'stats': stats, 'errors': errors[:80], 'warnings': warnings, 'error_count': len(errors)}
    print(json.dumps(result, ensure_ascii=False, indent=1))
    with open('/tmp/opencode/check_rust_r02.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
