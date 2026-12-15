# study-wiki 第1层 原站深度合并部署报告（R20）

**工作流步骤**：step 7 / 8「上传 Gitea 并部署」（按用户要求改为深度合并后的最终结果）
**执行范围**：全部在本机完成，未跨主机分派
**执行结果**：本层九科内容已直接合并进原站 Docusaurus 文档体系并上线，无单独 `/wiki/` 子路径；源码已增量推送至 GitHub 与 Gitea 的原 `main`；工作区已留项目说明

---

## 一、最终结果概览

| 项目 | 结果 |
| --- | --- |
| 线上原站（保留） | `https://study.chennet.dpdns.org/`（chennet 的学习站，Docusaurus） |
| 九科内容合并位置 | `https://study.chennet.dpdns.org/docs/subjects/`（9 科，5562 章直接作为站内文档） |
| 速查表合并位置 | `https://study.chennet.dpdns.org/docs/cheatsheets/`（2266 张，含总目录） |
| `/wiki/` 子路径 | **已移除**（源站与公网均 404） |
| 合并后仓库 `main` 提交 | `66cd21c58f5051ae6bb71a83610ce088c4826644`（GitHub 与 Gitea 一致） |
| 线上源码 | `/opt/study-wiki/app`（docs 已同步为深度合并后的 7839 个 .md + 757 个 .mdx） |
| 线上产物 | `/opt/study-wiki/www`（773M，8598 个 HTML） |
| 工作区项目说明 | `/root/project/study-wiki/PROJECT.md` |
| 合并脚本 | `/root/project/study-wiki/tools/deep_merge_to_site.py` |

## 二、更正过程（按用户「深度合并，直接合并内容，不要单开 /wiki」）

1. 第 1 轮曾用独立分支 + 本机 8080 部署；第 2 轮曾误整站替换，随后恢复原站并改为 `/wiki/` 静态子路径 + 仓库 `static/wiki`/`study-wiki` 目录。
2. 用户明确指出要**深度合并、直接合并内容、不要单开 /wiki 之类**。本轮据此彻底改造：
   - 把本层 5562 章 + 2266 张速查表直接转换为原站 Docusaurus 文档，并入原站 `docs/subjects/`（数学/物理/化学合并进原有目录，其余 6 科新增目录）与 `docs/cheatsheets/`；
   - 从线上 `app/static/wiki`、`www` 与两个仓库 `main` 中移除 `static/wiki/`、`study-wiki/` 及独立分支/标签；
   - 原站硬件/软件教程、后台与原有页面全部保留。
3. 内容方向按用户指示「算了，补充上去然后部署即可」，本层九科内容完整并入原站既有学科体系，并保留原站原有的数学/物理/化学内容。

## 三、深度合并的实现细节

- 目录映射：`yuwen→chinese`、`shuxue→math`、`yingyu→english`、`wuli→physics`、`huaxue→chemistry`、`shengwu→biology`、`lishi→history`、`dili→geography`、`zhengzhi→politics`；`cheatsheets/topics` 保持 `topics`。
- 文档转换：章节 frontmatter 增加 `title`；速查表去掉会与路径文档 ID 冲突/导致 YAML 解析失败的 `id`、`keywords` 行（正文检索标签保留）；全部 30,088 条 Markdown 链接重写后逐条核对，断链 0。
- 入口整合：`docusaurus.config.ts` 学科下拉新增语文/英语/生物/历史/地理/思想政治（共 9 科），`markdown.format: 'detect'`（新增 .md 走 CommonMark，原 .mdx 保持 MDX）；`sidebars.ts` 学科侧栏与速查表侧栏加入新入口；`docs/subjects/index.mdx` 与原有数理化 index 加入九科索引链接。
- 生成文档数：7,839 个 `.md`（5562 章 + 9 个学科索引 + 2266 表 + 1 个速查表目录 + 1 个原站已有文件）+ 757 个原站 `.mdx`。

## 四、构建与部署

