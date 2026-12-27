# 结构与工具链说明（第 2 层 · R01 · 基座与快速上手）

> 本文件由「并行-结构与工具链」分支产出，对应 `docs/本轮批次规划（第2层·R01·20倍基线）.md` 第六节 E01–E50（50 项可核验改动）。
> 工作目录：`/root/project/study-wiki-worktrees/kettu-studywiki-wiki-stu-04bb4267`（git 分支 `kettu/studywiki-wiki-studychennetdpdnsorg-build-structure`）；线上站点源码目录：`/opt/study-wiki/app`。
> 全部操作在本机完成，未跨主机、未推送 Gitea/GitHub、未运行全量 `npm run build`、未覆盖 `/opt/study-wiki/www`、未 reload nginx、未改 `/admin/` 反代。
> 只改 E 负责范围：`/opt/study-wiki/app/{sidebars.ts,docusaurus.config.ts}`、`scripts/r01_structure.js`、`scripts/gen_homepage_nav_r01.js`、`static/data/**`、六栏目首页导航块；以及工作区 `tools/`、`data/`、`docs/`、`README.md`。未写入 A/B/C/D 正文，未触碰九科目录。

## 一、本层 R01 结构与工具链总览

| 指标 | 结果 |
| --- | ---: |
| R01 内容单元（A+B+C+D，按真实文件重算） | **11,690**（计划 11,690；下限 8,100） |
| A 软硬件 wiki | 6,720（新写 4,690 + 深化 2,030：原位 669 + 独立深化 1,361） |
| B 完整 Rust 教程 | 820 节（另 30 个导航索引页不计入） |
| C 多平台硬件速查表 | 3,330 张（9 平台组 + 10 个平台索引页） |
| D AI 辅助开发 | 820 页（新写 420 + 深化 400，既有 4 页保留 URL） |
| 知识点/要点（索引统计） | **98,448**（A 47,040 + B 4,920 + C 39,960 + D 6,528；≥40,500 下限） |
| 站点可构建内容单元 | 11,689（唯一排除项：`docs/hardware/boards/_交接文档.md`，见第五节问题 2） |
| 工具链更新 | **50 项**（导航 10 / 索引搜索 11 / 链接校验 12 / 构建部署 8 / 文档台账 9） |
| 九科零改动 | 7,852 个文件，`tree_sha256=8fb985ff…b57d` 与基线一致，R01 起始后 0 文件修改 |
| 全量 `npm run build` / 推送 / 部署 | **未执行**（按 PROJECT.md 留到第 2 层 R20） |

## 二、50 项工具链逐项落地证据（E01–E50）

### A. 导航与入口（E01–E10，10 项）

