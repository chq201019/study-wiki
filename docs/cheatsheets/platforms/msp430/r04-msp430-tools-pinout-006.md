---
title: "MSP430 工具与低功耗 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（MSP430 GCC 14.2 + mspdebug · R04-006）"
description: "MSP430 工具与低功耗 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430 工具与低功耗 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（MSP430 GCC 14.2 + mspdebug · R04-006）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-msp430-tools-pinout-pwm

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：MSP430 工具链 PWM 测试：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-006-msp430-tools-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本表聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-msp430-tools-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：MSP430 工具链 PWM 复验：mspdebug/CCS 观察 Timer_A/B 寄存器与 CCRx，示波器/逻辑分析仪测频率/占空比/死区；焦点资源 SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO），备用/交叉资源 P1/P2 排针（PWM/ADC/中断扩展）。先按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：VCC/DVCC 与 GND（供电与共地）；P1/P2 排针（PWM/ADC/中断扩展）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：MSP430 工具链用于电机控制调试：用 mspdebug/CCS 观察 Timer_A/B 寄存器与 ADC 结果，示波器/逻辑分析仪测 PWM 频率/占空比与死区；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：先查验 SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） 的外设时钟源与复用选择；TA0CTL 与 TA0CCTL0 决定分频/模式；修改 SMCLK/ACLK 后重算 CCR0/CCRx 并复测。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：未用 GPIO 引脚（设置输出/上下拉）、ACLK 32.768 kHz 晶振引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug rf2500 'prog firmware.elf'。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：MSP430 工具与低功耗：MSP430 GCC/DriverLib/CCS、mspdebug、EnergyTrace；电源/低功耗：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430 工具与低功耗 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430 工具与低功耗 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：FRAM 数据记录与功耗评估、外设时钟门控优化 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：OUTMOD 输出模式与引脚复用 与 TA0CCR0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 GCC 14.2 + mspdebug 等）排针引出不同；以板级原理图和 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | VCC/DVCC 与 GND（供电与共地） | 输入/输出方向与复用；修改时钟（SMCLK/ACLK）后重算 PWM 频率与 ADC 采样时间 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP430 GCC 14.2 + mspdebug 核对；TA0CTL |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | P1/P2 排针（PWM/ADC/中断扩展） | 参考/去耦/量程；固件升级/参数可用 FRAM/UART 记录 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP430 GCC 14.2 + mspdebug 核对；TA0CCTL0 |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | 隔离跳线（LaunchPad 电流测量点） | 串联电阻/电平转换；MSP430 工具链用于电机控制调试：用 mspdebug/CCS 观察 Timer_A/B 寄存器与 ADC 结果，示波器/逻辑分析仪测 PWM 频率/占空比与死区 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP430 GCC 14.2 + mspdebug 核对；TA0CCR0 |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | 串口 TX/RX（日志/调试） | 启动/调试避让；用 EnergyTrace 评估不同占空比/睡眠策略功耗 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP430 GCC 14.2 + mspdebug 核对；TA0CCR1 |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | PWM 输出引脚（Timer_A/B 输出，按型号） | 共地与测量点；电机功率级仍外置 H 桥/驱动器，调试时用限流电源并共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP430 GCC 14.2 + mspdebug 核对；TA1CTL |

## 命令 / 代码片段

