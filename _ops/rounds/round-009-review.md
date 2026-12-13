# 第 9 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-13
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`69e0133`（V）、`d4e6651`（E1）、`f696565`（E2），合并后 `45bc9de`
- 结论：**不通过**（内容质量与构建通过；两类遗留项未清，见「必须修复项」）

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-009.json --strict
→ gate: 13 页，错误 0，告警 1     [exit=0]
```

唯一告警：`docs/hardware/boards/stm/l4.mdx` 的 `description` 164 字（阈值 160）。属基线存量（全站 13/693 页同类），不阻断，不计入本轮不通过理由。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-009.json
→ sources: 13 页，51 个 URL；失败 0 / 51     [exit=0]
```

抽查三页单独验链（`sources --page`）：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/boards/esp/esp32-s2.mdx` | 5 | 5/5 200 |
| `docs/hardware/fieldbus/02-modbus.mdx` | 5 | 5/5 200 |
| `docs/course/l1-hardware/03-minimum-system.mdx` | 8 | 8/8 200 |

## 3. 六项固定检查

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | 通过（补 sidebars.ts 后复跑仍 OK） |
| `python scripts/check_docid.py` | 通过，697 个文件 id 与文件名一致 |
| `python scripts/check_jsx_safe.py` | **不通过（exit 1）**：1 处 |
| `python scripts/check_links.py` | 通过 |
| `python scripts/check_mdx_all.py` | 通过，697 个文件 0 问题 |
| `python scripts/check_frontmatter.py` | 通过，697 个文件 0 问题 |

`check_jsx_safe` 明细（全仓扫描恰好 2 处，均为基线存量，`origin/main` 上已存在）：

| 文件:行 | 内容 | 判断 |
| --- | --- | --- |
| `docs/subjects/physics/03-circuits.mdx:129` | `E_{\text{测}}<E_{\text{真}},\qquad r_{\text{测}}<r_{\text{真}}` | 在 `$$...$$` 内，未被 MDX 当 JSX；检查脚本按启发式报出 |
| `docs/subjects/math/01-functions.mdx:161` | 表格单元格 `$0<x<1$`（正 / 递增） | 在行内 `$...$` 内，同上 |

这两处不是本轮引入（两文件最后一次改动是 `f9f0ba4`，本轮 diff 未触碰），也不影响构建（见第 4 节，构建使用同一份源码）。**但固定检查要求退出码 0**，不消除就永远是红的；且该脚本无参运行时扫「最近修改的 20 个文件」，在新检出工作区里由 mtime 决定扫到哪些文件，结果不稳定。

## 4. 构建

```
npm ci                                    → added 1339 packages
npm run build                             → [SUCCESS] Generated static files in "build"   [exit=0]
                                            [postbuild] search-index -> build/assets/search-index.js (22327 KB)
```

| 指标 | 本轮 | 上一轮 |
| --- | --- | --- |
| `build/**/index.html` | **699** | 695（主仓 round-8 产物） |
| 新增 4 页是否产出 | `build/docs/hardware/fieldbus/index.html`、`.../01-rs485/index.html`、`.../02-modbus/index.html`、`build/docs/hardware/rf/05-lora/index.html` 均存在 | — |

页数 699 ≥ 695，构建通过。

## 5. sidebars.ts（本步职责内已补齐）

按 E2 交付说明改 `sidebars.ts`（commit `fb06ee1`）：

1. 「射频与天线（4 篇）」→「射频与天线（5 篇）」，`items` 末尾加 `'hardware/rf/05-lora'`；
2. 在射频分类之后插入「工业现场总线（3 篇）」分类（`link` + `index` / `01-rs485` / `02-modbus`）。

四个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/boards/esp/esp32-s2.mdx`（V） | 894 | 0（V 线不要求） | 370 | bash/c/text | 5 条 | 通过 |
| `docs/hardware/fieldbus/02-modbus.mdx`（E2） | 306 | 2 | 96 | c/mermaid/python/text | 5 条 | 通过 |
| `docs/course/l1-hardware/03-minimum-system.mdx`（E1） | 244 | 1 | 70 | bash/c/mermaid/text | 8 条 | 通过 |

逐项核对（数字是否指得到「型号 + 文档 + 章节/表号」）：

