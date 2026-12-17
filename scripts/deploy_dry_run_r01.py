#!/usr/bin/env python3
"""E39–E40 本机发布 dry-run / 备份校验（不执行发布、不改 www、不 reload nginx）。

只检查：
  - /opt/study-wiki/publish.sh 与 precompress.sh 存在且语法通过（sh -n）
  - 备份目录 /tmp/opencode/study-wiki-deploy 可写
  - 当前 www 大小与 8G swap / 可用磁盘 / 内存
  - 现有备份归档可读（如存在）
  - 输出 R01 发布命令样例与回滚步骤（不执行）
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys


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
    errors = []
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
    os.makedirs(args.backup_dir, exist_ok=True)
    checks["backup_dir_writable"] = os.access(args.backup_dir, os.W_OK)
    if not checks["backup_dir_writable"]:
        errors.append(f"备份目录不可写 {args.backup_dir}")
    checks["www_exists"] = os.path.isdir(args.www)
    if checks["www_exists"]:
        du = run(f"du -sh {args.www} | cut -f1")
        checks["www_size"] = du["out"]
    mem = {}
    try:
        for line in open("/proc/meminfo", encoding="utf-8"):
            k, v = line.split(":", 1)
            mem[k] = v.strip()
    except Exception:
        pass
    swap = run("swapon --show=NAME,SIZE --noheadings")
    disk = run("df -h /opt /tmp | tail -n +2")
    checks["memory"] = {"MemTotal": mem.get("MemTotal"), "MemAvailable": mem.get("MemAvailable"), "SwapTotal": mem.get("SwapTotal"), "swap_devices": swap["out"].splitlines()}
    checks["disk"] = disk["out"].splitlines()
    backups = sorted(f for f in os.listdir(args.backup_dir) if f.startswith("www-backup-") and f.endswith(".tar.gz")) if os.path.isdir(args.backup_dir) else []
    checks["existing_backups"] = backups[-5:]
    if backups:
        r = run(f"tar tzf {os.path.join(args.backup_dir, backups[-1])} | head -n 3")
        checks["latest_backup_readable"] = r["exit"] == 0
        if r["exit"] != 0:
            errors.append("最新备份归档不可读")
    checks["dry_run_commands"] = {
        "backup": f"mkdir -p {args.backup_dir} && tar czf {args.backup_dir}/www-backup-$(date +%Y%m%d-%H%M%S).tar.gz -C /opt/study-wiki www",
        "build": f"cd {args.app} && npm run build",
        "publish": f"sh {publish} {args.app}/build",
        "verify": "curl -skI --resolve study.chennet.dpdns.org:443:127.0.0.1 https://study.chennet.dpdns.org/ | head -n 1",
        "rollback": f"rm -rf /opt/study-wiki/www && mkdir -p /opt/study-wiki/www && tar xzf <backup>.tar.gz -C /opt/study-wiki && sh /opt/study-wiki/precompress.sh && nginx -t && systemctl reload nginx",
    }
    checks["executed_publish"] = False
    result = {"ok": not errors, "errors": errors, "checks": checks, "note": "R01 只做 dry-run，不覆盖 /opt/study-wiki/www、不 reload nginx、不推送远端"}
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(result, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
