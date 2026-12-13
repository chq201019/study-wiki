# 第 14 轮集中修复记录（对应复核「未通过项」1 条 Q 任务 + 1 条流程建议）

- 修复时间：2026-12-14
- 修复工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 输入：`_ops/rounds/round-014-review.md` 第 7 节「未通过项：Q-hardware-index 未执行（连续第六轮）」及其「建议」
- 结论：**页面问题 1 条已修 + 流程规则已落盘**；未放宽任何检查脚本、未删页、未删既有内容
- 改动面：2 个文件，+7 / −4 行（`docs/hardware/index.mdx` +4/−3；`_ops/PIPELINE.md` +3/−1）

## 一、页面：Q-hardware-index

| # | 文件:行（修复前） | 问题 | 修复内容 | 状态 |
| --- | --- | --- | --- | --- |
| 1 | `docs/hardware/index.mdx:50` | 标题写「九个横向专题」，实际已有 10 个 | 改「## 十个横向专题」 | 已修 |
| 2 | `docs/hardware/index.mdx:52` | 「下面九个专题不问芯片型号…」 | 改「下面十个专题…」 | 已修 |
| 3 | `docs/hardware/index.mdx:64` 之后 | 专题表 9 行，缺 CAN 上层协议，新栏目在板块首页无入口 | 表尾加一行：`[**CAN 上层协议**](./canopen-lin/)` / `CANopen 的对象字典与 PDO/SDO/NMT、LIN 的主从调度与帧、伺服/电机/车用设备对接` / `接伺服、电机、电池包或车用设备时` | 已修 |
| 4 | `docs/hardware/index.mdx:67` | 「这九个专题是『做产品』的知识…」 | 改「这十个专题…」 | 已修 |

表格行文案取自 `round-014.json` 的 `Q-hardware-index` focus 原文。其余段落一行未动；未碰 `sidebars.ts`（复核步骤已补「CAN 上层协议」分类）与 canopen-lin 三页。

## 二、流程：把「Q 并入 E2」写进 PIPELINE.md

复核第 7 节的建议原文是「让集中修复步骤在补完本轮页面的同时，把这条规则写进 `_ops/PIPELINE.md` 的阶段 2 或选页说明」。本步按此执行，改两处：

1. **阶段 0 · 选页**，在优先级列表末尾加第 5 条：
   > `Q-*`（站点导航与口径一致性，如板块首页的栏目入口与专题计数）不单独派出写作分支：把它的 `path` 一并写进 E2 分支的任务里（`lane` 仍标 `Q`），并由 E2 验收「板块首页对应栏目行 + 三处计数」。三条写作分支都不含 `docs/hardware/index.mdx`，Q 只登记不分配就必然每轮漏一次（第 9～14 轮已连续六次靠集中修复补）。
2. **阶段 2 · 写作/修订**，在「只改分配给你的文件」之后加一条：
   > `Q-*` 任务若并入 E2：E2 除新页外，必须同时改板块首页（`docs/hardware/index.mdx`）的栏目标题计数与专题表行，并在交付说明里逐条对应；不要把它留给「Q 线」——工作流没有 Q 执行步骤。

`_ops/` 不在站点产物里，这次改动只影响后续轮次的选页/写作约定，不改变线上内容，也不放松任何门禁。

## 复验结果（本机，修复后）

### 门禁与来源

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-014.json --strict
→ gate: 11 页，错误 0，告警 0          [exit=0]

node _ops/pipeline.mjs sources --round _ops/rounds/round-014.json
→ sources: 11 页，64 个 URL；失败 0 / 64   [exit=0]
```

本步只加站内链接（`./canopen-lin/`），没有新增外链；仍整轮复跑确认无回归。

### 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | `sidebars.ts OK` |
| `python scripts/check_docid.py` | 712 文件 id 与文件名一致 |
| `python scripts/check_jsx_safe.py`（全仓 712 文件口径，不用默认「最近 20 个」） | OK，0 处 |
| `python scripts/check_links.py` | 所有相对链接有效（新增的 `./canopen-lin/` 通过） |
| `python scripts/check_mdx_all.py` | 扫描 712 文件，0 个有问题 |
| `python scripts/check_frontmatter.py` | 扫描 712 文件，0 处问题 |

### 构建

```
npm run build → [SUCCESS] Generated static files in "build"   [exit=0]
[postbuild] search-index -> build/assets/search-index.js (23761 KB)
```

- `build/**/index.html` = **714**，与复核时持平（第 13 轮 711，本轮 +3 页），未因本次修复回退。
- 产物直读 `build/docs/hardware/index.html`：`/docs/hardware/canopen-lin/` 命中 2 处（正文表格 1 + 侧边栏 1）、`CAN 上层协议` 3 处、`十个横向专题` 7 处（标题 + 目录锚点）、`这十个专题` 1 处。
- CAN 栏目首页产物在：`build/docs/hardware/canopen-lin/index.html`。

## 环境事实（下游会用到）

- 本 worktree 有 `node_modules`，`npm run build` 可直接跑（本次约 4 分钟）。
- 跑 git 前仍需清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 构建与来源日志写在 `_ops/rounds/*.log`（被 `.gitignore` 忽略，未入库）。
- 控制台中文输出会乱码，判读以退出码与产物直读为准。