1. **E01 六栏目 R01 入口与子批次分组**：`/opt/study-wiki/app/sidebars.ts` 在 `softwareSidebar`/`hardwareSidebar`/`espSidebar`/`othersSidebar`/`referenceSidebar` 接入 `...buildR01ColumnSidebar('<column>')`；`scripts/r01_structure.js` 动态扫描六个栏目下真实 `r01-*` 与 `*-deepen` 目录，按 HW-01–10、SW-01–09、CR-01–10、CH-01–07、RF-01–08、QS-01–07 共 51 个子批次生成中文分组（每目录再分独立深化页），目录/文档缺失返回空数组不报错；实测侧栏共 11,823 个唯一 doc id，缺失 0、跨侧栏重复 0。
2. **E02 新建 `rustTutorialSidebar`**：`scripts/r01_structure.js::buildRustTutorialSidebar()` 生成总入口 `software/rust/index`、`正式章节 C01–C24（820 节）`、`专题 X-01–X-05（190 节）`、以及指向 `/docs/software/rust-embedded/` 的互链；24 章与 5 专题均为带章节索引 `link` 的折叠 category；侧栏 850 个 doc 项（820 正文 + 30 索引）。
3. **E03 扩展 `referenceSidebar` 平台速查表**：`buildPlatformCheatsheetItems()` 挂接 `docs/cheatsheets/platforms/index.md` 与 9 个平台分组（esp32 450 / stm32 700 / rp2040-rp2350 250 / nrf 250 / avr 300 / mcs51 250 / msp430 250 / linux-sbc 500 / cross-platform 380），实测 3,340 个平台 doc 项（3,330 张表 + 10 索引页），分组计数由文件实时计算。
4. **E04 扩展 `aiSidebar`**：`buildAiSidebar()` 挂接既有 4 页（保留原 URL）+ `R01 模块 D01–D20（816 页）` 20 个模块分组（D01 208 文件 + 顶部 2 页 = 210，D02 228+2 = 230，D03/D04 各 30，其余各 20），实测 820 个 doc 项；模块目录不存在时安全跳过。
5. **E05 顶部导航 Rust 教程入口**：`docusaurus.config.ts` navbar 新增顶层 `{to:'/docs/software/rust/', label:'Rust 教程'}`，并在「软件编程」下拉与 footer「软件编程」加入 Rust 教程链接。
6. **E06 顶部导航 AI 辅助开发下拉**：`aiSidebar` 顶层入口升级为下拉：`模块总览`（`ai-coding/index`）、`D01 工具选型`（动态取 d01 目录首篇）、`D02 提示工程`（动态取 d02 目录首篇）、`全部 AI 模块（D01–D20）`（`docSidebar: aiSidebar`）；缺失目录时回退到 `/docs/ai-coding/`，不产生死链。
7. **E07 六栏目首页 R01 导航块**：`scripts/gen_homepage_nav_r01.js` 幂等写入/刷新 `docs/{hardware,software,course,chips,reference,quickstart}/index.mdx` 末尾 `{/* r01-nav-start */} … {/* r01-nav-end */}` 块：列 51 个子批次首篇链接与篇数（reference 首页额外有 `../cheatsheets/platforms/index.md` 多平台速查表入口），AI 入口正文由 D 负责，E 只校验链接挂接。
8. **E08 Rust 入口挂接导航与搜索**：`software/rust/index` 与 24 章索引、5 专题索引已挂入 `rustTutorialSidebar` 与 navbar/footer；搜索配置 `indexDocs: true`、`docsRouteBasePath: ['docs']` 覆盖 `/docs/software/rust/**`；docs 插件按真实 `.md`/`.mdx` 自动索引（subject 之外无 ignore）。
9. **E09 平台速查表入口**：`docs/cheatsheets/platforms/index.md` 与 9 平台索引页经 `buildPlatformCheatsheetItems()` 挂入 `referenceSidebar`（category link + items），顶部「速查表」下拉动态加入「多平台硬件速查表（R01）」，navbar footer「资源」同样动态加入；`reference/index.mdx` R01 导航块链接平台总索引。
10. **E10 页脚/跨栏目跳转**：`docusaurus.config.ts` footer 增加 Rust 教程（软件编程）、完整教程/快速上手（其他专栏）、平台速查表（资源，存在时）；六栏目首页导航块底部增加「跨栏目与专题入口」行，覆盖 A↔C↔reference↔quickstart↔hardware↔chips↔course↔software↔AI 入口；`docs/software/rust/index.mdx` 与 `rust-embedded/index.mdx` 互链（B 已实现，经侧栏 navbar 强化）。

### B. 索引与搜索（E11–E21，11 项）

