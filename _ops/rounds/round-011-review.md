# 第 11 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-13
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`30c6ab2`（V）、`edef7d3`（E1）、`238fd6a`（E2），合并后 `c2b5971`；基线 `f91a937`（第 10 轮台账回写，origin/main）
- 结论：**不通过**。11/13 条任务通过；`Q-software-index` 与 `Q-l4-desc` 两条未执行——这是连续第三轮 Q 线无人认领，且本轮 gate 的 1 条告警正是 Q-l4-desc 应该消掉的那条。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-011.json --strict
→ gate: 13 页，错误 0，告警 1     [exit=0]
  docs/hardware/boards/stm/l4.mdx (747 行)
  ! description 偏长（164 字）
```

本轮 acceptance 写明「l4 的 description 告警本轮应由 Q-l4-desc 消掉，目标是 0 告警」。实测 l4 的 description 仍是 164 字、文件本轮未被改动，所以目标未达成。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-011.json
→ sources: 13 页，84 个 URL；失败 0 / 84     [exit=0]
```

ST 站点带浏览器 UA 后均 200；`raspberrypi.com` 文档页 403 的问题已按任务单改用 `datasheets.raspberrypi.com` 的 PDF。抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/boards/mcu/rp2040.mdx` | 6 | 6/6 200 |
| `docs/course/l6-system/usb.mdx` | 6 | 6/6 200 |
| `docs/software/rust-embedded/01-no-std.mdx` | 11 | 11/11 200 |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补嵌入式 Rust 栏目后复跑仍 OK） |
| `check_docid.py` | 703 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 703 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 703 文件 0 问题 |
| `check_frontmatter.py` | 703 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 705（第 10 轮 702，+3 页；与验收预期 ≥705 一致）
```

三个新页均产出：`build/docs/software/rust-embedded/{index,01-no-std,02-embassy}/index.html`。侧边栏在软件板块页里可见（`href=/docs/software/rust-embedded/` 1 处、「嵌入式 Rust」2 处）。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「边缘 AI（2 篇）」之后、`softwareSidebar` 的 `],` 之前插入「嵌入式 Rust（3 篇）」分类（`link` + `index`/`01-no-std`/`02-embassy`）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/boards/mcu/rp2040.mdx`（V） | 659 | 0（V 线不要求） | 274 | asm/c/python/text | 6 条 | 通过 |
| `docs/course/l6-system/usb.mdx`（E1） | 287 | 1 | 86 | bash/c/mermaid/text | 6 条 | 通过 |
| `docs/software/rust-embedded/01-no-std.mdx`（E2） | 308 | 1 | 41 | bash/mermaid/powershell/rust/text/toml | 11 条 | 通过 |

逐项核对：

- **RP2040 规格表逐行带节号**：双核 M0+ 133 MHz（1.2 节）、1.15 V 下 200 MHz（2.15.3 节）、264 KB SRAM 分 6 bank（2.6.2 节）、16 KB ROM 含 UF2 下载器（2.6.1/2.8 节）、无片上 Flash 靠 XIP 最大 16 MB（2.6.3 节）、30 个用户 GPIO + 6 个 QSPI 脚（2.19.1 节）、ADC 通道 0～3 对应 GP26～GP29（4.9 节 + SDK `adc.h`）。`RP2040` 出现 81 次、`Datasheet` 21 次，`## 参考资料` 为真实标题。
- **USB 页**：`USB 2.0` 12 次、`端点` 33 次，6 条来源含 USB-IF 2.0 规范、HID 1.11、defined class codes、TinyUSB、ESP-USB；1 张 mermaid + 86 行表格，满足 E1 的「≥1 mermaid、≥2 表格」。
- **Rust 页**：`no_std` 15 次、`panic` 30 次，代码块语言标注齐全（rust/toml/bash），11 条来源全部是官方文档（rust-embedded book、embedonomicon、docs.rs、probe.rs、rustc platform-support）。

## 7. 未通过项：两条 Q 任务未执行

`git diff f91a937..HEAD` 里没有 `docs/software/index.mdx`，也没有 `docs/hardware/boards/stm/l4.mdx`；`--diff-filter=DR` 为空（无删页改名）；`scripts/` 无改动（未放宽检查）。

### 7.1 `Q-software-index`（`docs/software/index.mdx`）

| 位置 | 现状 | 应为 |
| --- | --- | --- |
| 第 30 行（三条主线表之后、`## 两条横向主线` 之前） | 无 Rust 入口 | 加 `:::tip[第四条线：嵌入式 Rust]` 块，2～3 句说明它是专线（no_std / 所有权 / async），入口 [嵌入式 Rust](./rust-embedded/)，并说明与 C/C++ 的关系（不是替代，先会 C 再学） |
| 第 103～108 行「## 下一步」 | 4 条，无 Rust | 加一条「想用 Rust 写固件 → [嵌入式 Rust](./rust-embedded/)」 |
| 其余 | — | 不动 mermaid、学习路径表与其它段落 |

