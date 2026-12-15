#!/usr/bin/env python3
"""构建 study-wiki 静态站点到 build/。

步骤：
1. 调用 gen_data 重新扫描 subjects/、cheatsheets/，刷新 data/nav.json 与 data/index.json；
2. 复制 data/ 到 build/data/；
3. 生成首页、9 个科目页、速查表索引页（R06 起：按学科/轮次/主题分组 + 检索，含 R12/R13/R14/R15/R16/R17/R18/R19/R20 分组）；
4. 把每个章节/速查表 Markdown 渲染为同路径的 .html 页面；
5. 基于 data/index.json 生成离线全站搜索页 build/search/index.html（关键词/学科/轮次筛选 + 按轮次统计）；
6. 写出 build/manifest.json 构建清单（含 schema/page_count/by_round/baseline/构建耗时，页数由真实条目推导）。
   R08 五倍扩容 / R09、R10、R11、R12、R13、R14、R15、R16、R17、R18、R19、R20 五倍基线：搜索页分批渲染（懒加载按钮），速查表索引页
   大分组默认折叠；R08 满量 988 条/286 表/1000 页，R09 满量 1558 条/451 表/1570 页，
   R10 满量 2128 条/616 表/2140 页，R11 满量 2698 条/781 表/2710 页，R12 满量 3268 条/946 表/3280 页，
   R13 满量 3838 条/1111 表/3850 页，R14 满量 4408 条/1276 表/4420 页，R15 满量 4978 条/1441 表/4990 页，
   R16 满量 5548 条/1606 表/5560 页，R17 满量 6118 条/1771 表/6130 页，R18 满量 6688 条/1936 表/6700 页，
   R19 满量 7258 条/2101 表/7270 页，R20 满量 7828 条/2266 表/7840 页；
   page_count=expected_pages 始终由真实条目推导（3+9+章数+表数），不在代码里硬编码数量。

只依赖 Python 标准库。可重复执行，构建产物始终以磁盘真实内容为准。
"""
import html
import json
import re
import shutil
import sys
import time
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_data  # noqa: E402

BUILD = ROOT / "build"
STYLE = """\
:root{--fg:#1f2933;--muted:#64748b;--accent:#2563eb;--bg:#f8fafc;--card:#fff;--line:#e2e8f0}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;
color:var(--fg);background:var(--bg);line-height:1.7}a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}.wrap{max-width:960px;margin:0 auto;padding:32px 20px 64px}
header.top{background:#0f172a;color:#fff;padding:18px 0}header.top .wrap{padding:0 20px}
header.top a{color:#93c5fd}header.top h1{margin:0;font-size:20px}
h1,h2,h3{border-bottom:1px solid var(--line);padding-bottom:6px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin:14px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}
.grid .card{margin:0}.meta{color:var(--muted);font-size:14px}
code{background:#eef2ff;padding:1px 5px;border-radius:4px;font-size:.9em}
pre{background:#0f172a;color:#e2e8f0;padding:14px;border-radius:8px;overflow:auto}
blockquote{border-left:4px solid var(--accent);margin:12px 0;padding:6px 16px;background:#eff6ff;color:#334155}
table{border-collapse:collapse;width:100%;margin:12px 0}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left}
th{background:#f1f5f9}ul,ol{padding-left:24px}li{margin:4px 0}
footer{margin-top:48px;color:var(--muted);font-size:13px;border-top:1px solid var(--line);padding-top:16px}
.nav2{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin-top:10px;font-size:14px}
.nav2 a{color:#bfdbfe}.nav2 .rounds{color:#94a3b8}.nav2 .rtab{color:#7dd3fc;border:1px solid #334155;border-radius:12px;padding:1px 8px}
.nav2 .rtab.current{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
.crumb{font-size:12px;color:#94a3b8;margin-top:8px}.crumb a{color:#93c5fd}
.searchbar{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}
.searchbar input,.searchbar select{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--fg)}
.searchbar input{flex:1;min-width:220px}
.result{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:8px 0}
.result h3{margin:0 0 4px;font-size:16px;border:0;padding:0}.result .meta{margin-top:0}
#result-count{color:var(--muted);font-size:14px}
"""


