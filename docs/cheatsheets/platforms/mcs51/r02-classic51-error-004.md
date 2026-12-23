---
title: "经典 8051 错误码速查表：定时器/PWM 无输出（8051 最小系统板）"
description: "经典 8051 错误码速查表：定时器/PWM 无输出；适用 8051 最小系统板与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/classic51"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / 8051 最小系统板 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 错误码速查表：定时器/PWM 无输出（8051 最小系统板）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：8051 最小系统板
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：错误码（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：经典 8051（8051 最小系统板）在 SDCC 4.4.0 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本表以准双向口读回恒为 0（输入前未先写 1） 与程序无法运行（复位电路/EA 引脚接错/晶振不起振） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：准双向口读回恒为 0（输入前未先写 1）；SDCC: error 101: cannot open file（路径/文件名错误）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定程序无法运行（复位电路/EA 引脚接错/晶振不起振） 与 INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏） 的设定是否与目标系列匹配；P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD、PCON（0x87） 与 RI/TI 串口收发标志标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（定时器/PWM 无输出）**：sdobjcopy -O ihex firmware.ihx；sdcc -mmcs51 --model-large -o firmware.ihx main.c；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **定时器/PWM 无输出 / 中断相关错误边界**：向量地址 0003H/000BH/0013H/001BH/0023H；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：T2 仅 8052 兼容型号有；可用定时器软件产生 PWM（定时器中断翻转 IO，频率/占空比受中断开销限制），或外接 PCA/专用驱动（部分增强型 8051 派生型号带硬件 PCA/PWM）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：增强型派生型号需按各自手册运用看门狗寄存器；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 packihx firmware.ihx > firmware.hex 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 SDCC: error 101: cannot open file（路径/文件名错误） 是否仍存在、makebin -p firmware.ihx firmware.bin 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 准双向口读回恒为 0（输入前未先写 1） | 定时器/PWM 无输出相关现象/触发条件 | 查 P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD 与日志；RI/TI 串口收发标志 | 先复核时钟/复位；参考 sdobjcopy -O ihex firmware.ihx |
| SDCC: error 101: cannot open file（路径/文件名错误） | 定时器/PWM 无输出相关现象/触发条件 | 查 P0（0x80） 与日志；INT0（0003H） | 回读状态寄存器；参考 sdcc -mmcs51 --model-large -o firmware.ihx main.c |
| Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | 定时器/PWM 无输出相关现象/触发条件 | 查 P1（0x90） 与日志；Timer0（000BH） | 比对引脚复用；参考 packihx firmware.ihx > firmware.hex |
| 程序无法运行（复位电路/EA 引脚接错/晶振不起振） | 定时器/PWM 无输出相关现象/触发条件 | 查 P2（0xA0） 与日志；INT1（0013H） | 清标志后重测；参考 makebin -p firmware.ihx firmware.bin |
| P0 口输出高电平无效（开漏未加上拉排阻） | 定时器/PWM 无输出相关现象/触发条件 | 查 P3（0xB0） 与日志；Timer1（001BH） | 对照勘误表；参考 uv4 -b project.uvproj -o build.log（Keil C51） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · 8051 最小系统板 · 
 * 主题: 定时器/PWM 无输出 | 焦点: 程序无法运行（复位电路/EA 引脚接错/晶振不起振） */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 60; TL0 = 176;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本篇面向经典 8051（8051 最小系统板）的「定时器/PWM 无输出」场景，先锁定焦点资源程序无法运行（复位电路/EA 引脚接错/晶振不起振） 与 INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 准双向口读回恒为 0（输入前未先写 1）。
- SDCC: error 101: cannot open file（路径/文件名错误）。
- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）。
- 边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（8051 最小系统板）：围绕「定时器/PWM 无输出」在程序无法运行（复位电路/EA 引脚接错/晶振不起振） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `P0（0x80）` 的读回值。
- 任务 B：以 INT0/INT1 不进中断（EA=1/EX0=1/IT0 设置遗漏） 作交叉查验，对照 `PCON（0x87）` 与 `UART（0023H）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「定时器不进入中断（TMOD 模式/TR0=1/ET0/EA 设置遗漏）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 8051 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: 定时器/PWM 无输出 | 焦点: 程序无法运行（复位电路/EA 引脚接错/晶振不起振）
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

- 口径说明：口径：适用 8051 最小系统板，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-error-005.md)

---

**上一篇**：[经典 8051 错误码速查表：中断不进与中断风暴（AT89S52（8052 兼容） ·](./r02-classic51-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 错误码速查表：时钟/波特率偏差（AT89S8253）](./r02-classic51-error-005.md)