11. **E11 `data/index.json` schema v3**：由 `tools/gen_r01_index.py` 动态生成；新增 `branches.A/B/C/D`（真实计数、新写/深化、逐栏目 51 子批次、Rust 24 章+5 专题、C 9 平台组×表型、D 20 模块）、`counts`、`tags.filters`、`duplicates`、`entry_shards`、`nine_subjects`；实际计数 11,690 / 98,448 点 / 3,330 表。
12. **E12 `data/nav.json`**：包含 `top_nav`（六栏目/Rust/AI/平台）、`columns`（六栏目与 51 子批次首篇）、`rust`（C01–C24 + X-01–X-05 章节/专题树）、`ai`（D01–D20 模块树）、`platforms`（9 组）、`cross_links`、`search`、`entry_shards`。
13. **E13 本地搜索配置核验**：`docusaurus.config.ts` 原 `@easyops-cn/docusaurus-search-local` 仅默认英文分词；本轮设置 `language: ['zh','en']`、`zhUserDictPath: require.resolve('./static/data/zh-user-dict.txt')`（1,858 字节，含 ESP32/STM32/RP2040/nRF/AVR/STC/MSP430/RK3568/寄存器/时钟树/Cargo/所有权/提示工程/MCP 等术语）并保持 `indexDocs: true`、`indexPages: true`、`docsRouteBasePath: ['docs']`、`hashed: true`；`postbuild.js` 复制 `search-index.json` → `/assets/search-index.js` 并 gzip 逻辑不变。
14. **E14 关键词抽检**：`tools/search_check_r01.py` 对 24 个中文/型号/工具链关键词做全量正文抽检（如「ESP32-S3 引脚」「Cargo workspace」「STM32H7 RCC」「PIO 状态机」「nRF5340」「ATmega328P fuse」「STC8 ADC」「MSP430 低功耗」「RK3568 设备树」「MCP 工具调用」「提示工程」「知识库 RAG」等），**24/24 有命中、0 零命中**，命中页面示例写入 `tools/search_check_r01.py` JSON 输出（见第五节）。
15. **E15 索引条目数=实际内容页数**：生成器按真实文件统计并与 A/B/C/D 清单交叉：A 6,720 / B 820（+30 导航索引） / C 3,330（+10 平台索引） / D 820（含既有 4 页），合计 **11,690**；索引分片路径存在性 0 缺失、路径重复 0、正文 SHA256 重复 0；`site_build_excluded_units` 明确列出 `_交接文档.md`。
16. **E16 标签/分类规范化过滤**：索引为每条内容补规范化标签 `branch/a|b|c|d`、`round/r01`（只写索引不改正文），保留原标签 `platform/*`、`module/dNN`、`chapter/cNN`、`sheet-type/*`；`index.json.tags.filters` 可按 `round/branch/module/chapter/platform/sheet_type/category` 过滤，并给出全站标签计数；D 分支 `branch/d`、B `branch/b`、C `platform/stm32`+`sheet-type/引脚映射` 等均可筛。
17. **E17 去重字段写入索引**：每条条目含 `path`、`doc_id`、`title`、`body_sha256`、`cjk_chars`、`points`、`code_blocks`；索引 `duplicates` 记录 path/doc_id/title/body_sha256/empty_shell/token_placeholder 计数，本次全为 0。
18. **E18 搜索/索引性能与体积**：条目按 `entries/{hardware,software,course,chips,reference,quickstart,rust,ai-coding,platforms}.json` 9 个分片写入，`index.json` 仅 45,714 字节、`nav.json` 34,371 字节、`manifest.json` 2,507 字节；分片合计约 12.8MB（最大 platforms 4.23MB、hardware 2.18MB、software 1.96MB），支持按需懒加载；生成耗时实测约 54 秒（扫描 19,653 个 Markdown）。
19. **E19 manifest 更新**：`data/manifest.json` 含 `round: R01`、`layer: 2`、`counts`（11,690 内容单元/19,652 站点 docs/3,330 表/8,360 长文/98,448 点）、`branch_status.A/B/C/D`（含 C/D 状态）、`navigation`（Rust 章/专题、AI 模块、平台组）、`search`、`entry_shards`、`validator_version: r01-structure-v1`、`generated_at`、`generation_seconds` 与 `deploy_note`。
20. **E20 生成脚本兼容新目录**：`tools/gen_r01_index.py` 对 `r01-*`/`*-deepen`/原位深化 frontmatter、`software/rust/cNN-*`/`r01-*`、`cheatsheets/platforms/<9平台>/**`、`ai-coding/dNN-*` 全部按目录/文件动态发现并计数，不硬编码数量；`docs/cheatsheets/platforms/r01-manifest.json` 不参与 docs 路由，生成器只读 `.md/.mdx` 并跳过 JSON。
21. **E21 搜索/索引一致性校验扩展**：`tools/search_check_r01.py` 校验 9 分片计数一致、content_units=11,690=四分支合计、路径存在、SHA256 无重复、Rust C01–C24/X-01–X-05 树完整无空章、AI D01–D20 无空模块、平台 9 组无空组且合计 3,330、搜索配置 zh+en+词典存在，自动接入 R01。

### C. 链接与内容校验（E22–E33，12 项）

