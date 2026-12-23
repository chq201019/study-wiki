# -*- coding: utf-8 -*-
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")

ROUND_TAG_RE = re.compile(r"^(?:round/r\d+|r\d+-.*深化.*|r\d+-原位深化|r\d+|R0[1-8].*|deepen(?:ed)?|branch/.+|原位深化|原位补强|新写|原写|原样|深化|补充)$", re.I)

def is_round_tag(t):
    return bool(ROUND_TAG_RE.match(t.strip()))

URL_RE = re.compile(r"https?://[^\s)）>|]+")
MD_LINK_RE = re.compile(r"\[([^\]\n]*)\]\(([^)\n]+)\)")

def scrub_plain(t):
    t = re.sub(r"R0[1-8](?:\s*[-–—+＋/／]\s*R0[1-8])+", "", t)
    t = re.sub(r"(?<![A-Za-z0-9])R0[1-8]-(?:[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)", "", t)
    t = re.sub(r"(?<![A-Za-z0-9])R0[1-8]_([A-Za-z0-9_]+)", r"\1", t)
    t = re.sub(r"[（(]\s*R0[1-8]\s*[）)]", "", t)
    t = re.sub(r"第\s*2\s*层\s*R0[1-8]\s*[，,：:·]?\s*", "", t)
    t = re.sub(r"第\s*2\s*层\s*", "", t)
    t = re.sub(r"R0[1-8]\s*(?=原位|深化|新增|补强|原写|新写|轮次)", "", t)
    t = re.sub(r"(?<![A-Za-z0-9])R0[1-8](?![0-9A-Za-z])", "", t)
    t = re.sub(r"\br0[1-8]-原位深化\b", "", t)
    # 全角竖线分隔的中文元数据字段（避免碰 ASCII markdown 表格/代码的 |）
    t = re.sub(r"｜\s*\*\*轮次\*\*[：:][^｜\n]*", "", t)
    t = re.sub(r"｜\s*\*\*本页\*\*[：:][^｜\n]*", "", t)
    t = re.sub(r"｜\s*轮次[：:][^｜\n]*", "", t)
    t = re.sub(r"轮次\s*\d+\s*[轮次]\s*[，,、/]?", "", t)
    t = re.sub(r"[，,]\s*轮次\s*\d+\s*(?:轮|次)", "", t)
    t = re.sub(r"｜\s*(?=｜)", "", t)
    t = re.sub(r"｜\s*$", "", t)
    t = re.sub(r"以\s*为可复现案例[，,]?", "", t)
    t = re.sub(r"[，,]\s*编号[：:]\s*(?=[。；，]|$)", "", t)
    t = re.sub(r"编号[：:]\s*[。；]?", "", t)
    t = re.sub(r"以\s*为(可复现案例|案例)", "作为案例", t)
    return t

def clean_punct(line):
    line = re.sub(r"[（(]\s*[，,、:：;；·]?\s*[）)]", "", line)
    line = re.sub(r"([（(])\s*[·，,、:：;；]\s*", r"\1", line)
    line = re.sub(r"\s*[·，,、:：;；]\s*([）)])", r"\1", line)
    line = re.sub(r"[·\-—]\s*([）)])", r"\1", line)
    line = re.sub(r"([（(])\s+", r"\1", line)
    line = re.sub(r"\s+([）)])", r"\1", line)
    line = re.sub(r"([，。；：、！？])\s*\1+", r"\1", line)
    line = re.sub(r"([，。；：、！？])\s+", r"\1", line)
    line = re.sub(r"、\s*(?=[，。；：）)])", "", line)
    line = re.sub(r"[ \t]+([，。；：、）)])", r"\1", line)
    line = re.sub(r"\s*/\s*/\s*", " / ", line)
    line = re.sub(r"：\s*：", "：", line)
    line = re.sub(r"\s*｜\s*｜\s*", " ｜ ", line)
    line = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", line)
    return line

def clean_indent_and_tail(line):
    m = re.match(r"^(\s*)(.*)$", line)
    if not m: return line
    lead, rest = m.group(1), m.group(2)
    rest = re.sub(r"[ \t]{2,}", " ", rest)
    if not re.fullmatch(r"[\s\-*_=#>|:]+", rest) and not rest.startswith("|"):
        rest = re.sub(r"\s*[·\-—]\s*$", "", rest)
    return lead + rest

def scrub_line(line, orig_has_round):
    if re.search(r"原位深化|原位补强|保留上方全部正文与原 URL", line):
        return None
    if re.match(r"^\s*[>＞]?\s*\*{0,2}深化说明\*{0,2}(?:（[^）]*）)?[：:]", line):
        return None
    line = scrub_plain(line)
    line = clean_punct(line)
    line = clean_indent_and_tail(line)
    line = re.sub(r"^(\s*#+\s*)深化[：:]\s*", r"\1", line)
    line = re.sub(r"^(\s*[-*]\s*)深化页[：:]\s*", r"\1延伸阅读：", line)
    if orig_has_round and line.lstrip().startswith("#"):
        body = re.sub(r"^#+\s*", "", line).strip()
        if not body or re.fullmatch(r"[（(）)\d\s条项节页轮]*|新增内容|新增节目|新增|新增列表|新增内容导航|章节入口|专题入口|深化说明|深化|补充|说明|专题", body):
            return None
    return line

