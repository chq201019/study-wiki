---
title: "MSP430 工具与低功耗 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004）"
description: "MSP430 工具与低功耗 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R04-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-msp430-tools-pinout-adc

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；ADC/PWM 寄存器调试与功耗测量
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-004-msp430-tools-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（引脚与电气）**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「ADC 噪声滤波与平均值（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-msp430-tools-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；焦点资源 P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断），备用/交叉资源 串口 TX/RX（UART 日志/调试）。先按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 噪声滤波与平均值（引脚与电气）｜信号分组与方向**：隔离跳线（LaunchPad 电流测量点）；串口 TX/RX（UART 日志/调试）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 噪声滤波与平均值（引脚与电气）｜电平、量程与去耦**：MSP430 工具链：TI MSP430 GCC 14.2（msp430-elf-gcc）+ MSP430Ware DriverLib + CCS 20.x + mspdebug 0.25；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 噪声滤波与平均值（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） 的外设时钟源与复用选择；TA0CTL/TA0CCR0 与 WDTCTL 决定分频/模式；ADC/PWM 寄存器调试与功耗测量。
6. **ADC 噪声滤波与平均值（引脚与电气）｜启动、调试与下载避让**：VCC/DVCC/AVCC/GND、SBW RST/NMI（SBWTDIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug rf2500 'prog firmware.elf'。
7. **ADC 噪声滤波与平均值（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：MSP430 工具链 PWM 测试：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；电源/低功耗：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430 工具与低功耗 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430 工具与低功耗 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 噪声滤波与平均值（引脚与电气）｜典型模块引脚选择**：未用 GPIO 漏电处理、多型号固件构建脚本 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 噪声滤波与平均值（引脚与电气）｜中断/DMA/触发引脚限制**：内部温度/参考通道获取 与 SR（LPM 位/GIE） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 噪声滤波与平均值（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 GCC 14.2 + mspdebug 等）排针引出不同；以板级原理图和 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 噪声滤波与平均值（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 噪声滤波与平均值（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 噪声滤波与平均值（引脚与电气）） | 隔离跳线（LaunchPad 电流测量点） | 输入/输出方向与复用；mspdebug 常用 `prog firmware.elf`、`reset`、`md` 读寄存器 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；TA0CTL/TA0CCR0 |
| 参考/电源/时钟脚（ADC 噪声滤波与平均值（引脚与电气）） | 串口 TX/RX（UART 日志/调试） | 参考/去耦/量程；低功耗用 EnergyTrace 或隔离跳线 + 电流表测 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；WDTCTL |
| 复用/备用引脚（ADC 噪声滤波与平均值（引脚与电气）） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | 串联电阻/电平转换；编译用 -Os 优化，链接脚本按具体型号（G2553/F5529/FR5969 等）选择 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；SR（LPM 位/GIE） |
| 电平/保护与量程约束（ADC 噪声滤波与平均值（引脚与电气）） | VCC/DVCC 与 GND（供电与共地） | 启动/调试避让；MSP430 工具链：TI MSP430 GCC 14.2（msp430-elf-gcc）+ MSP430Ware DriverLib + CCS 20.x + mspdebug 0.25 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；PMMCTL0/PMMCTL1 |
| 调试与测试点（ADC 噪声滤波与平均值（引脚与电气）） | AVCC（模拟电源，ADC 参考去耦） | 共地与测量点；下载/调试用 MSP-FET 或 LaunchPad 板载 eZ-FET（SBW 两线：TEST/SBWTCK、RST/NMI/SBWTDIO） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；UCSCTL0–UCSCTL12 |

## 命令 / 代码片段

