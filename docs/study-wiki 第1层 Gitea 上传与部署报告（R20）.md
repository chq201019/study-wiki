# study-wiki 第1层 Gitea 上传与部署报告（R20 · 五倍基线终轮）

**工作流步骤**：step 7 / 8「上传 Gitea 并部署」
**执行范围**：全部在本机完成，未跨主机、未向外部主机分派
**执行结果**：发布完成，可进入 step 8 用户验收

---

## 一、本步骤做了什么

上一环节（step 6）已汇报本层 20/20 轮闭环并结束本层循环。本步骤把这一层 20 轮的成果提交到本机 Gitea 仓库，并将自包含的静态站点部署到本机 Web 服务，最后完成可访问性验证。

工作目录 `/root/project/study-wiki` 起初尚未初始化 git，本步骤先完成 git 初始化，再提交并推送。

## 二、Git 提交与推送

| 项目 | 结果 |
| --- | --- |
| 本地工作副本 | `/root/project/study-wiki` |
| 提交号（完整 SHA） | `188ca94bc5665252147d20526723e15859118be6` |
| 提交说明 | study-wiki 第1层20轮成果发布：R20终检与发布准备（5562章/27810点/2266表/7840页） |
| 提交文件数 | 15,782 个（含 subjects/、cheatsheets/、data/、build/、docs/、scripts/、tools/、README.md） |
| 本地分支 | `kettu/session-d8636d8e` |
| 远端分支 | `kettu/session-d8636d8e`（新建，未覆盖任何既有分支） |
| 发布标签 | `layer1-r20-publish` → 同上提交号 |
| 仓库（本机地址） | `http://localhost:3001/chq/study-wiki.git` |
| 仓库（对外地址） | `https://git.chennet.dpdns.org/chq/study-wiki.git` |
| 仓库归属 | 本机自托管 Gitea 1.22.6，账号 `chq`（管理员），私有仓库 |

**为什么推送到独立分支**：该 Gitea 仓库的 `main` 分支已有其他会话留下的 Docusaurus 项目历史（ITERATION.md、sidebars.ts、src/ 等），与本层产出结构完全不同。为避免覆盖他人工作，本步骤新建了与本会话对应的 `kettu/session-d8636d8e` 分支，并额外打上 `layer1-r20-publish` 标签便于定位。远端分支 HEAD 已通过 Gitea API 核对，与本地提交号逐字一致。

**凭据来源**：使用本机环境中已存在的 Gitea 管理员凭据文件完成推送，令牌值不在此文档记录；未向用户索取密码或验证码，未跨主机传输凭据。

## 三、静态部署

| 项目 | 结果 |
| --- | --- |
| 部署对象 | `build/`（自包含静态站点，无外部依赖） |
| 部署方式 | 本机 Python 静态服务器，监听 `0.0.0.0:8080`，根目录指向 `/root/project/study-wiki/build` |
| 部署地址 | **`http://localhost:8080/`**（等价 `http://127.0.0.1:8080/`） |
| 进程 PID | 16842（`python3 -m http.server 8080 --bind 0.0.0.0 --directory /root/project/study-wiki/build`） |
| 运行日志 | `/tmp/opencode/study-wiki-deploy/server.log` |
| 重启命令 | `nohup python3 -m http.server 8080 --bind 0.0.0.0 --directory /root/project/study-wiki/build > /tmp/opencode/study-wiki-deploy/server.log 2>&1 &` |

`build/` 内含首页、离线搜索页、9 个科目页、速查表索引页、全部内容页、`data/`、`assets/style.css` 与 `manifest.json`（v3 + baseline），可直接由本机静态服务器托管。

## 四、验证结果

### 4.1 构建产物静态自包含校验