现状核对：全文 `Rust` 0 处、`./rust-embedded/` 0 处，确认未执行。

### 7.2 `Q-l4-desc`（`docs/hardware/boards/stm/l4.mdx`）

只改 frontmatter 的 `description`，现 164 字（gate 唯一告警，阈值 160），按任务单压到 158 字：

> `80MHz Cortex-M4F，L476RG 是 1MB Flash+128KB SRAM，L452RE 是 512KB+160KB；Stop2 约 1.1µA、带 RTC 1.4µA，LPUART 可在 Stop 唤醒；ADC 原生 12 位靠过采样到 16 位，不是 L4+ 的原生 16 位，无 AES 引擎`

正文一个字不动。改完后 `gate --strict` 应为 0 错 0 警。

## 8. 非阻断观察

- E1 四页非空行 290 / 296 / 286 / 287，全部达到「≥280、目标 280～320」；比第 9、10 轮更实（第 9 轮为 244/236/242）。
- E2 三页非空行 308 / 334，index 62，符合 new_pages 口径。
- 本轮 diff 只含 11 个任务页 + `_ops/rounds` 文件，无越界改动。
- **流程观察**：Q 线已连续三轮（第 9、10、11 轮）在写作阶段无人认领，每次都要靠集中修复补。建议把 Q 任务并进 E2 分支（同属「站点导航/口径一致性」），或给 Q 单列一个执行步骤，否则每轮都要多跑一次「复核 → 不通过 → 修复」。

---

# 第 11 轮复检（第 2 次，集中修复后）

- 复检时间：2026-12-13
- 复检对象：`30d1354`（集中修复，第 1 次不通过后的修复提交）
- 结论：**通过**

## R1. 两条未通过项核销

| 任务 | 位置 | 修复内容 | 核销 |
| --- | --- | --- | --- |
| `Q-software-index` | `docs/software/index.mdx:31-34` | 三条主线表后新增 `:::tip[第四条线：嵌入式 Rust]`，含 `no_std`/所有权/embassy 三件事、入口 `./rust-embedded/`、与 C/C++ 的先后关系 | 是 |
| `Q-software-index` | `docs/software/index.mdx:113` | 「## 下一步」新增「想用 Rust 写固件 → [嵌入式 Rust](./rust-embedded/)」 | 是 |
| `Q-l4-desc` | `docs/hardware/boards/stm/l4.mdx:3` | `description` 164 字 → **158 字**（`Flash 加`→`Flash+`、`512KB 加 160KB`→`512KB+160KB`、`能在 Stop 模式唤醒`→`可在 Stop 唤醒`），事实不变，正文未动 | 是 |

改动面：`git show 30d1354 --name-status` 为 4 个文件（`docs/software/index.mdx`、`docs/hardware/boards/stm/l4.mdx`、`_ops/rounds/round-011-fix.md`、`_ops/rounds/round-011.json`），docs 侧 +7/−1；未碰 `sidebars.ts`、Rust 三页与 V/E1 页；`scripts/` 无改动；`--diff-filter=DR` 为空（无删页改名）。

## R2. 门禁（本轮首次 0 告警）、来源与六项检查

```
gate --round round-011.json --strict → 13 页，错误 0，告警 0     [exit=0]
sources --round round-011.json       → 84 个 URL，失败 0 / 84   [exit=0]
check_sidebar.js  → sidebars.ts OK
check_docid.py    → 703 文件 id 与文件名一致
check_jsx_safe.py → 无参 20 文件 OK；全仓 703 文件复算 0 处
check_links.py    → 所有相对链接有效（新增 ./rust-embedded/ 通过）
check_mdx_all.py  → 703 文件 0 问题
check_frontmatter.py → 703 文件 0 问题
```

l4 的 `description` 实测 158 字（阈值 160），连跑三轮 gate 的历史告警消失。

## R3. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 705（第 10 轮 702，第 1 次复核 705，未回退）
```

产物直读：

| 产物 | 命中 |
| --- | --- |
| `build/docs/software/index.html` | `href=/docs/software/rust-embedded/` 3 处（tip + 下一步 + 侧边栏）、「第四条线：嵌入式 Rust」1 处、「想用 Rust 写固件」1 处 |
| `build/docs/hardware/boards/stm/l4/index.html` | 新 description 已进页面（`512KB+160KB` 2 处、`可在 Stop 唤醒` 2 处、`过采样到 16 位` 3 处） |
| Rust 三页产物 | 3/3 存在 |

## R4. 复检结论

第 1 次不通过的两条 Q 任务已补齐：软件板块首页有 Rust 入口（tip + 下一步）且链接有效，l4 的 description 压到 158 字、gate 首次达到 0 错 0 警。来源 84/84、六项检查全过、构建 705 页未回退，抽查三页结论沿用第 1 次复核（本轮修复未触碰这三页），**通过**，可进入发布上线。

## R5. 遗留流程建议（不阻断）

Q 线连续三轮无人认领的问题未解决，本轮又靠集中修复补。下轮选页时建议把 Q 任务并入 E2 分支或单列步骤。

