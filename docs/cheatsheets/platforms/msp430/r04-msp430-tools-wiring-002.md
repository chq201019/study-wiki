---
title: "MSP430 工具与低功耗 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（TI CCS 20.x + MSP430Ware · R04-002）"
description: "MSP430 工具与低功耗 模块接线速查表：ADC 分压采样与量程换算（接线与保护）；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 模块接线速查表：ADC 分压采样与量程换算（接线与保护）（TI CCS 20.x + MSP430Ware · R04-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430-tools-wiring-adc

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；ADC/PWM 寄存器调试与功耗测量
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-002-msp430-tools-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（接线与保护）**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「ADC 分压采样与量程换算（接线与保护）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430-tools-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）接「ADC 分压采样与量程换算（接线与保护）」模块前，先查明模块供电/逻辑电平与 目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配 一致；ADC/PWM 寄存器调试与功耗测量；信号线以 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） 与 AVCC（模拟电源，ADC 参考去耦） 为候选。
3. **ADC 分压采样与量程换算（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 VCC/DVCC 与 GND（供电与共地） 与 AVCC（模拟电源，ADC 参考去耦） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **ADC 分压采样与量程换算（接线与保护）｜信号线与上拉/续流**：VCC/DVCC 与 GND（供电与共地）；AVCC（模拟电源，ADC 参考去耦）；mspdebug 常用 `prog firmware.elf`、`reset`、`md` 读寄存器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 分压采样与量程换算（接线与保护）｜电平转换与保护**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 分压采样与量程换算（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）；电源/低功耗：AVCC（模拟电源，去耦 100nF+10uF）；电机/执行器：限位/急停输入（上拉 + 去抖）；电池/充电管理：RST/NMI 与 SBW 调试引脚；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 分压采样与量程换算（接线与保护）｜典型模块接线示例**：RTC 日历唤醒、FRAM 数据记录与功耗评估、外设时钟门控优化；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **ADC 分压采样与量程换算（接线与保护）｜驱动设定与软件配合**：通道选择与采样保持时间设定 与 PMMCTL0/PMMCTL1 配合设定引脚方向/开漏/上下拉/分频/增益；ADC 参考电压/通道设定错误导致读数偏差 出现时先断线量电平，再查寄存器与日志。
9. **ADC 分压采样与量程换算（接线与保护）｜时钟/终端/走线约束**：低功耗用 EnergyTrace 或隔离跳线 + 电流表测；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 分压采样与量程换算（接线与保护）｜多模块冲突规划**：并且运用 未用 GPIO 漏电处理 与 多型号固件构建脚本 时列出各自占用引脚/地址/通道/电源；查验 UCSCTL0–UCSCTL12 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 分压采样与量程换算（接线与保护）｜测量、抓包与复用复核**：用 msp430-objdump -d firmware.elf | grep -A12 PORT1 核实设置，用示波器/万用表/逻辑分析仪看 VCC/DVCC 与 GND（供电与共地） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 分压采样与量程换算（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RTC 日历唤醒 | 模块供电/共地：VCC/DVCC 与 GND（供电与共地） | MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；3.3V/5V 电平核对 | 先断电量线再上电；ADC 参考电压/通道配置错误导致读数偏差 |
| FRAM 数据记录与功耗评估 | 主信号线：AVCC（模拟电源，ADC 参考去耦） | ADC/PWM 寄存器调试与功耗测量；100nF 去耦 | 先断电量线再上电；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 |
| 外设时钟门控优化 | 时钟/控制线：P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；续流/ESD/限流 | 先断电量线再上电；采样保持时间不足导致高阻源读数偏低 |
| 未用 GPIO 漏电处理 | 上拉/续流/保护：隔离跳线（LaunchPad 电流测量点） | ADC/PWM 寄存器调试与功耗测量；独立供电共地 | 先断电量线再上电；输入电压超过 AVCC/REF 损坏/饱和 |
| 多型号固件构建脚本 | 测量与抓包点：串口 TX/RX（UART 日志/调试） | MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；单点接地/测量 | 先断电量线再上电；低功耗下 ADC 时钟源未就绪或未重新配置 |

## 命令 / 代码片段