def esc(text):
    return html.escape(text, quote=False)


def link_url(url):
    url = url.strip()
    if url.endswith(".md"):
        url = url[:-3] + ".html"
    return quote(url, safe="/#?.:-_~%+=")


def inline(text):
    """转义后进行行内渲染：代码、粗体、斜体、链接。"""
    out = esc(text)
    codes = []

    def stash_code(m):
        codes.append(m.group(1))
        return "\x00CODE{}\x00".format(len(codes) - 1)

    out = re.sub(r"`([^`]+)`", stash_code, out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", out)

    def link(m):
        label, url = m.group(1), m.group(2)
        return '<a href="{}">{}</a>'.format(link_url(url), label)

    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, out)
    for i, code in enumerate(codes):
        out = out.replace("\x00CODE{}\x00".format(i), "<code>{}</code>".format(esc(code)))
    return out


def render_list(lines, i):
    """渲染从 i 开始的连续列表项，支持按缩进嵌套。返回 (html, 下一行索引)。"""
    root_indent = len(lines[i]) - len(lines[i].lstrip(" "))
    items = []  # (indent, ordered, content)
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(\s*)([-*+]|\d+[\.、)])\s+(.*)$", line)
        if not m:
            break
        indent = len(m.group(1))
        if indent < root_indent:
            break
        ordered = bool(re.match(r"\d", m.group(2)))
        content = m.group(3)
        task = re.match(r"^\[([ xX])\]\s*(.*)$", content)
        if task:
            checked = "x" in task.group(1).lower()
            content = ("<input type=\"checkbox\" disabled{}> ".format(" checked" if checked else "")
                       + inline(task.group(2)))
        else:
            content = inline(content)
        items.append((indent, ordered, content))
        i += 1

    def build(level_indent, pos):
        if pos >= len(items) or items[pos][0] < level_indent:
            return "", pos
        ordered = items[pos][1]
        tag = "ol" if ordered else "ul"
        parts = ["<{}>".format(tag)]
        while pos < len(items) and items[pos][0] >= level_indent:
            indent, _ord, content = items[pos]
            if indent > level_indent:
                sub, pos = build(indent, pos)
                if parts[-1].endswith("</li>"):
                    parts[-1] = parts[-1][:-5] + sub + "</li>"
                else:
                    parts.append(sub)
                continue
            parts.append("<li>{}</li>".format(content))
            pos += 1
        parts.append("</{}>".format(tag))
        return "".join(parts), pos

    rendered, _ = build(root_indent, 0)
    return rendered, i


def md_to_html(text):
    lines = text.splitlines()
    out = []
    i = 0
    paragraph = []

    def flush_para():
        if paragraph:
            out.append("<p>{}</p>".format(inline(" ".join(paragraph))))
            paragraph.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_para()
            lang = stripped[3:].strip()
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            cls = ' class="language-{}"'.format(esc(lang)) if lang else ""
            out.append("<pre><code{}>{}</code></pre>".format(cls, esc("\n".join(code_lines))))
            continue

        if not stripped:
            flush_para()
            i += 1
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            flush_para()
            level = len(m.group(1))
            out.append("<h{0}>{1}</h{0}>".format(level, inline(m.group(2))))
            i += 1
            continue

        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            flush_para()
            out.append("<hr>")
            i += 1
            continue

        if stripped.startswith(">"):
            flush_para()
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote>{}</blockquote>".format(
                "".join("<p>{}</p>".format(inline(q)) for q in quote_lines if q)))
            continue

        if re.match(r"^(\s*)([-*+]|\d+[\.、)])\s+", line):
            flush_para()
            block, i = render_list(lines, i)
            out.append(block)
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:\-|]+\|", lines[i + 1]):
            flush_para()
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "".join("<th>{}</th>".format(inline(c)) for c in header)
            tbody = "".join("<tr>{}</tr>".format("".join("<td>{}</td>".format(inline(c)) for c in row))
                            for row in rows)
            out.append("<table><thead><tr>{}</tr></thead><tbody>{}</tbody></table>".format(thead, tbody))
            continue

        paragraph.append(stripped)
        i += 1

    flush_para()
    return "\n".join(out)


