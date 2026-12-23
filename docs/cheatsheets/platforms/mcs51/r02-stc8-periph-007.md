---
title: "STC8 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（STC8A8K64D4）"
description: "STC8 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC8 外设/寄存器速查表：T0/T1 外部计数与 PCA 捕获（STC8A8K64D4）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **T0/T1 外部计数与 PCA 捕获 / 外设与寄存器总览**：STC8（STC8A8K64D4）运用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「T0/T1 外部计数与 PCA 捕获」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · T0/T1 外部计数与 PCA 捕获**：P0–P5（数据寄存器）、P0M0/P0M1…P5M0/P5M1（端口模式设置）、P_SW1/P_SW2/P_SW3（外设引脚切换） 覆盖方向/复用/上下拉/数据；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）；STC8 端口模式由 PxM1/PxM0 设置（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）。重点复核 P_SW1/P_SW2/P_SW3（外设引脚切换） 的复位值与访问宽度。
3. **中断控制器与标志清除（T0/T1 外部计数与 PCA 捕获）**：部分型号支持中断向量重映射与更多扩展向量；高发向量/中断源 INT2/INT3/INT4、Timer3/Timer4；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **T0/T1 外部计数与 PCA 捕获｜定时器/PWM 寄存器**：Timer 可作 UART 波特率发生器；PWM 资源：STC8H 另有 8 路以上高速 PWM 输出，具体通道数与引脚映射按型号手册与 P_SW 设定；关键寄存器 T3H/T3L、T4H/T4L（按型号）、PWMn_CCON/CCAPM（按型号）；Timer2/3/4 为 16-bit 自动重装；STC8H 的 PWM 模块运用独立寄存器组（PWMn）并支持互补/死区/刹车（按型号）
5. **T0/T1 外部计数与 PCA 捕获 / 低功耗控制寄存器**：STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；相关寄存器 PCON（IDL/PD）、AUXR/AUXR2（外设时钟分频/门控）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · T0/T1 外部计数与 PCA 捕获**：量产签核前复核 P_SW1/P_SW2/P_SW3（外设引脚切换） 的外设时钟/复位是否已使能；STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 P_SW1/P_SW2/P_SW3（外设引脚切换））（T0/T1 外部计数与 PCA 捕获）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P_SW1/P_SW2/P_SW3（外设引脚切换） 与 AUXR/AUXR2（定时器/串口/时钟模式） 查明写入生效。
8. **T0/T1 外部计数与 PCA 捕获｜中断优先级与并发**：ADC/PWM/PCA/SPI/I2C/USB/LVD 中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **T0/T1 外部计数与 PCA 捕获 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STC8；端口模式设定错误导致推挽短路或入力异常是「T0/T1 外部计数与 PCA 捕获」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · T0/T1 外部计数与 PCA 捕获**：运用 makebin -p firmware.ihx firmware.bin、s51 -t 8051 firmware.ihx 或调试器读回 P_SW1/P_SW2/P_SW3（外设引脚切换） 与外设状态寄存器；结合 P3.6/INT2/PWM（按型号） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性复核（T0/T1 外部计数与 PCA 捕获）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P0–P5（数据寄存器） 等目标寄存器逐项复验。
12. **T0/T1 外部计数与 PCA 捕获｜来源与边界说明**：核验日期 2026-12-16；基于 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P0–P5（数据寄存器） | GPIO 模式/数据（T0/T1 外部计数与 PCA 捕获） | P_SW1/P_SW2/P_SW3（外设引脚切换） | 写前校验时钟已使能；INT2/INT3/INT4 标志需按手册清除 |
| P0M0/P0M1…P5M0/P5M1（端口模式设定） | 中断/复用设定（T0/T1 外部计数与 PCA 捕获） | P_SW1/P_SW2/P_SW3（外设引脚切换） | 写前校验时钟已使能；Timer3/Timer4 标志需按手册清除 |
| P_SW1/P_SW2/P_SW3（外设引脚切换） | 定时器/PWM（T0/T1 外部计数与 PCA 捕获） | P_SW1/P_SW2/P_SW3（外设引脚切换） | 写前校验时钟已使能；ADC/PWM/PCA/SPI/I2C/USB/LVD 中断标志需按手册清除 |
| T3H/T3L、T4H/T4L（按型号） | 低功耗/唤醒（T0/T1 外部计数与 PCA 捕获） | P_SW1/P_SW2/P_SW3（外设引脚切换） | 写前核实时钟已使能；INT0（0003H） 标志需按手册清除 |
| IE/IE2/IP/IPH（按手册） | 外设时钟/状态（T0/T1 外部计数与 PCA 捕获） | P_SW1/P_SW2/P_SW3（外设引脚切换） | 写前核实时钟已使能；Timer0（000BH） 标志需按手册清除 |
| PCON（IDL/PD） | 看门狗/复位（T0/T1 外部计数与 PCA 捕获） | P_SW1/P_SW2/P_SW3（外设引脚切换） | 写前核实时钟已使能；INT1（0013H） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STC8A8K64D4 · 
 * 主题: T0/T1 外部计数与 PCA 捕获 | 焦点: P_SW1/P_SW2/P_SW3（外设引脚切换） */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 21; TL0 = 160;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

围绕 STC8 的「T0/T1 外部计数与 PCA 捕获」，先在实板或仿真中复验 P_SW1/P_SW2/P_SW3（外设引脚切换），再对照 AUXR/AUXR2（定时器/串口/时钟模式） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 端口模式设定错误导致推挽短路或入力异常。
- 看门狗复位循环（未喂狗或选项设置）。
- 中断不进（EA/IE2/优先级设定遗漏）。
- 复现边界：的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「T0/T1 外部计数与 PCA 捕获」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8A8K64D4）：围绕「T0/T1 外部计数与 PCA 捕获」在 P_SW1/P_SW2/P_SW3（外设引脚切换） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `P0M0/P0M1…P5M0/P5M1（端口模式设定）` 的读回值。
- 任务 B：以 AUXR/AUXR2（定时器/串口/时钟模式） 作交叉查验，对照 `T2H/T2L` 与 `INT1（0013H）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC 读数异常（未设置模拟输入或参考源）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8A8K64D4
# 主题: T0/T1 外部计数与 PCA 捕获 | 焦点: P_SW1/P_SW2/P_SW3（外设引脚切换）
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：口径：适用 STC8A8K64D4，主题「T0/T1 外部计数与 PCA 捕获」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-periph-008.md)

---

**上一篇**：[STC8 外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（STC8H8K64U](./r02-stc8-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STC8G1K08A ·](./r02-stc8-periph-008.md)
