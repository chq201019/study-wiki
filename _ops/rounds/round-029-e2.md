# 第 29 轮 E2（开新内容）记录

分支：`kettu/session-c92b70-expand-new-21`
工作树：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-exp-5c4586e6`
任务：`E2-afe-index`、`E2-bridge-rtd-tc`、`E2-4-20ma`，以及并入本线的 `Q-hardware-index`。

## 1. 交付页面（gate 口径：frontmatter 后非空行）

| 页面 | 行数 | 目标 | mermaid | 表格 | 带语言代码块 | 来源 URL | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/analog-frontend/index.mdx`（不写 id，sidebar_position 0） | 54 | 50～80 | 1 | 2 | 1 | 4 | 74 字 |
| `docs/hardware/analog-frontend/01-bridge-rtd-tc.mdx`（id 与文件名一致） | 338 | 300～420 | 2 | 16 | 15 | 6 | 73 字 |
| `docs/hardware/analog-frontend/02-4-20ma-isolation.mdx`（id 与文件名一致） | 300 | 300～420 | 2 | 15 | 7 | 7 | 73 字 |

三页 frontmatter 都有 title / sidebar_position / description；index 不写 id；正文无半角 `~`、无 `<!-- -->`、无 TODO/占位；admonition 全是 `:::tip[标题]` / `:::warning[标题]` / `:::danger[标题]` 方括号形式。

## 2. 互链

- index → 01、02；→ sensors、adc-calibration、power、pcb、measurement、isolated-power、fieldbus。
- 01 → index（`./`）、02（`./02-4-20ma-isolation`）、sensors、adc-calibration、power、pcb、measurement。
- 02 → index（`./`）、01（`./01-bridge-rtd-tc`）、isolated-power（`../isolated-power/`）、fieldbus、adc-calibration。
- 目录首页一律写 `../xxx/` 或 `./`，不写 `index`。

## 3. 每页写了什么

### index（54 行）

这一栏解决什么问题（称重漂、测温跳、4-20 mA 读不准、小信号被噪声淹没）；信号链五段 mermaid；四种小信号对比表（满量程、源阻抗、主要误差、对应页面）；两页目录与阅读顺序；与 sensors / adc-calibration / power / pcb / measurement / isolated-power / fieldbus 的分工；三条安全边界（热电偶浮空、4-20 mA 高共模、隔离不是可选项）。

### 01-bridge-rtd-tc（338 行）

- 惠斯通电桥：四臂公式推导、灵敏度、非线性 `ΔR/(2R)`、单臂/全桥对比表、2 mV/V 100 kg 算例（10 mV、100 µV/kg、25 µV = 0.25 kg）。
- 恒压/恒流/比例式激励对比表；比例式接法与分压比误差；零点、温漂、假桥。
- RTD：CVD 方程与 IEC 60751 系数（A/B/C）、−200～850 ℃ 阻值表、0.39083 Ω/℃ 与 0.385 Ω/℃ 的区别。
- 两线/三线/四线误差表（0.5 Ω 引线 ≈ 2.6 ℃）；三线两路 IDAC 推导（2²³ → 2²²）；ADS124S08 图 113 与 SBAA275A 的拓扑差异。
- 自热 `ΔT = I²R/E`（E=2.5 / 65 mW/℃）与 100 µA～2 mA 表；ADS124S08 表 45 的 IDAC/分辨率/功耗/RREF 设计值。
- 比例式 `code = 2²³ × RRTD/RREF`；AD7124-8 第 75 页 Pt100 算例（313.71 Ω、156.86 mV、增益 16、5.11 kΩ、2.555 V、顺从 2.93 V、AIN0 2.712 V）。
- 热电偶：Seebeck 原理、J/K/T/E/S 参数表、K 型 39.48 µV/℃；冷端补偿三步法 mermaid 与 SBAA274A 的 24.904 mV + 1.000 mV = 25.904 mV → 623.5 ℃ 算例（直接相加会差 1.5 ℃）；三种冷端测法；偏置与断线（BOCS 0.2/1/10 µA、0x7FFFFF 判据）；增益选择表（128/64/32/16）。
- 仪表放大器 vs PGA：INA333 / AD8422 / ADS124S08 PGA 对比表；增益电阻公式与 10/100/200/1000 的 RG 表；CMRR 折算表（80/100/120/126/150 dB）；噪声量级。
- 滤波：RC 截止频率算例（1 kΩ + 100 nF ≈ 1.59 kHz）、20/25 SPS 同时抑制 50/60 Hz、共模电容匹配。
- 误差预算表（失调 25 µV = 0.25%、温漂、增益、CMRR、参考、ADC 噪声、量化）与 RSS ≈ 0.37%；Python 脚本。
- C 代码两段：桥码值→kg（比例式 + 两点校准）、PT100 电阻→℃（牛顿迭代 CVD）。
- 验证 6 条、常见坑 8 行、下一步、参考资料 6 条。

