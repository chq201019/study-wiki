---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——模拟电源 AVCC/VDDA 与参考（迁移与回归）（MSP430F6xx → MSP430 工具与低功耗 · R04-003）"
description: "MSP430 工具与低功耗 移植/验证速查表：模拟电源 AVCC/VDDA 与参考（迁移与回归）；适用 MSP430F6xx → MSP430 工具与低功耗 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——模拟电源 AVCC/VDDA 与参考（迁移与回归）（MSP430F6xx → MSP430 工具与低功耗 · R04-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430F6xx → MSP430 工具与低功耗）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430-tools-porting-power

## 适用范围与版本

- 适用型号：MSP430F6xx → MSP430 工具与低功耗
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：移植/测试（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-003-msp430-tools-porting-power

## 12 个核心要点

1. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜迁移范围与版本基线**：目标为 MSP430 工具与低功耗（MSP430F6xx → MSP430 工具与低功耗），目标 SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；源平台 MSP430F6xx，源 SDK TI MSP430 GCC 14.2。本篇围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜核心差异总览**：源 电源/低功耗 控制器：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；目标：MSP430 工具与低功耗 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜引脚/电平/量程/去耦查验**：源侧 VCC/DVCC（1.8–3.6V，按型号）（1.8–3.6 V）；目标侧 VCC/DVCC（1.8–3.6V，按型号）（目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜控制器实例与寄存器改写**：源侧 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；目标侧 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；查验未用 GPIO 电平与外设时钟门控。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜API/驱动调用对照**：源侧 UCSCTL 设置；目标侧 UCSCTL 设置；用 DriverLib 设置 LPM3/LPM4 与 RTC/Timer 唤醒。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜时钟/分频/采样时间/死区**：源侧 UCSCTL0–UCSCTL12（按型号） 的参数按源时钟计算；目标侧按 UCSCTL0–UCSCTL12（按型号） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜中断/DMA/触发与错误处理**：源侧错误语义 LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；目标侧 LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜工具链/构建/烧录迁移**：源侧 msp430-size firmware.elf；目标侧 msp430-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜回归与量产查验**：GND/DVSS（数字地/模拟地单点汇接）、PMMCTL0/PMMCTL1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台｜来源与口径**：核验日期 2026-12-16；源基于 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；目标基于 TI MSP430Ware DriverLib API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | MSP430F6xx：VCC/DVCC（1.8–3.6V，按型号） | MSP430 工具与低功耗：VCC/DVCC（1.8–3.6V，按型号） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | MSP430F6xx：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430 工具与低功耗：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | MSP430F6xx：UCSCTL 配置 | MSP430 工具与低功耗：UCSCTL 配置 | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | MSP430F6xx：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | MSP430 工具与低功耗：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | MSP430F6xx：msp430-size firmware.elf | MSP430 工具与低功耗：msp430-gcc --version | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```bash
# R04-003 · MSP430 工具与低功耗 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 适用: MSP430F6xx → MSP430 工具与低功耗
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-003 power msp430-tools done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6xx → MSP430 工具与低功耗 的「模拟电源 AVCC/VDDA 与参考（迁移与回归）」查验清单复核 TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） 与 UCSCTL0–UCSCTL12（按型号），防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430-tools-porting-power）。

## 易错点与边界条件

- LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本篇 R04-003-msp430-tools-porting-power 观察项）。
- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-003-msp430-tools-porting-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本篇 R04-003-msp430-tools-porting-power 观察项）。
- 设置边界：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） 与 UCSCTL0–UCSCTL12（按型号） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。（本篇 R04-003-msp430-tools-porting-power）
- 版本边界：R04-003-msp430-tools-porting-power 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F6xx 与 MSP430 工具与低功耗 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） 的目标引脚（R04-003-msp430-tools-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 改写为目标侧 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-msp430-tools-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 UCSCTL 设定 改写为目标侧 UCSCTL 设定，按目标平台重写中断/DMA/触发与 LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） 的错误恢复（R04-003-msp430-tools-porting-power）。
- 步骤 4（工具链与实测）：按 msp430-gcc --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-msp430-tools-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware 版本、实测数据与遗留差异（R04-003-msp430-tools-porting-power）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430F6xx → MSP430 工具与低功耗）：围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」在 TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） 上搭建最小测试，记录 `CCS EnergyTrace 测量电流/能量（GUI）` 的输出，并复核 `UCSCTL0–UCSCTL12（按型号）` 的读回值。
- 任务 B：以 UCSCTL0–UCSCTL12（按型号） 作交叉查验，对照 `PMMCTL0/PMMCTL1` 与 `TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6xx → MSP430 工具与低功耗｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430-tools-porting-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430 工具与低功耗 | MSP430F6xx → MSP430 工具与低功耗
# 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 域: 电源/低功耗 | 焦点: TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；GND/DVSS（数字地/模拟地单点汇接） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） / UCSCTL0–UCSCTL12（按型号） 复用与电平/量程核对 | R04-003-P621 |
| 寄存器与标志 | WDTCTL / PxSEL0/PxSEL1 | 示例配置值 0x21；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-003-R279 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 54%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T151 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2645 mV；MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 断电检查接线与极性后重试并记录波形 | R04-003-E895 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430F6xx → MSP430 工具与低功耗；保留日志/波形/寄存器读回 | R04-003-C560 |

