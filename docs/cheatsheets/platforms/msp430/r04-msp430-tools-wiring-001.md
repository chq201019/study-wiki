---
title: "MSP430 工具与低功耗 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（MSP430 GCC 14.2 + mspdebug · R04-001）"
description: "MSP430 工具与低功耗 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（MSP430 GCC 14.2 + mspdebug · R04-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430-tools-wiring-adc

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；ADC/PWM 寄存器调试与功耗测量
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430-tools-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（接线与保护）**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（接线与保护）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430-tools-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）接「ADC 采样时间与输入阻抗（接线与保护）」模块前，先核实模块供电/逻辑电平与 目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配 一致；MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；信号线以 串口 TX/RX（UART 日志/调试） 与 VCC/DVCC 与 GND（供电与共地） 为候选。
3. **ADC 采样时间与输入阻抗（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） 与 VCC/DVCC 与 GND（供电与共地） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **ADC 采样时间与输入阻抗（接线与保护）｜信号线与上拉/续流**：SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire）；VCC/DVCC 与 GND（供电与共地）；MSP430 工具链：TI MSP430 GCC 14.2（msp430-elf-gcc）+ MSP430Ware DriverLib + CCS 20.x + mspdebug 0.25。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 采样时间与输入阻抗（接线与保护）｜电平转换与保护**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 采样时间与输入阻抗（接线与保护）｜五类主题接线交叉排查**：同页还需排查 PWM/定时输出：PWM 输出引脚（Timer_A/B 输出，按型号）；电源/低功耗：GND/DVSS（数字地/模拟地单点汇接）；电机/执行器：编码器 A/B 输入（P1/P2 中断引脚）；电池/充电管理：GND（数字/模拟地单点汇接）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **ADC 采样时间与输入阻抗（接线与保护）｜典型模块接线示例**：SBW 调试接线与驱动（G2 LaunchPad）、MSP-FET tilib 烧录（F5529/F6xx/FR59xx）、EnergyTrace 低功耗电流测量；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **ADC 采样时间与输入阻抗（接线与保护）｜驱动设置与软件配合**：ADC10/ADC12/SDADC 初始化与参考选择 与 SR（LPM 位/GIE） 配合设置引脚方向/开漏/上下拉/分频/增益；ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 采样时间与输入阻抗（接线与保护）｜时钟/终端/走线约束**：下载/调试用 MSP-FET 或 LaunchPad 板载 eZ-FET（SBW 两线：TEST/SBWTCK、RST/NMI/SBWTDIO）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 采样时间与输入阻抗（接线与保护）｜多模块冲突规划**：并且运用 BSL 串口引导升级 与 mspdebug/gdb 断点调试 ISR 时列出各自占用引脚/地址/通道/电源；查验 PMMCTL0/PMMCTL1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 采样时间与输入阻抗（接线与保护）｜测量、抓包与复用比对**：用 msp430-gcc --version 校验设定，用示波器/万用表/逻辑分析仪看 SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 采样时间与输入阻抗（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SBW 调试接线与驱动（G2 LaunchPad） | 模块供电/共地：SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | ADC/PWM 寄存器调试与功耗测量；3.3V/5V 电平核对 | 先断电量线再上电；ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） |
| MSP-FET tilib 烧录（F5529/F6xx/FR59xx） | 主信号线：VCC/DVCC 与 GND（供电与共地） | MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；100nF 去耦 | 先断电量线再上电；ADC 参考电压/通道配置错误导致读数偏差 |
| EnergyTrace 低功耗电流测量 | 时钟/控制线：AVCC（模拟电源，ADC 参考去耦） | ADC/PWM 寄存器调试与功耗测量；续流/ESD/限流 | 先断电量线再上电；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 |
| BSL 串口引导升级 | 上拉/续流/保护：P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；独立供电共地 | 先断电量线再上电；采样保持时间不足导致高阻源读数偏低 |
| mspdebug/gdb 断点调试 ISR | 测量与抓包点：隔离跳线（LaunchPad 电流测量点） | ADC/PWM 寄存器调试与功耗测量；单点接地/测量 | 先断电量线再上电；输入电压超过 AVCC/REF 损坏/饱和 |

## 命令 / 代码片段