### 02-4-20ma-isolation（300 行）

- 为什么用电流：0-5 V / 0-20 mA / 4-20 mA 对比表；串联电流处处相等；活零点（4 mA = 0%，0 mA = 断线）。
- 两线/三线/四线对比表；24 V、250 Ω、100 Ω 的 7.0 V 压降/17.0 V 可用电压算例；4 mA 预算表（XTR116 200 µA + MCU + ADC + 传感器 + 余量）；三线/四线接地与地环流表。
- 接收端：100/250/500 Ω 采样电阻表（1-5 V、0.1 W）；高共模两条路（AD8422 过程控制输入 / 低边采样）；24 V 直连 ADC 的警告。
- TIDA-060020 接收端：250 Ω 总负载拆分、R2 = 24.9 Ω、PGA=4、3.5 mA→348.6 mV、23.5 mA→2.34 V、220 mW、<0.05% FSR。
- 发送端：XTR116 `IO = 100 × IIN`、RIN=20 kΩ、0.8-4 V→4-20 mA、7.5-36 V、200 µA、0.05% span、0.003% 非线性、外部 TIP29C；4 mA/20 mA 两点校准。
- 隔离：地环流来源；现场 ADC + ISO7741 数字隔离 mermaid；三种隔离边界表；四种隔离方案对比表；隔离电源功率预算（1.2～1.4 倍经验值、ISO7741 1.5 mA/通道）；5000 V RMS 是测试等级不是工作电压。
- 保护：环路电源选择表；反接/TVS/PPTC/短路表；TVS standoff 与钳位；WAGO 750-482 的 3.6/21/23 mA 阈值；西门子 ET200SP 的 3.8/20.5 mA 迟滞；故障表。
- 精度预算：250 Ω 0.1%、25 ppm/℃、增益 0.1%、失调 25 µV、参考 0.05%，RSS ≈ 0.032 mA（0.16%）；长线与 HART 衰减。
- C 代码两段：码值→mA/百分比（两点校准）、故障判断（3.6/21 进入、3.8/20.5 恢复）；Python 环路电压/功耗预算。
- 验证 6 条、调试流程 7 步、常见坑 8 行、术语表 7 行、下一步、参考资料 7 条。

### Q-hardware-index（并入 E2）

`docs/hardware/index.mdx`：

1. 第 50 行「## 二十个横向专题」→「## 二十一个横向专题」。
2. 第 52 行「下面二十个专题」→「下面二十一个专题」。
3. 第 78 行「这二十个专题」→「这二十一个专题」。
4. 专题表尾（步进电机行之后）新增：

```markdown
| [**模拟前端**](./analog-frontend/) | 惠斯通电桥与激励、RTD 两/三/四线、热电偶冷端补偿、仪表放大器、4-20 mA 环路与隔离 | 称重/测温跳、4-20 mA 读不准、小信号被噪声淹没时 |
```

产物核对：`二十一个横向专题` 1 处、`下面二十一个专题` 1 处、`这二十一个专题` 1 处、`二十个横向专题` 0 处、`十九` 0 处；`| [**` 24 行（3 条芯片主线 + 21 个专题）；build 产物里 `二十一个横向专题` 命中 7 处。

## 4. 来源（11 个去重 URL，`sources` 全部 200）

