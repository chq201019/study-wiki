# 第 9 轮集中修复记录（对应复核「必须修复项」7 条）

- 修复时间：2026-12-13
- 修复工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 输入：`_ops/rounds/round-009-review.md` 第 7 节「必须修复项」表（7 条）
- 结论：**7 条全部修复**，未放宽任何检查脚本、未删页、未删既有内容
- 改动面：4 个文件，+8 / −6 行

## 逐条对应

| # | 文件:行（修复前） | 问题 | 修复内容 | 状态 |
| --- | --- | --- | --- | --- |
| 1 | `docs/hardware/rf/index.mdx:4` | `description` 写「四页讲清…」，栏目实为 5 页 | 改「五页讲清…」，并补上第 5 页的主题「LoRa 扩频与链路预算」（原描述只列了前 4 页的内容，改计数后仍不完整） | 已修 |
| 2 | `docs/hardware/rf/index.mdx:13-19` | 「怎么读」表只有 4 行，缺 05-lora，栏目首页进不去新页 | 表尾加第 5 行：`5` / `[LoRa 与 LoRaWAN：扩频因子、链路预算与入网](./05-lora)` / `SF 与空中时间、链路预算、SX1262、OTAA 入网与 Class A/B/C` | 已修 |
| 3 | `docs/hardware/index.mdx:50` | 「## 五个横向专题」与实际 6 个不符 | 改「## 六个横向专题」 | 已修 |
| 4 | `docs/hardware/index.mdx:52`、`:63` | 正文两处「五个专题」 | 分别改「下面六个专题」「这六个专题」 | 已修 |
| 5 | `docs/hardware/index.mdx:54-61` | 专题表缺工业现场总线，新栏目在板块首页无入口 | 表尾加一行：`[**工业现场总线**](./fieldbus/)` / `RS-485 差分接线与终端、Modbus 读写、PLC/电表对接` / `做工业采集、或要接现成设备时` | 已修 |
| 6 | `docs/subjects/physics/03-circuits.mdx:129` | `check_jsx_safe.py` exit 1 之一（`$$…$$` 内 `<`） | 数学里的 `<` 改 `\lt`：`E_{\text{测}}\lt E_{\text{真}},\qquad r_{\text{测}}\lt r_{\text{真}}`。KaTeX 把 `\lt` 渲染成同一个关系符，公式语义与排版不变 | 已修 |
| 7 | `docs/subjects/math/01-functions.mdx:161` | `check_jsx_safe.py` exit 1 之二（行内 `$0<x<1$`） | 改 `$0\lt x\lt 1$`，同上 | 已修 |

第 1～5 项即本轮任务单里未执行的 `Q-rf-index` / `Q-hardware-index`（三条写作分支都未认领），修完后新栏目与新页在栏目首页、板块首页都有入口。

## 复验结果（本机，修复后）

### 门禁与来源

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-009.json --strict
→ gate: 13 页，错误 0，告警 1   [exit=0]
```

唯一告警仍是 `docs/hardware/boards/stm/l4.mdx` 的 `description` 164 字（阈值 160）。复核报告已把它列为「非阻断观察，记录即可」，且属全站 13/693 页的基线存量，本步**按要求不动**（改它要动一页本轮已核对过的 V 页 frontmatter，收益只是消一条不阻断的告警，留给后续统一处理）。

### 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `node scripts/check_sidebar.js` | `sidebars.ts OK` |
| `python scripts/check_docid.py` | `所有 id 与文件名一致`（697 文件） |
| `python scripts/check_jsx_safe.py`（全仓 697 文件，不再用默认的「最近 20 个」口径） | `OK: 697 个文件正文无 JSX 风险的 <`（修复前 1～2 处） |
| `python scripts/check_links.py` | `所有相对链接有效`（新增的 `./05-lora`、`./fieldbus/` 均通过） |
| `python scripts/check_mdx_all.py` | `扫描 697 个文件，0 个有问题` |
| `python scripts/check_frontmatter.py` | `扫描 697 个文件，0 处问题` |

### 构建

```
npm run build → [SUCCESS] Generated static files in "build"   [exit=0]
                [postbuild] search-index -> build/assets/search-index.js (22328 KB)
build/**/index.html = 699（复核时为 699，上一轮主仓 695）
```

产物抽验（直接读 `build/` 下的 HTML，不只看退出码）：

| 检查点 | 结果 |
| --- | --- |
| `build/docs/hardware/rf/index.html` 含 `href=/docs/hardware/rf/05-lora` 与「五页讲清」 | 是 |
| `build/docs/hardware/index.html` 含 `href=/docs/hardware/fieldbus/`、「六个横向专题」、「这六个专题」 | 是 |
| `build/docs/hardware/fieldbus/index.html`、`build/docs/hardware/rf/05-lora/index.html` 存在 | 是 |
| 两页数学公式 `katex-error` 计数 | 0 / 0 |
| `03-circuits` 第 66 条 TeX annotation | `E_{\text{测}}\lt E_{\text{真}},\qquad r_{\text{测}}\lt r_{\text{真}}`，KaTeX 正常渲染 |
| `01-functions` 表格单元格 TeX annotation | `0\lt x\lt 1`，KaTeX 正常渲染 |

`\lt` 在 KaTeX 0.16 里是 `<` 的等价别名（本机 `katex.renderToString(..., {throwOnError:true})` 直接验证通过），因此第 6、7 条只改写法、不改公式含义，也不属于「放宽检查」——检查脚本的 `BAD = /<[A-Za-z_=]/` 规则原样未动。

## 未改动的东西（边界声明）

- 未改 `sidebars.ts`（复核步骤已在 `fb06ee1` 补齐）。
- 未改任何被报页面的正文、未删页、未删段落。
- 未改六个检查脚本与 `_ops/pipeline.mjs`。
- `_ops/rounds/round-009.json` 只在 `notes` 追加一条本步说明，任务条目未动。

## 环境事实

- 本 worktree 已有 `node_modules`（复核步骤 `npm ci` 留下的 1339 包），构建可直接跑。
- 跑 git 前仍需清 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 控制台输出中文会乱码（`ɨ�� 697 ���ļ�`），判读以退出码为准。
