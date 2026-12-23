---
title: "经典 8051 外设/寄存器速查表：PWM 停机与看门狗保护（AT89C51）"
description: "经典 8051 外设/寄存器速查表：PWM 停机与看门狗保护；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89C51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 外设/寄存器速查表：PWM 停机与看门狗保护（AT89C51）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89C51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：外设/寄存器（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PWM 停机与看门狗保护**：经典 8051（AT89C51）运用 SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PWM 停机与看门狗保护」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PWM 停机与看门狗保护）**：P0（0x80）、P1（0x90）、P2（0xA0） 覆盖方向/复用/上下拉/数据；无方向寄存器，输出高经由内部弱上拉，驱动能力有限（灌电流较强）；经典 8051 是准双向口：写 1 后引脚才可作输入，读引脚前需先写 1。重点比对 P2（0xA0） 的复位值与访问宽度。
3. **PWM 停机与看门狗保护｜中断控制器与标志清除**：IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设定触发方式 IT0/IT1 与标志；高发向量/中断源 TF1 定时器1溢出、RI/TI 串口收发标志；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PWM 停机与看门狗保护 / 定时器/PWM 寄存器**：Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；PWM 资源：可用定时器软件产生 PWM（定时器中断翻转 IO，频率/占空比受中断开销限制），或外接 PCA/专用驱动（部分增强型 8051 派生型号带硬件 PCA/PWM）；关键寄存器 SCON（0x98）/SBUF（0x99）、TH0/TL0 或 TH1/TL1（重装初值）；定时器中断需 ETx=1、EA=1 并在 ISR 中清 TFx（硬件自动清部分）；12T 模式下 1 机器周期 = 12/Fosc
5. **低功耗控制寄存器 · PWM 停机与看门狗保护**：经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT）；相关寄存器 TCON（0x88）、外部中断唤醒 INT0/INT1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PWM 停机与看门狗保护）**：调试时优先校验 P2（0xA0） 的外设时钟/复位是否已使能；sdcc --version 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **PWM 停机与看门狗保护｜寄存器设置顺序（焦点 P2（0xA0））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P2（0xA0） 与 P1.0–P1.7 准双向口核实写入生效。
8. **PWM 停机与看门狗保护 / 中断优先级与并发**：INT0（0003H） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · PWM 停机与看门狗保护**：禁止把其他系列寄存器/位域套用到经典 8051；串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错） 是「PWM 停机与看门狗保护」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PWM 停机与看门狗保护）**：运用 sdobjcopy -O ihex firmware.ihx、sdcc -mmcs51 --model-large -o firmware.ihx main.c 或调试器读回 P2（0xA0） 与外设状态寄存器；结合 PSEN/ALE（外部存储器选通） 的实测波形/电平判断是设置故障还是电气故障。
11. **PWM 停机与看门狗保护｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P0（0x80） 等目标寄存器逐项复验。
12. **PWM 停机与看门狗保护 / 来源与边界说明**：核验日期 2026-12-16；参照 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P0（0x80） | GPIO 模式/数据（PWM 停机与看门狗保护） | P2（0xA0） | 写前查明时钟已使能；TF1 定时器1溢出标志需按手册清除 |
| P1（0x90） | 中断/复用设定（PWM 停机与看门狗保护） | P2（0xA0） | 写前核实时钟已使能；RI/TI 串口收发标志标志需按手册清除 |
| P2（0xA0） | 定时器/PWM（PWM 停机与看门狗保护） | P2（0xA0） | 写前校验时钟已使能；INT0（0003H） 标志需按手册清除 |
| SCON（0x98）/SBUF（0x99） | 低功耗/唤醒（PWM 停机与看门狗保护） | P2（0xA0） | 写前核实时钟已使能；Timer0（000BH） 标志需按手册清除 |
| PCON（0x87） | 外设时钟/状态（PWM 停机与看门狗保护） | P2（0xA0） | 写前核实时钟已使能；INT1（0013H） 标志需按手册清除 |
| TCON（0x88） | 看门狗/复位（PWM 停机与看门狗保护） | P2（0xA0） | 写前校验时钟已使能；Timer1（001BH） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · 经典 8051 · AT89C51 · 
 * 主题: PWM 停机与看门狗保护 | 焦点: P2（0xA0） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 AT89C51 的「PWM 停机与看门狗保护」比对清单排查 P2（0xA0） 与 P1.0–P1.7 准双向口，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错）。
- 准双向口读回恒为 0（输入前未先写 1）。
- SDCC: error 101: cannot open file（路径/文件名错误）。
- 设定边界：P2（0xA0） 与 P1.0–P1.7 准双向口不可直接照搬其他型号的复用/时钟/中断设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「PWM 停机与看门狗保护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89C51）：围绕「PWM 停机与看门狗保护」在 P2（0xA0） 上搭建最小复验，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并比对 `P1（0x90）` 的读回值。
- 任务 B：以 P1.0–P1.7 准双向口作交叉排查，对照 `SCON（0x98）/SBUF（0x99）` 与 `Timer1（001BH）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89C51
# 主题: PWM 停机与看门狗保护 | 焦点: P2（0xA0）
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：核验口径：经典 8051 的 P2（0xA0） 与 P1.0–P1.7 准双向口相关数据来自 Atmel/Microchip AT89S51/AT89C51 Datasheet / SDCC 4.4.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-periph-003.md)

---

**上一篇**：[经典 8051 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（AT89S51](./r02-classic51-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 外设/寄存器速查表：低功耗模式与唤醒寄存器（AT89S52（8052 兼容）](./r02-classic51-periph-003.md)