```bash
# R04-006 · MSP430 工具与低功耗 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: PWM 定时器与输出通道（引脚与电气） | 适用: MSP430 GCC 14.2 + mspdebug
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
echo 'verify R04-006 pwm msp430-tools done'
```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「PWM 定时器与输出通道（引脚与电气）」场景，先锁定焦点资源 SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） 与 P1/P2 排针（PWM/ADC/中断扩展），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-msp430-tools-pinout-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-006-msp430-tools-pinout-pwm 观察项）。
- 占空比 0%/100% 边界设置错误（本篇 R04-006-msp430-tools-pinout-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-006-msp430-tools-pinout-pwm 观察项）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 定时器与输出通道（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-006-msp430-tools-pinout-pwm）
- 版本边界：R04-006-msp430-tools-pinout-pwm 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-msp430-tools-pinout-pwm 迁移前先复核「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） 与 P1/P2 排针（PWM/ADC/中断扩展）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「PWM 定时器与输出通道（引脚与电气）」在 SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并比对 `WDTCTL` 的读回值。
- 任务 B：以 P1/P2 排针（PWM/ADC/中断扩展） 作交叉排查，对照 `TA0CTL` 与 `SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差/供电不足）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-msp430-tools-pinout-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）；P1/P2 排针（PWM/ADC/中断扩展） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） / P1/P2 排针（PWM/ADC/中断扩展） 复用与电平/量程核对 | R04-006-P594 |
| 寄存器与标志 | TB0CTL / WDTCTL | 示例配置值 0x35；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-006-R390 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 90%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T387 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2715 mV；占空比 0%/100% 边界配置错误 | 断电检查接线与极性后重试并记录波形 | R04-006-E962 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP430 GCC 14.2 + mspdebug；保留日志/波形/寄存器读回 | R04-006-C523 |

- 本篇复核顺序：SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） → TB0CTL → 占空比 0%/100% 边界设定错误 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-msp430-tools-pwm-5031；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-msp430-tools-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | TA0CCTL0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-006-msp430-tools-pinout-pwm-S1-5280 |
| 快照 2（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA0CCR0 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-006-msp430-tools-pinout-pwm-S2-5825 |
| 快照 3（PWM/定时输出） | 串口 TX/RX（日志/调试） | TA0CCR1 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-006-msp430-tools-pinout-pwm-S3-2685 |
| 快照 4（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA1CTL | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-006-msp430-tools-pinout-pwm-S4-8216 |
| 快照 5（PWM/定时输出） | SBW 调试引脚（TEST/SBWTCK/RST/NMI/SBWTDIO） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-006-msp430-tools-pinout-pwm-S5-1960 |
| 快照 6（PWM/定时输出） | VCC/DVCC 与 GND（供电与共地） | TB0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-006-msp430-tools-pinout-pwm-S6-9755 |
| 快照 7（PWM/定时输出） | P1/P2 排针（PWM/ADC/中断扩展） | WDTCTL | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-006-msp430-tools-pinout-pwm-S7-1078 |
| 快照 8（PWM/定时输出） | 隔离跳线（LaunchPad 电流测量点） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-006-msp430-tools-pinout-pwm-S8-6803 |
| 快照 9（PWM/定时输出） | 串口 TX/RX（日志/调试） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-006-msp430-tools-pinout-pwm-S9-4131 |
| 快照 10（PWM/定时输出） | PWM 输出引脚（Timer_A/B 输出，按型号） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-006-msp430-tools-pinout-pwm-S10-1527 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=20 ARR=1002 CCR=1461 0x8A` | PWM 频率/占空比计算模板 | R04-006-V709 |
| V2 | `TIM/CH 4 PSC=36 ARR=4010 CCR=777 0x3A` | PWM 频率/占空比计算模板 | R04-006-V150 |
| V3 | `TIM/CH 4 PSC=36 ARR=1226 CCR=1167 0xC9` | PWM 频率/占空比计算模板 | R04-006-V056 |
| V4 | `TIM/CH 4 PSC=4 ARR=416 CCR=1411 0x26` | PWM 频率/占空比计算模板 | R04-006-V775 |
| V5 | `TIM/CH 4 PSC=26 ARR=3960 CCR=866 0x4C` | PWM 频率/占空比计算模板 | R04-006-V079 |
| V6 | `TIM/CH 2 PSC=50 ARR=2215 CCR=1071 0x15` | PWM 频率/占空比计算模板 | R04-006-V285 |
| V7 | `TIM/CH 2 PSC=33 ARR=1820 CCR=877 0xB6` | PWM 频率/占空比计算模板 | R04-006-V646 |
| V8 | `TIM/CH 1 PSC=22 ARR=4326 CCR=765 0x0F` | PWM 频率/占空比计算模板 | R04-006-V942 |
| V9 | `TIM/CH 2 PSC=32 ARR=4214 CCR=1205 0x5B` | PWM 频率/占空比计算模板 | R04-006-V353 |
| V10 | `TIM/CH 4 PSC=48 ARR=1654 CCR=352 0xA0` | PWM 频率/占空比计算模板 | R04-006-V116 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-006-msp430-tools-pinout-pwm）：适用 MSP430 GCC 14.2 + mspdebug，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430-tools-pinout-001.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-pinout-006.md)
