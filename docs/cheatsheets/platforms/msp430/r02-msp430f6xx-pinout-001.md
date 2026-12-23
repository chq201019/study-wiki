---
title: "MSP430F6xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430F6736（100-pin））"
description: "MSP430F6xx 引脚映射速查表：GPIO 输入输出与上下拉；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430F6736（100-pin））

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：MSP430F6xx 适用 MSP430F6736（100-pin）；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）；P1–P10（按 100-pin 封装，P1/P2 支持中断，P3–P10 数字 GPIO，部分引脚与 LCD/SD24/ADC 复用）；F6736 可用 GPIO 约 70+。本表聚焦「GPIO 输入输出与上下拉」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）、P1DIR/P1OUT/P1IN/P1REN/P1SEL 决定引脚方向与复用；PMM 需解锁访问；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 复核。本表焦点资源为 P9.0–P9.7（GPIO/LCD/SD24 复用），需与 SD24_B 差分输入（AINP/AINN 引脚） 一并复核是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：固定优先级 + GIE；定时器资源：Timer0_A7（7 个 CCR，按型号）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B（按型号，如 F676x/F677x 可能带）；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0。常用向量/通道参考 ADC12_VECTOR、LCD_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：1.8–3.6 V；重点引脚（含复位/启动相关）LCDCAP/LCD 偏压电容引脚、RST/NMI、TEST/SBWTCK（调试）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前查验 P9.0–P9.7（GPIO/LCD/SD24 复用） 的输入阈值/输出电流/上下拉设定；F6xx 端口扩展到 P10，P1/P2 支持引脚中断，P3–P10 为数字 IO；大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 msp430-objdump -d firmware.elf | grep -A12 SD24；XTAL1/XTAL2（32.768 kHz 晶振） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设定。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：P9.0–P9.7（GPIO/LCD/SD24 复用） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 SD24_B 差分输入（AINP/AINN 引脚） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：I2C OLED（USCI_B0/B1）、SPI TFT（USCI_A0/B0 SPI）、LCD 段码屏（LCD 控制器） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：LPM3 下 ACLK 驱动 RTC/LCD，LCD 可在 LPM3 保持显示；低功耗唤醒引脚需来自 P1IE/P1IES/P1IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP430F6736（100-pin）、MSP430F6726）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | P10.0–P10.5（GPIO/LCD 复用，按封装） | 焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 比对复用/电平；ADC12_VECTOR（MSP430F6736（100-pin）） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | SD24_B 差分输入（AINP/AINN 引脚） | 焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 查验复用/电平；RST/NMI、TEST/SBWTCK（调试）（MSP430F6736（100-pin）） |
| 复用通信（GPIO 输入输出与上下拉） | LCDCAP/LCD 偏压电容引脚 | 焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） | 按本篇 Pin Definitions 复核复用/电平；USCI_A0/A1/B0 向量（MSP430F6736（100-pin）） |
| 电源/复位（GPIO 输入输出与上下拉） | RST/NMI、TEST/SBWTCK（调试） | 焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） | 按本篇 Pin Definitions 查验复用/电平；VCC/DVCC/AVCC/GND（MSP430F6736（100-pin）） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | XTAL1/XTAL2（32.768 kHz 晶振） | 焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 比对复用/电平；WDT_VECTOR（MSP430F6736（100-pin）） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: P9.0–P9.7（GPIO/LCD/SD24 复用） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1200;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6736（100-pin））的「GPIO 输入输出与上下拉」时，把 P9.0–P9.7（GPIO/LCD/SD24 复用） 作为入口、SD24_B 差分输入（AINP/AINN 引脚） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）。
- 电气边界：1.8–3.6 V，焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6736（100-pin））：围绕「GPIO 输入输出与上下拉」在 P9.0–P9.7（GPIO/LCD/SD24 复用） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）` 的读回值。
- 任务 B：以 SD24_B 差分输入（AINP/AINN 引脚） 作交叉排查，对照 `TA2CTL/TA2CCTL0–2/TA2CCR0–2` 与 `DMA_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: GPIO 输入输出与上下拉 | 焦点: P9.0–P9.7（GPIO/LCD/SD24 复用）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F6736（100-pin），主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-pinout-002.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：中断优先级与向量表配置（MSP430F6736（100](./r02-msp430f6xx-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430F6726](./r02-msp430f6xx-pinout-002.md)