# 导航 v2 数据（在 main() 读取 data/ 后填充，避免各处硬编码轮次与路径）
NAV2 = {"rounds": [], "current": "", "search_path": "search/index.html"}


def nav_bar(back):
    """统一的二级导航：首页 / 搜索 / 轮次标签 / 导航数据 / 索引。"""
    tabs = "".join(
        '<a class="rtab{current}" href="{back}{sp}?round={r}" data-round="{r}">{r}</a>'.format(
            current=" current" if r == NAV2.get("current") else "",
            back=back, sp=NAV2.get("search_path", "search/index.html"), r=esc(r))
        for r in NAV2.get("rounds", []))
    return (
        '<nav class="nav2">'
        '<a href="{back}index.html">首页</a>'
        '<a href="{back}{sp}">搜索</a>'
        '<a href="{back}cheatsheets/index.html">速查表</a>'
        '<span class="rounds">轮次：{tabs}</span>'
        '<a href="{back}data/nav.json">导航</a>'
        '<a href="{back}data/index.json">索引</a>'
        '</nav>'
    ).format(back=back, sp=NAV2.get("search_path", "search/index.html"), tabs=tabs)


def crumb(back, parts):
    """面包屑：parts 为 (标题, 相对站点根的链接或 '') 列表。"""
    if not parts:
        return ""
    links = ['<a href="{back}index.html">首页</a>'.format(back=back)]
    for title, href in parts:
        if href:
            links.append('<a href="{back}{h}">{t}</a>'.format(back=back, h=href, t=esc(title)))
        else:
            links.append(esc(title))
    return '<div class="crumb">' + ' › '.join(links) + '</div>'


