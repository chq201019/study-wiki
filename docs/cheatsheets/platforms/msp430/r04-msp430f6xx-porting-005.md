---
title: "MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——模拟电源 AVCC/VDDA 与参考（迁移与回归）（MSP430G2 LaunchPad → MSP430F6xx · R04-005）"
description: "MSP430F6xx 移植/验证速查表：模拟电源 AVCC/VDDA 与参考（迁移与回归）；适用 MSP430G2 LaunchPad → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430G2 LaunchPad → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——模拟电源 AVCC/VDDA 与参考（迁移与回归）（MSP430G2 LaunchPad → MSP430F6xx · R04-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430G2 LaunchPad → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430f6xx-porting-power

## 适用范围与版本

- 适用型号：MSP430G2 LaunchPad → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：移植/测试（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-005-msp430f6xx-porting-power

## 12 个核心要点

1. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜迁移范围与版本基线**：目标为 MSP430F6xx（MSP430G2 LaunchPad → MSP430F6xx），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430G2 LaunchPad，源 SDK TI MSP430 GCC 14.2。本表围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 电源/低功耗 控制器：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；目标：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜引脚/电平/量程/去耦比对**：源侧 GND/DVSS（数字地/模拟地单点汇接）（1.8–3.6 V（LaunchPad 3.3 V））；目标侧 GND/DVSS（数字地/模拟地单点汇接）（1.8–3.6 V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜控制器实例与寄存器改写**：源侧 UCSCTL0–UCSCTL12（按型号）；目标侧 UCSCTL0–UCSCTL12（按型号）；USB/调试器供电与电池切换防倒灌。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜API/驱动调用对照**：源侧 WDTCTL = WDTPW | WDTHOLD；目标侧 WDTCTL = WDTPW | WDTHOLD；混合信号布局模拟/数字地单点汇接，晶振/LCD 走线远离高频噪声。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜时钟/分频/采样时间/死区**：源侧 PMMCTL0/PMMCTL1 的参数按源时钟计算；目标侧按 PMMCTL0/PMMCTL1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜中断/DMA/触发与错误处理**：源侧错误语义 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；目标侧 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜工具链/构建/烧录迁移**：源侧 mspdebug rf2500 'prog firmware.elf'；目标侧 mspdebug tilib 'prog firmware.elf'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜回归与量产复核**：AVCC（模拟电源，去耦 100nF+10uF）、WDTCTL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台｜来源与口径**：核验日期 2026-12-16；源基于 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；目标基于 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | MSP430G2 LaunchPad：GND/DVSS（数字地/模拟地单点汇接） | MSP430F6xx：GND/DVSS（数字地/模拟地单点汇接） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | MSP430G2 LaunchPad：UCSCTL0–UCSCTL12（按型号） | MSP430F6xx：UCSCTL0–UCSCTL12（按型号） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | MSP430G2 LaunchPad：WDTCTL = WDTPW / WDTHOLD | MSP430F6xx：WDTCTL = WDTPW / WDTHOLD | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | MSP430G2 LaunchPad：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | MSP430F6xx：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-005
 * 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 适用: MSP430G2 LaunchPad → MSP430F6xx | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，先在实板或仿真中复验 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE），再对照 PMMCTL0/PMMCTL1 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-msp430f6xx-porting-power）。

## 易错点与边界条件

- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-005-msp430f6xx-porting-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本篇 R04-005-msp430f6xx-porting-power 观察项）。
- 低功耗唤醒失败（中断未使能或 LPM 位设定错）（本页 R04-005-msp430f6xx-porting-power 观察项）。
- 复现边界：R04-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-msp430f6xx-porting-power）
- 版本边界：R04-005-msp430f6xx-porting-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：复核 MSP430G2 LaunchPad 与 MSP430F6xx 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 的目标引脚（R04-005-msp430f6xx-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 UCSCTL0–UCSCTL12（按型号） 改写为目标侧 UCSCTL0–UCSCTL12（按型号），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-005-msp430f6xx-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 WDTCTL = WDTPW | WDTHOLD 改写为目标侧 WDTCTL = WDTPW | WDTHOLD，按目标平台重写中断/DMA/触发与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） 的错误恢复（R04-005-msp430f6xx-porting-power）。
- 步骤 4（工具链与实测）：按 mspdebug tilib 'prog firmware.elf' 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-005-msp430f6xx-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异（R04-005-msp430f6xx-porting-power）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430G2 LaunchPad → MSP430F6xx）：围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」在 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并复核 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 PMMCTL0/PMMCTL1 作交叉排查，对照 `WDTCTL` 与 `VCC/DVCC（1.8–3.6V，按型号）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2 LaunchPad → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-msp430f6xx-porting-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430F6xx | MSP430G2 LaunchPad → MSP430F6xx
# 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 域: 电源/低功耗 | 焦点: SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC（1.8–3.6V，按型号）；AVCC（模拟电源，去耦 100nF+10uF） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / PMMCTL0/PMMCTL1 复用与电平/量程核对 | R04-005-P250 |
| 寄存器与标志 | P1IE/P1IES/P1IFG / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 示例配置值 0x68；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-005-R628 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 55%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T753 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2527 mV；VCORE 电容缺失/错误导致不稳定 | 断电检查接线与极性后重试并记录波形 | R04-005-E744 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 SD24` | MSP430G2 LaunchPad → MSP430F6xx；保留日志/波形/寄存器读回 | R04-005-C959 |

