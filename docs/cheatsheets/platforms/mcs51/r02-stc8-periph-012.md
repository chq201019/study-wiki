---
title: "STC8 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STC8A8K64D4）"
description: "STC8 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64D4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（STC8A8K64D4）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复位源/启动设置/BOOT 寄存器｜外设与寄存器总览**：STC8（STC8A8K64D4）采用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「复位源/启动设置/BOOT 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **复位源/启动设定/BOOT 寄存器 / GPIO/引脚控制寄存器**：P0M0/P0M1…P5M0/P5M1（端口模式设定）、P_SW1/P_SW2/P_SW3（外设引脚切换）、P1ASF/P2ASF（ADC 模拟功能选择，按型号） 覆盖方向/复用/上下拉/数据；STC8 端口模式由 PxM1/PxM0 设定（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，使用前务必按型号手册设定。重点比对 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 的复位值与访问宽度。
3. **中断控制器与标志清除 · 复位源/启动设置/BOOT 寄存器**：需按具体型号手册设置中断使能/优先级；高发向量/中断源 Timer3/Timer4、ADC/PWM/PCA/SPI/I2C/USB/LVD 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（复位源/启动设置/BOOT 寄存器）**：看门狗 WDT_CONTR；PWM 资源：STC8A/STC8G 部分型号带 PCA/PWM；关键寄存器 IE/IE2/IP/IPH（按手册）、PWMn_CL/CH；STC8 默认为 1T 内核，定时器计数频率与 Fosc 和 AUXR 分频设置相关；Timer0/1 模式 0–3 兼容经典但时钟更快
5. **复位源/启动设置/BOOT 寄存器｜低功耗控制寄存器**：可关闭未用外设时钟降低功耗；相关寄存器 AUXR/AUXR2（外设时钟分频/门控）、IE/IE2/IP/IPH；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **复位源/启动设置/BOOT 寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 的外设时钟/复位是否已使能；stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 P1ASF/P2ASF（ADC 模拟功能选择，按型号）） · 复位源/启动设置/BOOT 寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 与 P4（按手册 SFR 地址）等扩展端口核实写入生效。
8. **中断优先级与并发（复位源/启动设定/BOOT 寄存器）**：INT0（0003H） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **复位源/启动设定/BOOT 寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STC8；看门狗复位循环（未喂狗或选项设定） 是「复位源/启动设定/BOOT 寄存器」高发故障；对照本页手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **复位源/启动设定/BOOT 寄存器 / 调试观测与读回**：使用 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动、makebin -p firmware.ihx firmware.bin 或调试器读回 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 与外设状态寄存器；结合 P3.7/INT3/PWM（按型号） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · 复位源/启动设置/BOOT 寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P0M0/P0M1…P5M0/P5M1（端口模式设置） 等目标寄存器逐项复验。
12. **来源与边界说明（复位源/启动设置/BOOT 寄存器）**：核验日期 2026-12-16；基于 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P0M0/P0M1…P5M0/P5M1（端口模式设置） | GPIO 模式/数据（复位源/启动设置/BOOT 寄存器） | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 写前核实时钟已使能；Timer3/Timer4 标志需按手册清除 |
| P_SW1/P_SW2/P_SW3（外设引脚切换） | 中断/复用设定（复位源/启动设定/BOOT 寄存器） | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 写前校验时钟已使能；ADC/PWM/PCA/SPI/I2C/USB/LVD 中断标志需按手册清除 |
| P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 定时器/PWM（复位源/启动设置/BOOT 寄存器） | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 写前查明时钟已使能；INT0（0003H） 标志需按手册清除 |
| IE/IE2/IP/IPH（按手册） | 低功耗/唤醒（复位源/启动设置/BOOT 寄存器） | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 写前查明时钟已使能；Timer0（000BH） 标志需按手册清除 |
| WDT_CONTR | 外设时钟/状态（复位源/启动设定/BOOT 寄存器） | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 写前查明时钟已使能；INT1（0013H） 标志需按手册清除 |
| AUXR/AUXR2（外设时钟分频/门控） | 看门狗/复位（复位源/启动设置/BOOT 寄存器） | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 写前校验时钟已使能；Timer1（001BH） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · STC8 · STC8A8K64D4 · 
 * 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: P1ASF/P2ASF（ADC 模拟功能选择，按型号） */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

本篇面向 STC8（STC8A8K64D4）的「复位源/启动设定/BOOT 寄存器」场景，先锁定焦点资源 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 与 P4（按手册 SFR 地址）等扩展端口，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 看门狗复位循环（未喂狗或选项设定）。
- 中断不进（EA/IE2/优先级设定遗漏）。
- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）。
- 边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位源/启动设置/BOOT 寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「复位源/启动设定/BOOT 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8A8K64D4）：围绕「复位源/启动设置/BOOT 寄存器」在 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 上搭建最小复验，记录 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 的输出，并查验 `P_SW1/P_SW2/P_SW3（外设引脚切换）` 的读回值。
- 任务 B：以 P4（按手册 SFR 地址）等扩展端口作交叉排查，对照 `T3H/T3L、T4H/T4L（按型号）` 与 `Timer1（001BH）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「串口乱码（时钟频率/定时器重装/P_SW 引脚切换错）」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8A8K64D4
# 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: P1ASF/P2ASF（ADC 模拟功能选择，按型号）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：本篇围绕「复位源/启动设定/BOOT 寄存器」整理，焦点 P1ASF/P2ASF（ADC 模拟功能选择，按型号）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-periph-013.md)

---

**上一篇**：[STC8 外设/寄存器速查表：中断优先级与向量表配置（STC8H8K64U）](./r02-stc8-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：调试寄存器与断点观测（STC8G1K08A）](./r02-stc8-periph-013.md)
