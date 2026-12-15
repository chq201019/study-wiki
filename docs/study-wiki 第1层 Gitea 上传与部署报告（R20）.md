# study-wiki 第1层 原站合并部署报告（R20）

**工作流步骤**：step 7 / 8「上传 Gitea 并部署」（第 2 轮更正后最终结果）
**执行范围**：全部在本机完成，未跨主机分派
**执行结果**：本层 wiki 已并入线上原站子路径 `/wiki/`、原站保留；源码合并已推送 GitHub 与 Gitea 的原 `main`；工作区已留项目说明

---

## 一、最终结果概览

| 项目 | 结果 |
| --- | --- |
| 线上原站（保留未变） | `https://study.chennet.dpdns.org/`（chennet 的学习站，Docusaurus） |
| 本层 wiki 部署地址 | **`https://study.chennet.dpdns.org/wiki/`**（R20，7840 页） |
| 本机部署地址 | `http://localhost:8080/`（PID 16842，保留） |
| 原站源码 | `/opt/study-wiki/app`（Docusaurus，线上由它构建） |
| 线上静态产物 | `/opt/study-wiki/www`（nginx root） |
| 合并后仓库 main 提交 | `b4c20af37ae9812b6c912402cc6e5ab2b7ae4cda`（GitHub 与 Gitea 一致，快进于原 `96cf0de7`） |
| 工作区项目说明 | `/root/project/study-wiki/PROJECT.md` |

## 二、更正说明（按用户「在原基础上加东西」要求重做）

- 第 1 轮曾创建独立分支/标签并以 `localhost:8080` 部署。
- 第 2 轮最初误把「直接合并」做成整站替换：域名根站点被换成本层 wiki。用户指出「这是新做了一个，要在原来的基础上加东西」。
- 随后按用户确认处理：先从备份恢复原站，再把本层 wiki 作为子路径 `/wiki/` 追加进原站；仓库改为在原有 `main` 上增量叠加，删除此前新建的独立分支 `kettu/session-d8636d8e` 与标签 `layer1-r20-publish`（GitHub、Gitea 均已清理）。
- 内容方向用户最终确认「算了，补充上去然后部署即可」，本层 5562 章九科内容按原样并入原站既有分类体系（原 `subjects` 数学/物理/化学、`hardware`、`software` 等分类均保留）。

## 三、原站合并与部署细节

1. 从备份恢复原域名站点：`/tmp/opencode/study-wiki-deploy/www-backup-20261215-220039.tar.gz`（恢复后原站首页即「chennet 的学习站」）。
2. 把本层构建产物复制到原站 Docusaurus 的持久静态目录：`/opt/study-wiki/app/static/wiki/`（86M，7840 页），这样后续原站重建也不会丢失 `/wiki/`。
3. 在原站加入口（不改原内容）：
   - `docusaurus.config.ts` 的「学科」下拉新增 `九科 Wiki` 菜单项，指向 `/wiki/index.html`；
   - `docs/subjects/index.mdx` 新增「九科 Wiki 总站」小节与入口链接。
4. 重建原站：`cd /opt/study-wiki/app && npm run build` 成功（含原站搜索索引）。
5. 发布：`sh /opt/study-wiki/publish.sh /opt/study-wiki/app/build`，预压缩 9544 个文件，nginx -t 与 reload 成功，首页自检 200，线上 303M。
6. 未改动 nginx `/admin/` 反代与其他 vhost；原站源码原有文档与分类保持完整。

## 四、仓库合并（原 `main` 增量叠加）

| 项目 | 结果 |
| --- | --- |
| GitHub | `https://github.com/chq201019/study-wiki`，`main` = `b4c20af` |
| 本机 Gitea | `https://git.chennet.dpdns.org/chq/study-wiki.git`，`main` = `b4c20af` |
| 合并前 main | `96cf0de7`（两个远端一致） |
| 合并提交 | `b4c20af37ae9812b6c912402cc6e5ab2b7ae4cda`（父提交为原 `96cf0de7`，快进推送，未改写原历史） |
| 新增文件 | 15,787 个变更：`static/wiki/`（本层构建产物，线上 `/wiki/` 来源）、`study-wiki/`（本工作区源码副本 67M，不含 `.git`/`build`）、`docusaurus.config.ts` 与 `docs/subjects/index.mdx` 的入口增量 |
| 原有内容 | 原站 `docs/`（hardware/software/subjects/chips/course/quickstart/reference/ai-coding 等）全部保留，未被覆盖 |
| 旧独立引用 | `kettu/session-d8636d8e` 分支、`layer1-r20-publish` 标签已从两个远端删除 |

## 五、工作区项目说明（`PROJECT.md`）

已在 `/root/project/study-wiki/PROJECT.md` 写明：

- **本工作区改的是线上站点 `https://study.chennet.dpdns.org`**，不是独立新站；
- 线上站点结构：原站源码 `/opt/study-wiki/app`、线上产物 `/opt/study-wiki/www`、nginx vhost、后台 `/admin/` 反代、`publish.sh` / `precompress.sh`；
- 本工作区 wiki 通过 `app/static/wiki/` 由原站重建发布到 `/wiki/`；
- 正确部署步骤：`bash scripts/build.sh` → 复制 `build/. ` 到 `/opt/study-wiki/app/static/wiki/` → `npm run build` → `sh /opt/study-wiki/publish.sh /opt/study-wiki/app/build`；
- 明确警告：**不要**直接 `publish.sh /root/project/study-wiki/build` 覆盖整站；发布前备份原 `www`；不要改动 `/admin/` 反代；
- 仓库合并方式与后续在 `main` 上追加提交的约定。

## 六、可访问性验证

源站（`--resolve study.chennet.dpdns.org:443:127.0.0.1`）与 Cloudflare 公网均为 200：

| URL | 结果 |
| --- | --- |
| `/` 原站首页 | 200，标题「chennet 的学习站」，导航含「九科 Wiki」入口 |
| `/docs/subjects/` 学科总览 | 200，保留原内容并含九科 Wiki 入口 |
| `/wiki/`、`/wiki/index.html` | 200，标题「首页 · study-wiki」 |
| `/wiki/manifest.json` | 200，`round=R20`、`page_count=expected_pages=7840` |
| `/wiki/data/index.json` | 200，`round=R20`、stats=5562 章/27810 点/2266 表/27192 要点 |
| `/wiki/search/index.html` | 200，内嵌搜索 7828 条 |
| `/wiki/cheatsheets/index.html`、`/wiki/subjects/yuwen/index.html` | 200 |

## 七、本层成果快照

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

## 八、交接

- 发布结果：**发布完成**（原站保留 + 本层 wiki 合并至 `/wiki/` 上线 + 两个仓库原 `main` 增量合并）。
- 线上验收地址：`https://study.chennet.dpdns.org/`（原站）与 `https://study.chennet.dpdns.org/wiki/`（本层 wiki）。
- 工作区说明：`/root/project/study-wiki/PROJECT.md`。
- 下一步：进入 step 8「用户验收」；验收通过后本层干净结束，不跳回第一步。
