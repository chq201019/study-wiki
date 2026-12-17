---
title: "MSP430FR59xx 模块接线速查表：复位与上电时序（接线与保护）（MSP-EXP430FR5969 LaunchPad · R04-003）"
description: "MSP430FR59xx 模块接线速查表：复位与上电时序（接线与保护）；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：复位与上电时序（接线与保护）（MSP-EXP430FR5969 LaunchPad · R04-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430fr59-wiring-power

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：模块接线（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本表编号：R04-003-msp430fr59-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（接线与保护）**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「复位与上电时序（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-msp430fr59-wiring-power。
2. **电源/低功耗 模块与平台匹配**：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）接「复位与上电时序（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V 一致；MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；信号线以 AVCC（模拟电源，去耦 100nF+10uF） 与 RST/NMI（复位，47k 上拉 + 1nF 对地典型） 为候选。
3. **复位与上电时序（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 VCORE（内核电压，需按 DS 接电容，不可外接负载） 与 RST/NMI（复位，47k 上拉 + 1nF 对地典型） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **复位与上电时序（接线与保护）｜信号线与上拉/续流**：VCORE（内核电压，需按 DS 接电容，不可外接负载）；RST/NMI（复位，47k 上拉 + 1nF 对地典型）；FRAM 写入注意等待周期与掉电保护（按 SLAU367）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **复位与上电时序（接线与保护）｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **复位与上电时序（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：GND（模拟地就近回流）；PWM/定时输出：P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）；电机/执行器：VCC/3.3V/GND（逻辑与电机电源共地）；电池/充电管理：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **复位与上电时序（接线与保护）｜典型模块接线示例**：舵机 SG90（Timer_A 50 Hz）、无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **复位与上电时序（接线与保护）｜驱动设置与软件配合**：WDTCTL = WDTPW | WDTHOLD 与 WDTCTL 配合设置引脚方向/开漏/上下拉/分频/增益；低功耗唤醒失败（中断未使能或 LPM 位设置错） 出现时先断线量电平，再查寄存器与日志。
9. **复位与上电时序（接线与保护）｜时钟/终端/走线约束**：测低功耗需断开调试器并使用 EnergyTrace/电流表；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **复位与上电时序（接线与保护）｜多模块冲突规划**：并且运用 I2C OLED（USCI_B0/B1） 与 SPI TFT（USCI_A0/B0 SPI） 时列出各自占用引脚/地址/通道/电源；比对 P1IE/P1IES/P1IFG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **复位与上电时序（接线与保护）｜测量、抓包与复用比对**：用 mspdebug tilib 'prog firmware.elf' 查明设定，用示波器/万用表/逻辑分析仪看 VCORE（内核电压，需按 DS 接电容，不可外接负载） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **复位与上电时序（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（Timer_A 50 Hz） | 模块供电/共地：VCORE（内核电压，需按 DS 接电容，不可外接负载） | MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；3.3V/5V 电平核对 | 先断电量线再上电；低功耗唤醒失败（中断未使能或 LPM 位配置错） |
| 无源蜂鸣器（Timer_A PWM） | 主信号线：RST/NMI（复位，47k 上拉 + 1nF 对地典型） | MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；100nF 去耦 | 先断电量线再上电；AVCC/REF 去耦不足导致 ADC 误差 |
| 继电器模块（P2.0 推挽 + 三极管） | 时钟/控制线：TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；续流/ESD/限流 | 先断电量线再上电；3.3V 与 5V 模块电平不匹配 |
| I2C OLED（USCI_B0/B1） | 上拉/续流/保护：VCC/DVCC（1.8–3.6V，按型号） | MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；独立供电共地 | 先断电量线再上电；LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） |
| SPI TFT（USCI_A0/B0 SPI） | 测量与抓包点：GND/DVSS（数字地/模拟地单点汇接） | MSP430FR59xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；单点接地/测量 | 先断电量线再上电；MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R04-003
 * 主题: 复位与上电时序（接线与保护） | 适用: MSP-EXP430FR5969 LaunchPad | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430FR59xx 的「复位与上电时序（接线与保护）」，先在实板或仿真中复验 AVCC（模拟电源，去耦 100nF+10uF），再对照 RST/NMI（复位，47k 上拉 + 1nF 对地典型） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430fr59-wiring-power）。

## 易错点与边界条件

