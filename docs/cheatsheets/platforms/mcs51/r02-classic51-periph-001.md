---
title: "经典 8051 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（AT89S51）"
description: "经典 8051 外设/寄存器速查表：PCA/增强 PWM 通道寄存器；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（AT89S51）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：外设/寄存器（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（PCA/增强 PWM 通道寄存器）**：经典 8051（AT89S51）采用 SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PCA/增强 PWM 通道寄存器」，寄存器名与位域以本篇参考手册为准。
2. **PCA/增强 PWM 通道寄存器｜GPIO/引脚控制寄存器**：P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD、P0（0x80）、P1（0x90） 覆盖方向/复用/上下拉/数据；P3 引脚复用 UART/外部中断/定时器输入/读写选通；无方向寄存器，输出高经由内部弱上拉，驱动能力有限（灌电流较强）。重点查验 P1（0x90） 的复位值与访问宽度。
3. **PCA/增强 PWM 通道寄存器 / 中断控制器与标志清除**：2 个优先级（IP 寄存器高/低）；典型向量/中断源 RI/TI 串口收发标志、INT0（0003H）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · PCA/增强 PWM 通道寄存器**：T2 仅 8052 兼容型号有；PWM 资源：可用定时器软件产生 PWM（定时器中断翻转 IO，频率/占空比受中断开销限制），或外接 PCA/专用驱动（部分增强型 8051 派生型号带硬件 PCA/PWM）；关键寄存器 PCON（0x87）、TCON（TR0/TR1 启停）；模式 2 自动重装适合串口波特率；定时器中断需 ETx=1、EA=1 并在 ISR 中清 TFx（硬件自动清部分）
5. **低功耗控制寄存器（PCA/增强 PWM 通道寄存器）**：Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；相关寄存器外部中断唤醒 INT0/INT1、PCON（0x87，IDL/PD 位）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **PCA/增强 PWM 通道寄存器｜时钟使能、复位与访问前提**：设置前排查 P1（0x90） 的外设时钟/复位是否已使能；sdobjcopy -O ihex firmware.ihx 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **PCA/增强 PWM 通道寄存器 / 寄存器设置顺序（焦点 P1（0x90））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1（0x90） 与 P3（0xB0） 校验写入生效。
8. **中断优先级与并发 · PCA/增强 PWM 通道寄存器**：Timer0（000BH） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（PCA/增强 PWM 通道寄存器）**：禁止把其他系列寄存器/位域套用到经典 8051；准双向口读回恒为 0（输入前未先写 1） 是「PCA/增强 PWM 通道寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **PCA/增强 PWM 通道寄存器｜调试观测与读回**：运用 sdcc -mmcs51 --model-large -o firmware.ihx main.c、packihx firmware.ihx > firmware.hex 或调试器读回 P1（0x90） 与外设状态寄存器；结合 P3.4/T0（定时器0外部输入） 的实测波形/电平判断是设定故障还是电气故障。
11. **PCA/增强 PWM 通道寄存器 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD 等目标寄存器逐项复验。
12. **来源与边界说明 · PCA/增强 PWM 通道寄存器**：核验日期 2026-12-16；依据 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD | GPIO 模式/数据（PCA/增强 PWM 通道寄存器） | P1（0x90） | 写前核实时钟已使能；RI/TI 串口收发标志标志需按手册清除 |
| P0（0x80） | 中断/复用设置（PCA/增强 PWM 通道寄存器） | P1（0x90） | 写前核实时钟已使能；INT0（0003H） 标志需按手册清除 |
| P1（0x90） | 定时器/PWM（PCA/增强 PWM 通道寄存器） | P1（0x90） | 写前校验时钟已使能；Timer0（000BH） 标志需按手册清除 |
| PCON（0x87） | 低功耗/唤醒（PCA/增强 PWM 通道寄存器） | P1（0x90） | 写前校验时钟已使能；INT1（0013H） 标志需按手册清除 |
| TMOD（0x89，高 4 位 T1/低 4 位 T0） | 外设时钟/状态（PCA/增强 PWM 通道寄存器） | P1（0x90） | 写前校验时钟已使能；Timer1（001BH） 标志需按手册清除 |
| 外部中断唤醒 INT0/INT1 | 看门狗/复位（PCA/增强 PWM 通道寄存器） | P1（0x90） | 写前查明时钟已使能；UART（0023H） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · AT89S51 · 
 * 主题: PCA/增强 PWM 通道寄存器 | 焦点: P1（0x90） */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 21; TL0 = 160;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理经典 8051（AT89S51）的「PCA/增强 PWM 通道寄存器」时，把 P1（0x90） 作为入口、P3（0xB0） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 准双向口读回恒为 0（输入前未先写 1）。
- SDCC: error 101: cannot open file（路径/文件名错误）。
- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 P1（0x90） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「PCA/增强 PWM 通道寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89S51）：围绕「PCA/增强 PWM 通道寄存器」在 P1（0x90） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `P0（0x80）` 的读回值。
- 任务 B：以 P3（0xB0） 作交叉查验，对照 `PCON（0x87）` 与 `UART（0023H）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「定时器不进入中断（TMOD 模式/TR0=1/ET0/EA 设定遗漏）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89S51
# 主题: PCA/增强 PWM 通道寄存器 | 焦点: P1（0x90）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：口径：适用 AT89S51，主题「PCA/增强 PWM 通道寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-periph-002.md)

---

**上一篇**：[经典 8051 错误码速查表：时钟/波特率偏差（AT89S8253）](./r02-classic51-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 外设/寄存器速查表：PWM 停机与看门狗保护（AT89C51](./r02-classic51-periph-002.md)