| 项目 | 结果 |
| --- | --- |
| 构建内存 | 首次构建因物理内存不足 OOM（峰值需求约 15G）；已创建并启用 `/swapfile` 8G，调整 `future.faster`（保留 SWC/rspack 加速，关闭多线程渲染与内存缓存） |
| 构建结果 | 成功：`npm run build` 生成 8598 个 HTML / 652M，搜索索引 126MB；耗时约 118 分钟（swap 导致较慢），峰值 Node 约 7.1G + swap 约 5.4G |
| 发布 | `sh /opt/study-wiki/publish.sh /opt/study-wiki/app/build`：预压缩 17376 个文件，nginx -t 与 reload 成功，首页自检 200，线上 `/opt/study-wiki/www` 约 773M |
| 保留项 | nginx `/admin/` 反代与其他 vhost 未动；原站 `docs/hardware`、`docs/software` 等全部保留 |

## 五、可访问性验证（源站 + Cloudflare 公网）

| URL | 结果 |
| --- | --- |
| `/` | 200，标题「chennet 的学习站」，导航含 语文/英语/生物/历史/地理/思想政治 |
| `/docs/subjects/` | 200，含「九科 Wiki（已并入本学科专区）」与九科链接 |
| `/docs/subjects/chinese/`、`/docs/subjects/math/`、`/docs/subjects/biology/` | 200 |
| `/docs/subjects/math/wiki-index/` | 200（九科 Wiki 全轮次索引） |
| `/docs/subjects/chinese/必修上册/现代文阅读/` | 200（URL 编码后公网 200），含知识点与已解析的上一篇/下一篇/跨学科链接 |
| `/docs/cheatsheets/` | 200（九科速查表目录 2266 张） |
| `/docs/cheatsheets/chinese/实用类文本查漏补缺速查表（R19）/` | 200（URL 编码后公网 200） |
| `/search/` | 200 |
| `/docs/hardware/` | 200（原站硬件教程保留） |
| `/wiki/` | 源站 404、公网 404（已移除） |
| 随机抽检 | 从合并后的 subjects/cheatsheets 页面随机抽 40 个，公网 40/40 返回 200 |

## 六、仓库合并（原 `main` 增量，无独立目录）

- GitHub `https://github.com/chq201019/study-wiki` 与 Gitea `https://git.chennet.dpdns.org/chq/study-wiki.git` 的 `main` 均为 `66cd21c5`（父提交 `b4c20af3` → 原 `96cf0de7`，快进推送，未改写历史）。
- 本次提交变更：新增 7838 个合并文档、修改 6 个原站配置/索引文件、删除上一版临时目录 `static/wiki/` 与 `study-wiki/`（15,785 个删除）；原站既有文件完整保留，仓库内无单独 wiki 目录。

## 七、工作区项目说明

`/root/project/study-wiki/PROJECT.md` 已重写为最终口径：本工作区改的是线上站点 `study.chennet.dpdns.org`；九科内容已深度合并进原站 `/docs/subjects/...` 与 `/docs/cheatsheets/...`；记录了目录映射、`npm run build` 的高内存/约 2 小时耗时提示（保留 8G swap）、`publish.sh` 发布方式、禁止用工作区独立 `build/` 覆盖线上，以及仓库合并提交。并附 `tools/deep_merge_to_site.py` 可重复执行合并。

## 八、本层成果快照

| 指标 | 数量 |
| --- | --- |
| 完成轮次 | 20 / 20 |
| 学科 | 9 |
| 章节 | 5562（R20 当轮 405） |
| 知识点 | 27810（R20 当轮 2025） |
| 速查表 | 2266（R20 当轮 165，每表 12 要点） |
| 速查表要点 | 27192（R20 当轮 1980） |
| 工具链项 | 621 |
| 合并后站点 HTML 页面 | 8598 |

## 九、交接

- 发布结果：**发布完成**（原站保留 + 九科内容深度合并在站内文档并上线 + 两个仓库原 `main` 增量合并 + 工作区项目说明就绪）。
- 线上验收地址：`https://study.chennet.dpdns.org/` → 学科 → 任选九科查看章节/速查表，或访问 `https://study.chennet.dpdns.org/docs/subjects/`、`https://study.chennet.dpdns.org/docs/cheatsheets/`。
- 下一步：进入 step 8「用户验收」；验收通过后本层干净结束，不跳回第一步。