- **ESP32-S2 位宽口径**：description、特征表、外设表、RTC/数字控制器对照表、避坑表、自测清单共 10 余处统一为「12 位 0～4095，13 位仅 chip revision v0.0」，并各注 DS v1.9 4.2.2.1 / TRM v1.3 32.1 注 / 32.2.3.2 `Vdata = Vref/4095 × data` / Revision History v1.7 与 PCN20240602；第 349～359 行有专门的「13 位还是 12 位」取舍表。与第 2 步结论一致。
- **Modbus 例子可验算**：正文 `01 03 00 00 00 02 → C4 0B`、`01 03 00 00 00 0A → C5 CD`。按 CRC-16/MODBUS（初值 0xFFFF、多项式 0xA001、低字节先发）独立复算，结果完全一致；125 寄存器 / 253 字节 / 1968 线圈等上限均对齐 V1.1b3 §6。
- **最小系统算例可复算**：`t = RC·ln4 ≈ 1.386 RC`，10 kΩ/1 µF → 13.9 ms、0.1 µF → 1.39 ms、C ≥ 3.6 nF 下限，三组数字自洽；晶振 `CL = C1·C4/(C1+C4) + Cstray`，CL=10 pF、Cstray=3 pF → 14 pF 也对得上。每个数字后面都跟了 Checklist / AVR042 / DS5319 的章节名。
- 三页均无「实测」式无据断言（`esp32-s2` 中 2 处「实测」为基线存量措辞，一处为代码注释里的经验值、一处为「以自己板子的实测数据为准」的方法表述）。

## 7. 必须修复项（交「集中修复」）

| # | 文件:行 | 问题 | 怎么修 |
| --- | --- | --- | --- |
| 1 | `docs/hardware/rf/index.mdx:4` | `description` 仍写「四页讲清…」，栏目实为 5 页 | 改「五页」 |
| 2 | `docs/hardware/rf/index.mdx:13-18` | 「怎么读」表只有 4 行，缺 05-lora，读者从栏目首页进不去新页 | 表尾加第 5 行，三列依次为 `5`、`[LoRa 与 LoRaWAN：扩频因子、链路预算与入网](./05-lora)`、`SF 与空中时间、链路预算、SX1262、OTAA 入网与 Class A/B/C` |
| 3 | `docs/hardware/index.mdx:50` | 「## 五个横向专题」与实际 6 个不符 | 改「六个横向专题」 |
| 4 | `docs/hardware/index.mdx:52`、`:63` | 正文两处「五个专题」 | 改「六个专题」 |
| 5 | `docs/hardware/index.mdx:54-60` | 专题表缺工业现场总线一行，新栏目在板块首页没有任何入口 | 表尾加一行，三列依次为 `[**工业现场总线**](./fieldbus/)`、`RS-485 差分接线与终端、Modbus 读写、PLC/电表对接`、`做工业采集、或要接现成设备时` |
| 6 | `docs/subjects/physics/03-circuits.mdx:129` | `check_jsx_safe.py` exit 1 之一 | 数学里的 `<` 改 `\lt`（KaTeX 等价渲染）：`E_{\text{测}}\lt E_{\text{真}},\qquad r_{\text{测}}\lt r_{\text{真}}` |
| 7 | `docs/subjects/math/01-functions.mdx:161` | `check_jsx_safe.py` exit 1 之二 | `$0<x<1$` → `$0\lt x\lt 1$` |

第 1～5 项属本轮任务单里未执行的 Q-rf-index / Q-hardware-index 两条任务（三条写作分支都未认领，主仓 `D:\项目\study_wiki` 也未做）。它们不影响构建，但违反本轮 E2 验收的「侧边栏、栏目首页、上下页互链齐全」：新栏目与新页在栏目首页 / 板块首页都查不到，读者只能靠侧边栏硬找。第 6～7 项不是本轮引入，但不修则固定检查永远红。

## 8. 非阻断观察（记录，不要求改）