22. **E22 新校验器 `tools/check_r01_content.py`**：按分支检查 frontmatter 必填：A（title/description/tags 含 round/r01/category/round/updated/sources）、B（另 edition/toolchain/chapter/section）、C（另 platform/sheet_type/sources）、D（另 sources，工具/模型主题要求 verified_at）；结果：A 6,720 / B 820 / C 3,330 / D 820 全部 0 缺失。
23. **E23 Rust 单节校验**：B 820 节逐条检查 ≥6 个「要点 N」、中文 ≥2,500（最小 2,630）、≥2 个代码/命令围栏（最小 2）、含「练习」、edition/toolchain/chapter/section/sources 齐全；30 个索引页只检导航基本字段；结果 0 错误。
24. **E24 速查表校验**：C 3,330 张逐条检查 12 个连续编号要点（最小 12）、含表格/代码片段、sources 非空、platform/sheet_type 字段与 9 平台分组一致；10 个索引页只要求 title（导航页不计表）；结果 0 错误。
25. **E25 AI 页校验**：D 820 页中文均 ≥2,000（最小 3,204）、sources 非空、verified_at 覆盖工具/模型/价格/许可类页面、含实战示例/模板/清单/检查关键词；结果 0 错误。
26. **E26 深化页校验**：A 深化 2,030 篇（原位 669 + 独立深化 1,361）均含 `deepened_in: 第2层R01`；原位深化页均含「第 2 层 R01 深化说明」块（缺失 0），独立深化页正文含「深化」说明；原位深化保留原路径/URL（索引 route 由 doc id 现路径推导，未改既有路径）；独立深化页与原页双向互链由 A 分支校验通过（1,361/1,361）。
27. **E27 重复/空壳检测**：全量 11,690 单元 path/doc_id/标题/正文 SHA256 全量比对全部 0 重复、中文字符 <200 的空壳页 0；索引保留重复检测字段供 step 5/6 复核。
28. **E28 相对链接/锚点/图片校验**：`check_r01_content.py` 对 A/B/C/D 全部文件 + 六首页共 11,736 个文件、67,689 条 Markdown 链接/图片解析：相对 `.md/.mdx`、相对无扩展名、`/docs/` 路由、站内静态资源均校验，断链 0；锚点（含显式 `{#id}` 与中文标题 slug 近似）候选未命中 0；图片 88 张全部可定位。
29. **E29 跨栏目链接比例**：A 6,720 篇中 6,720 篇含至少 1 条其他六栏目链接（100%，≥2,016 / 30% 下限），跨栏目链接合计 20,610 条；Rust/AI/C/reference 入口互链已静态校验解析。
30. **E30 九科零改动校验**：`data/nine-subjects-baseline.json` 记录 `docs/subjects/**` 与九科 `docs/cheatsheets/{chinese,math,english,physics,chemistry,biology,history,geography,politics,topics}/**` + `cheatsheets/index.md` 共 7,852 文件 SHA256 与 mtime；`tree_sha256=8fb985ffd5f7a9a538ac2a014aa389b4364eae0f8116ab41518dbe391739b57d` 与基线一致，2026-12-16 00:00 +0800 后修改文件 0。
31. **E31 数据手册/来源字段检查**：A 中涉引脚/寄存器/电气/时序/错误码页面 sources 全部非空（0 缺失）；B/C/D sources 均为必填且实测 0 缺失；索引每条保留 title/description/tags/路径便于回溯。
32. **E32 代码/命令示例抽检**：`tools/check_r01_code_samples.py` 从 B 内容页抽取 36 块含 `fn main` 且不依赖嵌入式外部 crate 的 Rust 示例，用本机 `rustc 1.85.0`（edition 2024）逐块编译 **36/36 通过**；从 A/D 抽取 Python 12 块（`ast.parse` 12/12）、Shell 12 块（`bash -n` 12/12），合计 60 块全部通过、失败 0。
33. **E33 独立复核抽样**：`tools/review_sample_r01.py` 生成确定性分层抽样清单 `data/r01-review-sample.json`：总体 11,690 → 抽样 **1,170 页**（10%），其中高风险页 **827 页**（≥200）；`docs/独立复核记录（第2层·R01）.md` 已填程序化全量初检结果与人工抽检模板，待独立复核步骤签字。

### D. 构建与部署准备（E34–E41，8 项）

