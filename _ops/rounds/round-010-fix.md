# 第 10 轮集中修复记录（对应复核「未通过项」1 条）

- 修复时间：2026-12-13
- 修复工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 输入：`_ops/rounds/round-010-review.md` 第 7 节「未通过项：Q-hardware-index 未执行」
- 结论：**1 条已修**（即本轮任务单第 11 条 `Q-hardware-index`），未放宽任何检查脚本、未删页、未删既有内容
- 改动面：1 个文件（`docs/hardware/index.mdx`），+4 / −3 行

## 复核结论里唯一的未通过项

复核报告 1～6 节全部通过（gate 11 页 0 错 0 告警、sources 56/56 200、六项检查 exit 0、构建 702 页、sidebars.ts 已补齐、抽查三页通过），只有第 11 条任务 `Q-hardware-index` 没有分支执行：

```
git diff 79e2a41..HEAD -- docs/hardware/index.mdx   → 空
```

修复前核对确认：`docs/hardware/index.mdx` 仍是第 9 轮末尾的状态（`## 六个横向专题`、表格 6 行、末行是工业现场总线）。本轮 E2 新增的「测量与仪器」栏目在板块首页没有任何入口，且页面对读者给出的专题数量是错的（6 ≠ 实际 7）。

## 逐条对应

| # | 文件:行（修复前） | 问题 | 修复内容 | 状态 |
| --- | --- | --- | --- | --- |
| 1 | `docs/hardware/index.mdx:50` | 标题写「六个横向专题」，实际已有 7 个 | 改「## 七个横向专题」 | 已修 |
| 2 | `docs/hardware/index.mdx:52` | 「下面六个专题不问芯片型号…」 | 改「下面七个专题…」 | 已修 |
| 3 | `docs/hardware/index.mdx:61` 之后 | 专题表 6 行，缺测量与仪器，新栏目在板块首页无入口 | 表尾加一行：`[**测量与仪器**](./measurement/)` / `示波器带宽与采样率、探头与接地、纹波与上电时序、电流测量与逻辑分析仪` / `要「看见」波形、量功耗、查通信错时` | 已修 |
| 4 | `docs/hardware/index.mdx:64` | 「这六个专题是『做产品』的知识…」 | 改「这七个专题…」 | 已修 |

表格行文案取自本轮任务单 `Q-hardware-index` 的 `focus` 原文，没有另写；三处计数改动只动数字，语义与句子结构未变。其余段落（三大方向、四层、学习路径、必备三件事、下一步）一行未动。

## 复验结果（本机，修复后）

### 门禁与六项检查

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-010.json --strict
→ gate: 11 页，错误 0，告警 0   [exit=0]
```

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | `sidebars.ts OK` |
| `python scripts/check_docid.py` | `所有 id 与文件名一致`（700 文件） |
| `python scripts/check_jsx_safe.py`（全仓 700 文件口径，不用默认的「最近 20 个」） | `OK: 700 个文件正文无 JSX 风险的 <` |
| `python scripts/check_links.py` | `所有相对链接有效`（新增的 `./measurement/` 通过） |
| `python scripts/check_mdx_all.py` | `扫描 700 个文件，0 个有问题` |
| `python scripts/check_frontmatter.py` | `扫描 700 个文件，0 处问题` |

来源复验（本步改动只加了一个站内链接，未新增外链，仍整轮复跑）：

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-010.json
→ sources: 11 页，56 个 URL；失败 0 / 56     [exit=0]
```

### 构建

```
npm run build → [SUCCESS] Generated static files in "build"   [exit=0]
[postbuild] search-index -> build/assets/search-index.js (22647 KB)
```

- `build/**/index.html` = **702**，与复核时持平（第 9 轮 699，本轮 +3 页），未因本次修复回退。
- 产物直读 `build/docs/hardware/index.html`：`七个横向专题` 命中 7 处（标题 + 目录锚点）、`这七个专题` 1 处、`href="/docs/hardware/measurement/"` 2 处（正文表格 1 处 + 侧边栏 1 处），说明板块首页入口已真正进产物。
- 三个新页产物均在：`build/docs/hardware/measurement/{index,01-oscilloscope,02-current-logic}/index.html`。

### 页面自身

- `docs/hardware/index.mdx` 非空行 78（修复前 77，新增表格行 1 行）；三处计数与一处表格行之外无改动，`git diff --stat` 为 1 file changed, 4 insertions(+), 3 deletions(-)。
- 新增 `./measurement/` 指向 `docs/hardware/measurement/index.mdx`，`check_links.py` 已判有效；该目录首页与两篇正文在复核步已存在。

## 未改动的东西（边界声明）

- 未改 `sidebars.ts`（复核步骤已补「测量与仪器（3 篇）」分类，`check_sidebar.js` 复跑 OK）。
- 未改 `docs/hardware/measurement/` 三页、未改四个 V 页与三个 E1 页的正文。
- 未改六个检查脚本与 `_ops/pipeline.mjs`。
- `_ops/rounds/round-010.json` 只在 `notes` 追加一条本步说明，任务条目未动。

## 环境事实

- 本 worktree 有 `node_modules`（复核步骤留下的安装），`npm run build` 可直接跑。
- 跑 git 前仍需清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 控制台中文输出会乱码，判读以退出码为准。