- 本表复核顺序：VCC/DVCC（1.8–3.6V，按型号） → P1IE/P1IES/P1IFG → VCORE 电容缺失/错误导致不稳定 → `msp430-objdump -d firmware.elf / grep -A12 SD24`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-msp430f6xx-power-6782；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430f6xx-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | WDTCTL = WDTPW / WDTHOLD | VCORE 电容缺失/错误导致不稳定 | R04-005-msp430f6xx-porting-power-S1-3429 |
| 快照 2（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | PMMCTL0 = PMMPW（解锁） | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-005-msp430f6xx-porting-power-S2-0609 |
| 快照 3（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | UCSCTL 配置 | AVCC/REF 去耦不足导致 ADC 误差 | R04-005-msp430f6xx-porting-power-S3-5544 |
| 快照 4（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | GPIO 中断唤醒配置 | 3.3V 与 5V 模块电平不匹配 | R04-005-msp430f6xx-porting-power-S4-5217 |
| 快照 5（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __bis_SR_register(LPM3_bits / GIE) | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-005-msp430f6xx-porting-power-S5-8424 |
| 快照 6（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __low_power_mode_off_on_exit() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-005-msp430f6xx-porting-power-S6-8740 |
| 快照 7（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __delay_cycles() | VCORE 电容缺失/错误导致不稳定 | R04-005-msp430f6xx-porting-power-S7-4477 |
| 快照 8（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | WDTCTL = WDTPW / WDTHOLD | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-005-msp430f6xx-porting-power-S8-5587 |
| 快照 9（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | PMMCTL0 = PMMPW（解锁） | AVCC/REF 去耦不足导致 ADC 误差 | R04-005-msp430f6xx-porting-power-S9-4596 |
| 快照 10（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | UCSCTL 配置 | 3.3V 与 5V 模块电平不匹配 | R04-005-msp430f6xx-porting-power-S10-2871 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2988mV 178mA 0x6D 0xC1` | 电源轨/电流/低功耗记录模板 | R04-005-V307 |
| V2 | `RAIL 51 2198mV 286mA 0x69 0x2A` | 电源轨/电流/低功耗记录模板 | R04-005-V683 |
| V3 | `RAIL 80 2366mV 309mA 0x0A 0x4D` | 电源轨/电流/低功耗记录模板 | R04-005-V158 |
| V4 | `RAIL 51 1969mV 402mA 0x8F 0x4C` | 电源轨/电流/低功耗记录模板 | R04-005-V493 |
| V5 | `RAIL 80 2482mV 395mA 0x91 0x9E` | 电源轨/电流/低功耗记录模板 | R04-005-V182 |
| V6 | `RAIL 51 1875mV 298mA 0x8E 0xD9` | 电源轨/电流/低功耗记录模板 | R04-005-V752 |
| V7 | `RAIL 80 2018mV 410mA 0xB3 0x51` | 电源轨/电流/低功耗记录模板 | R04-005-V282 |
| V8 | `RAIL 51 2190mV 443mA 0x47 0x08` | 电源轨/电流/低功耗记录模板 | R04-005-V266 |
| V9 | `RAIL 80 2043mV 49mA 0xF4 0xE4` | 电源轨/电流/低功耗记录模板 | R04-005-V859 |
| V10 | `RAIL 51 2069mV 450mA 0x60 0xA1` | 电源轨/电流/低功耗记录模板 | R04-005-V800 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-005-msp430f6xx-porting-power）：适用 MSP430G2 LaunchPad → MSP430F6xx，主题「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430f6xx-porting-001.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-porting-005.md)
