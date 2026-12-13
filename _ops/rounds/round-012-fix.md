# 第 12 轮集中修复记录（对应复核「未通过项」1 条 Q 任务）

- 修复时间：2026-12-13
- 修复工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 输入：`_ops/rounds/round-012-review.md` 第 7 节「未通过项：Q-hardware-index 未执行」
- 结论：**1 条已修**（本轮任务单唯一 Q 任务），未放宽任何检查脚本、未删页、未删既有内容
- 改动面：1 个文件（`docs/hardware/index.mdx`），+4 / −3 行

## 逐条对应

| # | 文件:行（修复前） | 问题 | 修复内容 | 状态 |
| --- | --- | --- | --- | --- |
| 1 | `docs/hardware/index.mdx:50` | 标题写「七个横向专题」，实际已有 8 个 | 改「## 八个横向专题」 | 已修 |
| 2 | `docs/hardware/index.mdx:52` | 「下面七个专题不问芯片型号…」 | 改「下面八个专题…」 | 已修 |
| 3 | `docs/hardware/index.mdx:62` 之后 | 专题表 7 行，缺热设计，新栏目在板块首页无入口 | 表尾加一行：`[**热设计与散热**](./thermal/)` / `结温与热阻、散热器与导热界面材料、PCB 铜箔与过孔散热、温升测量与降额` / `板子发烫、要过高温环境或做密闭外壳时` | 已修 |
| 4 | `docs/hardware/index.mdx:65` | 「这七个专题是『做产品』的知识…」 | 改「这八个专题…」 | 已修 |

表格行文案取自 `round-012.json` 的 `Q-hardware-index` focus 原文，未另写。其余段落（三大方向、四层、学习路径、必备三件事、下一步）一行未动；未碰 `sidebars.ts`（复核步骤已补「热设计与散热（3 篇）」分类）与热设计三页。

## 复验结果（本机，修复后）

### 门禁与来源

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-012.json --strict
→ gate: 11 页，错误 0，告警 0          [exit=0]

node _ops/pipeline.mjs sources --round _ops/rounds/round-012.json
→ sources: 11 页，37 个 URL；失败 0 / 37   [exit=0]
```

本步只加站内链接（`./thermal/`），没有新增外链；仍整轮复跑确认无回归。

### 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | `sidebars.ts OK` |
| `python scripts/check_docid.py` | 706 文件 id 与文件名一致 |
| `python scripts/check_jsx_safe.py`（全仓 706 文件口径，不用默认「最近 20 个」） | OK，0 处 |
| `python scripts/check_links.py` | 所有相对链接有效（新增的 `./thermal/` 通过） |
| `python scripts/check_mdx_all.py` | 扫描 706 文件，0 个有问题 |
| `python scripts/check_frontmatter.py` | 扫描 706 文件，0 处问题 |

### 构建

```
npm run build → [SUCCESS] Generated static files in "build"   [exit=0]
[postbuild] search-index -> build/assets/search-index.js (23217 KB)
```

- `build/**/index.html` = **708**，与复核时持平（第 11 轮 705，本轮 +3 页），未因本次修复回退。
- 产物直读 `build/docs/hardware/index.html`：`/docs/hardware/thermal/` 命中 2 处（正文表格 1 + 侧边栏 1）、`热设计与散热` 3 处、`八个横向专题` 7 处（标题 + 目录锚点）、`这八个专题` 1 处。
- 热设计栏目首页产物在：`build/docs/hardware/thermal/index.html`。

### 改动面

```
docs/hardware/index.mdx | 7 ++++---
1 file changed, 4 insertions(+), 3 deletions(-)
```

## 环境事实（下游会用到）

- 本 worktree 有 `node_modules`，`npm run build` 可直接跑（本次约 4 分钟）。
- 跑 git 前仍需清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 构建与来源日志写在 `_ops/rounds/*.log`（被 `.gitignore` 忽略，未入库）。
- 控制台中文输出会乱码，判读以退出码与产物直读为准。
