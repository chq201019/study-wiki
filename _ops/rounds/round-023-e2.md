# 第 23 轮 E2 交付说明（EMC 测试与整改）

分支 `kettu/session-c92b70-expand-new-15`，工作区 `D:\项目\study_wiki-worktrees\kettu-session-c92b70-exp-a0e80b81`。
本线只做 round-023.json 里分给 E2 的 3 个新页与 Q-hardware-index；**没有碰 sidebars.ts**，没有删页，没有改 V/E1 的页面。

## 一、交付页面（行数 = gate 口径，frontmatter 之后的非空行）

| 页面 | 行数 | 目标 | mermaid | 表格 | 带语言代码块 | 唯一来源 | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/emc-testing/index.mdx`（不写 id，sidebar_position 0） | 64 | 50～80 | 1 | 2 | 1 | 3 | 71 字 |
| `docs/hardware/emc-testing/01-precompliance.mdx`（id: 01-precompliance） | 315 | 300～420 | 1 | 15 | 6 | 7 | 89 字 |
| `docs/hardware/emc-testing/02-fix-cases.mdx`（id: 02-fix-cases） | 314 | 300～420 | 1 | 12 | 10 | 7 | 74 字 |

三页 id 与文件名一致（index 按站内口径不写 id）；正文无半角 `~`、无 TODO/占位、无 `<!-- -->`；admonition 全为 `:::tip/warning/danger[标题]`。
互链：index → 两篇正文；01 → `./`（index）、`./02-fix-cases`、`../pcb/05-emc-basics`、`../power/06-protection`、`../measurement/`、`../isolated-power/`；02 → `./`、`./01-precompliance`、`../pcb/05-emc-basics`、`../power/06-protection`、`../isolated-power/`。均经 gate 与 check_links 验证存在。

## 二、Q-hardware-index（`docs/hardware/index.mdx`）

- 第 50 行「## 十六个横向专题」→「## 十七个横向专题」；
- 第 52 行「下面十六个专题」→「下面十七个专题」；
- 第 75 行「这十六个专题」→「这十七个专题」；
- 专题表尾（隔离电源行之后）新增：
  `| [**EMC 测试**](./emc-testing/) | 预兼容布置（暗室/LISN/近场）、IEC 61000-4 各测试项、读报告与整改案例 | 送检不过、想提前摸底或不知道从哪改时 |`
- 其余段落未动。

## 三、sidebars.ts（留给复核步骤统一改，本步不动）

hardwareSidebar 在「隔离电源（3 篇）」分类之后、「传感器与执行器（4 篇）」之前插入：

```ts
{
  type: 'category',
  label: 'EMC 测试与整改（3 篇）',
  collapsed: true,
  link: {type: 'doc', id: 'hardware/emc-testing/index'},
  items: [
    'hardware/emc-testing/index',
    'hardware/emc-testing/01-precompliance',
    'hardware/emc-testing/02-fix-cases',
  ],
},
```

## 四、内容要点

### 1) index（栏目首页）

送检不过的四个典型问题；预兼容 vs 正式认证对照表（场地、设备、布置、结论、花费）；七项测试地图（标准、频段/等级、去哪页）；两页读法；与 pcb/05、rf/04、power/06、measurement、isolated-power 的分工；高压与 ESD 安全边界；3 条来源。

### 2) 01-precompliance（测试布置与标准）

- 预兼容的两个天生短板：场地没有 NSA 校验、天线电缆没校准，只能做相对比较。
- 辐射发射：测量链路 mermaid；参数表（10 m/3 m、10.5 dB 外推、天线 1～4 m 与 1～2 m、转台 0～360 度、双极化、120 kHz/1 MHz、PK→QP、bilog/喇叭、0.8 m 台面）；CISPR 32 Class A/B 限值表（30～230 MHz 与 230～1000 MHz，3 m/10 m 四列）；1 GHz 以上 PK/AVG 限值表；线缆与辅助设备；六步预扫流程。
- 传导发射：LISN 的四件事、50 µH/50 Ω 与 CISPR 25 的 5 µH、0.1 µF 耦合电容与 1 kΩ 放电电阻、9 kHz 带宽与 QP/AVG、CM/DM 拆分公式。
- 抗扰度：IEC 61000-4-2/4-4/4-5/4-3/4-6 五项总表；ESD 参数表（150 pF、330 Ω、50 MΩ、0.7～1.0 ns、30/60 ns、8 kV 接触/15 kV 空气、HCP 1.6 m × 0.8 m、2 × 470 kΩ、每极性 10 次）；EFT 参数表（5/50 ns、5 kHz、15 ms/300 ms、75 个、10 cm）；浪涌波形与四种耦合电阻（0/10/40/500 Ω → 2/12/42/502 Ω）；辐射/传导抗扰的场强、频段、调制。
- 标准对上产品：CISPR 32、IEC 61000-6-3/6-4、CISPR 25 + UNECE R10、无线模组证书与整机 EMC。
- 设备清单与替代、校准与期间核查；报告 10 个字段的读法与三个快速读法、不确定度与判定规则；测试计划 YAML 模板与测量记录表；两个可运行脚本（限值余量、CM/DM 拆分）及其真实输出；验证表；8 行坑表。

### 3) 02-fix-cases（定位与整改）

- 定位决策树 mermaid；三种定位工具表；定位三原则。
- 案例一（96 MHz/160 MHz 辐射）：1.5 m 排线在 96 MHz 接近半波谐振（λ 3.125 m、λ/2 1.56 m）；160 MHz 同时是 32 MHz 的 5 次谐波与 6.25 ns 振铃谐振；共模扼流 600 Ω@100 MHz 的 16.9 dB 插入损耗估算；RC 缓冲 10 Ω+1 nF（fc 15.9 MHz，160 MHz 约 20 dB）；串阻 33/100/220 Ω 对应 fc 482.3/159.2/72.3 MHz 与 0.5/3.0/7.7 dB；复测表。
- 案例二（500 kHz 传导）：CM 58.9 vs DM 51.6；10 mH + 2×2.2 nF 的 fc 24 kHz、理论 52.8 dB、实测 12 dB 的四个差距；差模 100 µH+0.1 µF 的 fc 50.3 kHz、39.9 dB；Y 电容漏电流 0.318 mA；改法与复测（余量 15.1 dB）。
- 案例三（8 kV ESD）：24.2 A、24.2 A/ns、4.8 mJ；10 nH 走线在 24.2 A/ns 下 242 V 的 L·di/dt；TVS 三条选型硬指标；λ/20 缝隙；STM32 复位原因与看门狗固件代码；复测从 D 类到 B 类。
- 案例四（EFT）：5/50 ns、5 kHz、15 ms/300 ms、75 个、持续 1 分钟；恢复要 10 秒的三个原因；改法表（共模扼流、隔离 485、200 ms 重试落进 285 ms 静默窗口、接收状态机超时、全程可喂狗）；复测。
- 验证表（余量、可复现、无新问题、工况、判定、批量、回归）；8 行误区表；两个可运行脚本（谐波/振铃/串阻、滤波器/漏电流/ESD 能量）及真实输出。

## 五、来源（9 个唯一 URL，全部 200）

| # | 文档 | 支撑什么 |
| --- | --- | --- |
| 1 | TI SDAA168《Passing CISPR 32 Class-B Radiated Emissions...》 | CISPR 32 布置：转台、10 m/3 m、天线 1～4 m 与 1～2 m、双极化、0～360 度；Class A/B 定义；长电缆当天线 |
| 2 | TI SLYY208《An Engineer's Guide to EMI in DC/DC Regulators》 | CISPR 22/32 限值表（3 m/10 m、10.5 dB）、1 GHz 以上 PK/AVG 限值、120 kHz/1 MHz 与检波器、LISN 50 µH/5 µH 与 0.1 µF/1 kΩ/50 Ω、CM/DM 分离、6.25 ns→160 MHz、IEC 61000-6-3/6-4 |
| 3 | TI SLAAET8A《EMC Improvement Guide for MSPM0》 | Table 2-1/2-2 五项抗扰与 CISPR 25/32 发射范围；Table 3-2 的 TVS 20% 余量、600 Ω@100 MHz 共模扼流 |
| 4 | ST AN1709 Rev 5 | ESD 150 pF/330 Ω/50 MΩ、0.7～1.0 ns、30/60 ns、Table 4 等级、Table 5 行为类别；EFT 5/50 ns、5 kHz、15 ms/300 ms、75 个、10 cm |
| 5 | ST AN3353 Doc ID 018527 Rev 1 | 接触优先、level 4 的 8 kV/15 kV、HCP 1.6 m × 0.8 m、2 × 470 kΩ、每极性 10 次 |
| 6 | TI SLYY152《Demystifying surge protection》 | 1.2/50 µs 与 8/20 µs（Table 1）、2 Ω 源阻抗与 0/10/40/500 Ω 耦合（Table 2） |
| 7 | TI SNVA489C | LISN 测量、DM/CM 分解、输入滤波器衰减与转折频率 |
| 8 | TI SZZA009 | 回路面积、时钟与去耦布局 |
| 9 | Espressif Certificates | 模组证书与整机 EMC 的分工实例 |

## 六、本机实测（全部 exit 0）

- 只含本线 4 个任务的临时 round（`%TEMP%\e2-23\round-023-e2.json`，未入库）：
  `node _ops/pipeline.mjs gate --round ... --strict` → 4 页，错误 0，告警 0。
- `node _ops/pipeline.mjs sources --round ...` → 4 页 9 个 URL 全部 200，失败 0/9。
- 六项固定检查：`check_sidebar.js` → sidebars.ts OK；`check_docid.py` → 739 文件 id 一致；`check_jsx_safe.py` 指定 4 文件 0 处；`check_links.py` → 全部有效；`check_mdx_all.py` → 739 文件 0 问题；`check_frontmatter.py` → 739 文件 0 问题。
- `npm run build`：SUCCESS，postbuild 正常；docs 736 → 739，`build/**/index.html` = 741（第 22 轮基线 738，+3）。
- 两个 Python 脚本在 Python 3.11 下逐段运行，页面里的输出是真实输出（含 10.46 dB 换算、CM/DM 拆分、24.2 A/4.8 mJ、52.8 dB 理论值等）。

## 七、给复核步骤

1. sidebars.ts 按第三节插入；插入后复跑 `check_sidebar.js` 与 `npm run build`。
2. 本线只新增 3 页、改 hardware/index.mdx 一个文件；没有改 scripts/、没有放宽任何检查。
3. 整轮 gate 时，V/E1 的页面由各自分支负责；本线 4 页单独 0 错 0 警。
4. 新页线上路径：`/docs/hardware/emc-testing/`、`.../01-precompliance`、`.../02-fix-cases`。
5. 已知全站问题（本步不修）：`docusaurus.config.ts` 只开 `markdown.mermaid`，未注册 `@docusaurus/theme-mermaid`，mermaid 在产物里不渲染；三页的关键结论都有表格/文字版本，不依赖图也能读。
