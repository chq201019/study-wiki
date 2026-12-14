# 第 23 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`54938a1`（V）、`fd7e1ac`（E1）、`6e7449a`（E2），合并后 `0bc53c5`；基线 `b0d27b4`（第 22 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成；三条写作分支已全部合入，本轮无合并冲突。

## 0. 分支合并与来源抖动（本轮两个环境情况）

**分支**：`expand-existing-15`（`f48947d`）、`expand-new-15`（`ab2fd50`）、`verify-15`（`0bc53c5`）在复核开始前都已合入 HEAD，本轮没有合并冲突，也不需要补合。

**来源校验出现一次网络抖动**：第一次跑 `sources --round` 报「失败 4 / 52」（重跑一次变成 5 / 52），失败的全是 man7.org（`tcp.7`、`listen.2`、`ss.8`、`bpf.2`、`capabilities.7`），状态是 `ERR` 而不是 4xx/5xx。查证：

- 本机 DNS 把 `man7.org` 解析到 `198.18.2.129`（黑洞地址段）与 `2001:2::271`，`Invoke-WebRequest` 直接超时——是本机域名解析/出网的问题；
- 换用另一条抓取通道访问 `https://man7.org/linux/man-pages/man7/tcp.7.html`，返回 **HTTP 200**，页面内容正常（`tcp(7)`，man-pages 6.20）；
- 紧接着连跑三次 `sources --round`，都是 **失败 0 / 52**。

结论：这 5 条链接本身有效，失败是本机 DNS 的瞬时问题，不是内容缺陷，不在本轮修页面。记录在此，供发布时若再遇 `ERR` 时快速判断（先重试 / 换通道验证，不要急着替换 man7 链接）。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-023.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验（复跑三次后）

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-023.json
→ sources: 11 页，52 个 URL；失败 0 / 52     [exit=0]   ×3 次
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/isolated-power/01-flyback.mdx` | 7 | 7/7 200（含本轮新增的 TDK E25/13/7 磁芯手册） |
| `docs/software/cpp/chrono.mdx` | 10 | 10/10 200（cppreference 的 system_clock/steady_clock/TrivialClock、gcc libstdc++ status、google/benchmark） |
| `docs/hardware/emc-testing/01-precompliance.mdx` | 7 | 7/7 200（ST AN1709/AN3353、TI SDAA168/SLAAET8/SLYY208/SLYY152） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 EMC 栏目后复跑仍 OK） |
| `check_docid.py` | 739 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 739 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 739 文件 0 问题 |
| `check_frontmatter.py` | 739 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 741（第 22 轮 738，+3；验收预期 ≥741）
docs 下 .mdx = 739（736 → 739）
```

三个新页均产出：`build/docs/hardware/emc-testing/{index,01-precompliance,02-fix-cases}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「隔离电源（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「EMC 测试与整改（3 篇）」。doc id 按 note 原文并先核对 frontmatter（`01-precompliance` / `02-fix-cases`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/isolated-power/01-flyback.mdx`（V） | 369 | 2 | 97 | mermaid/python/text | 7 条 | 通过 |
| `docs/software/cpp/chrono.mdx`（E1） | 300 | 1 | 57 | cpp/mermaid | 10 条 | 通过 |
| `docs/hardware/emc-testing/01-precompliance.mdx`（E2） | 321 | 1 | 121 | mermaid/python/text/yaml | 15 条 | 通过 |

逐项核对：

- **磁芯数据与假设分得清**：正文写「EF25/E25 的实际 Ae 是 0.525 cm²」，而算例用的是「Ae ≈ 0.40 cm²（示例假设）」，并新增 TDK E 25/13/7 数据手册（Ae = 52.5 mm²、B66208 骨架绕线宽度 9.4 mm）作为窗口校核来源。抽查数据手册页确认 Ae 52.5 mm²、骨架宽度 9.4 mm 与正文一致——「假设值」与「手册值」没有混写，这是上一轮我抽查时认可的做法，本轮继续成立。
- **ESD 等级有出处**：接触放电按 2/4/6/8 kV 分档、空气最高 15 kV，标到 ST AN3353 第 1 节与 AN1709 Table 4；判定类别 A/B/C/D 标到 AN1709 Table 5；还写了「整改目标通常是至少 B 类：允许复位，但要自己站起来」这种可执行的口径。
- **chrono 课**：10 条来源全是标准/实现文档（cppreference 的 clock 与 TrivialClock 要求、gcc libstdc++ 实现状态、google/benchmark），把 `system_clock` 与 `steady_clock` 的取舍讲在 C++20 的 `chrono` 语义上。
- E1 三页非空 300 / 323 / 342（templates-04 略超目标 340，在硬上限 450 内）；E2 三页 69 / 321 / 320，符合口径。

## 7. Q 任务：连续第八轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 分支里一并改好：标题「十七个横向专题」、两处正文、专题表尾加「EMC 测试 `./emc-testing/`」。产物里 `href=/docs/hardware/emc-testing/` 2 处、「十七个横向专题」7 处、「EMC 测试」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
