# 第 11 轮集中修复记录（对应复核「未通过项」2 条 Q 任务）

- 修复时间：2026-12-13
- 修复工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 输入：`_ops/rounds/round-011-review.md` 第 7 节「未通过项：两条 Q 任务未执行」（`Q-software-index`、`Q-l4-desc`）
- 结论：**2 条已修**，未放宽任何检查脚本、未删页、未删既有内容
- 改动面：2 个文件，+7 / −1 行（`docs/software/index.mdx` +6，`docs/hardware/boards/stm/l4.mdx` 1 行替换）

## 逐条对应

| # | 文件:行 | 问题 | 修复内容 | 状态 |
| --- | --- | --- | --- | --- |
| 1 | `docs/software/index.mdx:31-34` | 板块首页没有嵌入式 Rust 入口（全文 `Rust` 0 处） | 在「三条主线怎么选」表格之后、`## 两条横向主线` 之前加 `:::tip[第四条线：嵌入式 Rust]` 块：说明它是专线（`no_std` / 所有权与借用 / embassy async）、入口 [嵌入式 Rust](./rust-embedded/)、与 C/C++ 是「先会 C 再学」而非替代关系 | 已修 |
| 2 | `docs/software/index.mdx:113` | 「## 下一步」4 条里没有 Rust | 在「想学现代 C++」之后加一条「想用 Rust 写固件 → [嵌入式 Rust](./rust-embedded/)」 | 已修 |
| 3 | `docs/hardware/boards/stm/l4.mdx:3` | frontmatter `description` 164 字，gate 唯一告警（阈值 160） | 按任务单原文压到 158 字：`1MB Flash 加 128KB SRAM` → `1MB Flash+128KB SRAM`、`512KB 加 160KB` → `512KB+160KB`、`LPUART 能在 Stop 模式唤醒` → `LPUART 可在 Stop 唤醒`；事实与正文均未变 | 已修 |

第 1、2 项即本轮未执行的 `Q-software-index`；第 3 项即 `Q-l4-desc`。复核报告第 7.1/7.2 节给的应为内容与任务单 `focus` 一致，本步按原文落盘，未另写文案。

## 未改动的边界

- 未改 `docs/software/index.mdx` 的 mermaid、学习路径表、`## 两条横向主线` 表与其它段落（第 1 项只插 tip 块，第 2 项只加一条列表项）。
- 未改 `docs/hardware/boards/stm/l4.mdx` 正文一个字，只替换 frontmatter `description` 一行。
- 未改 `sidebars.ts`（复核步骤已按 `sidebar_notes` 补「嵌入式 Rust（3 篇）」分类，本步复跑 `check_sidebar.js` 仍 OK）。
- 未改六个检查脚本与 `_ops/pipeline.mjs`；未删除任何页面或内容。

## 复验结果（本机，修复后）

### 门禁与来源

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-011.json --strict
→ gate: 13 页，错误 0，告警 0            [exit=0]
```

修复前是「错误 0、告警 1（l4 description 164 字）」，现在唯一告警已消掉，达到本轮 acceptance 的「0 告警」目标。

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-011.json
→ sources: 13 页，84 个 URL；失败 0 / 84   [exit=0]
```

本步只加了站内链接（`./rust-embedded/`），没有新增外链；仍整轮复跑一遍确认没有回归。

### 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | `sidebars.ts OK` |
| `python scripts/check_docid.py` | 703 文件 id 与文件名一致 |
| `python scripts/check_jsx_safe.py`（全仓 703 文件口径，不用默认「最近 20 个」） | OK，0 处 |
| `python scripts/check_links.py` | 所有相对链接有效（新增的 `./rust-embedded/` 通过） |
| `python scripts/check_mdx_all.py` | 扫描 703 文件，0 个有问题 |
| `python scripts/check_frontmatter.py` | 扫描 703 文件，0 处问题 |

### 构建

```
npm run build → [SUCCESS] Generated static files in "build"   [exit=0]
[postbuild] search-index -> build/assets/search-index.js (22888 KB)
```

- `build/**/index.html` = **705**，与复核时持平（第 10 轮 702，本轮 +3 页），未因本次修复回退。
- 产物直读 `build/docs/software/index.html`：`/docs/software/rust-embedded/` 命中 3 处（正文 tip 1 + 下一步 1 + 侧边栏 1）、`第四条线：嵌入式 Rust` 1 处、`想用 Rust 写固件` 1 处。
- 产物直读 `build/docs/hardware/boards/stm/l4/index.html`：`512KB+160KB`、`LPUART 可在 Stop 唤醒`、`过采样到 16 位` 均在，description 已进页面元数据。

### 改动面

```
docs/hardware/boards/stm/l4.mdx | 2 +-
docs/software/index.mdx         | 6 ++++++
2 files changed, 7 insertions(+), 1 deletion(-)
```

## 环境事实（下游会用到）

- 本 worktree 有 `node_modules`（复核步骤留下），`npm run build` 可直接跑（本次约 4 分钟）。
- 跑 git 前仍需清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 构建与来源日志写在 `_ops/rounds/*.log`（被 `.gitignore` 忽略，未入库）。
- 控制台中文输出会乱码，判读以退出码与产物直读为准。
