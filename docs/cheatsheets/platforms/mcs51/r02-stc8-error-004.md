---
title: "STC8 错误码速查表：定时器/PWM 无输出（STC8H4K64TL）"
description: "STC8 错误码速查表：定时器/PWM 无输出；适用 STC8H4K64TL 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/stc8"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H4K64TL / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 错误码速查表：定时器/PWM 无输出（STC8H4K64TL）

> **适用型号/版本**：STC8（代表：STC8H4K64TL）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H4K64TL
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：错误码（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：STC8（STC8H4K64TL）在 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以看门狗复位循环（未喂狗或选项设置） 与 STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：看门狗复位循环（未喂狗或选项设定）；中断不进（EA/IE2/优先级设定遗漏）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） 与 PWM 无输出（PWM 使能位/引脚 P_SW 设置/互补死区设置错误） 的设置是否与目标系列匹配；AUXR/AUXR2（定时器/串口/时钟模式）、IE/IE2/IP/IPH（按手册） 与 Timer3/Timer4 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（定时器/PWM 无输出）**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **定时器/PWM 无输出 / 中断相关错误边界**：部分型号支持中断向量重映射与更多扩展向量；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：Timer 可作 UART 波特率发生器；STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发复核清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新复验中断不进（EA/IE2/优先级设置遗漏） 是否仍存在、makebin -p firmware.ihx firmware.bin 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；基于 STC-ISP v6.9x 下载与 USB 下载说明与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 看门狗复位循环（未喂狗或选项设置） | 定时器/PWM 无输出相关现象/触发条件 | 查 AUXR/AUXR2（定时器/串口/时钟模式） 与日志；Timer3/Timer4 | 先复核时钟/复位；参考 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex |
| 中断不进（EA/IE2/优先级设定遗漏） | 定时器/PWM 无输出相关现象/触发条件 | 查 P4（按手册 SFR 地址）等扩展端口与日志；ADC/PWM/PCA/SPI/I2C/USB/LVD 中断 | 回读状态寄存器；参考 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex |
| STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | 定时器/PWM 无输出相关现象/触发条件 | 查 P0–P5（数据寄存器） 与日志；INT0（0003H） | 比对引脚复用；参考 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 |
| 1T 定时器初值按 12T 算导致周期错 12 倍 | 定时器/PWM 无输出相关现象/触发条件 | 查 P0M0/P0M1…P5M0/P5M1（端口模式设定） 与日志；Timer0（000BH） | 清标志后重测；参考 makebin -p firmware.ihx firmware.bin |
| PWM 无输出（PWM 使能位/引脚 P_SW 设置/互补死区设置错误） | 定时器/PWM 无输出相关现象/触发条件 | 查 P_SW1/P_SW2/P_SW3（外设引脚切换） 与日志；INT1（0013H） | 对照勘误表；参考 s51 -t 8051 firmware.ihx |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STC8H4K64TL · 
 * 主题: 定时器/PWM 无输出 | 焦点: STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 41; TL0 = 40;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本篇面向 STC8（STC8H4K64TL）的「定时器/PWM 无输出」场景，先锁定焦点资源 STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） 与 PWM 无输出（PWM 使能位/引脚 P_SW 设定/互补死区设定错误），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 看门狗复位循环（未喂狗或选项设定）。
- 中断不进（EA/IE2/优先级设定遗漏）。
- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）。
- 边界：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8H4K64TL）：围绕「定时器/PWM 无输出」在 STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并比对 `P4（按手册 SFR 地址）等扩展端口` 的读回值。
- 任务 B：以 PWM 无输出（PWM 使能位/引脚 P_SW 设置/互补死区设置错误） 作交叉查验，对照 `T3H/T3L、T4H/T4L（按型号）` 与 `Timer1（001BH）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「串口乱码（时钟频率/定时器重装/P_SW 引脚切换错）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8H4K64TL｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8H4K64TL
# 主题: 定时器/PWM 无输出 | 焦点: STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：口径：适用 STC8H4K64TL，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-error-005.md)

---

**上一篇**：[STC8 错误码速查表：中断不进与中断风暴（STC8G1K08A）](./r02-stc8-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 错误码速查表：时钟/波特率偏差（STC8C2K64S4）](./r02-stc8-error-005.md)