ash tools/deploy_check.sh` 通过：

- 7840 页 / 5562 章 / 2266 表 / 站内链接 251400 条 / 基线 6 项
- manifest schema v3、`page_count = expected_pages = 7840`、页面无重复、无 frontmatter 泄漏
- 搜索页内嵌条目数与索引一致、`manifest.baseline = index.baseline`
- 结论：构建产物自包含、链接可解析、基线一致

### 4.2 HTTP 可访问性抽检

| 抽检 URL | 状态 |
| --- | --- |
| `/` 首页 | 200 |
| `/index.html` | 200 |
| `/search/index.html` 离线搜索页 | 200 |
| `/cheatsheets/index.html` 速查表索引 | 200 |
| `/subjects/yuwen/index.html` 语文科目页 | 200 |
| `/subjects/shuxue/index.html` 数学科目页 | 200 |
| `/data/index.json` | 200 |
| `/data/nav.json` | 200 |
| `/manifest.json` | 200 |
| `/assets/style.css` | 200 |
| R20 章节页（中文路径，URL 编码后） | 200 |
| R20 速查表页（中文路径，URL 编码后） | 200 |

补充随机抽检：从 manifest 的 7840 个页面中随机取 60 个，60/60 返回 200 且内容非空。

内容一致性：首页含导航 v2 与搜索入口及 R20 标记；搜索页内嵌条目 7828 条；`data/index.json` 的 `round=R20`、`stats={subjects:9, chapters:5562, knowledge_points:27810, cheatsheets:2266, cheatsheet_points:27192}`。

### 4.3 浏览器检查说明

Kettu 内置浏览器在当前工作流回合不可用（该回合并非来自桌面端交互），因此本步骤以 HTTP 抽检与内容断言完成验证。用户可直接在桌面端打开 **`http://localhost:8080/`** 查看站点；该标签页保留给用户验收使用。

## 五、本层成果快照（供验收参考）

| 指标 | 数量 |
| --- | --- |
| 完成轮次 | 20 / 20 |
| 学科 | 9（语文、数学、英语、物理、化学、生物、历史、地理、思想政治） |
| 章节 | 5562（R20 当轮 405） |
| 知识点 | 27810（R20 当轮 2025） |
| 速查表 | 2266（R20 当轮 165，每表 12 要点） |
| 速查表要点 | 27192（R20 当轮 1980） |
| 工具链项 | 621 |
| 静态页面 | 7840 |
| 站内链接 | 251400，断链 0 |
| 回归规则扫描 | 7829 个 Markdown，0 错误 0 警告 |

## 六、交接

- 发布结果：**发布完成**。
- 产物：提交 `188ca94b`、分支 `kettu/session-d8636d8e`、标签 `layer1-r20-publish`，已推送至本机 Gitea。
- 部署：`http://localhost:8080/` 已上线并通过可访问性验证。
- 下一步：进入 step 8「用户验收」，请用户打开部署地址验收本层成果；验收通过后本层干净结束，不跳回第一步。


---

## 七、域名上线核验（用户退回补查）

> 用户退回意见：**检验一下是不是上线域名了**。核验时间 2026-12-15（UTC 约 13:48），详细证据见《study-wiki 域名上线核验报告（第1层·R20）》（artifact art_01M9WZHGZSY5RW8FBVS8C0YNZQ）。

| 核验项 | 结果 |
| --- | --- |
| \`study.chennet.dpdns.org\` DNS | 解析至 Cloudflare（104.21.90.169、172.67.158.54 等） |
| \`http://study.chennet.dpdns.org/\` | 301 跳转 HTTPS |
| \`https://study.chennet.dpdns.org/\` | 200（Cloudflare + 源站均 200），标题「chennet 的学习站」，Docusaurus v3.10.2 |
| 域名是否本层 R20 构建 | **否**：\`/manifest.json\`、\`/data/index.json\`、\`/cheatsheets/index.html\`、\`/subjects/yuwen/index.html\` 均为 404；nginx root 为 \`/opt/study-wiki/www\`（既有 ESP32 学习站，3468 文件） |
| \`git.chennet.dpdns.org\` | 200（Gitea 在线）；仓库页 404（私有）、Git 智能 HTTP 401（需鉴权），仅代码仓库 |
| 本层 R20 build 部署位置 | 仅本机 \`http://localhost:8080/\`（标题「首页 · study-wiki」，manifest 7840 页，搜索 7828 条）；无 nginx vhost 指向本层 build |

**核验结论**：本层 R20 站点**尚未上线域名**，仅本机 8080 可访问；\`study.chennet.dpdns.org\` 虽在线，但服务的是另一个既有 Docusaurus 站点（ESP32 学习站），不是本层 7840 页构建产物。为避免覆盖既有站点及其后台发布链路，未执行覆盖发布；后续可按用户确认选择覆盖发布、独立子域名/路径或仅本机验收。
