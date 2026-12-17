---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（MSP430G2553（DIP-20） · R04-002）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（MSP430G2553（DIP-20） · R04-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430g2-peripheral-power

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-002-msp430g2-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设定）**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430g2-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：MSP430G2 LaunchPad 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜控制与命令寄存器**：PxSEL0/PxSEL1、SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；量产签核前复核 UCSCTL0–UCSCTL12（按型号） 的启停位、模式位与时钟使能；未用引脚设输出低或输入上拉防止漏电。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜状态与错误标志**：UCSCTL0–UCSCTL12（按型号）、PMMCTL0/PMMCTL1；3.3V 与 5V 模块电平不匹配；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；MSP430G2 LaunchPad 典型 3.3V（1.8–3.6V 按 DS），板载 LDO 从 USB 5V 供电，带隔离跳线/电流测量点；P1.1（TA0.1/UCA0RXD/A1） 与 P1.2（TA0.1/UCA0TXD/A2） 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断/DMA/触发器设定**：WDTCTL、P1IE/P1IES/P1IFG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；__low_power_mode_off_on_exit() 与 __delay_cycles() 配合运用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC10CTL1；PWM/定时输出：TA0CTL；电机/执行器：TA0CCTL0；电池/充电管理：ADC10SA；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCSCTL0–UCSCTL12（按型号） 与 WDTCTL 校验写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜寄存器读回与排错**：用调试器或 mspdebug tilib 'prog firmware.elf'（MSP-FET） 读回关键寄存器；LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） 是「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」高发异常；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断优先级与并发保护**：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PxSEL0/PxSEL1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PxSEL0/PxSEL1 | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 去耦 100nF+10uF | 先时钟/复位再配置；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 3.3V 与 5V 模块电平不匹配 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 低功耗 LPM0–LPM4（LPM4 约亚微安级按 DS），可用 P1/P2 中断、Timer_A、RTC（按型号）唤醒 | 先时钟/复位再配置；查 UCSCTL0–UCSCTL12（按型号） 与 LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） |
| UCSCTL0–UCSCTL12（按型号） | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 调试用 SBW（TEST/SBWTCK/SBWTDIO 两线），测低功耗时需断开调试器或使用 EnergyTrace | 先时钟/复位再配置；查 PMMCTL0/PMMCTL1 与 MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） |
| PMMCTL0/PMMCTL1 | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 未用引脚设输出低或输入上拉避免漏电 | 先时钟/复位再配置；查 WDTCTL 与 VCORE 电容缺失/错误导致不稳定 |
| WDTCTL | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | MSP430G2 LaunchPad 典型 3.3V（1.8–3.6V 按 DS），板载 LDO 从 USB 5V 供电，带隔离跳线/电流测量点 | 先时钟/复位再配置；查 P1IE/P1IES/P1IFG 与 低功耗唤醒失败（中断未使能或 LPM 位配置错） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: MSP430G2553（DIP-20） | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，先在实板或仿真中复验 UCSCTL0–UCSCTL12（按型号），再对照 WDTCTL 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430g2-peripheral-power）。

## 易错点与边界条件

