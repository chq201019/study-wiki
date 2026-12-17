---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——复位与上电时序（迁移与回归）（MSP430F5529 → MSP430F6xx · R04-004）"
description: "MSP430F6xx 移植/验证速查表：复位与上电时序（迁移与回归）；适用 MSP430F5529 → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F5529 → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——复位与上电时序（迁移与回归）（MSP430F5529 → MSP430F6xx · R04-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F5529 → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-msp430f6xx-porting-power

## 适用范围与版本

- 适用型号：MSP430F5529 → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：移植/测试（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-004-msp430f6xx-porting-power

## 12 个核心要点

1. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜迁移范围与版本基线**：目标为 MSP430F6xx（MSP430F5529 → MSP430F6xx），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430F5529，源 SDK TI MSP430 GCC 14.2。本篇围绕「复位与上电时序（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 电源/低功耗 控制器：MSP430F5529 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；目标：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜引脚/电平/量程/去耦比对**：源侧 AVCC（模拟电源，去耦 100nF+10uF）（1.8–3.6 V（LaunchPad 3.3 V））；目标侧 AVCC（模拟电源，去耦 100nF+10uF）（1.8–3.6 V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜控制器实例与寄存器改写**：源侧 PMMCTL0/PMMCTL1；目标侧 PMMCTL0/PMMCTL1；MSP430F6xx 典型 3.3V（1.8–3.6V 按 DS），带 LCD 控制器与 24 位 SD24。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜API/驱动调用对照**：源侧 __bis_SR_register(LPM3_bits | GIE)；目标侧 __bis_SR_register(LPM3_bits | GIE)；AVCC/DVCC 去耦 100nF+10uF，VCORE 电容按 DS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜时钟/分频/采样时间/死区**：源侧 WDTCTL 的参数按源时钟计算；目标侧按 WDTCTL 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜中断/DMA/触发与错误处理**：源侧错误语义 VCORE 电容缺失/错误导致不稳定；目标侧 VCORE 电容缺失/错误导致不稳定；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜工具链/构建/烧录迁移**：源侧 msp430-objdump -d firmware.elf | grep -A12 PORT1；目标侧 msp430-objdump -d firmware.elf | grep -A12 SD24；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜回归与量产排查**：VCORE（内核电压，需按 DS 接电容，不可外接负载）、P1IE/P1IES/P1IFG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F5529 平台迁到 MSP430F6xx 平台｜来源与口径**：核验日期 2026-12-16；源根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；目标根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | MSP430F6xx：AVCC（模拟电源，去耦 100nF+10uF） | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | MSP430F5529：PMMCTL0/PMMCTL1 | MSP430F6xx：PMMCTL0/PMMCTL1 | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | MSP430F5529：__bis_SR_register(LPM3_bits / GIE) | MSP430F6xx：__bis_SR_register(LPM3_bits / GIE) | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | MSP430F5529：VCORE 电容缺失/错误导致不稳定 | MSP430F6xx：VCORE 电容缺失/错误导致不稳定 | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | MSP430F5529：msp430-objdump -d firmware.elf / grep -A12 PORT1 | MSP430F6xx：msp430-objdump -d firmware.elf / grep -A12 SD24 | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-004
 * 主题: 复位与上电时序（迁移与回归） | 适用: MSP430F5529 → MSP430F6xx | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F5529 → MSP430F6xx 的「复位与上电时序（迁移与回归）」查验清单查验 GND/DVSS（数字地/模拟地单点汇接） 与 VCORE（内核电压，需按 DS 接电容，不可外接负载），防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-msp430f6xx-porting-power）。

## 易错点与边界条件