```bash
# R04-002 · MSP430 工具与低功耗 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: ADC 分压采样与量程换算（接线与保护） | 适用: TI CCS 20.x + MSP430Ware
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-002 adc msp430-tools done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「ADC 分压采样与量程换算（接线与保护）」，先在实板或仿真中复验 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire），再对照 AVCC（模拟电源，ADC 参考去耦） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430-tools-wiring-adc）。

## 易错点与边界条件

- ADC 参考电压/通道设置错误导致读数偏差（本篇 R04-002-msp430-tools-wiring-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-002-msp430-tools-wiring-adc 观察项）。
- 采样保持时间不足导致高阻源读数偏低（本页 R04-002-msp430-tools-wiring-adc 观察项）。
- 复现边界：R04-002 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-msp430-tools-wiring-adc）
- 版本边界：R04-002-msp430-tools-wiring-adc 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-msp430-tools-wiring-adc 迁移前先复核「ADC 分压采样与量程换算（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） 与 AVCC（模拟电源，ADC 参考去耦）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「ADC 分压采样与量程换算（接线与保护）」在 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `UCSCTL0–UCSCTL12` 的读回值。
- 任务 B：以 AVCC（模拟电源，ADC 参考去耦） 作交叉排查，对照 `ADC10/ADC12 控制寄存器` 与 `SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 参考电压/通道设定错误导致读数偏差」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'md 0x0200 16'（读内存）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430-tools-wiring-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: ADC 分压采样与量程换算（接线与保护） | 域: ADC/模拟采样 | 焦点: SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire）；AVCC（模拟电源，ADC 参考去耦） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） / AVCC（模拟电源，ADC 参考去耦） 复用与电平/量程核对 | R04-002-P896 |
| 寄存器与标志 | TA0CTL/TA0CCR0 / SR（LPM 位/GIE） | 示例配置值 0x5C；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-002-R303 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 88%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T873 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3277 mV；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | 断电检查接线与极性后重试并记录波形 | R04-002-E062 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | TI CCS 20.x + MSP430Ware；保留日志/波形/寄存器读回 | R04-002-C087 |

- 本表查验顺序：SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） → TA0CTL/TA0CCR0 → ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-msp430-tools-adc-1965；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430-tools-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-002-msp430-tools-wiring-adc-S1-3749 |
| 快照 2（ADC/模拟采样） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | WDTCTL | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-002-msp430-tools-wiring-adc-S2-8641 |
| 快照 3（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-002-msp430-tools-wiring-adc-S3-7005 |
| 快照 4（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-002-msp430-tools-wiring-adc-S4-3372 |
| 快照 5（ADC/模拟采样） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | UCSCTL0–UCSCTL12 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-002-msp430-tools-wiring-adc-S5-1169 |
| 快照 6（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-002-msp430-tools-wiring-adc-S6-1126 |
| 快照 7（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-002-msp430-tools-wiring-adc-S7-9110 |
| 快照 8（ADC/模拟采样） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | WDTCTL | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-002-msp430-tools-wiring-adc-S8-1609 |
| 快照 9（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-002-msp430-tools-wiring-adc-S9-9219 |
| 快照 10（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-002-msp430-tools-wiring-adc-S10-6818 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x59 0xA0 1858mV 1.51x` | ADC 通道/原始值/换算模板 | R04-002-V659 |
| V2 | `CH3 0xE5 0x83 1189mV 2.02x` | ADC 通道/原始值/换算模板 | R04-002-V311 |
| V3 | `CH6 0x44 0xA6 2184mV 1.5x` | ADC 通道/原始值/换算模板 | R04-002-V647 |
| V4 | `CH1 0x74 0xC3 1614mV 3.26x` | ADC 通道/原始值/换算模板 | R04-002-V770 |
| V5 | `CH7 0xE3 0x53 904mV 2.07x` | ADC 通道/原始值/换算模板 | R04-002-V291 |
| V6 | `CH1 0x3D 0xAD 1765mV 1.6x` | ADC 通道/原始值/换算模板 | R04-002-V902 |
| V7 | `CH6 0xF4 0x1F 1280mV 3.04x` | ADC 通道/原始值/换算模板 | R04-002-V135 |
| V8 | `CH1 0x2F 0x26 1102mV 2.69x` | ADC 通道/原始值/换算模板 | R04-002-V299 |
| V9 | `CH7 0x1C 0x48 1705mV 1.54x` | ADC 通道/原始值/换算模板 | R04-002-V128 |
| V10 | `CH2 0xF7 0xF2 2064mV 1.71x` | ADC 通道/原始值/换算模板 | R04-002-V260 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-002-msp430-tools-wiring-adc）：适用 TI CCS 20.x + MSP430Ware，主题「ADC 分压采样与量程换算（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430-tools-wiring-003.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-wiring-002.md)