- `l4.mdx` 的 `description` 164 字超 160（基线存量）。要消掉这条告警只需压到 160 字以内，语义不变。
- E1 三页非空行数为 244 / 236 / 242，写作分支报的是含空行的 338 / 311 / 320。验收硬线是「≥200 行」，三页均过；若按「目标 280 行非空」的口径则偏短，建议后续轮次补，不作为本轮阻断项。
- 本轮 diff 另含 `docs/hardware/power/05-power-integrity.mdx`、`06-protection.mdx`、`docs/reference/index.mdx` 的链接文案同步（改标题后跟着改 label），每处 2 行，无实质内容变更，不构成越界。

---

# 第 9 轮复检（第 2 次，集中修复后）

- 复检时间：2026-12-13
- 复检对象：`4e8bc01`（集中修复，第 1 次不通过后的修复提交）
- 结论：**通过**

## R1. 7 条必须修复项逐条核销

| # | 位置 | 修复内容 | 核销 |
| --- | --- | --- | --- |
| 1 | `docs/hardware/rf/index.mdx:4` | description「四页」→「五页」，并补第 5 页主题「LoRa 扩频与链路预算」 | 是 |
| 2 | `docs/hardware/rf/index.mdx:19` | 「怎么读」表加第 5 行指向 `./05-lora` | 是 |
| 3 | `docs/hardware/index.mdx:50` | 「五个横向专题」→「六个横向专题」 | 是 |
| 4 | `docs/hardware/index.mdx:52`、`:64` | 正文两处「五个专题」→「六个」 | 是 |
| 5 | `docs/hardware/index.mdx:61` | 专题表加「工业现场总线」行指向 `./fieldbus/` | 是 |
| 6 | `docs/subjects/physics/03-circuits.mdx:129` | 两处 `<` → `\lt` | 是 |
| 7 | `docs/subjects/math/01-functions.mdx:161` | `$0<x<1$` → `$0\lt x\lt 1$` | 是 |

改动面核对：`git show --numstat 4e8bc01` 为 docs 侧 +8/−6（4/3、2/1、1/1、1/1），与交付说明一致；`git diff --diff-filter=DR d73e5fd..HEAD` 为空（无删页、无改名）；`git diff --stat d73e5fd..HEAD -- scripts/` 为空（未放宽任何检查脚本）。

## R2. 门禁与来源

```
gate --round round-009.json --strict → 13 页，错误 0，告警 1     [exit=0]
sources --round round-009.json       → 51 个 URL，失败 0 / 51   [exit=0]
```

告警仍是 `l4.mdx` description 164 字（基线存量），按第 8 节口径不动。

## R3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK |
| `check_docid.py` | 697 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参口径 20 个文件）；全仓 697 文件复算 **0 处**（修复前 1～2 处） |
| `check_links.py` | 所有相对链接有效（新增 `./05-lora`、`./fieldbus/` 通过） |
| `check_mdx_all.py` | 697 文件 0 问题 |
| `check_frontmatter.py` | 697 文件 0 问题 |

## R4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 699（上一轮主仓 695；本轮 +4 页，与第 1 次复检持平）
```

产物直读核对（Docusaurus 输出为无引号属性，按 `href=/docs/...` 匹配）：

| 产物 | 命中 |
| --- | --- |
| `build/docs/hardware/rf/index.html` | `href=/docs/hardware/rf/05-lora` ×2（侧边栏 + 目录表）；「五页」×2 |
| `build/docs/hardware/index.html` | `href=/docs/hardware/fieldbus/` ×2（侧边栏 + 专题表）；「六个」×9 |
| `build/docs/subjects/math/01-functions/index.html` | `katex-error` 0；MathML 输出 `<mo>&lt;</mo>`，annotation `0\lt x\lt 1` |
| `build/docs/subjects/physics/03-circuits/index.html` | `katex-error` 0；`&lt;` 4 处（含改动的两个关系符） |

`\lt` 在 KaTeX 里是 `<` 的等价写法，MathML 与视觉输出都是小于号，公式含义未变。

## R5. 复检结论

第 1 次不通过的两类原因均已消除：Q-rf-index / Q-hardware-index 补齐后，新栏目与 05-lora 在侧边栏、栏目首页、板块首页三处都有入口；`check_jsx_safe` 在无参与全仓两种口径下都是 0。门禁 0 错误、来源 51/51、六项检查全过、构建 699 页不减，**通过**，可进入发布上线。

