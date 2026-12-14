# 第 22 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`dd80c84`（V）、`95de7e5`（E1）、`8fe8d77`（E2），合并后 `857f900`；基线 `0d0da98`（第 18 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成。

## 0. 合并冲突处理（结构性冲突，第二次）

这次合的是 E2 分支（前几轮多是 verify 最后合）。`_ops/rounds/round-022.json` 两边结构不同：

- HEAD（已含 V）：`notes` 收尾后接 `verify` 对象（260 条断言、17 处改正、1 处降级、1 处补注），但 `verify.notes` 数组未收尾；
- 入站（E2）：`notes` 里一条发布提醒，后接 `e2_result`（3 页统计、7 条来源、`q_result`、`verification`），`e2_result.notes` 未收尾。

重建成：`notes`（选页 7 条 + 发布提醒 + V 完成）、`verify`（完整）、`e2_result`（完整），顺序按先 verify 后 e2_result（JSON 键顺序不影响语义）。

校验：`json.loads` 通过；`round=22`、`tasks=11`、`notes=9`、`verify.assertions=260`、`verify.fixes=17`、`e2_result.pages=3`、`e2_result.notes=4` 全在。

过程里重建脚本有两处错，都在提交前被 `json.loads` 挡下来并修掉：① 在已带逗号的「发布提醒」后又补了一个逗号，出现 `,,`；② 关 `verify` 时多补了一个 `}`。最终文件通过校验才提交，坏 JSON 没有进合并提交。

## 0.1 三条写作分支这次都在

`expand-existing-14`（`000fff0`）、`verify-14`（`e7c4cbc`）在复核开始前已合入，`expand-new-14` 正由 Kettu 合入（本步解的冲突就是它），补合后三支齐全，不需要像 17/18/19/21 轮那样手工 merge 分支。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-022.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-022.json
→ sources: 11 页，55 个 URL；失败 0 / 55     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/software/architecture/01-layers.mdx` | 7 | 7/7 200（含 esp-mqtt 的 `mqtt_client.h`，本轮 V 新增） |
| `docs/hardware/linux/tcp-ip.mdx` | 6 | 6/6 200（RFC 9293、man7 的 tcp/ss/listen、kernel.org 的 `tcp.h`） |
| `docs/hardware/isolated-power/01-flyback.mdx` | 6 | 6/6 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补隔离电源栏目后复跑仍 OK） |
| `check_docid.py` | 736 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 736 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 736 文件 0 问题 |
| `check_frontmatter.py` | 736 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 738（第 21 轮 735，+3；验收预期 ≥738）
docs 下 .mdx = 736（733 → 736）
```

三个新页均产出：`build/docs/hardware/isolated-power/{index,01-flyback,02-isolation-safety}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「音频编解码器（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「隔离电源（3 篇）」。doc id 按 note 原文并先核对 frontmatter（`01-flyback` / `02-isolation-safety`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/software/architecture/01-layers.mdx`（V） | 374 | 1 | 47 | c/cmake/kconfig/mermaid/yaml | 7 条 | 通过 |
| `docs/hardware/linux/tcp-ip.mdx`（E1） | 292 | 1 | 93 | bash/c/mermaid/text | 6 条 | 通过 |
| `docs/hardware/isolated-power/01-flyback.mdx`（E2） | 368 | 2 | 97 | mermaid/python/text | 6 条 | 通过 |

逐项核对：

- **反激变压器的算例能复算**（5 V/1 A、EF25、Ae=0.40 cm²、lg=0.015 in）：`Np = √(Lp·lg/(μ0·Ae))` 用 1.52 mH、0.381 mm、0.40 cm² 代入得 107.3，取 107 匝；次级 `107×5.6/100.2 = 5.98 → 6 匝`、辅助 `107×15.6/100.2 = 16.7 → 17 匝`；`Bmax = Lp·Ipk/Ae` 用 0.250 A 得约 884 G（88 mT），对 100 °C 下饱和磁密 300 mT 以上的铁氧体留有余量；回头用 `Lp = μ0·Np²·Ae/lg` 验算得 1.51 mH，与目标 1.52 mH 一致。取整后还验算了匝比 17.83、反射电压 99.9 V、占空比 0.499 的偏差（0.3%），这正是不该「把 107.4 直接当 107」的理由。
- **TCP/IP 页**：6 条来源里有 RFC 9293（TCP 现行标准）、man7 的 tcp(7)/listen(2)/ss(8) 与内核 `tcp.h`、ip-sysctl，全是可核的原文；93 行表格覆盖状态机与 sysctl 项。
- **架构分层页**：7 条来源（ESP-IDF build-system/hardware-abstraction/host-apps、Zephyr modules、QP/C、Unity、以及本轮新增的 esp-mqtt `mqtt_client.h`）全部 200。
- E1 三页非空 292 / 297 / 297，落在「目标 280～340」内；E2 三页 66 / 368 / 397，符合 300～420 口径。

## 7. Q 任务：连续第七轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 分支里一并改好：标题「十六个横向专题」、两处正文、专题表尾加「隔离电源 `./isolated-power/`」。产物里 `href=/docs/hardware/isolated-power/` 2 处、「十六个横向专题」7 处、「隔离电源」3 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