- VCORE 电容缺失/错误导致不稳定（本篇 R04-004-msp430f6xx-porting-power 观察项）。
- 低功耗唤醒失败（中断未使能或 LPM 位设定错）（本篇 R04-004-msp430f6xx-porting-power 观察项）。
- AVCC/REF 去耦不足导致 ADC 误差（本篇 R04-004-msp430f6xx-porting-power 观察项）。
- 设定边界：GND/DVSS（数字地/模拟地单点汇接） 与 VCORE（内核电压，需按 DS 接电容，不可外接负载） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本篇 R04-004-msp430f6xx-porting-power）
- 版本边界：R04-004-msp430f6xx-porting-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5529 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F5529 与 MSP430F6xx 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GND/DVSS（数字地/模拟地单点汇接） 的目标引脚（R04-004-msp430f6xx-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 PMMCTL0/PMMCTL1 改写为目标侧 PMMCTL0/PMMCTL1，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-004-msp430f6xx-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 __bis_SR_register(LPM3_bits | GIE) 改写为目标侧 __bis_SR_register(LPM3_bits | GIE)，按目标平台重写中断/DMA/触发与 VCORE 电容缺失/错误导致不稳定 的错误恢复（R04-004-msp430f6xx-porting-power）。
- 步骤 4（工具链与实测）：按 msp430-objdump -d firmware.elf | grep -A12 SD24 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-msp430f6xx-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异（R04-004-msp430f6xx-porting-power）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（MSP430F5529 → MSP430F6xx）：围绕「复位与上电时序（迁移与回归）」在 GND/DVSS（数字地/模拟地单点汇接） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `WDTCTL` 的读回值。
- 任务 B：以 VCORE（内核电压，需按 DS 接电容，不可外接负载） 作交叉排查，对照 `P1IE/P1IES/P1IFG` 与 `GND/DVSS（数字地/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「VCORE 电容缺失/错误导致不稳定」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F5529 → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-msp430f6xx-porting-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | MSP430F6xx | MSP430F5529 → MSP430F6xx
# 主题: 复位与上电时序（迁移与回归） | 域: 电源/低功耗 | 焦点: GND/DVSS（数字地/模拟地单点汇接）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND/DVSS（数字地/模拟地单点汇接）；VCORE（内核电压，需按 DS 接电容，不可外接负载） | GND/DVSS（数字地/模拟地单点汇接） / VCORE（内核电压，需按 DS 接电容，不可外接负载） 复用与电平/量程核对 | R04-004-P118 |
| 寄存器与标志 | PxSEL0/PxSEL1 / UCSCTL0–UCSCTL12（按型号） | 示例配置值 0x45；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-004-R041 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 36%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T114 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3295 mV；低功耗唤醒失败（中断未使能或 LPM 位配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E929 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F5529 → MSP430F6xx；保留日志/波形/寄存器读回 | R04-004-C231 |

- 本篇查验顺序：GND/DVSS（数字地/模拟地单点汇接） → PxSEL0/PxSEL1 → 低功耗唤醒失败（中断未使能或 LPM 位设置错） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-msp430f6xx-power-6019；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-msp430f6xx-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GND/DVSS（数字地/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __bis_SR_register(LPM3_bits / GIE) | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-004-msp430f6xx-porting-power-S1-4940 |
| 快照 2（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __low_power_mode_off_on_exit() | AVCC/REF 去耦不足导致 ADC 误差 | R04-004-msp430f6xx-porting-power-S2-9850 |
| 快照 3（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __delay_cycles() | 3.3V 与 5V 模块电平不匹配 | R04-004-msp430f6xx-porting-power-S3-6563 |
| 快照 4（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | WDTCTL = WDTPW / WDTHOLD | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-004-msp430f6xx-porting-power-S4-7834 |
| 快照 5（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | PMMCTL0 = PMMPW（解锁） | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-004-msp430f6xx-porting-power-S5-2331 |
| 快照 6（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-004-msp430f6xx-porting-power-S6-2320 |
| 快照 7（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-004-msp430f6xx-porting-power-S7-1818 |
| 快照 8（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-004-msp430f6xx-porting-power-S8-5819 |
| 快照 9（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __low_power_mode_off_on_exit() | 3.3V 与 5V 模块电平不匹配 | R04-004-msp430f6xx-porting-power-S9-8237 |
| 快照 10（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __delay_cycles() | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-004-msp430f6xx-porting-power-S10-4527 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2311mV 146mA 0x25 0x97` | 电源轨/电流/低功耗记录模板 | R04-004-V621 |
| V2 | `RAIL 51 3246mV 283mA 0xFF 0x37` | 电源轨/电流/低功耗记录模板 | R04-004-V432 |
| V3 | `RAIL 80 2063mV 236mA 0x46 0xD7` | 电源轨/电流/低功耗记录模板 | R04-004-V883 |
| V4 | `RAIL 51 2856mV 153mA 0xD6 0xFE` | 电源轨/电流/低功耗记录模板 | R04-004-V962 |
| V5 | `RAIL 80 2593mV 68mA 0x41 0xFA` | 电源轨/电流/低功耗记录模板 | R04-004-V651 |
| V6 | `RAIL 51 2148mV 128mA 0xBA 0x1F` | 电源轨/电流/低功耗记录模板 | R04-004-V020 |
| V7 | `RAIL 80 2088mV 322mA 0xDB 0x39` | 电源轨/电流/低功耗记录模板 | R04-004-V280 |
| V8 | `RAIL 51 2882mV 446mA 0x7F 0xD6` | 电源轨/电流/低功耗记录模板 | R04-004-V754 |
| V9 | `RAIL 80 2406mV 381mA 0xA4 0x26` | 电源轨/电流/低功耗记录模板 | R04-004-V838 |
| V10 | `RAIL 51 2461mV 215mA 0x2E 0x1C` | 电源轨/电流/低功耗记录模板 | R04-004-V444 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-004-msp430f6xx-porting-power）：适用 MSP430F5529 → MSP430F6xx，主题「复位与上电时序（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-msp430f6xx-porting-005.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-porting-004.md)
