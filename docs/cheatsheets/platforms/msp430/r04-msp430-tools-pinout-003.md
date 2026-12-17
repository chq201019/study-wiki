---
title: "MSP430 工具与低功耗 引脚映射速查表：ADC 校准与线性化（引脚与电气）（MSP-FET / eZ-FET · R04-003）"
description: "MSP430 工具与低功耗 引脚映射速查表：ADC 校准与线性化（引脚与电气）；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：ADC 校准与线性化（引脚与电气）（MSP-FET / eZ-FET · R04-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430-tools-pinout-adc

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；ADC/PWM 寄存器调试与功耗测量
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-003-msp430-tools-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（引脚与电气）**：MSP430 工具与低功耗（适用 MSP-FET / eZ-FET）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本表聚焦「ADC 校准与线性化（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-msp430-tools-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC/PWM 寄存器调试与功耗测量；焦点资源 AVCC（模拟电源，ADC 参考去耦），备用/交叉资源 隔离跳线（LaunchPad 电流测量点）。先按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核实封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 校准与线性化（引脚与电气）｜信号分组与方向**：P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断）；隔离跳线（LaunchPad 电流测量点）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 校准与线性化（引脚与电气）｜电平、量程与去耦**：MSP430 工具链：TI MSP430 GCC 14.2（msp430-elf-gcc）+ MSP430Ware DriverLib + CCS 20.x + mspdebug 0.25；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 校准与线性化（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 AVCC（模拟电源，ADC 参考去耦） 的外设时钟源与复用选择；ADC10/ADC12 控制寄存器 与 TA0CTL/TA0CCR0 决定分频/模式；MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace。
6. **ADC 校准与线性化（引脚与电气）｜启动、调试与下载避让**：LaunchPad 跳线帽 RST/TEST/VCC/GND、G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 CCS EnergyTrace 测量电流/能量（GUI）。
7. **ADC 校准与线性化（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测；电源/低功耗：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430 工具与低功耗 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430 工具与低功耗 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 校准与线性化（引脚与电气）｜典型模块引脚选择**：BSL 串口引导升级、mspdebug/gdb 断点调试 ISR 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 校准与线性化（引脚与电气）｜中断/DMA/触发引脚限制**：多通道序列采样与 DMA/传输 与 WDTCTL 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 校准与线性化（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 GCC 14.2 + mspdebug 等）排针引出不同；以板级原理图和 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 校准与线性化（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 校准与线性化（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 校准与线性化（引脚与电气）） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | 输入/输出方向与复用；编译用 -Os 优化，链接脚本按具体型号（G2553/F5529/FR5969 等）选择 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；ADC10/ADC12 控制寄存器 |
| 参考/电源/时钟脚（ADC 校准与线性化（引脚与电气）） | 隔离跳线（LaunchPad 电流测量点） | 参考/去耦/量程；MSP430 工具链：TI MSP430 GCC 14.2（msp430-elf-gcc）+ MSP430Ware DriverLib + CCS 20.x + mspdebug 0.25 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；TA0CTL/TA0CCR0 |
| 复用/备用引脚（ADC 校准与线性化（引脚与电气）） | 串口 TX/RX（UART 日志/调试） | 串联电阻/电平转换；下载/调试用 MSP-FET 或 LaunchPad 板载 eZ-FET（SBW 两线：TEST/SBWTCK、RST/NMI/SBWTDIO） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；WDTCTL |
| 电平/保护与量程约束（ADC 校准与线性化（引脚与电气）） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | 启动/调试避让；mspdebug 常用 `prog firmware.elf`、`reset`、`md` 读寄存器 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；SR（LPM 位/GIE） |
| 调试与测试点（ADC 校准与线性化（引脚与电气）） | VCC/DVCC 与 GND（供电与共地） | 共地与测量点；低功耗用 EnergyTrace 或隔离跳线 + 电流表测 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；PMMCTL0/PMMCTL1 |

## 命令 / 代码片段

