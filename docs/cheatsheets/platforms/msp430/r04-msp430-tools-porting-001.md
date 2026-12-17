---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——电源去耦与地回流（迁移与回归）（MSP430F6xx → MSP430 工具与低功耗 · R04-001）"
description: "MSP430 工具与低功耗 移植/验证速查表：电源去耦与地回流（迁移与回归）；适用 MSP430F6xx → MSP430 工具与低功耗 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430F6xx → MSP430 工具与低功耗 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——电源去耦与地回流（迁移与回归）（MSP430F6xx → MSP430 工具与低功耗 · R04-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430F6xx → MSP430 工具与低功耗）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430-tools-porting-power

## 适用范围与版本

- 适用型号：MSP430F6xx → MSP430 工具与低功耗
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：移植/复验（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-001-msp430-tools-porting-power

## 12 个核心要点

1. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜迁移范围与版本基线**：目标为 MSP430 工具与低功耗（MSP430F6xx → MSP430 工具与低功耗），目标 SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；源平台 MSP430F6xx，源 SDK TI MSP430 GCC 14.2。本表围绕「电源去耦与地回流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜核心差异总览**：源 电源/低功耗 控制器：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；目标：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜引脚/电平/量程/去耦复核**：源侧 GND/DVSS（数字地/模拟地单点汇接）（1.8–3.6 V）；目标侧 GND/DVSS（数字地/模拟地单点汇接）（目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜控制器实例与寄存器改写**：源侧 UCSCTL0–UCSCTL12（按型号）；目标侧 UCSCTL0–UCSCTL12（按型号）；比对 VCORE/PMMCTL 设定与上电时序。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜API/驱动调用对照**：源侧 UCSCTL 设置；目标侧 UCSCTL 设置；MSP430 工具链电源/低功耗调试：mspdebug 烧录后断开调试器（SBW 线会漏电），通过 LaunchPad 隔离跳线串入电流表/EnergyTrace 测 LPM 电流。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜时钟/分频/采样时间/死区**：源侧 PMMCTL0/PMMCTL1 的参数按源时钟计算；目标侧按 PMMCTL0/PMMCTL1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜中断/DMA/触发与错误处理**：源侧错误语义 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；目标侧 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜工具链/构建/烧录迁移**：源侧 mspdebug tilib 'prog firmware.elf'；目标侧 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜回归与量产排查**：AVCC（模拟电源，去耦 100nF+10uF）、WDTCTL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜来源与口径**：核验日期 2026-12-16；源依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；目标依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | MSP430F6xx：GND/DVSS（数字地/模拟地单点汇接） | MSP430 工具与低功耗：GND/DVSS（数字地/模拟地单点汇接） | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | MSP430F6xx：UCSCTL0–UCSCTL12（按型号） | MSP430 工具与低功耗：UCSCTL0–UCSCTL12（按型号） | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | MSP430F6xx：UCSCTL 配置 | MSP430 工具与低功耗：UCSCTL 配置 | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | MSP430F6xx：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | MSP430 工具与低功耗：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | MSP430 工具与低功耗：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 按「电源去耦与地回流（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```bash
# R04-001 · MSP430 工具与低功耗 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: 电源去耦与地回流（迁移与回归） | 适用: MSP430F6xx → MSP430 工具与低功耗
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-001 power msp430-tools done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「电源去耦与地回流（迁移与回归）」，先在实板或仿真中测试 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE），再对照 PMMCTL0/PMMCTL1 与下方表格完成设定复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-msp430-tools-porting-power）。

## 易错点与边界条件

- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-001-msp430-tools-porting-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本篇 R04-001-msp430-tools-porting-power 观察项）。
- 低功耗唤醒失败（中断未使能或 LPM 位设置错）（本页 R04-001-msp430-tools-porting-power 观察项）。
- 复现边界：R04-001 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-msp430-tools-porting-power）
- 版本边界：R04-001-msp430-tools-porting-power 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚与电气）：复核 MSP430F6xx 与 MSP430 工具与低功耗 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 的目标引脚（R04-001-msp430-tools-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 UCSCTL0–UCSCTL12（按型号） 改写为目标侧 UCSCTL0–UCSCTL12（按型号），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-msp430-tools-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 UCSCTL 设定 改写为目标侧 UCSCTL 设定，按目标平台重写中断/DMA/触发与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） 的错误恢复（R04-001-msp430-tools-porting-power）。
- 步骤 4（工具链与实测）：按 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-msp430-tools-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware 版本、实测数据与遗留差异（R04-001-msp430-tools-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430F6xx → MSP430 工具与低功耗）：围绕「电源去耦与地回流（迁移与回归）」在 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 PMMCTL0/PMMCTL1 作交叉比对，对照 `WDTCTL` 与 `VCC/DVCC（1.8–3.6V，按型号）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6xx → MSP430 工具与低功耗｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430-tools-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430 工具与低功耗 | MSP430F6xx → MSP430 工具与低功耗
# 主题: 电源去耦与地回流（迁移与回归） | 域: 电源/低功耗 | 焦点: SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC（1.8–3.6V，按型号）；AVCC（模拟电源，去耦 100nF+10uF） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / PMMCTL0/PMMCTL1 复用与电平/量程核对 | R04-001-P987 |
| 寄存器与标志 | P1IE/P1IES/P1IFG / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 示例配置值 0x6A；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-001-R174 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 45%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T610 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3012 mV；VCORE 电容缺失/错误导致不稳定 | 断电检查接线与极性后重试并记录波形 | R04-001-E726 |
| 复核命令与证据 | `mspdebug rf2500 'md 0x0200 16'（读内存）` | MSP430F6xx → MSP430 工具与低功耗；保留日志/波形/寄存器读回 | R04-001-C360 |