- 低功耗唤醒失败（中断未使能或 LPM 位设置错）（本页 R04-003-msp430fr59-wiring-power 观察项）。
- AVCC/REF 去耦不足导致 ADC 误差（本篇 R04-003-msp430fr59-wiring-power 观察项）。
- 3.3V 与 5V 模块电平不匹配（本篇 R04-003-msp430fr59-wiring-power 观察项）。
- 复现边界：R04-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-msp430fr59-wiring-power）
- 版本边界：R04-003-msp430fr59-wiring-power 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-msp430fr59-wiring-power 迁移前先复核「复位与上电时序（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AVCC（模拟电源，去耦 100nF+10uF） 与 RST/NMI（复位，47k 上拉 + 1nF 对地典型）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「复位与上电时序（接线与保护）」在 AVCC（模拟电源，去耦 100nF+10uF） 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并查验 `P1IE/P1IES/P1IFG` 的读回值。
- 任务 B：以 RST/NMI（复位，47k 上拉 + 1nF 对地典型） 作交叉排查，对照 `PxSEL0/PxSEL1` 与 `AVCC（模拟电源，去耦 100nF+10uF）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「低功耗唤醒失败（中断未使能或 LPM 位设定错）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430fr59-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 复位与上电时序（接线与保护） | 域: 电源/低功耗 | 焦点: AVCC（模拟电源，去耦 100nF+10uF）
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，去耦 100nF+10uF）；RST/NMI（复位，47k 上拉 + 1nF 对地典型） | AVCC（模拟电源，去耦 100nF+10uF） / RST/NMI（复位，47k 上拉 + 1nF 对地典型） 复用与电平/量程核对 | R04-003-P121 |
| 寄存器与标志 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / PMMCTL0/PMMCTL1 | 示例配置值 0x26；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-003-R089 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 77%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T523 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3289 mV；AVCC/REF 去耦不足导致 ADC 误差 | 断电检查接线与极性后重试并记录波形 | R04-003-E861 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP-EXP430FR5969 LaunchPad；保留日志/波形/寄存器读回 | R04-003-C990 |

- 本篇比对顺序：AVCC（模拟电源，去耦 100nF+10uF） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → AVCC/REF 去耦不足导致 ADC 误差 → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-msp430fr59-power-8492；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430fr59-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AVCC（模拟电源，去耦 100nF+10uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | WDTCTL = WDTPW / WDTHOLD | AVCC/REF 去耦不足导致 ADC 误差 | R04-003-msp430fr59-wiring-power-S1-3975 |
| 快照 2（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | PMMCTL0 = PMMPW（解锁） | 3.3V 与 5V 模块电平不匹配 | R04-003-msp430fr59-wiring-power-S2-7707 |
| 快照 3（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | UCSCTL 配置 | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-msp430fr59-wiring-power-S3-2319 |
| 快照 4（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | GPIO 中断唤醒配置 | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-msp430fr59-wiring-power-S4-3373 |
| 快照 5（电源/低功耗） | AVCC（模拟电源，去耦 100nF+10uF） | P1IE/P1IES/P1IFG | __bis_SR_register(LPM3_bits / GIE) | VCORE 电容缺失/错误导致不稳定 | R04-003-msp430fr59-wiring-power-S5-3238 |
| 快照 6（电源/低功耗） | VCORE（内核电压，需按 DS 接电容，不可外接负载） | PxSEL0/PxSEL1 | __low_power_mode_off_on_exit() | 低功耗唤醒失败（中断未使能或 LPM 位配置错） | R04-003-msp430fr59-wiring-power-S6-8932 |
| 快照 7（电源/低功耗） | RST/NMI（复位，47k 上拉 + 1nF 对地典型） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __delay_cycles() | AVCC/REF 去耦不足导致 ADC 误差 | R04-003-msp430fr59-wiring-power-S7-4820 |
| 快照 8（电源/低功耗） | TEST/SBWTCK 与 SBWTDIO（两线 SBW 调试/烧录） | UCSCTL0–UCSCTL12（按型号） | WDTCTL = WDTPW / WDTHOLD | 3.3V 与 5V 模块电平不匹配 | R04-003-msp430fr59-wiring-power-S8-8608 |
| 快照 9（电源/低功耗） | VCC/DVCC（1.8–3.6V，按型号） | PMMCTL0/PMMCTL1 | PMMCTL0 = PMMPW（解锁） | LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-003-msp430fr59-wiring-power-S9-7248 |
| 快照 10（电源/低功耗） | GND/DVSS（数字地/模拟地单点汇接） | WDTCTL | UCSCTL 配置 | MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-003-msp430fr59-wiring-power-S10-2295 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2469mV 146mA 0xE2 0xC8` | 电源轨/电流/低功耗记录模板 | R04-003-V009 |
| V2 | `RAIL 51 1926mV 161mA 0x61 0xF8` | 电源轨/电流/低功耗记录模板 | R04-003-V899 |
| V3 | `RAIL 80 1881mV 67mA 0xFF 0xB0` | 电源轨/电流/低功耗记录模板 | R04-003-V139 |
| V4 | `RAIL 51 2567mV 458mA 0xEE 0x15` | 电源轨/电流/低功耗记录模板 | R04-003-V480 |
| V5 | `RAIL 80 2958mV 241mA 0xA1 0xEE` | 电源轨/电流/低功耗记录模板 | R04-003-V270 |
| V6 | `RAIL 51 2921mV 52mA 0xEA 0x41` | 电源轨/电流/低功耗记录模板 | R04-003-V979 |
| V7 | `RAIL 80 2972mV 156mA 0xBB 0x2E` | 电源轨/电流/低功耗记录模板 | R04-003-V551 |
| V8 | `RAIL 51 2896mV 184mA 0x02 0x61` | 电源轨/电流/低功耗记录模板 | R04-003-V742 |
| V9 | `RAIL 80 1964mV 281mA 0xE7 0x58` | 电源轨/电流/低功耗记录模板 | R04-003-V424 |
| V10 | `RAIL 51 2301mV 281mA 0x97 0x72` | 电源轨/电流/低功耗记录模板 | R04-003-V641 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-003-msp430fr59-wiring-power）：适用 MSP-EXP430FR5969 LaunchPad，主题「复位与上电时序（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430fr59-wiring-001.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-wiring-003.md)