34. **E34 环境检查**：`tools/deploy_dry_run_r01.py` 实测 MemTotal 8.0G / MemAvailable ≈5.5G、SwapTotal 8.0G（`/swapfile` 已启用 8G）、根分区剩余约 14G；未运行全量 `npm run build`（遵守 PROJECT.md 约 2 小时/峰值 7.1G+5.4G swap 约定）。
35. **E35 增量/静态编译校验**：`cd /opt/study-wiki/app && npm run typecheck` 通过（TypeScript ~6.0.2）；`node tools/check_sidebars_r01.js /opt/study-wiki/app` 用 TypeScript 转译加载 `sidebars.ts` 与 `docusaurus.config.ts`，校验所有侧栏 doc id 存在、无跨侧栏重复、Rust/AI 下拉/平台入口/搜索配置齐全；`node pre_mdx.mjs` 对六首页 + 30 个 Rust 索引页编译 **36/36 通过**；`.md` 走 `markdown.format: 'detect'` CommonMark。
36. **E36 链接/资源/manifest 检查**：全量静态链接校验 67,689 条 0 断链；`data/*.json` 全部 `json.load` 通过、分片条目路径 0 缺失；`check_sidebars_r01.js` 校验首页导航标记与关键入口；静态数据可由 `/opt/study-wiki/app/static/data/` 直接作为站点资源访问（`/data/index.json`、`/data/nav.json`、`/data/manifest.json`、`/data/entries/*.json`、`/data/zh-user-dict.txt`）。
37. **E37 静态资源检查**：内容图片链接 88 张全部解析；站点静态资源 `static/data/zh-user-dict.txt` 存在且非空（1,858 字节），无新增缺失图片/附件；`static/data` 未包含内部基线大文件（仅工作区 `data/` 留档）。
38. **E38 发布前检查清单**：新增 `docs/发布前检查清单（第2层·R01）.md`，含线上源码/产物路径、备份命令样例、构建/发布/验证命令、R01 新增路径清单、回滚预案、swap/磁盘/内存要求与不执行项说明。
39. **E39 发布 dry-run**：`tools/deploy_dry_run_r01.py` 只检查 `/opt/study-wiki/publish.sh`、`precompress.sh` 存在且 `sh -n` 通过，备份目录可写，现有备份归档可读；明确 `executed_publish: false`，未覆盖 www、未 reload nginx、未改 `/admin/`。
40. **E40 回滚预案与备份校验**：清单中写明 `tar czf /tmp/opencode/study-wiki-deploy/www-backup-<时间>.tar.gz -C /opt/study-wiki www` 备份命令、`tar tzf` 可读性校验与解包回滚 + 预压缩 + nginx reload 步骤；dry-run 确认旧备份 `www-backup-20261215-220039.tar.gz` 可读、当前 www 773M。
41. **E41 资源/耗时评估**：写入 `docs/发布前检查清单（第2层·R01）.md` 第六节与 `data/manifest.json`：源码 docs 169M、Markdown 19,653 个、可构建页面约 19,651；新增内容文件约 11,057 个；估算 R20 全量构建 5~7 小时、峰值内存 8~10G + 8G swap，建议构建前确认 swap/磁盘/内存；本轮增量校验总耗时约 2–4 分钟。

### E. 文档与台账（E42–E50，9 项）

