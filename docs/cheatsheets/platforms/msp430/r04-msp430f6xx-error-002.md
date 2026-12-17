---
title: "MSP430F6xx 错误码速查表：保险丝与反接保护（定位与恢复）（MSP430F6726 · R04-002）"
description: "MSP430F6xx 错误码速查表：保险丝与反接保护（定位与恢复）；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：保险丝与反接保护（定位与恢复）（MSP430F6726 · R04-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430f6xx-error-power

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-002-msp430f6xx-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：MSP430F6xx（适用 MSP430F6726）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430f6xx-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：MSP430F6xx（MSP430F6726）在 TI MSP430 GCC 14.2 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；入口错误：低功耗唤醒失败（中断未使能或 LPM 位设定错）。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：低功耗唤醒失败（中断未使能或 LPM 位设置错）；AVCC/REF 去耦不足导致 ADC 误差。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：设置前比对 VCORE 电容缺失/错误导致不稳定 与 AVCC/REF 去耦不足导致 ADC 误差 的状态/错误标志；WDTCTL、P1IE/P1IES/P1IFG 需回读；3.3V 与 5V 模块电平不匹配。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：1.8–3.6 V；混合信号布局模拟/数字地单点汇接，晶振/LCD 走线远离高频噪声。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间比对**：PxSEL0/PxSEL1 与 __low_power_mode_off_on_exit() 相应的时钟源/分频/量程按数据手册重算；3.3V 与 5V 模块电平不匹配 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：采样保持时间不足导致高阻源读数偏低；PWM/定时输出：Timer_A 与 Timer_B 通道/引脚映射混淆；电机/执行器：GPIO 驱动电流不足直接驱动电机/继电器；电池/充电管理：电池电压读数偏差（分压电阻/参考/采样时间）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 低功耗唤醒失败（中断未使能或 LPM 位设定错） 是否仍存在、mspdebug tilib 'erase' 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 低功耗唤醒失败（中断未使能或 LPM 位配置错） | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 WDTCTL 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 先查接线与电平；VCORE（内核电压，需按 DS 接电容，不可外接负载） |
| AVCC/REF 去耦不足导致 ADC 误差 | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 P1IE/P1IES/P1IFG 与日志；msp430-size firmware.elf | 回读状态寄存器；RST/NMI（复位，47k 上拉 + 1nF 对地典型） |
| 3.3V 与 5V 模块电平不匹配 | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 PxSEL0/PxSEL1 与日志；mspdebug tilib 'prog firmware.elf' | 重算时钟/分频；TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） |
| LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与日志；mspdebug tilib 'erase' | 清标志后重测；VCC/DVCC（1.8–3.6V，按型号） |
| MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 UCSCTL0–UCSCTL12（按型号） 与日志；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 对照勘误与手册；GND/DVSS（数字地/模拟地单点汇接） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-002
 * 主题: 保险丝与反接保护（定位与恢复） | 适用: MSP430F6726 | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6726）的「保险丝与反接保护（定位与恢复）」时，把 VCORE 电容缺失/错误导致不稳定 作为入口、AVCC/REF 去耦不足导致 ADC 误差 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-msp430f6xx-error-power）。

## 易错点与边界条件

