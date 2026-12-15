# study-wiki 域名上线核验报告（第 1 层 · R20）

> 本报告回应 step 6 退回意见「检验一下是不是上线域名了」，对第 1 层 R20 构建产物是否已上线域名做本机与公网双向核验。
> 核验时间：2026-12-15（UTC 约 13:48）。核验范围：本机服务、nginx 配置、Gitea 对外地址、域名 `study.chennet.dpdns.org` 的公网 DNS 与 HTTPS 响应。
> 核验结论：**尚未上线域名**。`study.chennet.dpdns.org` 域名本身在线，但服务的是另一个既有 Docusaurus 站点（chennet 的学习站 / ESP32 学习站），不是本层 R20 生成的 7840 页 study-wiki 站点；本层产物目前仅在本机 `http://localhost:8080/` 可达。

## 一、核验结果总表

| 核验项 | 实测结果 | 是否本层 R20 站点 |
| --- | --- | --- |
| 域名 DNS `study.chennet.dpdns.org` | 解析到 Cloudflare IP：104.21.90.169、172.67.158.54 及对应 IPv6 | — |
| HTTP → HTTPS | `http://study.chennet.dpdns.org/` 返回 301，跳转到 HTTPS | — |
| HTTPS 首页 | 200，经 Cloudflare；源站 `--resolve study.chennet.dpdns.org:443:127.0.0.1` 同样 200 | ❌ 否 |
| 域名首页标题/框架 | `chennet 的学习站`，`Docusaurus v3.10.2`，Last-Modified 为 2026-12-14 10:10:56 GMT | ❌ 否 |
| 域名站根目录/规模 | nginx `study.chennet.dpdns.org` 的 root 为 `/opt/study-wiki/www`，3468 个文件、约 185M，含 `docs/`、`assets/`、`search/`、`sitemap.xml` | ❌ 否（既有站点） |
| 域名 `/manifest.json` | 404 | ❌ 否 |
| 域名 `/data/index.json` | 404 | ❌ 否 |
| 域名 `/cheatsheets/index.html` | 404 | ❌ 否 |
| 域名 `/subjects/yuwen/index.html` | 404 | ❌ 否 |
| Gitea 对外地址 `https://git.chennet.dpdns.org/` | 200（Gitea 服务在线） | 仓库托管，不是静态站 |
| Gitea 仓库页 `/chq/study-wiki` | 404（私有仓库未登录不可见）；`/chq/study-wiki.git/info/refs?service=git-upload-pack` 返回 401（需鉴权） | 仅代码仓库 |
| 本机 `http://localhost:8080/` | 200，标题 `首页 · study-wiki`；manifest 7840 页、搜索 7828 条、round=R20 | ✅ 是，但仅本机 |
| nginx 是否有指向本层 build 的 server/location | 无；`/etc/nginx/conf.d/study.chennet.conf` 指向 `/opt/study-wiki/www`，无 `/root/project/study-wiki/build` 或 8080 反代 | ❌ 否 |
| 本层 build 目录 | `/root/project/study-wiki/build`，86M，7840 页（首页含 `subjects/`、`cheatsheets/`、`search/`、`data/`、`manifest.json`、`assets/`） | 本层产物，仅本机 8080 服务 |

## 二、关键证据

### 2.1 域名在线但内容不是本层站点

```text
$ getent ahosts study.chennet.dpdns.org
104.21.90.169 ...
172.67.158.54 ...

$ curl -sS -I https://study.chennet.dpdns.org/
HTTP/2 200
server: cloudflare
last-modified: Mon, 14 Dec 2026 10:10:56 GMT

$ curl -ks https://study.chennet.dpdns.org/ | head
<!doctype html><html ...><title data-rh=true>chennet 的学习站</title>
<meta name=generator content="Docusaurus v3.10.2">

$ curl -ks -o /dev/null -w '%{http_code}\n' https://study.chennet.dpdns.org/manifest.json
404
$ curl -ks -o /dev/null -w '%{http_code}\n' https://study.chennet.dpdns.org/data/index.json
404
$ curl -ks -o /dev/null -w '%{http_code}\n' https://study.chennet.dpdns.org/cheatsheets/index.html
404
$ curl -ks -o /dev/null -w '%{http_code}\n' https://study.chennet.dpdns.org/subjects/yuwen/index.html
404
```

源站核对同样得到 200 且内容为 `chennet 的学习站`：`curl -sk --resolve study.chennet.dpdns.org:443:127.0.0.1 https://study.chennet.dpdns.org/`。

### 2.2 已有站点归属与本层产物的区别

- `/etc/nginx/conf.d/study.chennet.conf` 将 `study.chennet.dpdns.org` 的静态根目录指向 `/opt/study-wiki/www`，并反代 `/admin/` 到 `127.0.0.1:8097`。
- `/opt/study-wiki/PROJECT.md`、`HANDOVER.md` 明确该站点为「ESP32 学习站」（Docusaurus 源码在 `/opt/study-wiki/app`，有独立后台 `study-admin.service`），与本层高中九科 study-wiki 站点不是同一套产物。
- 本层构建产物在 `/root/project/study-wiki/build`（7840 页、5562 章、27810 知识点、2266 表、7828 条搜索），本机 `http://localhost:8080/` 由 `python3 -m http.server 8080 --bind 0.0.0.0 --directory /root/project/study-wiki/build` 提供，仅监听本机 8080。
- 未将本层 build 发布到 `/opt/study-wiki/www`，避免覆盖既有 ESP32 学习站及其后台发布链路。`/opt/study-wiki/publish.sh` 仅用于该既有站点的发布，未在未经确认的情况下对 `study.chennet.dpdns.org` 执行覆盖发布。

### 2.3 Gitea 在线情况

`https://git.chennet.dpdns.org/` 返回 200，Gitea 服务通过公网域名可达；`/chq/study-wiki` 页面 404（私有仓库，未登录），Git 智能 HTTP 入口返回 401（需要凭据）。仓库在线不等于静态站点已上线域名。

## 三、结论与建议

1. **结论**：本层 R20 构建产物**尚未上线任何公网域名**，目前只部署在本机 `http://localhost:8080/`；`study.chennet.dpdns.org` 虽然在线（HTTP 200、Cloudflare + 源站正常），但内容是另一个既有 Docusaurus 站点（chennet 的学习站 / ESP32 学习站），不能视为本层已上线。
2. **未覆盖原因**：直接使用 `/opt/study-wiki/publish.sh` 覆盖 `study.chennet.dpdns.org` 会替换该既有站点的 `/opt/study-wiki/www` 并影响其后台发布，属于破坏性操作，需用户明确授权。
3. **可选的后续上线方式（需用户确认）**：
   - 方案 A：确认以本层 build 替换 `study.chennet.dpdns.org` 现有站点（先备份 `/opt/study-wiki/www` 与旧源码，再发布并验证）；
   - 方案 B：为本层站点分配独立子域名（需新增 DNS 记录与 nginx vhost）或独立路径，并保留现有 ESP32 学习站不变；
   - 方案 C：维持当前本机 `http://localhost:8080/` 验收，不发布到公网域名。
4. **交接**：本层内容仍为 R20 已复核状态（20/20，5562 章 / 27810 知识点 / 2266 表 / 7840 页），本次核验未修改学科内容与构建产物；待确认域名方案后再执行覆盖/新增部署与公网访问复验。
