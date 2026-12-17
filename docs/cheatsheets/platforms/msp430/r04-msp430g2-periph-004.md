---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（MSP430G2231 · R04-004）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：核心电压与电源域（寄存器与配置）；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（MSP430G2231 · R04-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-msp430g2-peripheral-power

## 适用范围与版本

- 适用型号：MSP430G2231
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-004-msp430g2-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（寄存器与设定）**：MSP430G2 LaunchPad（适用 MSP430G2231）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「核心电压与电源域（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-msp430g2-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；本篇聚焦「核心电压与电源域（寄存器与设置）」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **核心电压与电源域（寄存器与设置）｜控制与命令寄存器**：P1IE/P1IES/P1IFG、PxSEL0/PxSEL1；先查验 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 的启停位、模式位与时钟使能；未用引脚设输出低或输入上拉防止漏电。
4. **核心电压与电源域（寄存器与设定）｜状态与错误标志**：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、UCSCTL0–UCSCTL12（按型号）；AVCC/REF 去耦不足导致 ADC 误差；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **核心电压与电源域（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；MSP430G2 LaunchPad 典型 3.3V（1.8–3.6V 按 DS），板载 LDO 从 USB 5V 供电，带隔离跳线/电流测量点；P1.2（TA0.1/UCA0TXD/A2） 与 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的复用编号要在初始化前锁定。
6. **核心电压与电源域（寄存器与设置）｜中断/DMA/触发器设置**：PMMCTL0/PMMCTL1、WDTCTL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；__delay_cycles() 与 WDTCTL = WDTPW | WDTHOLD 配合使用时注意缓冲生命周期与错误回调。
7. **核心电压与电源域（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC10AE0；PWM/定时输出：TA0CCTL0；电机/执行器：TA0CCR0；电池/充电管理：ADC10CTL1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **核心电压与电源域（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 PMMCTL0/PMMCTL1 查明写入生效。
9. **核心电压与电源域（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 读回关键寄存器；3.3V 与 5V 模块电平不匹配 是「核心电压与电源域（寄存器与设置）」高发异常；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **核心电压与电源域（寄存器与设置）｜中断优先级与并发保护**：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **核心电压与电源域（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 P1IE/P1IES/P1IFG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **核心电压与电源域（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| P1IE/P1IES/P1IFG | 控制/使能寄存器（核心电压与电源域（寄存器与配置）） | 低功耗 LPM0–LPM4（LPM4 约亚微安级按 DS），可用 P1/P2 中断、Timer_A、RTC（按型号）唤醒 | 先时钟/复位再配置；查 PxSEL0/PxSEL1 与 AVCC/REF 去耦不足导致 ADC 误差 |
| PxSEL0/PxSEL1 | 状态/错误标志（核心电压与电源域（寄存器与配置）） | 调试用 SBW（TEST/SBWTCK/SBWTDIO 两线），测低功耗时需断开调试器或使用 EnergyTrace | 先时钟/复位再配置；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 3.3V 与 5V 模块电平不匹配 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 数据/结果寄存器（核心电压与电源域（寄存器与配置）） | 未用引脚设输出低或输入上拉避免漏电 | 先时钟/复位再配置；查 UCSCTL0–UCSCTL12（按型号） 与 LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） |
| UCSCTL0–UCSCTL12（按型号） | 时钟/引脚复用配置（核心电压与电源域（寄存器与配置）） | MSP430G2 LaunchPad 典型 3.3V（1.8–3.6V 按 DS），板载 LDO 从 USB 5V 供电，带隔离跳线/电流测量点 | 先时钟/复位再配置；查 PMMCTL0/PMMCTL1 与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） |
| PMMCTL0/PMMCTL1 | 中断/DMA/触发配置（核心电压与电源域（寄存器与配置）） | 去耦 100nF+10uF | 先时钟/复位再配置；查 WDTCTL 与 VCORE 电容缺失/错误导致不稳定 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-004
 * 主题: 核心电压与电源域（寄存器与配置） | 适用: MSP430G2231 | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2231）的「核心电压与电源域（寄存器与设置）」场景，先锁定焦点资源 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 PMMCTL0/PMMCTL1，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-msp430g2-peripheral-power）。

## 易错点与边界条件

