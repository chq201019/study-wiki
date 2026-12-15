# 项目说明 · study-wiki 工作区

> **一句话：本工作区改的是线上站点 `https://study.chennet.dpdns.org`，不是另起一个独立新站。**

## 一、线上站点结构（本工作区的修改对象）

| 项 | 路径 / 地址 |
| --- | --- |
| 线上站点 | <https://study.chennet.dpdns.org>（原站「chennet 的学习站」） |
| 原站 Docusaurus 源码 | `/opt/study-wiki/app`（后台编辑内容后执行 `npm run build` 构建） |
| 线上静态产物 | `/opt/study-wiki/www`（nginx root） |
| nginx vhost | `/etc/nginx/conf.d/study.chennet.conf` |
| 后台 | <https://study.chennet.dpdns.org/admin/>（反代 127.0.0.1:8097） |
| 发布脚本 | `/opt/study-wiki/publish.sh <build 目录>`（原子替换 + 预压缩 + 重载 nginx + 自检） |
| 预压缩脚本 | `/opt/study-wiki/precompress.sh` |

原站 `docs/` 已有分类：`hardware`、`software`、`subjects`、`chips`、`course`、`quickstart`、`reference`、`ai-coding`。原站保持不改动，本工作区产出以子路径方式并入。

## 二、本工作区产出了什么

- 内容：9 科（语文、数学、英语、物理、化学、生物、历史、地理、思想政治）R01–R20 共 5562 章 / 27810 知识点 / 2266 张速查表 / 7840 页静态站点。
- 构建：`bash scripts/build.sh` → 生成自包含静态产物 `build/`。
- 校验：`bash tools/deploy_check.sh`、`python3 tools/link_check.py`、`python3 tools/regression_check.py` 等。

## 三、如何合并与部署（重要：不要覆盖原站）

本工作区的 `build/` 已并入原站 Docusaurus 的 `static/wiki/`，由原站重建后发布到线上子路径：

- 线上原站：<https://study.chennet.dpdns.org/>（未改动）
- 本工作区 wiki：**<https://study.chennet.dpdns.org/wiki/>**
- 本机静态服务（可选）：`http://localhost:8080/`

发布步骤：

```bash
# 1. 在工作区重建
cd /root/project/study-wiki
bash scripts/build.sh

# 2. 把构建产物放进原站 Docusaurus 的 static/wiki/
rm -rf /opt/study-wiki/app/static/wiki
mkdir -p /opt/study-wiki/app/static/wiki
cp -a build/. /opt/study-wiki/app/static/wiki/

# 3. 重建原站并发布（会同时包含原站与 /wiki/）
cd /opt/study-wiki/app
npm run build
sh /opt/study-wiki/publish.sh /opt/study-wiki/app/build
```

注意事项：

- **不要**执行 `sh /opt/study-wiki/publish.sh /root/project/study-wiki/build`，那会把原站整站替换成本工作区 wiki（会丢失原站硬件/软件教程与后台入口）。
- `publish.sh` 会整目录替换 `/opt/study-wiki/www`，线上发布前先备份原 `www`（示例：`tar czf /tmp/opencode/study-wiki-deploy/www-backup-$(date +%Y%m%d-%H%M%S).tar.gz -C /opt/study-wiki www`）。
- nginx 的 `/admin/` 反代与其他 vhost 不要改动；改完 nginx 配置先 `nginx -t` 再 `systemctl reload nginx`。
- 原站「学科」导航与 `/docs/subjects/` 页已加入「九科 Wiki」入口（指向 `/wiki/index.html`）。

## 四、代码仓库（原站仓库的合并方式）

- GitHub：`chq201019/study-wiki`，`main` 分支
- 本机 Gitea：`chq/study-wiki`，`main` 分支
- 两个远端的 `main` 是原站 Docusaurus 源码；本工作区内容以**增量叠加**方式合并进 `main`：
  - `static/wiki/`：本工作区构建产物（线上 `/wiki/` 的来源）
  - `study-wiki/`：本工作区源码副本（`subjects/`、`cheatsheets/`、`docs/`、`scripts/`、`tools/`、`data/` 等，不含 `.git` 与 `build/`）
  - `docusaurus.config.ts`、`docs/subjects/index.mdx`：新增「九科 Wiki」导航与入口
- 不要 force-push 或用本工作区的独立历史覆盖 `main` 原有历史；后续更新请基于 `main` 追加提交。

## 五、远端与本机约定

- 全部操作在本机执行，不跨主机分派。
- 凭据：本机 Gitea 访问令牌在 `/root/gitea-admin.txt`（不要写入文档或提交），GitHub 使用本机已登录的 `gh` CLI。
- 本工作区目录：`/root/project/study-wiki`。
