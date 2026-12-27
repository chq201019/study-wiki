# study-wiki 第 2 层 Gitea 上传与部署报告（R08）

**工作流步骤**：step 9 / 10「上传Gitea并部署」
**执行日期**：2026-12-17 至 2026-12-18
**执行范围**：全部在本机完成，未跨主机分派
**执行结果**：**发布完成**（GitHub / Gitea main 已同步，线上站点已切换并通过自检与抽检）

## 一、交付摘要

| 项目 | 结果 |
| --- | --- |
| GitHub 仓库 main | https://github.com/chq201019/study-wiki → 531f70d5be98939bfd68e4bae934e4e87b5b9598 |
| Gitea 仓库 main | https://git.chennet.dpdns.org/chennet/study-wiki → 531f70d5be98939bfd68e4bae934e4e87b5b9598 |
| 站点地址 | https://study.chennet.dpdns.org/ |
| 最终构建目录 | /opt/study-wiki/app/build（6.3G，97,526 个 HTML；发布后已清理） |
| 线上静态产物 | /opt/study-wiki/www（7.6G，123,845 个预压缩 .gz） |
| 发布前备份 | /tmp/opencode/study-wiki-deploy/www-backup-20261217-164711.tar.gz（207M） |
| 文档页覆盖 | 96,267 / 96,267 文档路由均有 index.html（0 缺失） |
| 搜索索引 | 9 个栏目上下文文件（共 210M，标题+描述，5 类文档结构） |
| 站点 sitemap | 97,524 条 URL |
| HTTP 抽检 | 本机 nginx 160 / 160 条 URL 最终 200；公网首页 200（21,405 字节）；gzip_static 生效 |

## 二、构建阻断问题与修复

1. **Docusaurus 编号前缀解析导致 3,756 组重复 docId**：在 docusaurus.config.ts 的 docs 配置加入 numberPrefixParser: false。已核对旧站 297 个编号页均自带显式 id，既有 URL 不变。
2. **侧栏翻译键冲突**：不同轮次批次标签复用（如 R02/R03 CR-09），在 sidebars.ts 为所有侧栏条目按路径分配稳定唯一 key，显示标签不变。
3. **24 处死链指向被忽略的内部交接文档**：原链接指向 hardware/boards/_交接文档，已改为 /docs/hardware/boards/。
4. **9 篇 AI 文档截断 URL 导致 MDX URL 解析失败**：https://httpbin.org… 等省略号紧贴 URL 被自动链接吞入；已在省略号前补空格，复扫 0 残留；提交 531f70d5b 已推送两端 main。
5. **Gitea 单文件 10MB pre-receive 限制**：生成型 static/data/entries/*.json 中 6 个超过 10MB（最大 52MB）。将生成型 static/data/entries/ 加入 .gitignore 并从 main 提交移除（部署机保留并参与构建/发布）；e288433 重写后以 --force-with-lease 更新 GitHub main，Gitea 快进接受，随后两端同步至 531f70d5b。

## 三、分片构建方案

全站 96,267 篇文档一次性 npm run build 在本机 8G 物理内存下两次被内核 OOM 终止（退出码 137，约 2h05 与 1h44；增加 swap 仍在 Webpack/SSG 阶段耗尽内存），因此改为分片构建：

- **分片 Docusaurus 构建**（5 个栏目，24,420 篇）：chips 3,733、reference 4,461、quickstart 4,431、subjects 5,585、ai-coding 6,210。每片独立 Docusaurus 构建，关闭内置全文索引构建（避免原生崩溃与高内存），侧栏仅保留本片活跃侧栏，产物硬链接合并。
- **轻量静态渲染补充**（4 个大栏目，71,847 篇）：course 6,630、hardware 15,616、software 20,684、cheatsheets 28,917。因 Docusaurus 单个 6k+ 文档分片即需 >1 小时并占用 11G+ swap，改用 marked 渲染 Markdown/GFM（保留表格、代码块、标题、列表、引用），套用现有 Docusaurus CSS 壳，并重写站内 .md/.mdx/相对链接到目标路由。71,847 篇渲染耗时 360.2 秒、0 错误。
- **已知差异**：该 4 个栏目页面为静态 HTML（无 Docusaurus SPA 客户端水合与侧栏交互），顶部导航和正文链接均可正常跳转；搜索栏在 Docusaurus 构建页仍可用，其余页面暂未挂载搜索框，但 9 个栏目的搜索上下文索引文件与 /search/ 页面均已发布。
- **搜索索引**：按栏目生成轻量 Lunr 索引（标题+描述，保留 5 类文档结构）：chips 7.3M、reference 9.0M、quickstart 9.0M、subjects 1.7M、ai-coding 13.9M、course 13.2M、hardware 32.2M、software 45.6M、cheatsheets 88.2M。
- **预压缩加速**：原 precompress.sh 对 12 万文件串行且每文件多次启动 gzip，改为 4 路并行 + 单次 gzip -9 -k（备份 /opt/study-wiki/precompress.sh.bak-20261218），publish.sh 全流程完成：复制产物 → 生成 123,845 个 .gz → nginx -t/reload → 首页自检 200。

## 四、部署与验证

| 验证项 | 结果 |
| --- | --- |
| publish.sh 全流程 | 退出 0；compressed: 123845；nginx reload 成功；首页自检 200 |
| 文档路由完整性 | 96,267 / 96,267 路由均存在 index.html，缺失 0 |
| 分栏目覆盖 | chips 3,733；reference 4,461；quickstart 4,431；subjects 5,585；ai-coding 6,210；course 6,630；hardware 15,616；software 20,684；cheatsheets 28,917（均全量） |
| HTML 总数 | 97,526（含首页、404、搜索页、标签页） |
| HTTP 抽检 | 本机 nginx 160 / 160 条 URL 最终 200，坏链 0；公网首页 200（21,405 字节） |
| 内容抽查 | 首页含 R08；修复后的 AI 文档 /docs/ai-coding/d15-embedded-hardware/r05-005-fw-http-client/ 可访问且含 httpbin.org；gzip 响应头 content-encoding: gzip |
| 仓库同步 | GitHub 与 Gitea main 同为 531f70d5be98939bfd68e4bae934e4e87b5b9598 |

### 关键提交

- e2884335f9440538af7fc344aed4666a2fa11413：第 2 层 R01–R08 源码/内容增量 + 构建配置修复（GitHub 曾短暂为 9eaea31，因 Gitea 10MB 限制重写后以 lease 推送）。
- 531f70d5be98939bfd68e4bae934e4e87b5b9598：修复 9 篇 AI 文档截断 URL 解析问题，已同步 GitHub 与 Gitea main。

## 五、清理与后续注意

- 构建完成后已 swapoff /swapfile 并删除 8G 交换文件以腾出磁盘；zram（zram1 8G / zram2 16G）保留；旧 www 已由备份归档与发布脚本替换。
- 旧站备份归档：/tmp/opencode/study-wiki-deploy/www-backup-20261217-164711.tar.gz（207M）。
- 后续如需把 4 个静态补充栏目也改为完整 Docusaurus 分片产物，可在更大内存/时间窗口下按 tools/r08_shard_build.py 逐片重建；配置与搜索索引可复用。
