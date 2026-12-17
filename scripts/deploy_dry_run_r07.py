#!/usr/bin/env python3
"""E37–E41 本机发布 dry-run / 备份演练 / 资源评估（R07，不执行发布、不改 www、不 reload nginx、不推送）。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time


def run(cmd):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return {"cmd": cmd, "exit": p.returncode, "out": (p.stdout or p.stderr or "").strip()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default="/opt/study-wiki/app")
    ap.add_argument("--www", default="/opt/study-wiki/www")
    ap.add_argument("--backup-dir", default="/tmp/opencode/study-wiki-deploy")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()
    errors, warnings = [], []
    checks = {}
    publish = "/opt/study-wiki/publish.sh"
    precompress = "/opt/study-wiki/precompress.sh"
    for p in (publish, precompress):
        checks[f"exists:{p}"] = os.path.isfile(p)
        if not os.path.isfile(p):
            errors.append(f"缺少 {p}")
            continue
        r = run(f"sh -n {p}")
        checks[f"syntax:{p}"] = r["exit"] == 0
        if r["exit"] != 0:
            errors.append(f"脚本语法错误 {p}: {r['out']}")
    if os.path.isfile(publish):
        ptext = open(publish, encoding="utf-8", errors="replace").read()
        checks["publish_script_guard"] = {
            "has_src_arg_check": 'SRC="${1:' in ptext,
            "requires_index_html": 'test -f "$SRC/index.html"' in ptext,
            "runs_nginx_t": "nginx -t" in ptext,
            "reloads_nginx": "systemctl reload nginx" in ptext,
            "atomic_replace": ".www.new" in ptext and ".www.old" in ptext,
            "sha256": hashlib.sha256(ptext.encode()).hexdigest(),
        }
        if not all(checks["publish_script_guard"][k] for k in ("has_src_arg_check", "requires_index_html", "runs_nginx_t", "reloads_nginx")):
            warnings.append("publish.sh 结构与预期模板略有差异，发布前需人工复核")
    os.makedirs(args.backup_dir, exist_ok=True)
    checks["backup_dir_writable"] = os.access(args.backup_dir, os.W_OK)
    if not checks["backup_dir_writable"]:
        errors.append(f"备份目录不可写 {args.backup_dir}")
    checks["www_exists"] = os.path.isdir(args.www)
    www_mtime_before = int(os.stat(args.www).st_mtime) if os.path.isdir(args.www) else None
    if checks["www_exists"]:
        checks["www_size"] = run(f"du -sh {args.www} | cut -f1")["out"]
    mem = {}
    try:
        for line in open("/proc/meminfo", encoding="utf-8"):
            k, v = line.split(":", 1)
            mem[k] = v.strip()
    except Exception:
        pass
    swap = run("swapon --show=NAME,SIZE --noheadings")
    disk = run("df -h /opt /tmp | tail -n +2")
    swap_devices = swap["out"].splitlines()
    checks["memory"] = {"MemTotal": mem.get("MemTotal"), "MemAvailable": mem.get("MemAvailable"),
                        "SwapTotal": mem.get("SwapTotal"), "swap_devices": swap_devices}
    checks["disk"] = disk["out"].splitlines()
    if not any("/swapfile" in x for x in swap_devices):
        warnings.append("/swapfile 未在 swapon 输出中，构建前需确认 8G swap 已启用")
    backups = sorted(f for f in os.listdir(args.backup_dir) if f.startswith("www-backup-") and f.endswith(".tar.gz")) if os.path.isdir(args.backup_dir) else []
    checks["existing_backups"] = backups[-5:]
    if backups:
        r = run(f"tar tzf {os.path.join(args.backup_dir, backups[-1])} | head -n 3")
        checks["latest_backup_readable"] = r["exit"] == 0
        if r["exit"] != 0:
            errors.append("最新备份归档不可读")

    # E40 备份/回滚演练（只操作 /tmp 演练目录，不触碰 /opt/study-wiki/www）
    drill = {"executed": False}
    drill_root = os.path.join(args.backup_dir, f"dryrun-drill-{os.getpid()}")
    try:
        os.makedirs(os.path.join(drill_root, "www", "docs"), exist_ok=True)
        open(os.path.join(drill_root, "www", "index.html"), "w", encoding="utf-8").write("<!doctype html><title>drill</title>\n")
        open(os.path.join(drill_root, "www", "docs", "index.html"), "w", encoding="utf-8").write("drill\n")
        archive = os.path.join(drill_root, "www-drill.tar.gz")
        r1 = run(f"tar czf {archive} -C {drill_root} www")
        r2 = run(f"tar tzf {archive}")
        os.makedirs(os.path.join(drill_root, "restore"), exist_ok=True)
        r3 = run(f"tar xzf {archive} -C {os.path.join(drill_root, 'restore')}")
        restored_ok = open(os.path.join(drill_root, "restore", "www", "docs", "index.html"), encoding="utf-8").read() == "drill\n"
        drill = {"executed": True, "create_ok": r1["exit"] == 0, "list_ok": r2["exit"] == 0 and "www/index.html" in r2["out"],
                 "extract_ok": r3["exit"] == 0 and restored_ok, "scope": "仅 /tmp/opencode/study-wiki-deploy 演练目录，未触碰 www"}
        if not (drill["create_ok"] and drill["list_ok"] and drill["extract_ok"]):
            errors.append("备份/回滚演练失败")
    finally:
        shutil.rmtree(drill_root, ignore_errors=True)

    # 资源评估：统计当前 docs 规模（Markdown 数/大小），估算 R20 全量构建
    md_count = 0
    for dp, dns, fns in os.walk(os.path.join(args.app, "docs")):
        dns[:] = [d for d in dns if not d.startswith(".")]
        md_count += sum(1 for f in fns if f.endswith((".md", ".mdx")))
    docs_size = run(f"du -sh {args.app}/docs | cut -f1")["out"]
    static_data_size = run(f"du -sh {args.app}/static/data 2>/dev/null | cut -f1")["out"]
    checks["scale"] = {
        "markdown_files": md_count,
        "docs_size": docs_size,
        "static_data_size": static_data_size,
        "estimated_r20_pages": md_count,
        "estimated_full_build_hours": "28–44（R01–R07 共约 85,323 个 Markdown、docs 1.6G、static/data 同步后约 166M；按 R01–R06 74,378 个/20–32 小时线性外推并预留索引/搜索膨胀，R20 前须复核磁盘与 swap）",
        "estimated_memory": "峰值 Node 内存约 18–24G + 8G swap 或更高（保持 /swapfile 启用，构建前确认磁盘余量 15–25G）",
    }
    # 发布 dry-run 命令清单（不执行）
    checks["dry_run_commands"] = {
        "backup": f"mkdir -p {args.backup_dir} && tar czf {args.backup_dir}/www-backup-$(date +%Y%m%d-%H%M%S).tar.gz -C /opt/study-wiki www",
        "build": f"cd {args.app} && npm run build",
        "publish": f"sh {publish} {args.app}/build",
        "verify_local": "curl -skI --resolve study.chennet.dpdns.org:443:127.0.0.1 https://study.chennet.dpdns.org/ | head -n 1",
        "verify_r07": "curl -skI --resolve study.chennet.dpdns.org:443:127.0.0.1 https://study.chennet.dpdns.org/docs/reference/r07-rf01-storage-index/ | head -n 1",
        "rollback": f"rm -rf /opt/study-wiki/www && mkdir -p /opt/study-wiki/www && tar xzf <backup>.tar.gz -C /opt/study-wiki && sh {precompress} && nginx -t && systemctl reload nginx",
    }
    www_mtime_after = int(os.stat(args.www).st_mtime) if os.path.isdir(args.www) else None
    checks["www_untouched"] = www_mtime_before == www_mtime_after
    if not checks["www_untouched"]:
        errors.append("www 目录 mtime 在 dry-run 期间变化")
    checks["executed_publish"] = False
    checks["backup_drill"] = drill
    checks["no_github_gitea_push"] = True
    result = {
        "ok": not errors,
        "errors": errors,
        "warnings": warnings,
        "checks": checks,
        "note": "R07 仅做 dry-run、备份演练与资源评估，不运行全量 npm run build、不覆盖 /opt/study-wiki/www、不 reload nginx、不推送 Gitea/GitHub",
    }
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
