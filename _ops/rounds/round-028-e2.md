# 第 28 轮 E2 记录：hardware/stepper 三页 + Q-hardware-index

- 分支：`kettu/session-c92b70-expand-new-20`
- 范围：`docs/hardware/stepper/`（新建 3 页）、`docs/hardware/index.mdx`（Q 任务并入 E2）
- 未改：`sidebars.ts`、`docs/course/*`、其他栏目页面、`_ops/rounds/round-028.json`、`_ops/wiki_state.json`
- 依据：`_ops/PIPELINE.md` 阶段 0 第 5 条（Q 并入 E2）与阶段 2（E2 必须同时改板块首页计数与专题表行）

## 1. 交付页面（gate 口径：frontmatter 之后的非空行）

| 页面 | 行数 | 目标 | mermaid | 表格 | 带语言代码块 | 参考资料 URL | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/stepper/index.mdx`（无 id，sidebar_position 0） | 56 | 50～80 | 1 | 2 | 1（mermaid） | 4 | 86 字 |
| `docs/hardware/stepper/01-driver-microstep.mdx`（id: 01-driver-microstep） | 328 | 300～420 | 3 | 14 | 9 | 5 | 99 字 |
| `docs/hardware/stepper/02-motion-stall.mdx`（id: 02-motion-stall） | 301 | 300～420 | 4 | 13 | 9 | 4 | 78 字 |

三页 frontmatter 齐 title / sidebar_position / description；两个正文页 id 与文件名一致；index 不写 id；正文无半角 `~`、无 TODO/占位、无 `<!-- -->`，admonition 用 `:::tip[标题]` / `:::warning[标题]`；站内链接 check_links 全过。

## 2. 每页内容

### index（栏目首页）

- 这一栏解决什么问题：3D 打印丢层、CNC 走偏、云台抖、电机烫、回零差一点，根因是开环位置控制。
- 步进 / 有刷 / 无刷 FOC 三维对比表。
- 最小系统 mermaid：MCU（STEP/DIR）→ 驱动 IC → 电机，含采样电阻与 UART 虚线。
- 两页目录表（01 驱动与细分、02 运动与失步）与阅读顺序。
- 与站内 motor、bldc-esc、motor-driver、power、thermal、measurement 的分工。
- 安全边界：感性负载断电回灌、带电插拔电机线、5 线单极公共端。
- 参考资料 4 条。

### 01-driver-microstep（11 节）

原理部分：两相绕组与两个 H 桥（mermaid）；单极/双极/6 线/8 线接法表；`di/dt = (VM - I×R - V_bemf)/L` 与 24 V / 2 mH / 1.2 Ω 的算例；恒流斩波回路（mermaid）；斩波频率对比表（A4988 固定 30 µs 关断、DRV8825 30 kHz、TMC2209 StealthChop 35.1 kHz、SpreadCycle 由 TOFF 决定）；三种衰减模式（mermaid + 对比表）；混合衰减量级算例（慢衰减 22.5 mA / 快衰减 360 mA @30 µs）；细分正弦、每转脉冲表（200→51200）、MicroPlyer 12 Hz 下限；细分买到了什么/没买到什么；三颗驱动对比表与散热提醒。

电流设定：三个公式表（A4988 `VREF/(8×RS)`、DRV8825 `VREF/(5×RS)`、TMC2209 `(IRUN+1)/32 × VFS/(RS+0.02) × 1/√2`）；四个算例（1.0 A 峰值、2.0 A 满量程、1.64 A / 0.87 A 有效值）；峰值与有效值的 warning；从额定电流反算的 C 代码；设定与测量六步。

Step/Dir：三颗驱动时序表（1 µs / 1.9 µs / 100 ns；200 ns / 650 ns / 20 ns；唤醒 1 ms / 1.7 ms）；1 MHz 定时器半周期翻转的 C 代码；使能/睡眠/复位/故障引脚表。

TMC2209 UART：单线 PDN_UART、8 字节写帧 / 4 字节读请求 / 8 字节答复、CRC8-ATM（poly 0x07）；寄存器表（GCONF、IHOLD_IRUN、TPWMTHRS、TCOOLTHRS、SGTHRS、SG_RESULT、COOLCONF、DRV_STATUS）；CRC 与读写 C 代码；初始化顺序与注释纪律；MRES 在 CHOPCONF（0x6C）里、必须读改写而不能直接写 0x04000000 的 warning（TOFF=0 会关驱动器）。

散热与布局：DRV8825 `P_TOT = 4 × RDS(on) × IOUT(RMS)²` 算例 1.1 W；TMC2209 170 mΩ、1.4 A 时约 1.33 W 与数据手册的散热提醒；布局五条；断电回灌与急停顺序。

验证 7 项、常见坑 8 行、下一步 5 条、参考资料 5 条。

### 02-motion-stall（13 节）

原理部分：矩频曲线（反电势 + 电感，Kt=0.3 N·m/A 在 300 rpm 的 9.4 V 算例）；速度区间表；共振机理与五种缓解手段表；扫频四步；梯形/ S 曲线公式与 255 步、0.15 s、总行程 10000 步 3.27 s 的算例；单步周期表；`need_decel()` 判断；丢步成因表与诊断顺序；启动频率测法；StallGuard4 条件表（StealthChop、速度窗口、低速度限制、共振、电流、更新率）与标定流程；DIAG 与 DRV_STATUS 位定义；无感归零 sequenceDiagram；三种回零方式表（限位、StallGuard、INDEX）；闭环步进取舍表；噪声四来源表。

怎么做：三层固件结构（mermaid）；`isqrt32()` / `step_period_us()`；多轴脉冲的五种做法表；smoothstep 实现与 1.5 倍峰值加速度的推导；两段式归零代码（DIAG 中断 + `home_axis()`）；丢步自检表；示波器三波形。

验证 6 项、常见坑 8 行、下一步 5 条、参考资料 4 条。

## 3. Q-hardware-index 逐条

`docs/hardware/index.mdx`：

1. 第 50 行「## 十九个横向专题」→「## 二十个横向专题」。
2. 第 52 行「下面十九个专题不问芯片型号」→「下面二十个专题不问芯片型号」。
3. 第 78 行「这十九个专题是『做产品』的知识」→「这二十个专题是『做产品』的知识」。
4. 专题表在「无刷电机」行之后新增：

```text
| [**步进电机**](./stepper/) | 两相步进与 H 桥斩波、细分与电流设定、矩频曲线与共振、加减速与失步检测 | 做 3D 打印机、CNC、云台或遇到丢步/发热时 |
```

产物核对：专题表 20 行（`| [**` 共 23 行，前 3 行是 ESP/STM/Linux 三大方向）；「二十」3 处、「十九」0 处；`build/docs/hardware/index.html` 中 `/docs/hardware/stepper/` 与「步进电机」均存在。

## 4. 来源（全部实测 200）

| URL | 用途 |
| --- | --- |
| https://www.allegromicro.com/-/media/files/datasheets/a4988-datasheet.pdf | A4988 Rev.8：35 V / ±2 A / 1/16、`ITripMAX=VREF/(8×RS)`、Table 1 与 Table 2、31.25% 混合衰减、STEP 1 µs / setup 200 ns、tOFF 30 µs、RθJA 32 °C/W、TSD 165 °C |
| https://www.ti.com/lit/ds/symlink/drv8825.pdf | DRV8825 SLVSA73F：8.2～45 V / 2.5 A / 1/32、`IFS=VREF/(5×RS)`、DECAY 三态与 75% 混合、30 kHz PWM、blank 3.75 µs、STEP 1.9 µs / 650 ns、nSLEEP 1.7 ms、RDS(on) 0.2 Ω @25 °C、P_TOT 公式、TSD 160 °C |
| https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf | TMC2209 Rev.1.09：4.75～29 V、2.8 A 峰值 / 2 A 有效值、170 mΩ、MS1/MS2 细分表、RSENSE 表、电流公式与 20 mΩ、IHOLD_IRUN、GCONF 位、UART 帧与 CRC、StallGuard4（SGTHRS/SG_RESULT/DIAG）、CoolStep、TSTEP/TPWMTHRS、INDEX、§13.2 微步表、§14 速度规划 |
| https://www.analog.com/en/products/tmc2209.html | TMC2209 产品页：功能列表与 Rev.1.09 数据手册入口 |
| https://www.analog.com/en/resources/app-notes/an-001.html | AN-001《Parameterization of spreadCycle》：SpreadCycle 参数调整 |

说明：`round-028.json` 里 TMC2209 的来源写的是 Trinamic 站点的 `TMC2209_datasheet_rev1.17.pdf`，本机实测该 URL 返回 `text/html`（跳转/同意页），不是 PDF；正文改用 ADI 官方 Rev.1.09 PDF（`application/pdf`，200）。Rev.1.09 的章节号与数值已在正文逐条标注，未使用 1.17 的独有内容。

## 5. 本机实测

- `node _ops/pipeline.mjs gate --round <本线 4 任务> --strict`：4 页，错误 0，告警 0，exit 0。
- `node _ops/pipeline.mjs sources --round <本线 4 任务>`：5 个去重 URL 全部 200，失败 0。
- 六项固定检查：
  - `check_sidebar.js`：sidebars.ts OK（临时从主工作区 `D:\项目\study_wiki\node_modules` 建 junction，跑完 `cmd /c rmdir` 删除，主工作区 typescript 仍在）。
  - `check_docid.py`：754 文件 id 与文件名一致。
  - `check_jsx_safe.py`：指定 4 页 0 处 JSX 风险。
  - `check_links.py`：全部有效。
  - `check_mdx_all.py`：754 文件 0 问题。
  - `check_frontmatter.py`：754 文件 0 问题。
- `npm run build`：`[SUCCESS]`，postbuild 正常；`build/**/index.html` = 756（上一轮 753，达到验收 ≥756）；docs 751 → 754；三条新路由均产出。
- C 代码验证（本机 gcc 编译运行，未上硬件）：
  - CRC8 与独立 Python 实现逐字节一致（写帧 `05 00 80 00 00 00 C0 00` → CRC 0x40；读请求 `05 00 41` → 0xCF）。
  - `tmc2209_irun(1.64, 0.12, 2.5)` = 31，`(0.87, 0.12, 2.5)` = 16，与正文算例一致。
  - `isqrt32` 对 0/1/2/3/4/15/16/17/255/256/1000/65535/1e6/2^32-1 全部等于 floor(sqrt(x))。
  - `step_period_us(200, 20000, 0/1/100/255, 1 MHz)` = 5000 / 3546 / 497 / 312 µs，与正文表一致。
  - `need_decel(3200, 200, 20000, 5000/100)` = 0 / 1；`smoothstep(0.5)` = 0.5。

## 6. sidebars.ts（复核步统一改，本步不碰）

父栏目 `hardwareSidebar`；位置：「无刷电机（3 篇）」分类之后、「传感器与执行器（4 篇）」之前：

```ts
{
  type: 'category',
  label: '步进电机（3 篇）',
  collapsed: true,
  link: {type: 'doc', id: 'hardware/stepper/index'},
  items: [
    'hardware/stepper/index',
    'hardware/stepper/01-driver-microstep',
    'hardware/stepper/02-motion-stall',
  ],
},
```

插入后复核步需复跑 `check_sidebar.js` 与构建。

## 7. 给复核/发布

- docs 754 页；构建页数基线 756；新页线上路径 `/docs/hardware/stepper/`、`/docs/hardware/stepper/01-driver-microstep`、`/docs/hardware/stepper/02-motion-stall`。
- 发布抽检关键词建议：index「二十个横向专题」或「两页怎么读」、01「VREF」或「IHOLD_IRUN」、02「StallGuard」或「启动频率」、hardware 首页「步进电机」。
- 代码是寄存器级/流程参考实现，正文没有写「实测」；本步只做了本机编译与算法自测，没有上电机跑。
- TMC2209 数据手册对 StallGuard 阈值的两处表述（第 5.3 节「SGTHRS 的两倍」、第 11.2 节「低于 SGTHRS」）不一致，正文已明说并以实测标定为结论，未把它写成确定倍数。