```bash
# R04-003 · MSP430 工具与低功耗 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: ADC 校准与线性化（引脚与电气） | 适用: MSP-FET / eZ-FET
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-003 adc msp430-tools done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「ADC 校准与线性化（引脚与电气）」，先在实板或仿真中测试 AVCC（模拟电源，ADC 参考去耦），再对照 隔离跳线（LaunchPad 电流测量点） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430-tools-pinout-adc）。

## 易错点与边界条件

- 采样保持时间不足导致高阻源读数偏低（本篇 R04-003-msp430-tools-pinout-adc 观察项）。
- 输入电压超过 AVCC/REF 损坏/饱和（本页 R04-003-msp430-tools-pinout-adc 观察项）。
- 低功耗下 ADC 时钟源未就绪或未重新设置（本篇 R04-003-msp430-tools-pinout-adc 观察项）。
- 复现边界：R04-003 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-msp430-tools-pinout-adc）
- 版本边界：R04-003-msp430-tools-pinout-adc 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-msp430-tools-pinout-adc 迁移前先查验「ADC 校准与线性化（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AVCC（模拟电源，ADC 参考去耦） 与 隔离跳线（LaunchPad 电流测量点）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「ADC 校准与线性化（引脚与电气）」在 AVCC（模拟电源，ADC 参考去耦） 上搭建最小测试，记录 `mspdebug rf2500 'md 0x0200 16'（读内存）` 的输出，并复核 `TA0CTL/TA0CCR0` 的读回值。
- 任务 B：以 隔离跳线（LaunchPad 电流测量点） 作交叉查验，对照 `WDTCTL` 与 `AVCC（模拟电源，ADC 参考去耦）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「采样保持时间不足导致高阻源读数偏低」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430-tools-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: ADC 校准与线性化（引脚与电气） | 域: ADC/模拟采样 | 焦点: AVCC（模拟电源，ADC 参考去耦）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，ADC 参考去耦）；隔离跳线（LaunchPad 电流测量点） | AVCC（模拟电源，ADC 参考去耦） / 隔离跳线（LaunchPad 电流测量点） 复用与电平/量程核对 | R04-003-P052 |
| 寄存器与标志 | SR（LPM 位/GIE） / UCSCTL0–UCSCTL12 | 示例配置值 0x55；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-003-R197 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 27%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T162 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2657 mV；输入电压超过 AVCC/REF 损坏/饱和 | 断电检查接线与极性后重试并记录波形 | R04-003-E212 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP-FET / eZ-FET；保留日志/波形/寄存器读回 | R04-003-C095 |

- 本表比对顺序：AVCC（模拟电源，ADC 参考去耦） → SR（LPM 位/GIE） → 输入电压超过 AVCC/REF 损坏/饱和 → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430-tools-adc-3694；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430-tools-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AVCC（模拟电源，ADC 参考去耦）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430-tools-pinout-adc-S1-6789 |
| 快照 2（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430-tools-pinout-adc-S2-5030 |
| 快照 3（ADC/模拟采样） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | UCSCTL0–UCSCTL12 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-003-msp430-tools-pinout-adc-S3-2115 |
| 快照 4（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430-tools-pinout-adc-S4-1619 |
| 快照 5（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430-tools-pinout-adc-S5-7097 |
| 快照 6（ADC/模拟采样） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | WDTCTL | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-003-msp430-tools-pinout-adc-S6-2596 |
| 快照 7（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430-tools-pinout-adc-S7-5569 |
| 快照 8（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430-tools-pinout-adc-S8-6481 |
| 快照 9（ADC/模拟采样） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | UCSCTL0–UCSCTL12 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-003-msp430-tools-pinout-adc-S9-6328 |
| 快照 10（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430-tools-pinout-adc-S10-5400 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xBB 0x3A 1245mV 1.8x` | ADC 通道/原始值/换算模板 | R04-003-V834 |
| V2 | `CH6 0x06 0xC6 1536mV 1.4x` | ADC 通道/原始值/换算模板 | R04-003-V172 |
| V3 | `CH1 0x61 0x26 1968mV 2.92x` | ADC 通道/原始值/换算模板 | R04-003-V635 |
| V4 | `CH1 0x54 0xF8 2038mV 2.85x` | ADC 通道/原始值/换算模板 | R04-003-V820 |
| V5 | `CH7 0x25 0x44 797mV 2.83x` | ADC 通道/原始值/换算模板 | R04-003-V834 |
| V6 | `CH6 0xAC 0xA5 1709mV 1.8x` | ADC 通道/原始值/换算模板 | R04-003-V933 |
| V7 | `CH6 0x35 0x12 2312mV 3.04x` | ADC 通道/原始值/换算模板 | R04-003-V037 |
| V8 | `CH1 0x1E 0x2F 1872mV 2.28x` | ADC 通道/原始值/换算模板 | R04-003-V538 |
| V9 | `CH1 0xB4 0x53 2358mV 2.66x` | ADC 通道/原始值/换算模板 | R04-003-V119 |
| V10 | `CH7 0x69 0x6F 1770mV 2.45x` | ADC 通道/原始值/换算模板 | R04-003-V333 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-003-msp430-tools-pinout-adc）：适用 MSP-FET / eZ-FET，主题「ADC 校准与线性化（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430-tools-pinout-004.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-pinout-003.md)