42. **E42 批次规划归档**：`docs/本轮批次规划（第2层·R01·20倍基线）.md` 已在当前分支（提交 `54feefe7`）。
43. **E43 分支 A 清单校验**：`docs/分支A-软硬件wiki路径清单（第2层·R01）.txt`（6,720 行 + 表头）与 A 产出清单存在（A 分支提交 `aff81cb7`）；E 按真实文件重算六栏目/51 子批次与 A 清单一致。
44. **E44 分支 B 清单校验**：`docs/分支B-Rust教程产出清单（第2层·R01）.md` 存在（B 分支提交 `a367970a`）；E 重算 820 节 + 30 索引页、C01–C24/X-01–X-05 计数一致。
45. **E45 分支 C 清单校验**：C 分支落盘 `docs/cheatsheets/platforms/r01-manifest.json`（`branch=C`、`round=R01`、`total_sheets=3330`、`total_points=39960`、`navigation_index_pages=10`、9 groups）；E 重算 9 平台组计数与表型分布一致；产出清单模板与校验规则见 `docs/分支E-产出清单模板与校验说明（第2层·R01）.md`（不覆盖 C 分支自己的产出清单文件）。
46. **E46 分支 D 清单校验**：D 分支已提交 `分支D-AI辅助开发产出清单（第2层·R01）.md` + 路径清单（提交 `f4d25e49`）；E 重算 820 = 420 新写 + 400 深化（既有 4 页原位 + 396 独立深化）、D01–D20 分布一致。
47. **E47 结构与工具链说明**：本文件 `docs/结构与工具链说明（第2层·R01）.md`，逐项记录 E01–E50 落地证据、命令与校验输出、问题闭环与交给 step 6 的注意项。
48. **E48 进度台账**：`docs/进度台账.md` 追加「第 2 层（20 轮）」章节与 R01 待计轮行；已完成循环仍为 **0 / 20**，由 step 6 复核后计轮，不把未计轮写成已完成。
49. **E49 独立复核记录模板**：`docs/独立复核记录（第2层·R01）.md` 含抽样范围/高风险清单/程序化初检结果/人工抽检待填表/签字栏；抽样清单 `data/r01-review-sample.json`（1,170 页，高风险 827）。
50. **E50 README 更新**：`README.md` 顶部新增「第 2 层（20 倍基线 · R01）导航、结构与工具链」章节：五分支配额（11,690 单元 / 98,448 点 / 3,330 表 / 50 项工具链）、侧栏/顶部导航/搜索/索引结构、目录结构、8 条校验命令与 R20 构建发布约定；旧第 1 层静态站点说明保留为历史资料；未写任何令牌/密钥。

## 三、实际修改 / 新增文件清单

### 线上站点源码（`/opt/study-wiki/app`）

| 文件 | 操作 | 说明 |
| --- | --- | --- |
| `sidebars.ts` | 修改 | 引入 R01 结构辅助；六栏目挂接 R01 分组；新增 `rustTutorialSidebar`；扩展 `aiSidebar`（D01–D20）；`referenceSidebar` 加入多平台速查表 + RF R01；`softwareSidebar` 加入 Rust/AI 入口 |
| `docusaurus.config.ts` | 修改 | 搜索 `language: ['zh','en']` + 中文用户词典；顶部导航 Rust 教程顶层入口/软件下拉；AI 下拉（总览/D01/D02/全部模块）；速查表下拉（含平台速查表）；footer 跨栏目入口 |
| `scripts/r01_structure.js` | 新增 | 动态侧栏/导航辅助（目录缺失安全、计数实时推导） |
| `scripts/gen_homepage_nav_r01.js` | 新增 | 六栏目首页 R01 导航块幂等生成器 |
| `scripts/check_sidebars_r01.js` 等 7 个校验/生成脚本 | 新增（镜像自工作区 `tools/`） | 站点源码侧可直接运行结构校验 |
| `static/data/zh-user-dict.txt` | 新增 | jieba 中文搜索用户词典（1,858 字节） |
| `static/data/{index.json,nav.json,manifest.json}` + `static/data/entries/*.json` | 新增/更新 | 站点可访问的索引、导航、manifest 与 9 个索引分片（约 12.8MB） |
| `docs/{hardware,software,course,chips,reference,quickstart}/index.mdx` | 追加导航块 | 仅追加 `{/* r01-nav-start */} … {/* r01-nav-end */}` 导航块，原正文完整保留 |

### 工作区（本分支提交）

| 文件 | 说明 |
| --- | --- |
| `tools/r01_structure.js`、`tools/gen_homepage_nav_r01.js` | 与站点脚本同源副本 |
| `tools/gen_r01_index.py` | 索引/nav/manifest/分片生成器（动态扫描，不硬编码数量） |
| `tools/check_sidebars_r01.js` | 侧栏/导航/搜索配置静态校验（TypeScript 转译加载） |
| `tools/check_r01_content.py` | 内容/frontmatter/去重/链接/锚点/九科零改动校验器 |
| `tools/search_check_r01.py` | 索引一致性与 24 关键词搜索抽检 |
| `tools/check_r01_code_samples.py` | Rust 36 + Python 12 + Shell 12 代码抽检 |
| `tools/review_sample_r01.py` | 确定性 10% 独立复核抽样器 |
| `tools/deploy_dry_run_r01.py` | 发布 dry-run/备份校验（不执行发布） |
| `data/index.json`、`data/nav.json`、`data/manifest.json`、`data/entries/*.json` | R01 真实索引与分片（11,690 单元，单位点 98,448） |
| `data/zh-user-dict.txt`、`data/nine-subjects-baseline.json`、`data/r01-review-sample.json` | 搜索词典、九科只读快照、独立复核抽样清单 |
| `docs/结构与工具链说明（第2层·R01）.md` | 本文档 |
| `docs/分支E-产出清单模板与校验说明（第2层·R01）.md` | A/B/C/D 清单模板 + 实际盘点校验 |
| `docs/独立复核记录（第2层·R01）.md` | 独立复核模板 + 程序化全量初检结果 |
| `docs/发布前检查清单（第2层·R01）.md` | E37–E41 发布检查、回滚预案与资源评估 |
| `docs/进度台账.md` | 追加第 2 层章节与 R01 待计轮行（0/20） |
| `README.md` | 顶部新增第 2 层导航/目录/校验命令/五分支配额说明 |