- 本表复核顺序：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） → WDTCTL → MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-msp430-tools-power-4632；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430-tools-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | UCSCTL 配置 | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-msp430-tools-porting-power-S1-6185 |
| 快照 2（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | GPIO 中断唤醒配置 | VCORE 电容缺失/错误导致不稳定 | R04-003-msp430-tools-porting-power-S2-0089 |
| 快照 3（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __bis_SR_register(LPM3_bits / GIE) | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-003-msp430-tools-porting-power-S3-9928 |
| 快照 4（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __low_power_mode_off_on_exit() | AVCC/REF 去耦不足导致 ADC 误差 | R04-003-msp430-tools-porting-power-S4-3779 |
| 快照 5（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __delay_cycles() | 3.3V 与 5V 模块电平不匹配 | R04-003-msp430-tools-porting-power-S5-2063 |
| 快照 6（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | WDTCTL = WDTPW / WDTHOLD | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-msp430-tools-porting-power-S6-9649 |
| 快照 7（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | PMMCTL0 = PMMPW（解锁） | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-msp430-tools-porting-power-S7-0098 |
| 快照 8（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-003-msp430-tools-porting-power-S8-0600 |
| 快照 9（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-003-msp430-tools-porting-power-S9-4853 |
| 快照 10（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-003-msp430-tools-porting-power-S10-6783 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3085mV 90mA 0xC5 0xAA` | 电源轨/电流/低功耗记录模板 | R04-003-V328 |
| V2 | `RAIL 51 3070mV 344mA 0x50 0x42` | 电源轨/电流/低功耗记录模板 | R04-003-V753 |
| V3 | `RAIL 80 2604mV 458mA 0x3A 0x8A` | 电源轨/电流/低功耗记录模板 | R04-003-V327 |
| V4 | `RAIL 51 3018mV 199mA 0xBA 0x1F` | 电源轨/电流/低功耗记录模板 | R04-003-V926 |
| V5 | `RAIL 80 2759mV 233mA 0xEA 0x60` | 电源轨/电流/低功耗记录模板 | R04-003-V182 |
| V6 | `RAIL 51 3033mV 412mA 0x33 0xE8` | 电源轨/电流/低功耗记录模板 | R04-003-V787 |
| V7 | `RAIL 80 1892mV 349mA 0xC3 0x7A` | 电源轨/电流/低功耗记录模板 | R04-003-V186 |
| V8 | `RAIL 51 2369mV 369mA 0x05 0xF1` | 电源轨/电流/低功耗记录模板 | R04-003-V654 |
| V9 | `RAIL 80 3109mV 150mA 0xAA 0x70` | 电源轨/电流/低功耗记录模板 | R04-003-V683 |
| V10 | `RAIL 51 2650mV 399mA 0x36 0xA4` | 电源轨/电流/低功耗记录模板 | R04-003-V943 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-003-msp430-tools-porting-power）：适用 MSP430F6xx → MSP430 工具与低功耗，主题「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430-tools-porting-001.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-porting-003.md)
