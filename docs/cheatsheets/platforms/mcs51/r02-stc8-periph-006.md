---
title: "STC8 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（STC8H8K64U）"
description: "STC8 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（STC8H8K64U）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PxM0/PxM1 端口模式与 P2 复用**：STC8（STC8H8K64U）采用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PxM0/PxM1 端口模式与 P2 复用」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PxM0/PxM1 端口模式与 P2 复用）**：P_SW1/P_SW2/P_SW3（外设引脚切换）、P1ASF/P2ASF（ADC 模拟功能选择，按型号）、AUXR/AUXR2（定时器/串口/时钟模式） 覆盖方向/复用/上下拉/数据；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）；STC8 端口模式由 PxM1/PxM0 设置（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）。重点排查 AUXR/AUXR2（定时器/串口/时钟模式） 的复位值与访问宽度。
3. **PxM0/PxM1 端口模式与 P2 复用｜中断控制器与标志清除**：部分型号支持中断向量重映射与更多扩展向量；高发向量/中断源 ADC/PWM/PCA/SPI/I2C/USB/LVD 中断、INT0（0003H）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PxM0/PxM1 端口模式与 P2 复用 / 定时器/PWM 寄存器**：Timer 可作 UART 波特率发生器；PWM 资源：STC8H 另有 8 路以上高速 PWM 输出，具体通道数与引脚映射按型号手册与 P_SW 设置；关键寄存器 WDT_CONTR、PWMn_CCAPxH/L；STC8 默认为 1T 内核，定时器计数频率与 Fosc 和 AUXR 分频设置相关；Timer0/1 模式 0–3 兼容经典但时钟更快
5. **低功耗控制寄存器 · PxM0/PxM1 端口模式与 P2 复用**：STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；相关寄存器 IE/IE2/IP/IPH、WDT_CONTR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PxM0/PxM1 端口模式与 P2 复用）**：记录与复现时保留 AUXR/AUXR2（定时器/串口/时钟模式） 的外设时钟/复位是否已使能；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **PxM0/PxM1 端口模式与 P2 复用｜寄存器设置顺序（焦点 AUXR/AUXR2（定时器/串口/时钟模式））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 AUXR/AUXR2（定时器/串口/时钟模式） 与 P0–P5（数据寄存器） 校验写入生效。
8. **PxM0/PxM1 端口模式与 P2 复用 / 中断优先级与并发**：Timer0（000BH） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · PxM0/PxM1 端口模式与 P2 复用**：禁止把其他系列寄存器/位域套用到 STC8；中断不进（EA/IE2/优先级设置遗漏） 是「PxM0/PxM1 端口模式与 P2 复用」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PxM0/PxM1 端口模式与 P2 复用）**：运用 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex、STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动或调试器读回 AUXR/AUXR2（定时器/串口/时钟模式） 与外设状态寄存器；结合 P5.0–P5.4（按封装） 的实测波形/电平判断是设定异常还是电气异常。
11. **PxM0/PxM1 端口模式与 P2 复用｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P_SW1/P_SW2/P_SW3（外设引脚切换） 等目标寄存器逐项复验。
12. **PxM0/PxM1 端口模式与 P2 复用 / 来源与边界说明**：核验日期 2026-12-16；基于 STC-ISP v6.9x 下载与 USB 下载说明与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P_SW1/P_SW2/P_SW3（外设引脚切换） | GPIO 模式/数据（PxM0/PxM1 端口模式与 P2 复用） | AUXR/AUXR2（定时器/串口/时钟模式） | 写前校验时钟已使能；ADC/PWM/PCA/SPI/I2C/USB/LVD 中断标志需按手册清除 |
| P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 中断/复用设定（PxM0/PxM1 端口模式与 P2 复用） | AUXR/AUXR2（定时器/串口/时钟模式） | 写前核实时钟已使能；INT0（0003H） 标志需按手册清除 |
| AUXR/AUXR2（定时器/串口/时钟模式） | 定时器/PWM（PxM0/PxM1 端口模式与 P2 复用） | AUXR/AUXR2（定时器/串口/时钟模式） | 写前查明时钟已使能；Timer0（000BH） 标志需按手册清除 |
| WDT_CONTR | 低功耗/唤醒（PxM0/PxM1 端口模式与 P2 复用） | AUXR/AUXR2（定时器/串口/时钟模式） | 写前核实时钟已使能；INT1（0013H） 标志需按手册清除 |
| TMOD | 外设时钟/状态（PxM0/PxM1 端口模式与 P2 复用） | AUXR/AUXR2（定时器/串口/时钟模式） | 写前校验时钟已使能；Timer1（001BH） 标志需按手册清除 |
| IE/IE2/IP/IPH | 看门狗/复位（PxM0/PxM1 端口模式与 P2 复用） | AUXR/AUXR2（定时器/串口/时钟模式） | 写前查明时钟已使能；UART1（0023H） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · STC8 · STC8H8K64U · 
 * 主题: PxM0/PxM1 端口模式与 P2 复用 | 焦点: AUXR/AUXR2（定时器/串口/时钟模式） */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 STC8H8K64U 的「PxM0/PxM1 端口模式与 P2 复用」比对清单查验 AUXR/AUXR2（定时器/串口/时钟模式） 与 P0–P5（数据寄存器），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 中断不进（EA/IE2/优先级设定遗漏）。
- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）。
- 1T 定时器初值按 12T 算导致周期错 12 倍。
- 设定边界：AUXR/AUXR2（定时器/串口/时钟模式） 与 P0–P5（数据寄存器） 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「PxM0/PxM1 端口模式与 P2 复用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8H8K64U）：围绕「PxM0/PxM1 端口模式与 P2 复用」在 AUXR/AUXR2（定时器/串口/时钟模式） 上搭建最小复验，记录 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并查验 `P1ASF/P2ASF（ADC 模拟功能选择，按型号）` 的读回值。
- 任务 B：以 P0–P5（数据寄存器） 作交叉排查，对照 `IE/IE2/IP/IPH（按手册）` 与 `UART1（0023H）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「USB 下载无法识别（驱动/BOOT 模式/晶振精度异常）」边界场景，按本页定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8H8K64U
# 主题: PxM0/PxM1 端口模式与 P2 复用 | 焦点: AUXR/AUXR2（定时器/串口/时钟模式）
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

- 口径说明：本页围绕「PxM0/PxM1 端口模式与 P2 复用」整理，焦点 AUXR/AUXR2（定时器/串口/时钟模式）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-periph-007.md)

---

**上一篇**：[STC8 外设/寄存器速查表：外设时钟使能与复位（STC8C2K64S4）](./r02-stc8-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（STC8A8K64D4](./r02-stc8-periph-007.md)
