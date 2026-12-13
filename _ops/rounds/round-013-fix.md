# 第 13 轮集中修复记录（对应复核「未通过项」1 条 Q 任务）

- 修复时间：2026-12-14
- 修复工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 输入：`_ops/rounds/round-013-review.md` 第 7 节「未通过项：Q-hardware-index 未执行（连续第五轮）」
- 结论：**1 条已修**（本轮任务单唯一 Q 任务），未放宽任何检查脚本、未删页、未删既有内容
- 改动面：1 个文件（`docs/hardware/index.mdx`），+4 / −3 行

## 逐条对应

| # | 文件:行（修复前） | 问题 | 修复内容 | 状态 |
| --- | --- | --- | --- | --- |
| 1 | `docs/hardware/index.mdx:50` | 标题写「八个横向专题」，实际已有 9 个 | 改「## 九个横向专题」 | 已修 |
| 2 | `docs/hardware/index.mdx:52` | 「下面八个专题不问芯片型号…」 | 改「下面九个专题…」 | 已修 |
| 3 | `docs/hardware/index.mdx:63` 之后 | 专题表 8 行，缺 BMS，新栏目在板块首页无入口 | 表尾加一行：`[**电池管理与 BMS**](./bms/)` / `保护板与 MOS、电量计与 SOC 误差、被动/主动均衡、多节串联的安全边界` / `做电池供电产品、要算续航或做多节电池包时` | 已修 |
| 4 | `docs/hardware/index.mdx:66` | 「这八个专题是『做产品』的知识…」 | 改「这九个专题…」 | 已修 |

表格行文案取自 `round-013.json` 的 `Q-hardware-index` focus 原文，未另写。其余段落（三大方向、四层、学习路径、必备三件事、下一步）一行未动；未碰 `sidebars.ts`（复核步骤已补「电池管理与 BMS（3 篇）」分类）与 BMS 三页。

## 复验结果（本机，修复后）

### 门禁与来源

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-013.json --strict
→ gate: 11 页，错误 0，告警 0          [exit=0]

node _ops/pipeline.mjs sources --round _ops/rounds/round-013.json
→ sources: 11 页，38 个 URL；失败 0 / 38   [exit=0]
```

本步只加站内链接（`./bms/`），没有新增外链；仍整轮复跑确认无回归。

### 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | `sidebars.ts OK` |
| `python scripts/check_docid.py` | 709 文件 id 与文件名一致 |
| `python scripts/check_jsx_safe.py`（全仓 709 文件口径，不用默认「最近 20 个」） | OK，0 处 |
| `python scripts/check_links.py` | 所有相对链接有效（新增的 `./bms/` 通过） |
| `python scripts/check_mdx_all.py` | 扫描 709 文件，0 个有问题 |
| `python scripts/check_frontmatter.py` | 扫描 709 文件，0 处问题 |

### 构建

```
npm run build → [SUCCESS] Generated static files in "build"   [exit=0]
[postbuild] search-index -> build/assets/search-index.js (23489 KB)
```

- `build/**/index.html` = **711**，与复核时持平（第 12 轮 708，本轮 +3 页），未因本次修复回退。
- 产物直读 `build/docs/hardware/index.html`：`/docs/hardware/bms/` 命中 2 处（正文表格 1 + 侧边栏 1）、`电池管理与 BMS` 3 处、`九个横向专题` 7 处（标题 + 目录锚点）、`这九个专题` 1 处。
- BMS 栏目首页产物在：`build/docs/hardware/bms/index.html`。

### 改动面

```
docs/hardware/index.mdx | 7 ++++---
1 file changed, 4 insertions(+), 3 deletions(-)
```

## 关于「连续第五轮」

本步只修本轮已报出的页面问题，不改工作流结构。复核报告第 7 节与第 8 节已指出根因：Q 任务在工作流里没有执行步骤，三条写作分支都不含 `docs/hardware/index.mdx`，E2 还在 `e2_result.notes` 里明确把它留给「Q 线」。建议下轮选页时把 Q 任务的 `path` 并入 E2 分支执行，或让 E2 验收包含板块首页那一行；否则第 14 轮会继续重演。

## 环境事实（下游会用到）

- 本 worktree 有 `node_modules`，`npm run build` 可直接跑（本次约 4 分钟）。
- 跑 git 前仍需清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 构建与来源日志写在 `_ops/rounds/*.log`（被 `.gitignore` 忽略，未入库）。
- 控制台中文输出会乱码，判读以退出码与产物直读为准。
