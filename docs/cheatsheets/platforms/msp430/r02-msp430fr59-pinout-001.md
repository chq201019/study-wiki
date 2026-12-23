---
title: "MSP430FR59xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430FR5969）"
description: "MSP430FR59xx 引脚映射速查表：GPIO 输入输出与上下拉；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：MSP430FR59xx 适用 MSP430FR5969；16-bit RISC MSP430（超低功耗 FRAM 系列）；部分引脚复用晶振/调试/FRAM 等；FR5969：P1–P4（P1/P2 支持中断，P3/P4 数字 GPIO）。本篇聚焦「GPIO 输入输出与上下拉」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：FRCTL0（FRAM 控制）、UCSCTL0–12（FR59xx 时钟系统） 决定引脚方向与复用；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）；GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）。本表焦点资源为 P2.0–P2.7（PORT2 中断/GPIO/外设），需与 P4.0–P4.7（GPIO/外设，按封装） 一并查验是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；定时器资源：WDT；PWM 资源：在 LPM3 下 ACLK 可维持低频 PWM/定时，占空比/频率受限。常用向量/通道参考 TIMER1_A0/A1_VECTOR、TIMER2_A0/A1_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：1.8–3.6 V；重点引脚（含复位/启动相关）PJ.0–PJ.3（JTAG/SBW）、RST/NMI（SBW 数据/复位）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前查验 P2.0–P2.7（PORT2 中断/GPIO/外设） 的输入阈值/输出电流/上下拉设定；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设定需按 FR59xx User's Guide；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c；TEST/SBWTCK（SBW 时钟） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：P2.0–P2.7（PORT2 中断/GPIO/外设） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P4.0–P4.7（GPIO/外设，按封装） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管）、I2C OLED（USCI_B0/B1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设置恢复；低功耗唤醒引脚需来自 P2IE/P2IES/P2IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP-EXP430FR5969 LaunchPad、MSP430FR59691）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；参照 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | P3.0–P3.7（GPIO/外设，按封装） | 焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） | 按本篇 Pin Definitions 查验复用/电平；TIMER1_A0/A1_VECTOR（MSP430FR5969） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | P4.0–P4.7（GPIO/外设，按封装） | 焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） | 按本表 Pin Definitions 复核复用/电平；RST/NMI（SBW 数据/复位）（MSP430FR5969） |
| 复用通信（GPIO 输入输出与上下拉） | PJ.0–PJ.3（JTAG/SBW） | 焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） | 按本表 Pin Definitions 查验复用/电平；TIMERB0_VECTOR/TIMERB1_VECTOR（MSP430FR5969） |
| 电源/复位（GPIO 输入输出与上下拉） | RST/NMI（SBW 数据/复位） | 焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） | 按本篇 Pin Definitions 复核复用/电平；XTAL1/XTAL2（32.768 kHz 晶振）（MSP430FR5969） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | TEST/SBWTCK（SBW 时钟） | 焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） | 按本篇 Pin Definitions 比对复用/电平；ADC12_VECTOR（MSP430FR5969） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR5969 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1600;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5969）的「GPIO 输入输出与上下拉」时，把 P2.0–P2.7（PORT2 中断/GPIO/外设） 作为入口、P4.0–P4.7（GPIO/外设，按封装） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_B 影子寄存器设置错导致 PWM 不更新。
- PxSEL0/PxSEL1 设定错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- 电气边界：1.8–3.6 V，焦点 P2.0–P2.7（PORT2 中断/GPIO/外设） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5969）：围绕「GPIO 输入输出与上下拉」在 P2.0–P2.7（PORT2 中断/GPIO/外设） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `UCSCTL0–12（FR59xx 时钟系统）` 的读回值。
- 任务 B：以 P4.0–P4.7（GPIO/外设，按封装） 作交叉查验，对照 `TB0CTL/TB0CCTL0–6/TB0CCR0–6` 与 `RTC_C_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: GPIO 输入输出与上下拉 | 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430FR5969，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-pinout-002.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：外设时钟使能与复位（MSP430FR58xx](./r02-msp430fr59-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430FR5994](./r02-msp430fr59-pinout-002.md)