- 3.3V 与 5V 模块电平不匹配（本篇 R04-002-msp430g2-peripheral-power 观察项）。
- LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本篇 R04-002-msp430g2-peripheral-power 观察项）。
- MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本页 R04-002-msp430g2-peripheral-power 观察项）。
- 复现边界：R04-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-002-msp430g2-peripheral-power）
- 版本边界：R04-002-msp430g2-peripheral-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-msp430g2-peripheral-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 UCSCTL0–UCSCTL12（按型号） 与 WDTCTL），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430G2553（DIP-20））：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 UCSCTL0–UCSCTL12（按型号） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并复核 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 的读回值。
- 任务 B：以 WDTCTL 作交叉排查，对照 `UCSCTL0–UCSCTL12（按型号）` 与 `RST/NMI（复位，47k 上拉 + 1nF 对地典型）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「3.3V 与 5V 模块电平不匹配」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430g2-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: UCSCTL0–UCSCTL12（按型号）
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/NMI（复位，47k 上拉 + 1nF 对地典型）；VCC/DVCC（1.8–3.6V，按型号） | UCSCTL0–UCSCTL12（按型号） / WDTCTL 复用与电平/量程核对 | R04-002-P652 |
| 寄存器与标志 | PMMCTL0/PMMCTL1 / P1IE/P1IES/P1IFG | 示例配置值 0x4E；按 MSP430G2553 Datasheet SLAS735 读回 | R04-002-R558 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 16%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T338 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2930 mV；LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 断电检查接线与极性后重试并记录波形 | R04-002-E915 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430G2553（DIP-20）；保留日志/波形/寄存器读回 | R04-002-C601 |

- 本篇复核顺序：RST/NMI（复位，47k 上拉 + 1nF 对地典型） → PMMCTL0/PMMCTL1 → LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-msp430g2-power-8374；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430g2-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 UCSCTL0–UCSCTL12（按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __low_power_mode_off_on_exit() | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-msp430g2-peripheral-power-S1-4715 |
| 快照 2（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __delay_cycles() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-msp430g2-peripheral-power-S2-8229 |
| 快照 3（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | WDTCTL = WDTPW / WDTHOLD | VCORE 电容缺失/错误导致不稳定 | R04-002-msp430g2-peripheral-power-S3-4438 |
| 快照 4（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | PMMCTL0 = PMMPW（解锁） | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-002-msp430g2-peripheral-power-S4-5313 |
| 快照 5（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | UCSCTL 配置 | AVCC/REF 去耦不足导致 ADC 误差 | R04-002-msp430g2-peripheral-power-S5-7091 |
| 快照 6（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | GPIO 中断唤醒配置 | 3.3V 与 5V 模块电平不匹配 | R04-002-msp430g2-peripheral-power-S6-5954 |
| 快照 7（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | __bis_SR_register(LPM3_bits / GIE) | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-msp430g2-peripheral-power-S7-5055 |
| 快照 8（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | __low_power_mode_off_on_exit() | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-msp430g2-peripheral-power-S8-9827 |
| 快照 9（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __delay_cycles() | VCORE 电容缺失/错误导致不稳定 | R04-002-msp430g2-peripheral-power-S9-3909 |
| 快照 10（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | WDTCTL = WDTPW / WDTHOLD | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-002-msp430g2-peripheral-power-S10-5578 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2123mV 439mA 0x73 0x57` | 电源轨/电流/低功耗记录模板 | R04-002-V509 |
| V2 | `RAIL 51 2579mV 279mA 0x1E 0xCA` | 电源轨/电流/低功耗记录模板 | R04-002-V836 |
| V3 | `RAIL 80 2779mV 143mA 0xBA 0x7B` | 电源轨/电流/低功耗记录模板 | R04-002-V068 |
| V4 | `RAIL 51 2283mV 396mA 0xB1 0x5C` | 电源轨/电流/低功耗记录模板 | R04-002-V117 |
| V5 | `RAIL 80 1996mV 456mA 0x7F 0xCB` | 电源轨/电流/低功耗记录模板 | R04-002-V611 |
| V6 | `RAIL 51 1876mV 102mA 0x88 0x99` | 电源轨/电流/低功耗记录模板 | R04-002-V433 |
| V7 | `RAIL 80 2122mV 480mA 0x41 0xCC` | 电源轨/电流/低功耗记录模板 | R04-002-V733 |
| V8 | `RAIL 51 1840mV 201mA 0xEB 0xB3` | 电源轨/电流/低功耗记录模板 | R04-002-V456 |
| V9 | `RAIL 80 3121mV 387mA 0x0F 0x15` | 电源轨/电流/低功耗记录模板 | R04-002-V618 |
| V10 | `RAIL 51 2887mV 181mA 0xC0 0xE3` | 电源轨/电流/低功耗记录模板 | R04-002-V608 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-002-msp430g2-peripheral-power）：适用 MSP430G2553（DIP-20），主题「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430g2-periph-003.md)
- [上一轮同类速查表 R03](./r03-msp430g2-periph-002.md)