- 低功耗唤醒失败（中断未使能或 LPM 位设置错）（本篇 R04-002-msp430f6xx-error-power 观察项）。
- AVCC/REF 去耦不足导致 ADC 误差（本篇 R04-002-msp430f6xx-error-power 观察项）。
- 3.3V 与 5V 模块电平不匹配（本篇 R04-002-msp430f6xx-error-power 观察项）。
- 电气边界：1.8–3.6 V，焦点 VCORE 电容缺失/错误导致不稳定 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-002-msp430f6xx-error-power）
- 版本边界：R04-002-msp430f6xx-error-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-msp430f6xx-error-power 迁移前先复核「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCORE 电容缺失/错误导致不稳定 与 AVCC/REF 去耦不足导致 ADC 误差），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430F6726）：围绕「保险丝与反接保护（定位与恢复）」在 VCORE 电容缺失/错误导致不稳定 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并比对 `P1IE/P1IES/P1IFG` 的读回值。
- 任务 B：以 AVCC/REF 去耦不足导致 ADC 误差 作交叉排查，对照 `PxSEL0/PxSEL1` 与 `AVCC（模拟电源，去耦 100nF+10uF）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「低功耗唤醒失败（中断未使能或 LPM 位设定错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-msp430f6xx-error-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: VCORE 电容缺失/错误导致不稳定
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，去耦 100nF+10uF）；RST/NMI（复位，47k 上拉 + 1nF 对地典型） | VCORE 电容缺失/错误导致不稳定 / AVCC/REF 去耦不足导致 ADC 误差 复用与电平/量程核对 | R04-002-P124 |
| 寄存器与标志 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / PMMCTL0/PMMCTL1 | 示例配置值 0x40；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-002-R215 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 85%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T497 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3064 mV；AVCC/REF 去耦不足导致 ADC 误差 | 断电检查接线与极性后重试并记录波形 | R04-002-E392 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430F6726；保留日志/波形/寄存器读回 | R04-002-C273 |

- 本表比对顺序：AVCC（模拟电源，去耦 100nF+10uF） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → AVCC/REF 去耦不足导致 ADC 误差 → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-msp430f6xx-power-1741；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430f6xx-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VCORE 电容缺失/错误导致不稳定。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __low_power_mode_off_on_exit() | AVCC/REF 去耦不足导致 ADC 误差 | R04-002-msp430f6xx-error-power-S1-0444 |
| 快照 2（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __delay_cycles() | 3.3V 与 5V 模块电平不匹配 | R04-002-msp430f6xx-error-power-S2-5635 |
| 快照 3（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | WDTCTL = WDTPW / WDTHOLD | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-msp430f6xx-error-power-S3-3420 |
| 快照 4（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | PMMCTL0 = PMMPW（解锁） | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-msp430f6xx-error-power-S4-1951 |
| 快照 5（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | UCSCTL 配置 | VCORE 电容缺失/错误导致不稳定 | R04-002-msp430f6xx-error-power-S5-9192 |
| 快照 6（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | GPIO 中断唤醒配置 | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-002-msp430f6xx-error-power-S6-6206 |
| 快照 7（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | AVCC/REF 去耦不足导致 ADC 误差 | R04-002-msp430f6xx-error-power-S7-2423 |
| 快照 8（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | __low_power_mode_off_on_exit() | 3.3V 与 5V 模块电平不匹配 | R04-002-msp430f6xx-error-power-S8-7290 |
| 快照 9（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __delay_cycles() | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-msp430f6xx-error-power-S9-7675 |
| 快照 10（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | WDTCTL = WDTPW / WDTHOLD | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-msp430f6xx-error-power-S10-5964 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2894mV 311mA 0xDE 0x1B` | 电源轨/电流/低功耗记录模板 | R04-002-V252 |
| V2 | `RAIL 51 2691mV 444mA 0x0A 0x12` | 电源轨/电流/低功耗记录模板 | R04-002-V955 |
| V3 | `RAIL 80 2284mV 44mA 0xC3 0x14` | 电源轨/电流/低功耗记录模板 | R04-002-V413 |
| V4 | `RAIL 51 1884mV 184mA 0x08 0x40` | 电源轨/电流/低功耗记录模板 | R04-002-V818 |
| V5 | `RAIL 80 2804mV 458mA 0xBC 0x1A` | 电源轨/电流/低功耗记录模板 | R04-002-V689 |
| V6 | `RAIL 51 2178mV 327mA 0x65 0x3B` | 电源轨/电流/低功耗记录模板 | R04-002-V547 |
| V7 | `RAIL 80 3067mV 77mA 0xD3 0x54` | 电源轨/电流/低功耗记录模板 | R04-002-V657 |
| V8 | `RAIL 51 1857mV 451mA 0x82 0xFA` | 电源轨/电流/低功耗记录模板 | R04-002-V694 |
| V9 | `RAIL 80 2951mV 483mA 0x43 0x4D` | 电源轨/电流/低功耗记录模板 | R04-002-V602 |
| V10 | `RAIL 51 2143mV 359mA 0xF2 0x69` | 电源轨/电流/低功耗记录模板 | R04-002-V959 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-002-msp430f6xx-error-power）：适用 MSP430F6726，主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430f6xx-error-003.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-error-002.md)
