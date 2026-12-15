# study-wiki 第1层 Gitea 上传与部署报告（R20 · 第2轮域名上线补发）

**工作流步骤**：step 7 / 8「上传 Gitea 并部署」第 2 轮
**执行范围**：全部在本机完成，未跨主机分派（GitHub 推送使用本机已配置的 gh CLI）
**执行结果**：域名已上线、Gitea 与 GitHub 均已推送，可进入 step 8 用户验收

---

## 一、为什么有第 2 轮

第 1 轮把本层 20 轮成果推到本机 Gitea 并以 `http://localhost:8080/` 部署后，step 6 收到退回意见「检验一下是不是上线域名了」。核验结果（见《study-wiki 域名上线核验报告（第1层·R20）》，artifact `art_01M9WZHGZSY5RW8FBVS8C0YNZQ`）为：`study.chennet.dpdns.org` 虽在线，但服务的是另一个既有 Docusaurus 站点（ESP32 学习站），本层 7840 页构建当时**只在 localhost:8080 可达**。

第 2 轮开始时，用户明确答复：「现在的 stud-wiki 只有你在改，直接合并即可，githubCLI 已经配置好了，部署完一起传一下 github」。据此执行域名根站点合并发布，并把成果一并推送 GitHub。

## 二、Git 提交与双仓库推送

### 2.1 提交序列

| 提交号 | 内容 |
| --- | --- |
| `188ca94bc5665252147d20526723e15859118be6` | 本层 20 轮成果发布：15,782 个文件（5562 章 / 27810 知识点 / 2266 表 / 7840 页） |
| `e8fd8c997cb4cfc84baad7b60198aa486d4ad5b2` | 第 1 轮 Gitea 上传与部署报告 |
| `39675d2811f2a2d4722b3317134715054e5867e7` | 域名上线核验报告、台账域名状态、部署报告补域名核验节 |

### 2.2 本机 Gitea（私有仓库）

| 项目 | 结果 |
| --- | --- |
| 仓库地址 | `https://git.chennet.dpdns.org/chq/study-wiki.git`（本机 `http://localhost:3001/chq/study-wiki.git`） |
| 分支 | `kettu/session-d8636d8e`（远端 HEAD = `39675d2`） |
| 标签 | `layer1-r20-publish` → `188ca94b` |
| 说明 | 仓库 `main` 分支为其他会话留下的 Docusaurus 历史，未覆盖，使用独立分支 |

### 2.3 GitHub（公开仓库）

| 项目 | 结果 |
| --- | --- |
| 仓库地址 | `https://github.com/chq201019/study-wiki` |
| 分支 | `kettu/session-d8636d8e` → `39675d2`（远端已核对） |
| 标签 | `layer1-r20-publish` → `188ca94b` |
| 认证方式 | 本机 `gh auth setup-git` 配置的凭据助手（账号 `chq201019`） |
| 说明 | GitHub `main` 分支为既有 Docusaurus 站点，未覆盖，使用独立分支；可通过 PR 链接 `https://github.com/chq201019/study-wiki/pull/new/kettu/session-d8636d8e` 合并 |

## 三、域名上线部署（第 2 轮新增）

| 项目 | 结果 |
| --- | --- |
| 用户决策 | 用户确认「直接合并即可」，授权合并/替换现有 study-wiki 站点 |
| 备份 | `/tmp/opencode/study-wiki-deploy/www-backup-20261215-220039.tar.gz`（旧站 185M，压缩 68M） |
| 发布命令 | `sh /opt/study-wiki/publish.sh /root/project/study-wiki/build`（原子替换 + 预压缩 + nginx 重载 + 自检） |
| 发布目标 | `/opt/study-wiki/www`（域名 `study.chennet.dpdns.org` 的 nginx root） |
| 部署结果 | 预压缩 7844 个文件、磁盘 118M；nginx -t 通过、systemctl reload nginx 成功；首页自检 200 |
| 保留项 | nginx 的 `/admin/` 反代（127.0.0.1:8097）与其他 vhost 未改动；旧站源码 /opt/study-wiki/app 未删除 |
| 域名部署地址 | **`https://study.chennet.dpdns.org/`** |
| 本机部署地址 | `http://localhost:8080/`（PID 16842，仍保留） |

## 四、可访问性验证

### 4.1 域名双路径抽检（源站 + Cloudflare 公网）

以下 URL 在源站（`curl --resolve study.chennet.dpdns.org:443:127.0.0.1`）与公网（Cloudflare）均返回 **200**：

`/`、`/index.html`、`/manifest.json`、`/data/index.json`、`/data/nav.json`、`/search/index.html`、`/cheatsheets/index.html`、`/subjects/yuwen/index.html`、`/subjects/shuxue/index.html`、`/assets/style.css`

内容断言：

- 首页含「首页 · study-wiki」与 R20 标记；
- 公网 `/manifest.json`：`round=R20`、`page_count=expected_pages=7840`；
- 公网 `/data/index.json`：`round=R20`、`stats={subjects:9, chapters:5562, knowledge_points:27810, cheatsheets:2266, cheatsheet_points:27192}`；
- 公网搜索页内嵌条目 7828 条；
- 从 manifest 随机取 40 个页面（含中文路径与 R20 章节/速查表）经 Cloudflare 访问：**40/40 返回 200**。

### 4.2 本机静态与 HTTP 校验

- `bash tools/deploy_check.sh` 通过：7840 页 / 5562 章 / 2266 表 / 站内链接 251400 条、断链 0、基线 6 项、manifest 一致；
- 本机 8080 抽检 12 类 URL 全 200，随机 60/60 页可访问；
- 浏览器：Kettu 内置浏览器在工作流回合不可用，已由用户自行打开域名与本机地址验收。

## 五、本层成果快照

| 指标 | 数量 |
| --- | --- |
| 完成轮次 | 20 / 20 |
| 学科 | 9 |
| 章节 | 5562（R20 当轮 405） |
| 知识点 | 27810（R20 当轮 2025） |
| 速查表 | 2266（R20 当轮 165，每表 12 要点） |
| 速查表要点 | 27192（R20 当轮 1980） |
| 工具链项 | 621 |
| 静态页面 | 7840 |
| 站内链接 | 251400，断链 0 |

## 六、交接

- 发布结果：**发布完成**（域名上线 + Gitea 推送 + GitHub 推送）。
- 域名部署：`https://study.chennet.dpdns.org/`；本机：`http://localhost:8080/`。
- 代码：Gitea `chq/study-wiki` 与 GitHub `chq201019/study-wiki` 均有分支 `kettu/session-d8636d8e` 与标签 `layer1-r20-publish`，未覆盖既有 `main`。
- 下一步：进入 step 8「用户验收」；验收通过后本层干净结束，不跳回第一步。