| 来源 | 用在哪 | 关键章节/表 |
| --- | --- | --- |
| [ADS124S08 SBAS660C](https://www.ti.com/lit/ds/symlink/ads124s08.pdf) | 01、02、index | Features、表 45、图 113、第 10.1.3 节、第 7.5 节 BOCS |
| [AD7124-8 Rev. F](https://www.analog.com/media/en/technical-documentation/data-sheets/AD7124-8.pdf) | 01、index | 第 4 页、第 74～75 页 |
| [INA333](https://www.ti.com/lit/ds/symlink/ina333.pdf) | 01、index | 第 1、5、15 页 |
| [AD8422 Rev. C](https://www.analog.com/media/en/technical-documentation/data-sheets/AD8422.pdf) | 01、02、index | 第 1、3、26 页 |
| [SBAA275A](https://www.ti.com/lit/an/sbaa275a/sbaa275a.pdf) | 01 | 第 2、4～5、7 页 |
| [SBAA274A](https://www.ti.com/lit/an/sbaa274a/sbaa274a.pdf) | 01 | 表 1-1、第 7～10、17 页 |
| [XTR116 SBOS124C](https://www.ti.com/lit/ds/symlink/xtr116.pdf) | 02 | 第 7 页、第 8.1 节 |
| [ISO7741](https://www.ti.com/lit/ds/symlink/iso7741.pdf) | 02 | 第 1 页 |
| [TIDA-060020 TIDUEG0](https://www.ti.com/lit/ug/tidueg0/tidueg0.pdf) | 02 | 第 2.2.2 节、表 1.1 |
| [WAGO 750-482](https://www.wago.com/wagoweb/documentation/750/eng_dat/d07500482_00000001_0en.pdf) | 02 | 技术数据表（3.6～21 mA、23 mA、30 V） |
| [Siemens ET200SP HA](https://cache.industry.siemens.com/dl/files/921/109770921/att_996144/v1/et200sp_ha_ai_di_16_do_16x24vdc_hart_manual_zh-CHS_zh-CHS.pdf) | 02 | 第 C.3 节（3.8/20.5 mA 迟滞） |

注意事项：

- TI 站点用浏览器 UA 才稳定返回 PDF；AD7124-8 首次下载被截断在 1 MiB，`curl -C -` 续传后完整（1,717,460 字节），正文按续传后的完整 PDF 核对。
- Siemens 手册的 PDF 文本层缺中文，阈值 3.6/21/3.8/20.5 是用搜索摘要与页码交叉确认的；正文只引用第 C.3 节的结论，不引用其汉字原文。
- 正文没有写「实测」；C 代码与 Python 代码在本机 clang 23.1.1 / Python 3.11 上编译运行过，输出与正文一致。

## 5. 本机验证（全部 exit 0）

只含本线 4 个任务的临时 round：`%TEMP%\r29afe\e2-round.json`（未入库）。

- `node _ops/pipeline.mjs gate --round <临时 round> --strict` → `gate: 4 页，错误 0，告警 0`。
- `node _ops/pipeline.mjs sources --round <临时 round>` → `sources: 失败 0 / 11`，全部 200。
- `python scripts/check_docid.py` → 757 文件 id 一致。
- `python scripts/check_jsx_safe.py` → 无 JSX 风险。
- `python scripts/check_links.py` → 全部有效。
- `python scripts/check_mdx_all.py` → 757 文件 0 问题。
- `python scripts/check_frontmatter.py` → 757 文件 0 问题。
- `node scripts/check_sidebar.js` → `sidebars.ts OK`（借主工作区 `node_modules` junction，跑完 `rmdir` 删除）。
- `npm run build` → `[SUCCESS]`，exit 0；`build/**/index.html` = 759（上一轮 756，docs 754→757）。
- 三个新路由均产出：`build/docs/hardware/analog-frontend/index.html`、`.../01-bridge-rtd-tc/index.html`、`.../02-4-20ma-isolation/index.html`。
- 产物关键词：index「称重漂」2 处；01「惠斯通电桥」9 处、「INA333」12 处；02「活零点」5 处、「XTR116」16 处；hardware 首页「二十一个横向专题」7 处。
- C 代码：clang 23.1.1 `-std=c11 -Wall -Wextra` 编译运行，桥 100/50/0 kg → 100.000/50.000/0.0000；PT100 18.52/60.2558/100/138.5055/247.092/313.708/390.481 Ω → −200/−100/0/100/400/600/850 ℃；环路 4/12/20 mA → 4.000/12.000/20.000 mA、0/50/100%；故障 3.5→OPEN、3.7 prev OPEN→OPEN、3.9 prev OPEN→OK、21.5→OVER、20.8 prev OVER→OVER、20.3 prev OVER→OK。
- Python：误差预算 RSS = 37.148 µV = 0.371%；环路预算 7.00 V / 17.00 V / 100 mW。

## 6. sidebars.ts 请复核步插入（本步不改）

父栏目 `hardwareSidebar`；位置：「步进电机（3 篇）」之后、「传感器与执行器（4 篇）」之前；label「模拟前端（3 篇）」，`collapsed: true`，`link` 指向 `hardware/analog-frontend/index`。

```ts
{
  type: 'category',
  label: '模拟前端（3 篇）',
  collapsed: true,
  link: {type: 'doc', id: 'hardware/analog-frontend/index'},
  items: [
    'hardware/analog-frontend/index',
    'hardware/analog-frontend/01-bridge-rtd-tc',
    'hardware/analog-frontend/02-4-20ma-isolation',
  ],
},
```

## 7. 给复核/发布

- 本步未发布，未改 `sidebars.ts`，未改其他分支页面，未改 `wiki_state.json`。
- docs 754 → 757；构建页数 756 → 759。
- 线上路径：`/docs/hardware/analog-frontend/`、`.../01-bridge-rtd-tc`、`.../02-4-20ma-isolation`。
- 抽检关键词建议：index「称重漂」或「两页怎么读」；01「惠斯通电桥」或「0x7FFFFF」；02「活零点」或「XTR116」；hardware 首页「二十一个横向专题」或「模拟前端」。
- 本工作树有 `node_modules` junction（跑完已删）；`build/` 与 `.docusaurus/` 仍在，已被 `.gitignore` 忽略。
- 整轮 `gate --round round-029.json` 在本工作树会因 V/E1 页不存在而报错，属分支预期；合并三支后再跑整轮。