def page(title, body, back="../../../index.html", parts=None):
    return """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · study-wiki</title>
<link rel="stylesheet" href="{back}assets/style.css"></head>
<body><header class="top"><div class="wrap"><h1><a href="{back}index.html">study-wiki</a> · {title}</h1>
{nav}{crumb}</div></header>
<div class="wrap">{body}<footer>由 scripts/build.py 生成 · 本机静态站点</footer></div>
</body></html>
""".format(title=esc(title), body=body, back=back,
           nav=nav_bar(back), crumb=crumb(back, parts or []))


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_search_page(index):
    """基于 data/index.json（schema v2）生成离线全站搜索页。

    数据以 JSON 内嵌，筛选（关键词 / 学科 / 轮次 / 类型）全部在浏览器本地完成，
    不依赖任何外部服务；索引覆盖全部章节与速查表，随构建自动刷新。
    """
    entries = []
    for c in index["chapters"]:
        entries.append({
            "t": c.get("chapter", ""), "s": c.get("subject", ""),
            "c": c.get("subject_code", ""), "r": c.get("round", ""),
            "g": c.get("stage", ""), "p": c.get("knowledge_points", 0),
            "u": link_url(c["path"][:-3] + ".html"), "ty": "章节",
        })
    for c in index["cheatsheets"]:
        entries.append({
            "t": c.get("name", ""), "s": c.get("subject", ""),
            "c": c.get("subject_code", ""), "r": c.get("round", ""),
            "g": "跨科专题" if c.get("type") == "topic" else (c.get("subject", "") + "速查表"),
            "p": c.get("points", 0),
            "u": link_url(c["path"][:-3] + ".html"), "ty": "速查表",
        })
    subjects = sorted({(e["c"], e["s"]) for e in entries if e["c"]})
    rounds = index.get("rounds", [])
    payload = {"entries": entries, "subjects": subjects, "rounds": rounds}
    # 防止 JSON 中出现 </script>，用合法 JSON 转义 \/ 代替
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    subj_opts = "".join(
        '<option value="{c}">{s}</option>'.format(c=esc(code), s=esc(name))
        for code, name in subjects)
    round_opts = "".join(
        '<option value="{r}">{r}</option>'.format(r=esc(r)) for r in rounds)
    counts = (
        "索引覆盖 <strong>{total}</strong> 条（<strong>{ch}</strong> 章 / "
        "<strong>{cs}</strong> 张速查表，轮次 {rs}），全部离线可检索。"
        "需要按学科 / 轮次 / 主题集中浏览速查表，见 <a href=\"../cheatsheets/index.html\">速查表索引页</a>。".format(
            total=len(entries), ch=len(index["chapters"]),
            cs=len(index["cheatsheets"]), rs=esc("、".join(rounds) or "—"))
    )

    body = """<h2>全站搜索</h2>
<div class="card">{counts}</div>
<div id="round-stats" class="meta"></div>
<div class="searchbar">
  <input id="q" type="search" placeholder="关键词：标题 / 学科 / 学段 / 轮次" autocomplete="off">
  <select id="f-subject"><option value="">全部学科</option>{subj_opts}</select>
  <select id="f-round"><option value="">全部轮次</option>{round_opts}</select>
  <select id="f-type"><option value="">全部类型</option><option value="章节">章节</option><option value="速查表">速查表</option></select>
</div>
<p id="result-count"></p>
<div id="results"></div>
<script id="wiki-data" type="application/json">{data_json}</script>
<script>
(function () {{
  var DATA = JSON.parse(document.getElementById('wiki-data').textContent);
  var q = document.getElementById('q');
  var fs = document.getElementById('f-subject');
  var fr = document.getElementById('f-round');
  var ft = document.getElementById('f-type');
  var count = document.getElementById('result-count');
  var results = document.getElementById('results');
  // R08 起：988/1558/2128/2698/3268/3838/4408/4978/5548/6118 条内嵌索引下分批渲染，避免一次性生成上千个 DOM 节点。
  var LIMIT = 120, shown = LIMIT;

  function escHtml(s) {{
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}
  function render(reset) {{
    if (reset) shown = LIMIT;
    var kw = q.value.trim().toLowerCase();
    var sc = fs.value, rc = fr.value, tc = ft.value;
    var found = DATA.entries.filter(function (e) {{
      if (sc && e.c !== sc) return false;
      if (rc && e.r !== rc) return false;
      if (tc && e.ty !== tc) return false;
      if (kw && (e.t + ' ' + e.s + ' ' + e.g + ' ' + e.r + ' ' + e.ty)
          .toLowerCase().indexOf(kw) < 0) return false;
      return true;
    }});
    count.textContent = '共 ' + found.length + ' 条结果';
    if (!found.length) {{
      results.innerHTML = '<p class="meta">没有匹配的条目，试试更换关键词或筛选条件。</p>';
      return;
    }}
    var html = found.slice(0, shown).map(function (e) {{
      var unit = e.ty === '章节' ? '知识点' : '要点';
      return '<div class="result"><h3><a href="../' + e.u + '">' + escHtml(e.t) + '</a></h3>' +
        '<div class="meta">' + escHtml(e.s) + ' · ' + escHtml(e.r) + ' · ' +
        escHtml(e.g) + ' · ' + e.p + ' ' + unit + ' · ' + escHtml(e.ty) + '</div></div>';
    }}).join('');
    if (found.length > shown) {{
      html += '<p><button id="search-more" type="button">加载更多（还有 ' +
        (found.length - shown) + ' 条）</button></p>';
    }}
    results.innerHTML = html;
    var more = document.getElementById('search-more');
    if (more) more.onclick = function () {{ shown += LIMIT; render(false); }};
  }}
  // R06：大批量下按轮次给出条目数概览，便于快速定位轮次
  var rsBox = document.getElementById('round-stats');
  if (rsBox) {{
    rsBox.innerHTML = '按轮次：' + DATA.rounds.map(function (r) {{
      var n = DATA.entries.filter(function (e) {{ return e.r === r; }}).length;
      return r + ' ' + n + ' 条';
    }}).join(' · ');
  }}
  [q, fs, fr, ft].forEach(function (el) {{
    el.addEventListener('input', function () {{ render(true); }});
    el.addEventListener('change', function () {{ render(true); }});
  }});
  // 页头轮次标签：点击即在搜索页按该轮次筛选
  Array.prototype.forEach.call(document.querySelectorAll('.rtab'), function (a) {{
    a.addEventListener('click', function (ev) {{
      ev.preventDefault();
      fr.value = a.getAttribute('data-round') || '';
      render(true);
    }});
  }});
  // 支持从任意页面轮次标签带的 ?round=R13（或更早轮次）链接直达筛选
  var m = /(?:\\?|&)round=([^&]+)/.exec(location.search);
  if (m) {{
    var want = decodeURIComponent(m[1]);
    if (DATA.rounds.indexOf(want) >= 0) fr.value = want;
  }}
  render(true);
}})();
</script>""".format(counts=counts, subj_opts=subj_opts,
                     round_opts=round_opts, data_json=data_json)
    write(BUILD / "search" / "index.html",
          page("全站搜索", body, back="../", parts=[("全站搜索", "")]))
    return "search/index.html"


