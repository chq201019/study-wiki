# 第 24 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`344988b`（V）、`d8ff1e0`（E1）、`c3ee105`（E2），合并后 `7e39019`；基线 `522fb30`（第 23 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成；三支写作分支已全部合入，无合并冲突。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-024.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-024.json
→ sources: 11 页，70 个 URL；失败 0 / 70     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/software/cpp/chrono.mdx` | 12 | 12/12 200（含 man7 的 `localtime(3)` 与 POSIX 规范页） |
| `docs/software/cpp/build-03.mdx` | 9 | 9/9 200（GCC Warning/Instrumentation 选项、C++ Core Guidelines） |
| `docs/software/matter-thread/01-thread.mdx` | 12 | 12/12 200（RFC 4944 / 6282、ESP32-C6 数据手册等） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 Matter 栏目后复跑仍 OK） |
| `check_docid.py` | 742 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件） |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 742 文件 0 问题 |
| `check_frontmatter.py` | 742 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 744（第 23 轮 741，+3；验收预期 ≥744）
docs 下 .mdx = 742（739 → 742）
```

三个新页均产出：`build/docs/software/matter-thread/{index,01-thread,02-matter}/index.html`。

## 5. sidebars.ts（本步职责内已补齐，附锚点说明）

按 `sidebar_notes` 插入「Matter 与 Thread（3 篇）」。note 仍写「在嵌入式软件架构之后、嵌入式 Rust 之前」，但实际顺序是 Rust → DSP → 软件架构（第 15 轮把 DSP 加在 Rust 后、第 21 轮把架构加在 DSP 后），两个锚点无法同时满足；以「软件架构之后」为准，放在 `softwareSidebar` 末尾。doc id 按 note 原文并核对 frontmatter（`01-thread` / `02-matter`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/software/cpp/chrono.mdx`（V） | 304 | 1 | 57 | cpp/mermaid | 12 条 | 通过 |
| `docs/software/cpp/build-03.mdx`（E1） | 332 | 1 | 64 | bash/cpp/mermaid/text/yaml | 9 条 | 通过 |
| `docs/software/matter-thread/01-thread.mdx`（E2） | 362 | 2 | 104 | bash/cpp/mermaid/python/text | 24 条 | 通过 |

- **chrono 页**：本轮 V 改的是 `system_clock` 别名位宽与取整方向这类细节，出处为 cppreference 与 POSIX/man7 的 `localtime`；12 条来源全 200。
- **build-03（警告与检测）**：9 条来源为 GCC Warning/Instrumentation 选项与 C++ Core Guidelines，属可核原文。
- **Thread 页**：24 条来源含 RFC 4944（6LoWPAN）、RFC 6282（压缩）、ESP32-C6 数据手册；104 行表格覆盖 mesh 角色、地址与路由。
- E1 三页非空 332 / 323 / 328，E2 三页 72 / 362 / 333，均符合口径。

## 7. Q 任务：软件首页加 Matter/Thread 入口，由 E2 执行

`docs/software/index.mdx` 正文 `./matter-thread/` 链接 2 处；产物 `build/docs/software/index.html` 里 `href=/docs/software/matter-thread/` 3 处（正文入口 + 下一步 + 侧边栏）、「Matter 与 Thread」4 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
