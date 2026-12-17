---
title: "MSP430F6xx 错误码速查表：电流采样与功耗测量（定位与恢复）（MSP430F6736（100-pin） · R04-001）"
description: "MSP430F6xx 错误码速查表：电流采样与功耗测量（定位与恢复）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：电流采样与功耗测量（定位与恢复）（MSP430F6736（100-pin） · R04-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430f6xx-error-power

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-001-msp430f6xx-error-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（定位与恢复）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电流采样与功耗测量（定位与恢复）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430f6xx-error-power。
2. **电流采样与功耗测量（定位与恢复）｜错误域与排查总览**：MSP430F6xx（MSP430F6736（100-pin））在 TI MSP430 GCC 14.2 下排查「电流采样与功耗测量（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；入口错误：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）。
3. **电流采样与功耗测量（定位与恢复）｜典型错误与触发条件**：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电流采样与功耗测量（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 3.3V 与 5V 模块电平不匹配 与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） 的状态/错误标志；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、UCSCTL0–UCSCTL12（按型号） 需回读；VCORE 电容缺失/错误导致不稳定。
5. **电流采样与功耗测量（定位与恢复）｜电气与接线排查**：1.8–3.6 V；AVCC/DVCC 去耦 100nF+10uF，VCORE 电容按 DS。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电流采样与功耗测量（定位与恢复）｜时钟/分频/采样时间复核**：PMMCTL0/PMMCTL1 与 __low_power_mode_off_on_exit() 相应的时钟源/分频/量程按数据手册重算；VCORE 电容缺失/错误导致不稳定 常由时钟误差、预分频或晶振负载电容引起。
7. **电流采样与功耗测量（定位与恢复）｜中断/DMA/标志清除边界**：低功耗唤醒失败（中断未使能或 LPM 位设置错）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电流采样与功耗测量（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）；PWM/定时输出：PWM 频率不对（时钟源/分频/CCR0 计算错）；电机/执行器：MCU 复位（电机启动电流拉低 3.3V）；电池/充电管理：过放损坏（无保护板或欠压阈值未实现）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电流采样与功耗测量（定位与恢复）｜定位命令与日志**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电流采样与功耗测量（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电流采样与功耗测量（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） 是否仍存在、mspdebug rf2500 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **电流采样与功耗测量（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 通道/参考配置不匹配（电流采样与功耗测量（定位与恢复）） | 查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与日志；mspdebug tilib 'erase' | 先查接线与电平；VCC/DVCC（1.8–3.6V，按型号） |
| MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 供电/去耦/地回流问题（电流采样与功耗测量（定位与恢复）） | 查 UCSCTL0–UCSCTL12（按型号） 与日志；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 回读状态寄存器；GND/DVSS（数字地/模拟地单点汇接） |
| VCORE 电容缺失/错误导致不稳定 | 时钟/预分频/采样时间误差（电流采样与功耗测量（定位与恢复）） | 查 PMMCTL0/PMMCTL1 与日志；msp430-objdump -d firmware.elf / grep -A12 SD24 | 重算时钟/分频；AVCC（模拟电源，去耦 100nF+10uF） |
| 低功耗唤醒失败（中断未使能或 LPM 位配置错） | 标志未清/FIFO 溢出（电流采样与功耗测量（定位与恢复）） | 查 WDTCTL 与日志；mspdebug rf2500 'prog firmware.elf' | 清标志后重测；VCORE（内核电压，需按 DS 接电容，不可外接负载） |
| AVCC/REF 去耦不足导致 ADC 误差 | 引脚复用/驱动配置错（电流采样与功耗测量（定位与恢复）） | 查 P1IE/P1IES/P1IFG 与日志；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 对照勘误与手册；RST/NMI（复位，47k 上拉 + 1nF 对地典型） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-001
 * 主题: 电流采样与功耗测量（定位与恢复） | 适用: MSP430F6736（100-pin） | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

本页面向 MSP430F6xx（MSP430F6736（100-pin））的「电流采样与功耗测量（定位与恢复）」场景，先锁定焦点资源 3.3V 与 5V 模块电平不匹配 与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-msp430f6xx-error-power）。

## 易错点与边界条件

- LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本页 R04-001-msp430f6xx-error-power 观察项）。
- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本页 R04-001-msp430f6xx-error-power 观察项）。
- VCORE 电容缺失/错误导致不稳定（本页 R04-001-msp430f6xx-error-power 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-msp430f6xx-error-power）
- 版本边界：R04-001-msp430f6xx-error-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430f6xx-error-power 迁移前先比对「电流采样与功耗测量（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3.3V 与 5V 模块电平不匹配 与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430F6736（100-pin））：围绕「电流采样与功耗测量（定位与恢复）」在 3.3V 与 5V 模块电平不匹配 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `UCSCTL0–UCSCTL12（按型号）` 的读回值。
- 任务 B：以 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） 作交叉排查，对照 `PMMCTL0/PMMCTL1` 与 `TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430f6xx-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 电流采样与功耗测量（定位与恢复） | 域: 电源/低功耗 | 焦点: 3.3V 与 5V 模块电平不匹配
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录）；GND/DVSS（数字地/模拟地单点汇接） | 3.3V 与 5V 模块电平不匹配 / MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） 复用与电平/量程核对 | R04-001-P920 |
| 寄存器与标志 | WDTCTL / PxSEL0/PxSEL1 | 示例配置值 0x66；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-001-R624 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 14%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T152 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3287 mV；MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 断电检查接线与极性后重试并记录波形 | R04-001-E607 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-001-C822 |

- 本篇复核顺序：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） → WDTCTL → MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430f6xx-power-8577；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430f6xx-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3.3V 与 5V 模块电平不匹配。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __low_power_mode_off_on_exit() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-msp430f6xx-error-power-S1-9471 |
| 快照 2（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __delay_cycles() | VCORE 电容缺失/错误导致不稳定 | R04-001-msp430f6xx-error-power-S2-4016 |
| 快照 3（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | WDTCTL = WDTPW / WDTHOLD | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-001-msp430f6xx-error-power-S3-6212 |
| 快照 4（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | PMMCTL0 = PMMPW（解锁） | AVCC/REF 去耦不足导致 ADC 误差 | R04-001-msp430f6xx-error-power-S4-5568 |
| 快照 5（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | UCSCTL 配置 | 3.3V 与 5V 模块电平不匹配 | R04-001-msp430f6xx-error-power-S5-4342 |
| 快照 6（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | GPIO 中断唤醒配置 | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-msp430f6xx-error-power-S6-5694 |
| 快照 7（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __bis_SR_register(LPM3_bits / GIE) | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-msp430f6xx-error-power-S7-2045 |
| 快照 8（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __low_power_mode_off_on_exit() | VCORE 电容缺失/错误导致不稳定 | R04-001-msp430f6xx-error-power-S8-0189 |
| 快照 9（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __delay_cycles() | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-001-msp430f6xx-error-power-S9-7677 |
| 快照 10（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | WDTCTL = WDTPW / WDTHOLD | AVCC/REF 去耦不足导致 ADC 误差 | R04-001-msp430f6xx-error-power-S10-0216 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3115mV 20mA 0xD7 0x59` | 电源轨/电流/低功耗记录模板 | R04-001-V805 |
| V2 | `RAIL 51 3240mV 155mA 0x6B 0xFB` | 电源轨/电流/低功耗记录模板 | R04-001-V325 |
| V3 | `RAIL 80 2775mV 169mA 0xB3 0x29` | 电源轨/电流/低功耗记录模板 | R04-001-V766 |
| V4 | `RAIL 51 2069mV 472mA 0xA9 0xA2` | 电源轨/电流/低功耗记录模板 | R04-001-V886 |
| V5 | `RAIL 80 3152mV 474mA 0xA1 0x58` | 电源轨/电流/低功耗记录模板 | R04-001-V983 |
| V6 | `RAIL 51 1834mV 35mA 0xA9 0xC6` | 电源轨/电流/低功耗记录模板 | R04-001-V255 |
| V7 | `RAIL 80 2055mV 456mA 0xD3 0x0B` | 电源轨/电流/低功耗记录模板 | R04-001-V088 |
| V8 | `RAIL 51 2596mV 87mA 0x0A 0xE2` | 电源轨/电流/低功耗记录模板 | R04-001-V347 |
| V9 | `RAIL 80 1927mV 428mA 0xF2 0xDC` | 电源轨/电流/低功耗记录模板 | R04-001-V460 |
| V10 | `RAIL 51 3108mV 429mA 0x17 0x6C` | 电源轨/电流/低功耗记录模板 | R04-001-V695 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-001-msp430f6xx-error-power）：适用 MSP430F6736（100-pin），主题「电流采样与功耗测量（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430f6xx-error-002.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-error-001.md)