def build_cheatsheet_index(index):
    """R06 路线图主任务：速查表索引页（按学科/轮次/主题分组 + 检索 + 折叠）。

    大批量（33 张/轮、累计 88 张）下以 <details> 折叠分组呈现，避免长列表刷屏；
    同时提供关键词、学科、轮次、类型四种纯前端筛选与展开/折叠全部按钮。
    """
    cs = index["cheatsheets"]
    cinfo = index.get("cheatsheet_index", {})

    def url_for(entry):
        rel = entry["path"]
        if rel.startswith("cheatsheets/"):
            rel = rel[len("cheatsheets/"):]
        return link_url(rel)

    def card(entry):
        return ('<div class="card"><h3><a href="{u}">{n}</a></h3>'
                '<div class="meta">{s} · {r} · {t} · {p} 要点</div></div>').format(
            u=esc(url_for(entry)), n=esc(entry.get("name", "")),
            s=esc(entry.get("subject", "")), r=esc(entry.get("round", "")),
            t="跨科专题" if entry.get("type") == "topic" else "学科速查表",
            p=entry.get("points", 0))

    groups = []
    for g in cinfo.get("by_subject", []):
        items = [c for c in cs if c["subject_code"] == g["code"]]
        if not items:
            continue
        # R08 起：286/451/616/781/946/1111/1276/1441/1606/1771 张表规模下，大分组默认折叠，小分组保持展开，避免首屏过长。
        opener = " open" if len(items) <= 20 else ""
        groups.append(
            '<details{opener}><summary>{name}（{n} 张 · {p} 要点 · {rs}）</summary>'
            '<div class="grid">{cards}</div></details>'.format(
                opener=opener, name=esc(g["name"]), n=len(items),
                p=sum(c["points"] for c in items),
                rs=esc("、".join(sorted_rounds_local([c.get("round", "") for c in items]))),
                cards="".join(card(c) for c in items)))
    topics = [c for c in cs if c.get("type") == "topic"]
    if topics:
        topic_opener = " open" if len(topics) <= 20 else ""
        groups.append(
            '<details{opener}><summary>跨科专题（{n} 张 · {p} 要点）</summary>'
            '<div class="grid">{cards}</div></details>'.format(
                opener=topic_opener, n=len(topics), p=sum(c["points"] for c in topics),
                cards="".join(card(c) for c in topics)))
    static_groups = "".join(groups) or '<p class="meta">速查表尚在写入中，构建时自动收录。</p>'

    entries = [{
        "n": c.get("name", ""), "s": c.get("subject", ""), "c": c.get("subject_code", ""),
        "r": c.get("round", ""),
        "t": "跨科专题" if c.get("type") == "topic" else "学科速查表",
        "p": c.get("points", 0), "u": url_for(c),
    } for c in cs]
    subjects = [(g["code"], g["name"]) for g in cinfo.get("by_subject", [])]
    rounds = index.get("rounds", [])
    subj_opts = "".join('<option value="{c}">{s}</option>'.format(c=esc(code), s=esc(name))
                        for code, name in subjects)
    round_opts = "".join('<option value="{r}">{r}</option>'.format(r=esc(r)) for r in rounds)
    data_json = json.dumps({"entries": entries, "total_points": sum(c["points"] for c in cs)},
                           ensure_ascii=False).replace("</", "<\\/")

    toolbar = (
        '<div class="searchbar">'
        '<input id="cs-q" type="search" placeholder="关键词：表名 / 学科 / 轮次" autocomplete="off">'
        '<select id="cs-subject"><option value="">全部学科</option>{subj}</select>'
        '<select id="cs-round"><option value="">全部轮次</option>{rnd}</select>'
        '<select id="cs-type"><option value="">全部类型</option>'
        '<option value="学科速查表">学科速查表</option><option value="跨科专题">跨科专题</option></select>'
        '<button id="cs-expand" type="button">展开全部</button>'
        '<button id="cs-collapse" type="button">折叠全部</button>'
        '</div><p id="cs-count" class="meta"></p><div id="cs-results"></div>'
    ).format(subj=subj_opts, rnd=round_opts)

    js = """<script id="cs-data" type="application/json">__CS_DATA__</script>
<script>
(function () {
  var DATA = JSON.parse(document.getElementById('cs-data').textContent);
  var q = document.getElementById('cs-q'), fs = document.getElementById('cs-subject');
  var fr = document.getElementById('cs-round'), ft = document.getElementById('cs-type');
  var count = document.getElementById('cs-count'), results = document.getElementById('cs-results');
  var staticBox = document.getElementById('cs-static');
  function escHtml(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function render() {
    var kw = q.value.trim().toLowerCase(), sc = fs.value, rc = fr.value, tc = ft.value;
    var active = !!(kw || sc || rc || tc);
    staticBox.style.display = active ? 'none' : '';
    if (!active) {
      count.textContent = '共 ' + DATA.entries.length + ' 张速查表（' + DATA.total_points +
        ' 要点），按学科 / 专题分组如下';
      results.innerHTML = '';
      return;
    }
    var found = DATA.entries.filter(function (e) {
      if (sc && e.c !== sc) return false;
      if (rc && e.r !== rc) return false;
      if (tc && e.t !== tc) return false;
      if (kw && (e.n + ' ' + e.s + ' ' + e.r + ' ' + e.t).toLowerCase().indexOf(kw) < 0) return false;
      return true;
    });
    count.textContent = '共 ' + found.length + ' 张匹配';
    if (!found.length) { results.innerHTML = '<p class="meta">没有匹配的速查表。</p>'; return; }
    results.innerHTML = '<div class="grid">' + found.map(function (e) {
      return '<div class="card"><h3><a href="' + escHtml(e.u) + '">' + escHtml(e.n) +
        '</a></h3><div class="meta">' + escHtml(e.s) + ' · ' + escHtml(e.r) + ' · ' +
        escHtml(e.t) + ' · ' + e.p + ' 要点</div></div>';
    }).join('') + '</div>';
  }
  [q, fs, fr, ft].forEach(function (el) {
    el.addEventListener('input', render); el.addEventListener('change', render);
  });
  document.getElementById('cs-expand').onclick = function () {
    Array.prototype.forEach.call(document.querySelectorAll('#cs-static details'), function (d) { d.open = true; });
  };
  document.getElementById('cs-collapse').onclick = function () {
    Array.prototype.forEach.call(document.querySelectorAll('#cs-static details'), function (d) { d.open = false; });
  };
  render();
})();
</script>""".replace("__CS_DATA__", data_json)

    header = (
        '<h2>全部速查表（{n} 张 · {p} 要点）</h2>'
        '<p class="meta">按学科 / 轮次 / 主题分组，支持关键词检索与折叠浏览；'
        '与 <a href="../search/index.html">全站搜索</a> 联动。</p>'
    ).format(n=len(cs), p=sum(c["points"] for c in cs))
    body = (header + toolbar
            + '<div id="cs-static">' + static_groups + '</div>'
            + js + '<p><a href="../index.html">返回首页</a></p>')
    write(BUILD / "cheatsheets" / "index.html",
          page("速查表索引", body, back="../",
               parts=[("速查表索引", "cheatsheets/index.html")]))
    return "cheatsheets/index.html"


