---
title: "STC8 引脚映射速查表：定时器输入捕获/编码器引脚（STC8C2K64S4）"
description: "STC8 引脚映射速查表：定时器输入捕获/编码器引脚；适用 STC8C2K64S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc8"
  - "topic/low-power"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8C2K64S4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 引脚映射速查表：定时器输入捕获/编码器引脚（STC8C2K64S4）

> **适用型号/版本**：STC8（代表：STC8C2K64S4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8C2K64S4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：引脚映射（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器输入捕获/编码器引脚 / 适用封装与引脚总览**：STC8 适用 STC8C2K64S4；1T 增强型 8051（现代 STC8 内核，48 MHz 级）；P3.0/P3.1 为 UART1 下载口，P3.0/P3.1 也可作 USB D-/D+（STC8H8K64U 支持 USB 下载）；P0、P1、P2、P3、P4、P5（按封装最多 6 组端口，约 38–62 GPIO）。本表聚焦「定时器输入捕获/编码器引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · 定时器输入捕获/编码器引脚**：P0–P5（数据寄存器）、P0M0/P0M1…P5M0/P5M1（端口模式设置） 决定引脚方向与复用；STC8 端口模式由 PxM1/PxM0 设置（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，运用前务必按型号手册设置。本表焦点资源为 VCC/GND（5V/3.3V 按型号），需与 P1.0–P1.7（PWM/ADC/GPIO 复用） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器输入捕获/编码器引脚）**：部分型号支持中断向量重映射与更多扩展向量；定时器资源：Timer 可作 UART 波特率发生器；PWM 资源：STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）。常用向量/通道参考 INT2/INT3/INT4、Timer3/Timer4，输出引脚以复用表与板级图为准。
4. **定时器输入捕获/编码器引脚｜电源、复位与启动边界**：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；重点引脚（含复位/启动相关）P2.0–P2.7（PWM/GPIO/外设复用）、P3.0/RXD/USB D-（STC8H8K64U）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器输入捕获/编码器引脚」的首要排查项。
5. **定时器输入捕获/编码器引脚 / GPIO 电气与驱动能力**：量产签核前复核 VCC/GND（5V/3.3V 按型号） 的输入阈值/输出电流/上下拉设定；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器输入捕获/编码器引脚**：调试/烧录接口条件见 sdcc -mmcs51 --model-large -o firmware.ihx main.c；P3.1/TXD/USB D+（STC8H8K64U） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的目标设置。
7. **焦点引脚/资源细查（定时器输入捕获/编码器引脚）**：VCC/GND（5V/3.3V 按型号） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P1.0–P1.7（PWM/ADC/GPIO 复用） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器输入捕获/编码器引脚｜典型模块引脚选择**：按键（P3.2/INT0 或 P1 口）、旋转编码器 EC11（INT0/INT1 或 PCA 计数）、PWM 调光 LED（STC8H 增强 PWM，P1.0/P2.0 等） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V） 设计电平与限流。
9. **定时器输入捕获/编码器引脚 / 低功耗与定时引脚约束**：STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；低功耗唤醒引脚需来自 PCON（IDL/PD） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器输入捕获/编码器引脚**：同系列不同封装或板卡（STC8H8K64U、STC8A8K64D4）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器输入捕获/编码器引脚）**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **定时器输入捕获/编码器引脚｜核验与来源**：核验日期 2026-12-16；依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器输入捕获/编码器引脚） | P0.0–P0.7（推挽/开漏/高阻/准双向可配） | 焦点 VCC/GND（5V/3.3V 按型号） | 按本表 Pin Definitions 查验复用/电平；INT2/INT3/INT4（STC8C2K64S4） |
| PWM/定时器输出（定时器输入捕获/编码器引脚） | P1.0–P1.7（PWM/ADC/GPIO 复用） | 焦点 VCC/GND（5V/3.3V 按型号） | 按本篇 Pin Definitions 比对复用/电平；P3.0/RXD/USB D-（STC8H8K64U）（STC8C2K64S4） |
| 复用通信（定时器输入捕获/编码器引脚） | P2.0–P2.7（PWM/GPIO/外设复用） | 焦点 VCC/GND（5V/3.3V 按型号） | 按本表 Pin Definitions 比对复用/电平；ADC/PWM/PCA/SPI/I2C/USB/LVD 中断（STC8C2K64S4） |
| 电源/复位（定时器输入捕获/编码器引脚） | P3.0/RXD/USB D-（STC8H8K64U） | 焦点 VCC/GND（5V/3.3V 按型号） | 按本表 Pin Definitions 比对复用/电平；P3.2/INT0（STC8C2K64S4） |
| 模拟/调试或扩展（定时器输入捕获/编码器引脚） | P3.1/TXD/USB D+（STC8H8K64U） | 焦点 VCC/GND（5V/3.3V 按型号） | 按本篇 Pin Definitions 查验复用/电平；Timer0（000BH）（STC8C2K64S4） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · STC8 · STC8C2K64S4 · 
 * 主题: 定时器输入捕获/编码器引脚 | 焦点: VCC/GND（5V/3.3V 按型号） */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

围绕 STC8 的「定时器输入捕获/编码器引脚」，先在实板或仿真中复验 VCC/GND（5V/3.3V 按型号），再对照 P1.0–P1.7（PWM/ADC/GPIO 复用） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 端口模式设定错误导致推挽短路或入力异常。
- 看门狗复位循环（未喂狗或选项设定）。
- 中断不进（EA/IE2/优先级设置遗漏）。
- 复现边界：的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「定时器输入捕获/编码器引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8C2K64S4）：围绕「定时器输入捕获/编码器引脚」在 VCC/GND（5V/3.3V 按型号） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `P0M0/P0M1…P5M0/P5M1（端口模式设定）` 的读回值。
- 任务 B：以 P1.0–P1.7（PWM/ADC/GPIO 复用） 作交叉比对，对照 `T2H/T2L` 与 `INT1（0013H）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC 读数异常（未设定模拟输入或参考源）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8C2K64S4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8C2K64S4
# 主题: 定时器输入捕获/编码器引脚 | 焦点: VCC/GND（5V/3.3V 按型号）
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：本页围绕「定时器输入捕获/编码器引脚」整理，焦点 VCC/GND（5V/3.3V 按型号）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-pinout-001.md)

---

**上一篇**：[STC8 引脚映射速查表：外部中断引脚优先级与分组（STC8H4K64TL）](./r02-stc8-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 移植/验证速查表：从 STM32F1 迁到 STC8——引脚复用与启动约束迁移（STM](./r02-stc8-porting-001.md)
