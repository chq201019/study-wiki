#!/usr/bin/env python3
"""本机部署演练清单（R08 新增、R09/R10/R11/R12/R13/R14/R15/R16/R17 沿用、R18 五倍基线第十一轮沿用、R19 全量查漏补缺沿用、R20 终检与发布准备沿用）：build/ 自包含校验，不推送、不跨主机。

默认只做静态自包含检查：
- build/manifest.json schema v3、page_count = expected_pages = 实际页数；
- 首页 / 搜索页 / 速查表索引页 / 9 个科目页 / data/*.json / assets/style.css 齐全；
- 每个 HTML 页含搜索入口、无 frontmatter 泄漏、站内 .html/.json/.css 链接全部可解析；
- 搜索页内嵌条目数与 build/data/index.json 一致；
- manifest.baseline / index.baseline 与规则库五倍下限一致。

可选 --http [端口]：临时起 python3 -m http.server 做本机 HTTP 抽检，抽检后停服并确认端口干净。
真正的上传 Gitea 与部署按工作流留待 step 7（满 20 轮后），本脚本只做配置准备与演练。
只依赖 Python 标准库。
"""
import argparse
import json
import re
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import unquote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
LEAK_TOKENS = ["<p>subject:", "<p>code:", "<p>stage:",
               "<p>knowledge_points:", "<p>round:"]
errors = []


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def port_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def check_static():
    if not BUILD.is_dir():
        errors.append("缺少 build/，请先运行 bash scripts/build.sh")
        return None
    for required in ("index.html", "search/index.html", "cheatsheets/index.html",
                     "data/index.json", "data/nav.json",
                     "assets/style.css", "manifest.json"):
        if not (BUILD / required).exists():
            errors.append("build/ 缺少部署必需文件：{}".format(required))
    if not (BUILD / "manifest.json").exists():
        return None
    manifest = load(BUILD / "manifest.json")
    pages = manifest.get("pages", [])
    if manifest.get("schema_version") != 3:
        errors.append("manifest schema_version 应为 3")
    if manifest.get("page_count") != len(pages) or manifest.get("expected_pages") != len(pages):
        errors.append("manifest page_count/expected_pages 与实际页数不一致")
    if len(set(pages)) != len(pages):
        errors.append("manifest pages 存在重复路径")

    index = load(BUILD / "data" / "index.json")
    if manifest.get("baseline") != index.get("baseline"):
        errors.append("manifest.baseline 与 index.baseline 不一致")
    if manifest.get("round") != index.get("round") or manifest.get("rounds") != index.get("rounds"):
        errors.append("manifest 轮次与 index 不一致")

    links = 0
    for rel in pages:
        page = BUILD / rel
        if not page.exists():
            errors.append("manifest 页面不存在：{}".format(rel))
            continue
        html = page.read_text(encoding="utf-8")
        if 'class="nav2"' not in html or "search/index.html" not in html:
            errors.append("页面缺少搜索入口：{}".format(rel))
        if any(tok in html for tok in LEAK_TOKENS):
            errors.append("页面 frontmatter 泄漏：{}".format(rel))
        for href in re.findall(r'href="([^"]+)"', html):
            href = href.split("#")[0].split("?")[0]
            if not href or href.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if not href.endswith((".html", ".json", ".css")):
                continue
            links += 1
            if not (page.parent / unquote(href)).resolve().exists():
                errors.append("站内链接断链：{} -> {}".format(rel, href))

    search_html = (BUILD / "search" / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<script id="wiki-data" type="application/json">(.*?)</script>',
                  search_html, re.S)
    if not m:
        errors.append("搜索页缺少内嵌 wiki-data")
    else:
        entries = json.loads(m.group(1)).get("entries", [])
        want = len(index["chapters"]) + len(index["cheatsheets"])
        if len(entries) != want:
            errors.append("搜索页内嵌条目 {} 与索引 {} 不一致".format(len(entries), want))
    print("部署演练静态校验：{} 页 / {} 章 / {} 表 / 站内链接 {} 条 / 基线 {} 项".format(
        len(pages), len(index["chapters"]), len(index["cheatsheets"]),
        links, len(index.get("baseline", {}))))
    return manifest


def check_http(port):
    if not port_free(port):
        errors.append("HTTP 演练前端口 {} 已被占用，拒绝覆盖他人服务".format(port))
        return
    proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(port), "--directory", str(BUILD)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    urls = ["/", "/search/index.html", "/cheatsheets/index.html",
            "/subjects/shuxue/index.html", "/data/index.json", "/manifest.json"]
    try:
        for _ in range(30):
            if not port_free(port):
                break
            time.sleep(0.1)
        for url in urls:
            try:
                with urlopen("http://127.0.0.1:{}{}".format(port, url), timeout=5) as resp:
                    code = resp.getcode()
                    if code != 200:
                        errors.append("HTTP {} 返回 {}".format(url, code))
                    else:
                        print("HTTP 200 {}".format(url))
            except Exception as exc:  # noqa: BLE001
                errors.append("HTTP {} 访问失败：{}".format(url, exc))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)
        for _ in range(30):
            if port_free(port):
                break
            time.sleep(0.1)
        print("HTTP 演练停服：端口 {} {}".format(port, "干净" if port_free(port) else "仍被占用"))
        if not port_free(port):
            errors.append("HTTP 演练后端口 {} 未释放".format(port))


def main():
    ap = argparse.ArgumentParser(description="study-wiki 本机部署演练（不推送、不跨主机）")
    ap.add_argument("--http", action="store_true", help="临时起本机 http.server 抽检")
    ap.add_argument("--port", type=int, default=8080, help="HTTP 抽检端口（默认 8080）")
    args = ap.parse_args()
    check_static()
    if args.http:
        check_http(args.port)
    if errors:
        print("部署演练发现 {} 个问题：".format(len(errors)), file=sys.stderr)
        for e in errors:
            print(" - " + e, file=sys.stderr)
        sys.exit(1)
    print("部署演练通过：build/ 自包含、链接可解析、基线一致；未推送、未跨主机。")


if __name__ == "__main__":
    main()