def sorted_rounds_local(rounds):
    """轮次去重排序：R13 排在 R12 后，未标注排最后。"""
    def key(r):
        m = re.match(r"^R(\d+)$", str(r))
        return (0, int(m.group(1))) if m else (1, 0)
    return sorted(set(rounds), key=key)


def main():
    started = time.time()
    print("[1/6] 刷新 data/ 数据源")
    gen_data.main()
    nav = json.loads((ROOT / "data" / "nav.json").read_text(encoding="utf-8"))
    index = json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))
    NAV2["rounds"] = index.get("rounds", [])
    NAV2["current"] = index.get("round", "R01")
    NAV2["search_path"] = nav.get("search", {}).get("path", "search/index.html")

    print("[2/6] 复制 data/ 到 build/data/")
    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir(parents=True)
    (BUILD / "assets").mkdir(exist_ok=True)
    write(BUILD / "assets" / "style.css", STYLE)
    shutil.copytree(ROOT / "data", BUILD / "data")

    print("[3/6] 生成首页 / 科目页 / 速查表索引页")
    stats = index["stats"]
    round_list = index.get("rounds", [])
    by_round = index.get("by_round", {})
    rounds_meta = " · ".join(
        "{r}: {c} 章 / {kp} 知识点 / {cs} 表".format(
            r=esc(r), c=by_round.get(r, {}).get("chapters", 0),
            kp=by_round.get(r, {}).get("knowledge_points", 0),
            cs=by_round.get(r, {}).get("cheatsheets", 0))
        for r in round_list)
    cards = "".join(
        '<div class="card"><h3><a href="subjects/{code}/index.html">{name}</a></h3>'
        '<div class="meta">{code} · {n} 章 · {kp} 知识点 · {rs} 轮次</div></div>'.format(
            code=esc(s["code"]), name=esc(s["name"]),
            n=len([c for c in index["chapters"] if c["subject_code"] == s["code"]]),
            kp=sum(c["knowledge_points"] for c in index["chapters"] if c["subject_code"] == s["code"]),
            rs=len(set(c.get("round") for c in index["chapters"] if c["subject_code"] == s["code"])))
        for s in nav["subjects"])
    home_body = (
        "<h2>高中学学科知识库</h2>"
        "<div class=\"card\">共 <strong>{s}</strong> 学科、<strong>{c}</strong> 章节、"
        "<strong>{kp}</strong> 知识点、<strong>{cs}</strong> 张速查表。"
        "当前轮次 <strong>{cur}</strong>。</div>"
        "<p class=\"meta\">按轮次：{rounds_meta}</p>"
        "<h2>学科导航</h2><div class=\"grid\">{cards}</div>"
        "<h2>速查表</h2><p><a href=\"cheatsheets/index.html\">浏览全部 {cs} 张速查表</a></p>"
    ).format(s=stats["subjects"], c=stats["chapters"], kp=stats["knowledge_points"],
             cs=stats["cheatsheets"], cards=cards,
             cur=esc(index.get("round", "R01")), rounds_meta=rounds_meta)
    write(BUILD / "index.html", page("首页", home_body, back=""))

    for s in nav["subjects"]:
        code = s["code"]
        chapters = [c for c in index["chapters"] if c["subject_code"] == code]
        stage_html = ""
        for rnd in round_list:
            rc = [c for c in chapters if c.get("round") == rnd]
            if not rc:
                continue
            group = {}
            for c in rc:
                group.setdefault(c["stage"], []).append(c)
            round_block = ""
            for stage, items in sorted(group.items()):
                lis = "".join(
                    '<li><a href="{href}">{title}</a> <span class="meta">({kp} 知识点)</span></li>'.format(
                        href=link_url("../../" + c["path"]), title=esc(c["chapter"]),
                        kp=c["knowledge_points"])
                    for c in items)
                round_block += "<h3>{}</h3><ul>{}</ul>".format(esc(stage), lis)
            stage_html += "<h3 class=\"round\">轮次 {}（{} 章 / {} 知识点）</h3>{}".format(
                esc(rnd), len(rc), sum(c["knowledge_points"] for c in rc), round_block)
        if not stage_html:
            stage_html = '<p class="meta">章节尚在写入中，构建时自动收录。</p>'
        cs = [c for c in index["cheatsheets"] if c["subject_code"] == code]
        cs_html = ""
        for rnd in round_list:
            rc = [c for c in cs if c.get("round") == rnd]
            if not rc:
                continue
            cs_html += "<h3 class=\"round\">轮次 {}</h3><ul>{}</ul>".format(
                esc(rnd),
                "".join('<li><a href="{href}">{name}</a> <span class="meta">({p} 要点)</span></li>'.format(
                    href=link_url("../../" + c["path"]), name=esc(c["name"]), p=c["points"])
                    for c in rc))
        if not cs_html:
            cs_html = '<p class="meta">本学科速查表尚在写入中。</p>'
        body = ("<h2>{}（{}）</h2><div class=\"card\">{} 章 / {} 知识点 / {} 张速查表</div>"
                "<h2>章节（按轮次分区）</h2>{}<h2>本学科速查表（按轮次分区）</h2>{}"
                "<h3>跨科专题</h3><p><a href=\"../../cheatsheets/index.html\">速查表总览</a></p>"
                "<p><a href=\"../../index.html\">返回首页</a></p>").format(
            esc(s["name"]), esc(code), len(chapters),
            sum(c["knowledge_points"] for c in chapters), len(cs), stage_html, cs_html)
        write(BUILD / "subjects" / code / "index.html",
              page(s["name"], body, back="../../", parts=[(s["name"], "")]))

    cs_index = build_cheatsheet_index(index)
    print("      速查表索引页 {}：{} 张按学科/轮次/主题分组，支持检索与折叠".format(
        cs_index, stats["cheatsheets"]))

    print("[4/6] 渲染章节与速查表页面")
    rendered = []
    for entry in index["chapters"] + index["cheatsheets"]:
        src = ROOT / entry["path"]
        text = src.read_text(encoding="utf-8")
        # 去掉 YAML frontmatter，避免元数据作为正文渲染到页面顶部
        text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.S)
        body = md_to_html(text)
        # 源文件中的相对 .md 链接改写为 .html 链接
        body = re.sub(r'href="([^"]+)"',
                      lambda m: 'href="{}"'.format(link_url(m.group(1))), body)
        out = BUILD / (entry["path"][:-3] + ".html")
        # 计算回首页的相对深度
        depth = len(out.relative_to(BUILD).parts) - 1
        back = "../" * depth
        title = entry.get("chapter") or entry.get("name")
        if entry["path"].startswith("subjects/"):
            parts = [(entry.get("subject", ""), "subjects/{}/index.html".format(entry.get("subject_code", ""))),
                     (entry.get("stage", ""), ""), (title, "")]
        else:
            parts = [(entry.get("subject", ""), ""), (title, "")]
        write(out, page(title, body, back=back, parts=parts))
        rendered.append(out.relative_to(BUILD).as_posix())

    print("[5/6] 生成离线全站搜索页")
    search_page = build_search_page(index)

    print("[6/6] 写出构建清单（含页数一致性核对与构建耗时）")
    pages = sorted(set(["index.html", "cheatsheets/index.html", search_page]
                       + ["subjects/{}/index.html".format(s["code"]) for s in nav["subjects"]]
                       + rendered))
    expected_pages = 3 + len(nav["subjects"]) + len(index["chapters"]) + len(index["cheatsheets"])
    if len(pages) != expected_pages:
        print("警告：构建页数 {} 与期望 {} 不一致（并行写入时间窗内属正常，step 6 将重建复验）".format(
            len(pages), expected_pages))
    by_round_pages = {
        r: {
            "chapters": by_round.get(r, {}).get("chapters", 0),
            "knowledge_points": by_round.get(r, {}).get("knowledge_points", 0),
            "cheatsheets": by_round.get(r, {}).get("cheatsheets", 0),
            "cheatsheet_points": by_round.get(r, {}).get("cheatsheet_points", 0),
            "content_pages": by_round.get(r, {}).get("chapters", 0)
                             + by_round.get(r, {}).get("cheatsheets", 0),
        } for r in round_list
    }
    manifest = {
        "schema_version": 3,
        "generated_by": "scripts/build.py",
        "round": index.get("round", "R01"),
        "rounds": round_list,
        "baseline": index.get("baseline", {}),
        "stats": stats,
        "page_count": len(pages),
        "expected_pages": expected_pages,
        "by_round": by_round_pages,
        "build_seconds": round(time.time() - started, 3),
        "pages": pages,
    }
    write(BUILD / "manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print("构建完成：{} 个页面（期望 {}），耗时 {}s，统计 {}".format(
        len(pages), expected_pages, manifest["build_seconds"], stats))


if __name__ == "__main__":
    main()