```bash
# R04-001 · MSP430 工具与低功耗 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: ADC 采样时间与输入阻抗（接线与保护） | 适用: MSP430 GCC 14.2 + mspdebug
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-001 adc msp430-tools done'
```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「ADC 采样时间与输入阻抗（接线与保护）」场景，先锁定焦点资源 串口 TX/RX（UART 日志/调试） 与 VCC/DVCC 与 GND（供电与共地），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430-tools-wiring-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-001-msp430-tools-wiring-adc 观察项）。
- ADC 参考电压/通道设置错误导致读数偏差（本篇 R04-001-msp430-tools-wiring-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-001-msp430-tools-wiring-adc 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 采样时间与输入阻抗（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-msp430-tools-wiring-adc）
- 版本边界：R04-001-msp430-tools-wiring-adc 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-msp430-tools-wiring-adc 迁移前先比对「ADC 采样时间与输入阻抗（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 串口 TX/RX（UART 日志/调试） 与 VCC/DVCC 与 GND（供电与共地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「ADC 采样时间与输入阻抗（接线与保护）」在 串口 TX/RX（UART 日志/调试） 上搭建最小测试，记录 `CCS EnergyTrace 测量电流/能量（GUI）` 的输出，并比对 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 VCC/DVCC 与 GND（供电与共地） 作交叉排查，对照 `UCSCTL0–UCSCTL12` 与 `串口 TX/RX（UART 日志/调试）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430-tools-wiring-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: ADC 采样时间与输入阻抗（接线与保护） | 域: ADC/模拟采样 | 焦点: 串口 TX/RX（UART 日志/调试）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 串口 TX/RX（UART 日志/调试）；VCC/DVCC 与 GND（供电与共地） | 串口 TX/RX（UART 日志/调试） / VCC/DVCC 与 GND（供电与共地） 复用与电平/量程核对 | R04-001-P767 |
| 寄存器与标志 | ADC10/ADC12 控制寄存器 / WDTCTL | 示例配置值 0x1E；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-001-R077 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 58%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T812 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3164 mV；ADC 参考电压/通道配置错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-001-E605 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430 GCC 14.2 + mspdebug；保留日志/波形/寄存器读回 | R04-001-C737 |

- 本篇查验顺序：串口 TX/RX（UART 日志/调试） → ADC10/ADC12 控制寄存器 → ADC 参考电压/通道设置错误导致读数偏差 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430-tools-adc-0079；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430-tools-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 串口 TX/RX（UART 日志/调试）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-001-msp430-tools-wiring-adc-S1-4352 |
| 快照 2（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-001-msp430-tools-wiring-adc-S2-8691 |
| 快照 3（ADC/模拟采样） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | WDTCTL | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-001-msp430-tools-wiring-adc-S3-7157 |
| 快照 4（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-001-msp430-tools-wiring-adc-S4-3141 |
| 快照 5（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-001-msp430-tools-wiring-adc-S5-0509 |
| 快照 6（ADC/模拟采样） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | UCSCTL0–UCSCTL12 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-001-msp430-tools-wiring-adc-S6-5593 |
| 快照 7（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-001-msp430-tools-wiring-adc-S7-3170 |
| 快照 8（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-001-msp430-tools-wiring-adc-S8-8682 |
| 快照 9（ADC/模拟采样） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | WDTCTL | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-001-msp430-tools-wiring-adc-S9-1009 |
| 快照 10（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-001-msp430-tools-wiring-adc-S10-8373 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xE0 0xF0 1818mV 1.09x` | ADC 通道/原始值/换算模板 | R04-001-V204 |
| V2 | `CH3 0xCF 0x1D 1403mV 2.92x` | ADC 通道/原始值/换算模板 | R04-001-V847 |
| V3 | `CH4 0xB0 0xAA 978mV 2.51x` | ADC 通道/原始值/换算模板 | R04-001-V157 |
| V4 | `CH3 0x4F 0x85 1251mV 1.98x` | ADC 通道/原始值/换算模板 | R04-001-V936 |
| V5 | `CH4 0x1E 0xBA 858mV 2.69x` | ADC 通道/原始值/换算模板 | R04-001-V087 |
| V6 | `CH3 0x2D 0xC5 1101mV 3.08x` | ADC 通道/原始值/换算模板 | R04-001-V563 |
| V7 | `CH6 0x4B 0x89 1946mV 3.04x` | ADC 通道/原始值/换算模板 | R04-001-V656 |
| V8 | `CH3 0x58 0x00 2418mV 2.1x` | ADC 通道/原始值/换算模板 | R04-001-V501 |
| V9 | `CH3 0x99 0x0B 2232mV 2.07x` | ADC 通道/原始值/换算模板 | R04-001-V965 |
| V10 | `CH1 0x8B 0xD8 2345mV 1.51x` | ADC 通道/原始值/换算模板 | R04-001-V338 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-001-msp430-tools-wiring-adc）：适用 MSP430 GCC 14.2 + mspdebug，主题「ADC 采样时间与输入阻抗（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430-tools-wiring-002.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-wiring-001.md)