## 四、校验命令与最终结果（本机实测）

| 校验 | 命令 | 结果 |
| --- | --- | --- |
| 索引生成 | `python3 tools/gen_r01_index.py --docs /opt/study-wiki/app/docs --out data` | 通过；内容单元 11,690（A 6720/B 820/C 3330/D 820），点 98,448；重复/空壳/占位 0；耗时约 54s |
| 侧栏/导航/搜索配置 | `node tools/check_sidebars_r01.js /opt/study-wiki/app` | 通过；13 个侧栏、唯一 doc id 11,823、缺失 0、跨侧栏重复 0；navbar/搜索配置/六首页标记齐全 |
| TypeScript 类型检查 | `cd /opt/study-wiki/app && npm run typecheck` | 通过（exit 0） |
| 内容/链接/九科 | `python3 tools/check_r01_content.py --docs /opt/study-wiki/app/docs --app /opt/study-wiki/app --data data --json-out /tmp/opencode/check_r01_content.json` | **通过，0 错误 0 警告**；11,736 文件、67,689 链接/图片断链 0；A 最小中文 2,771/要点 7、B 2,630/6/代码块 2、C 要点 12、D 3,204；跨栏目 6,720/6,720（100%）；九科 7,852 文件基线一致、0 修改 |
| 搜索/索引一致性 | `python3 tools/search_check_r01.py --docs /opt/study-wiki/app/docs --app /opt/study-wiki/app --data data --json-out /tmp/opencode/search_check_r01.json` | **通过，0 错误 0 警告**；9 分片一致、Rust 24 章+5 专题、AI 20 模块、平台 9 组 3330；搜索 zh+en+词典；24/24 关键词有命中、0 零命中 |
| 代码示例抽样 | `python3 tools/check_r01_code_samples.py --docs /opt/study-wiki/app/docs --json-out /tmp/opencode/check_r01_code_samples.json` | **通过**；Rust 36/36（rustc 1.85.0 edition 2024）、Python 12/12、Shell 12/12 |
| MDX 解析抽检 | `cd /opt/study-wiki/app && node pre_mdx.mjs …`（六首页 + 30 Rust 索引页） | **36/36 通过** |
| 独立复核抽样 | `python3 tools/review_sample_r01.py --docs /opt/study-wiki/app/docs --json-out data/r01-review-sample.json` | 通过；总体 11,690，抽样 1,170（10%），高风险 827；`meets_ratio=true` |
| 发布 dry-run | `python3 tools/deploy_dry_run_r01.py --json-out /tmp/opencode/deploy_dry_run.json` | 通过；publish/precompress 语法通过、备份目录可写、旧备份可读、8G swap 启用；未执行发布 |

## 五、发现的问题与闭环记录