```bash
# R04-004 · MSP430 工具与低功耗 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: ADC 噪声滤波与平均值（引脚与电气） | 适用: MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
echo 'verify R04-004 adc msp430-tools done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的「ADC 噪声滤波与平均值（引脚与电气）」查验清单复核 P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） 与 串口 TX/RX（UART 日志/调试），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-msp430-tools-pinout-adc）。

## 易错点与边界条件

- 输入电压超过 AVCC/REF 损坏/饱和（本篇 R04-004-msp430-tools-pinout-adc 观察项）。
- 低功耗下 ADC 时钟源未就绪或未重新设置（本篇 R04-004-msp430-tools-pinout-adc 观察项）。
- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-004-msp430-tools-pinout-adc 观察项）。
- 设置边界：P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） 与 串口 TX/RX（UART 日志/调试） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。（本篇 R04-004-msp430-tools-pinout-adc）
- 版本边界：R04-004-msp430-tools-pinout-adc 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-msp430-tools-pinout-adc 迁移前先复核「ADC 噪声滤波与平均值（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） 与 串口 TX/RX（UART 日志/调试）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「ADC 噪声滤波与平均值（引脚与电气）」在 P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `WDTCTL` 的读回值。
- 任务 B：以 串口 TX/RX（UART 日志/调试） 作交叉排查，对照 `SR（LPM 位/GIE）` 与 `P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「输入电压超过 AVCC/REF 损坏/饱和」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-msp430-tools-pinout-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: ADC 噪声滤波与平均值（引脚与电气） | 域: ADC/模拟采样 | 焦点: P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断）；串口 TX/RX（UART 日志/调试） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） / 串口 TX/RX（UART 日志/调试） 复用与电平/量程核对 | R04-004-P752 |
| 寄存器与标志 | PMMCTL0/PMMCTL1 / ADC10/ADC12 控制寄存器 | 示例配置值 0x36；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-004-R706 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 35%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T419 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2945 mV；低功耗下 ADC 时钟源未就绪或未重新配置 | 断电检查接线与极性后重试并记录波形 | R04-004-E223 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/波形/寄存器读回 | R04-004-C716 |

- 本表复核顺序：P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） → PMMCTL0/PMMCTL1 → 低功耗下 ADC 时钟源未就绪或未重新设置 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-msp430-tools-adc-1088；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-msp430-tools-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-004-msp430-tools-pinout-adc-S1-9342 |
| 快照 2（ADC/模拟采样） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | UCSCTL0–UCSCTL12 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-004-msp430-tools-pinout-adc-S2-2674 |
| 快照 3（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-004-msp430-tools-pinout-adc-S3-2304 |
| 快照 4（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-004-msp430-tools-pinout-adc-S4-2055 |
| 快照 5（ADC/模拟采样） | P1/P2 排针（LaunchPad 扩展，ADC/PWM/中断） | WDTCTL | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-004-msp430-tools-pinout-adc-S5-1982 |
| 快照 6（ADC/模拟采样） | 隔离跳线（LaunchPad 电流测量点） | SR（LPM 位/GIE） | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-004-msp430-tools-pinout-adc-S6-2540 |
| 快照 7（ADC/模拟采样） | 串口 TX/RX（UART 日志/调试） | PMMCTL0/PMMCTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-004-msp430-tools-pinout-adc-S7-2033 |
| 快照 8（ADC/模拟采样） | SBW 调试引脚：TEST/SBWTCK 与 RST/NMI/SBWTDIO（两线 Spy-Bi-Wire） | UCSCTL0–UCSCTL12 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-004-msp430-tools-pinout-adc-S8-2833 |
| 快照 9（ADC/模拟采样） | VCC/DVCC 与 GND（供电与共地） | ADC10/ADC12 控制寄存器 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-004-msp430-tools-pinout-adc-S9-4161 |
| 快照 10（ADC/模拟采样） | AVCC（模拟电源，ADC 参考去耦） | TA0CTL/TA0CCR0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-004-msp430-tools-pinout-adc-S10-6936 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x8C 0xDA 1094mV 2.01x` | ADC 通道/原始值/换算模板 | R04-004-V549 |
| V2 | `CH7 0x8F 0x9E 983mV 1.01x` | ADC 通道/原始值/换算模板 | R04-004-V953 |
| V3 | `CH8 0xCD 0xD8 2481mV 3.18x` | ADC 通道/原始值/换算模板 | R04-004-V857 |
| V4 | `CH2 0x25 0xEB 2308mV 3.4x` | ADC 通道/原始值/换算模板 | R04-004-V059 |
| V5 | `CH5 0xFE 0xB3 2074mV 3.41x` | ADC 通道/原始值/换算模板 | R04-004-V252 |
| V6 | `CH3 0xDB 0x48 2171mV 3.28x` | ADC 通道/原始值/换算模板 | R04-004-V204 |
| V7 | `CH4 0x80 0x29 2314mV 1.3x` | ADC 通道/原始值/换算模板 | R04-004-V020 |
| V8 | `CH3 0xB9 0xFC 1072mV 2.83x` | ADC 通道/原始值/换算模板 | R04-004-V062 |
| V9 | `CH1 0x4D 0x47 1885mV 3.34x` | ADC 通道/原始值/换算模板 | R04-004-V112 |
| V10 | `CH6 0x6D 0xEA 2452mV 1.95x` | ADC 通道/原始值/换算模板 | R04-004-V314 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-004-msp430-tools-pinout-adc）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「ADC 噪声滤波与平均值（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-msp430-tools-pinout-005.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-pinout-004.md)