def scrub_link(m):
    label, url = m.group(1), m.group(2)
    nl = scrub_plain(label)
    nl = clean_punct(nl)
    nl = re.sub(r"\s+", " ", nl).strip()
    nl = re.sub(r"^深化[：:]\s*", "", nl)
    nl = re.sub(r"[·\-—：:]\s*$", "", nl).strip()
    if not nl:
        nl = scrub_plain(os.path.splitext(os.path.basename(url.split('#')[0]))[0]) or "链接"
    return "[" + nl + "](" + url + ")"

def scrub_prose(seg):
    urls = []
    def _u(m):
        urls.append(m.group(0)); return "\x01%d\x01" % (len(urls)-1)
    seg = URL_RE.sub(_u, seg)
    links = []
    def _l(m):
        links.append(scrub_link(m)); return "\x00%d\x00" % (len(links)-1)
    seg = MD_LINK_RE.sub(_l, seg)
    out = []
    for ln in seg.split("\n"):
        has_round = bool(re.search(r"R0[1-8]|第\s*2\s*层|原位深化|｜\s*\*\*轮次\*\*|｜\s*轮次[：:]", ln))
        nl = scrub_line(ln, has_round)
        if nl is not None: out.append(nl)
    seg = "\n".join(out)
    for k, lk in enumerate(links): seg = seg.replace("\x00%d\x00" % k, lk)
    for k, u in enumerate(urls): seg = seg.replace("\x01%d\x01" % k, u)
    return seg

def scrub_text(text):
    parts = re.split(r"(```[\s\S]*?```)", text)
    out = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            out.append(scrub_plain(part)); continue
        segs = re.split(r"(`[^`\n]*`)", part)
        buf = []
        for j, seg in enumerate(segs):
            buf.append(scrub_plain(seg) if j % 2 == 1 else scrub_prose(seg))
        out.append("".join(buf))
    return "".join(out)

def scrub_fm_value(line):
    line = scrub_plain(line)
    line = clean_punct(line)
    line = clean_indent_and_tail(line)
    line = re.sub(r"\s+", " ", line).rstrip()
    return line

def scrub_frontmatter(fm):
    lines = fm.split("\n")
    out = []; in_tags = False
    for line in lines:
        mm = re.match(r"^([A-Za-z0-9_]+):", line)
        key = mm.group(1) if mm else None
        if key:
            in_tags = (key == "tags")
            if re.match(r"^(round|rounds|deepened.*|r0[1-8]_.*|.*_inplace|.*_round|previous_.*|branch|layer)$", key):
                continue
            if key == "tags":
                if "[" in line:
                    vals = re.findall(r'"([^"]*)"', line)
                    vals = [v for v in vals if not is_round_tag(v)]
                    if vals:
                        out.append("tags: [" + ", ".join('"%s"' % v for v in vals) + "]")
                    continue
                out.append(line); continue
            if key in ("title", "description", "sidebar_label"):
                out.append(scrub_fm_value(line)); continue
            if re.search(r"R0[1-8]|第\s*2\s*层|原位深化", line):
                line = scrub_fm_value(line)
            out.append(line); continue
        if in_tags:
            m2 = re.match(r'^\s*-\s*"?(.*?)"?\s*$', line)
            if m2:
                v = m2.group(1).strip().strip('"')
                if is_round_tag(v): continue
                out.append(line); continue
        if re.search(r"R0[1-8]|第\s*2\s*层", line):
            line = scrub_plain(line)
        out.append(line)
    return "\n".join(out)

def process(path, dry=False):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", s, re.S)
    if m:
        fm = scrub_frontmatter(m.group(1))
        body = scrub_text(s[m.end():])
        ns = "---\n" + fm + "\n---\n" + body
    else:
        ns = scrub_text(s)
    if dry: return s, ns
    if ns != s:
        open(path, "w", encoding="utf-8", newline="\n").write(ns)
    return s, ns

if __name__ == "__main__":
    import difflib, random
    mode = sys.argv[1] if len(sys.argv) > 1 else "dry"
    if mode == "dry":
        files = []
        for r, ds, fs in os.walk(ROOT):
            for f in fs:
                if f.endswith((".md",".mdx")): files.append(os.path.join(r,f))
        random.seed(5)
        for p in random.sample(files, 6):
            a, b = process(p, dry=True)
            print("=" * 20, p)
            for line in list(difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0))[:14]: print(line[:190])
    elif mode == "run":
        n = 0; changed = 0
        for r, ds, fs in os.walk(ROOT):
            for f in fs:
                if not f.endswith((".md",".mdx")): continue
                n += 1; p = os.path.join(r,f)
                a, b = process(p)
                if a != b: changed += 1
        print("scanned", n, "changed", changed)