1. **首页导航块 MDX 注释语法**：初版导航块标记使用 HTML 注释 `<!-- r01-nav-start -->`，`node pre_mdx.mjs` 对 6 个 `.mdx` 首页报 `Unexpected character ! before name`；改为 MDX 注释 `{/* r01-nav-start */}` 并清理重复旧块后，MDX 抽检 36/36 通过（结构校验脚本同步检查 `r01-nav-start`）。
2. **`_交接文档.md` 被 Docusaurus 默认排除**：A 清单含 `docs/hardware/boards/_交接文档.md`（既有内部交接文档原位深化 1 篇）；Docusaurus docs 插件 `GlobExcludeDefault` 含 `**/_*.{md,mdx}`，该文件不会生成公开路由。保留其内部性质、不主动公开；索引 `counts.content_units=11,690` 与清单勾稽、`counts.site_build_excluded_units` 单列 1 篇（可构建内容单元 11,689），报告与清单模板均说明。
3. **搜索默认英文分词**：原配置未设置 `language`，`@easyops-cn/docusaurus-search-local` 默认 `['en']`，中文只能整段匹配；已改 `language: ['zh','en']` 并新增 jieba 用户词典 `static/data/zh-user-dict.txt`，搜索检查确认词典路径存在且 24 个中文/型号关键词全量正文命中。
4. **C 平台索引页 frontmatter 口径**：C 分支 10 个平台索引页只含 `title/sidebar_label`（导航页不计入 3,330 张表），初版校验器按内容页要求 round/tags/description 报 30 条误报；已调整校验规则对平台导航索引只要求 `title`，3,330 张速查表仍按完整规范校验（0 错误）。
5. **校验器侧栏重复计数口径**：`check_sidebars_r01.js` 初版把「category link 指向 index + items 首项同 index」的既有 Docusaurus 惯例计为 74 个重复；改为按 sidebar 内去重、仅拦截跨 sidebar 重复后为 0，未修改既有侧栏结构。
6. **关键词占位误判**：生成的重复/占位检查曾把 B 的「格式化占位符与精度」标题误判为占位页；规则收窄为 `TODO/待补充/待填写/占位页/placeholder page` 后 `token_placeholder_count=0`。
7. **Rust 工具链路径**：本机 `rustc 1.85.0` 安装在 `/tmp/opencode/rustup/toolchains/1.85.0-x86_64-unknown-linux-gnu/bin/rustc`，不在默认 PATH；代码抽检脚本自动探测该路径（支持 `--rustc` 指定），36 块示例编译全部通过。
8. **并行分支目录动态接入**：C/D 内容在 E 执行期间落盘；`scripts/r01_structure.js` 按目录动态扫描（缺失安全），最终一次索引/侧栏/校验均在 C/D 落盘后重跑，C 3330 张与 D 820 页全部纳入侧栏、索引与搜索。
9. **并发落盘最后重跑**：所有校验在最终落盘后重跑；`search_check_r01.py` / `check_r01_content.py` 最终输出均为 0 错误 0 警告；`data/` 与 `/opt/study-wiki/app/static/data/` 已同步最终版本。

## 六、交给 step 6（汇总复核并计轮）的注意项

1. **R01 待计轮**：`docs/进度台账.md` 第 2 层节仍为 0/20，R01 行状态「⏳ 待 step 6 汇总复核并计轮」；step 6 复核通过后改为 1/20 与 ✅。
2. **数量口径**：A 6,720 + B 820 + C 3,330 + D 820 = **11,690**；长文 8,360 ≥ 8,100 保守下限；速查表 3,330 ≥ 3,300；知识点/要点索引统计 **98,448** ≥ 40,500；E 50 项 ≥ 45。
3. **可构建单元**：站点可构建 11,689（排除 `_交接文档.md` 1 篇内部文档）；若复核要求严格 11,690 均可访问，可由内容/汇总步骤决定是否将该内部文档重命名为公开页，但 E 不越界改 A 正文/文件名。
4. **文件同步**：`/opt/study-wiki/app` 已含最终 `sidebars.ts`、`docusaurus.config.ts`、`scripts/r01_structure.js`、`scripts/gen_homepage_nav_r01.js`、`static/data/**`、六首页导航块；工作区 `data/` 与 `app/static/data/` 内容一致（除工作区独有 `nine-subjects-baseline.json`、`r01-review-sample.json`）。
5. **R01 不构建/不推送/不部署**：已遵守；全量 `npm run build`、备份 www、发布、Gitea/GitHub 推送按 `PROJECT.md` 留到第 2 层满 20 轮后执行；构建前确认 8G swap 启用，预计耗时显著长于上一版 2 小时。
6. **独立复核**：`docs/独立复核记录（第2层·R01）.md` 已含程序化全量初检与 1,170 页抽样清单（高风险 827），人工/独立抽检表待 step 5/6 填写签字。