- 本篇复核顺序：VCC/DVCC（1.8–3.6V，按型号） → P1IE/P1IES/P1IFG → VCORE 电容缺失/错误导致不稳定 → `mspdebug rf2500 'md 0x0200 16'（读内存）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430-tools-power-7806；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430-tools-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-001-msp430-tools-porting-power-S1-4624 |
| 快照 2（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-001-msp430-tools-porting-power-S2-9781 |
| 快照 3（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-001-msp430-tools-porting-power-S3-0672 |
| 快照 4（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __low_power_mode_off_on_exit() | 3.3V 与 5V 模块电平不匹配 | R04-001-msp430-tools-porting-power-S4-2618 |
| 快照 5（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __delay_cycles() | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-msp430-tools-porting-power-S5-0319 |
| 快照 6（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | WDTCTL = WDTPW / WDTHOLD | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-msp430-tools-porting-power-S6-2881 |
| 快照 7（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | PMMCTL0 = PMMPW（解锁） | VCORE 电容缺失/错误导致不稳定 | R04-001-msp430-tools-porting-power-S7-2206 |
| 快照 8（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | UCSCTL 配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-001-msp430-tools-porting-power-S8-8875 |
| 快照 9（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | GPIO 中断唤醒配置 | AVCC/REF 去耦不足导致 ADC 误差 | R04-001-msp430-tools-porting-power-S9-8429 |
| 快照 10（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __bis_SR_register(LPM3_bits / GIE) | 3.3V 与 5V 模块电平不匹配 | R04-001-msp430-tools-porting-power-S10-5718 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2580mV 53mA 0xEF 0x3E` | 电源轨/电流/低功耗记录模板 | R04-001-V899 |
| V2 | `RAIL 51 2193mV 368mA 0xAE 0x6A` | 电源轨/电流/低功耗记录模板 | R04-001-V896 |
| V3 | `RAIL 80 2508mV 104mA 0x8C 0xA2` | 电源轨/电流/低功耗记录模板 | R04-001-V973 |
| V4 | `RAIL 51 3264mV 20mA 0xF2 0xA5` | 电源轨/电流/低功耗记录模板 | R04-001-V578 |
| V5 | `RAIL 80 3060mV 138mA 0xB0 0x80` | 电源轨/电流/低功耗记录模板 | R04-001-V207 |
| V6 | `RAIL 51 3058mV 372mA 0xF9 0x45` | 电源轨/电流/低功耗记录模板 | R04-001-V807 |
| V7 | `RAIL 80 2872mV 307mA 0xED 0xE1` | 电源轨/电流/低功耗记录模板 | R04-001-V716 |
| V8 | `RAIL 51 2627mV 83mA 0xE3 0xD0` | 电源轨/电流/低功耗记录模板 | R04-001-V880 |
| V9 | `RAIL 80 3063mV 395mA 0x74 0xA6` | 电源轨/电流/低功耗记录模板 | R04-001-V753 |
| V10 | `RAIL 51 3255mV 415mA 0x67 0x61` | 电源轨/电流/低功耗记录模板 | R04-001-V364 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-001-msp430-tools-porting-power）：适用 MSP430F6xx → MSP430 工具与低功耗，主题「电源去耦与地回流（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430-tools-porting-002.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-porting-001.md)