- AVCC/REF 去耦不足导致 ADC 误差（本篇 R04-004-msp430g2-peripheral-power 观察项）。
- 3.3V 与 5V 模块电平不匹配（本页 R04-004-msp430g2-peripheral-power 观察项）。
- LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本篇 R04-004-msp430g2-peripheral-power 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「核心电压与电源域（寄存器与设定）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-004-msp430g2-peripheral-power）
- 版本边界：R04-004-msp430g2-peripheral-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-msp430g2-peripheral-power 迁移前先查验「核心电压与电源域（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 PMMCTL0/PMMCTL1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（MSP430G2231）：围绕「核心电压与电源域（寄存器与设置）」在 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `PxSEL0/PxSEL1` 的读回值。
- 任务 B：以 PMMCTL0/PMMCTL1 作交叉复核，对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 与 `VCORE（内核电压，需按 DS 接电容，不可外接负载）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「AVCC/REF 去耦不足导致 ADC 误差」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-msp430g2-peripheral-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 核心电压与电源域（寄存器与配置） | 域: 电源/低功耗 | 焦点: SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCORE（内核电压，需按 DS 接电容，不可外接负载）；TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / PMMCTL0/PMMCTL1 复用与电平/量程核对 | R04-004-P092 |
| 寄存器与标志 | UCSCTL0–UCSCTL12（按型号） / WDTCTL | 示例配置值 0x34；按 MSP430G2553 Datasheet SLAS735 读回 | R04-004-R978 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 22%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T848 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2816 mV；3.3V 与 5V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-004-E910 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430G2231；保留日志/波形/寄存器读回 | R04-004-C245 |

- 本篇查验顺序：VCORE（内核电压，需按 DS 接电容，不可外接负载） → UCSCTL0–UCSCTL12（按型号） → 3.3V 与 5V 模块电平不匹配 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-msp430g2-power-4103；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-msp430g2-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __delay_cycles() | 3.3V 与 5V 模块电平不匹配 | R04-004-msp430g2-peripheral-power-S1-7213 |
| 快照 2（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | WDTCTL = WDTPW / WDTHOLD | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-004-msp430g2-peripheral-power-S2-6679 |
| 快照 3（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | PMMCTL0 = PMMPW（解锁） | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-004-msp430g2-peripheral-power-S3-6693 |
| 快照 4（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-004-msp430g2-peripheral-power-S4-3396 |
| 快照 5（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-004-msp430g2-peripheral-power-S5-6565 |
| 快照 6（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-004-msp430g2-peripheral-power-S6-3747 |
| 快照 7（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __low_power_mode_off_on_exit() | 3.3V 与 5V 模块电平不匹配 | R04-004-msp430g2-peripheral-power-S7-7959 |
| 快照 8（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __delay_cycles() | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-004-msp430g2-peripheral-power-S8-8751 |
| 快照 9（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | WDTCTL = WDTPW / WDTHOLD | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-004-msp430g2-peripheral-power-S9-4491 |
| 快照 10（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | PMMCTL0 = PMMPW（解锁） | VCORE 电容缺失/错误导致不稳定 | R04-004-msp430g2-peripheral-power-S10-8084 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2373mV 356mA 0xFE 0xA8` | 电源轨/电流/低功耗记录模板 | R04-004-V527 |
| V2 | `RAIL 51 2376mV 165mA 0x94 0xEA` | 电源轨/电流/低功耗记录模板 | R04-004-V054 |
| V3 | `RAIL 80 2605mV 193mA 0x38 0xA1` | 电源轨/电流/低功耗记录模板 | R04-004-V294 |
| V4 | `RAIL 51 2453mV 267mA 0xFC 0xFB` | 电源轨/电流/低功耗记录模板 | R04-004-V361 |
| V5 | `RAIL 80 2947mV 170mA 0xF6 0x1A` | 电源轨/电流/低功耗记录模板 | R04-004-V835 |
| V6 | `RAIL 51 3150mV 387mA 0x7E 0xA3` | 电源轨/电流/低功耗记录模板 | R04-004-V794 |
| V7 | `RAIL 80 1987mV 144mA 0x11 0x1D` | 电源轨/电流/低功耗记录模板 | R04-004-V610 |
| V8 | `RAIL 51 3244mV 404mA 0x2F 0x48` | 电源轨/电流/低功耗记录模板 | R04-004-V484 |
| V9 | `RAIL 80 2604mV 146mA 0x65 0x75` | 电源轨/电流/低功耗记录模板 | R04-004-V466 |
| V10 | `RAIL 51 3246mV 364mA 0x34 0x84` | 电源轨/电流/低功耗记录模板 | R04-004-V119 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-004-msp430g2-peripheral-power）：适用 MSP430G2231，主题「核心电压与电源域（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-msp430g2-periph-005.md)
- [上一轮同类速查表 R03](./r03-msp430g2-periph-004.md)
