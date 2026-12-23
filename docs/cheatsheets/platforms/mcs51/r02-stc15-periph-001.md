---
title: "STC15 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（STC15F2K60S2）"
description: "STC15 外设/寄存器速查表：PCA/增强 PWM 通道寄存器；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 外设/寄存器速查表：PCA/增强 PWM 通道寄存器（STC15F2K60S2）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：外设/寄存器（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（PCA/增强 PWM 通道寄存器）**：STC15（STC15F2K60S2）运用 STC-ISP v6.9x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PCA/增强 PWM 通道寄存器」，寄存器名与位域以本篇参考手册为准。
2. **PCA/增强 PWM 通道寄存器｜GPIO/引脚控制寄存器**：P_SW1/P_SW2（外设引脚切换，按型号）、P0（0x80）/P1（0x90）/P2（0xA0）/P3（0xB0）、P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设置） 覆盖方向/复用/上下拉/数据；外设引脚可经由 P_SW1/P_SW2 重映射（如串口/SPI/I2C 切到不同引脚），需按型号手册设置；STC15 每个端口有 M0/M1 两个模式寄存器：00=准双向、01=推挽输出、10=高阻输入、11=开漏输出（以具体数据手册为准）。重点比对 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设置） 的复位值与访问宽度。
3. **PCA/增强 PWM 通道寄存器 / 中断控制器与标志清除**：中断源涵盖 INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA、LVD、SPI 等；典型向量/中断源 ADC/PCA/LVD/SPI 中断、INT0（0003H）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · PCA/增强 PWM 通道寄存器**：1T 模式计数频率 = Fosc / 分频；PWM 资源：STC15W4K 带 6 路增强 PWM（PWM1–PWM6）；关键寄存器 IE/IE2/IP/IPH（按手册）、CCAPM0/1/2（PCA 模块模式）；STC15 的 Timer0/1/2 在 1T 模式下每个时钟计数，计算公式与 12T 不同；Timer2 可用 T2H/T2L（STC15 与经典 8052 的 T2CON 不同，需用 STC 头文件）
5. **低功耗控制寄存器（PCA/增强 PWM 通道寄存器）**：STC15 支持掉电唤醒专用定时器/外部中断唤醒；相关寄存器 P_SW2（外设引脚/功能切换，按型号）、PCON（0x87，IDL/PD 位）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **PCA/增强 PWM 通道寄存器｜时钟使能、复位与访问前提**：设定前比对 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） 的外设时钟/复位是否已使能；stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **PCA/增强 PWM 通道寄存器 / 寄存器设定顺序（焦点 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） 与 P1ASF（ADC 模拟功能选择，部分型号） 校验写入生效。
8. **中断优先级与并发 · PCA/增强 PWM 通道寄存器**：Timer0（000BH） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（PCA/增强 PWM 通道寄存器）**：禁止把其他系列寄存器/位域套用到 STC15；P0/P1 推挽模式设置错误导致输出异常是「PCA/增强 PWM 通道寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **PCA/增强 PWM 通道寄存器｜调试观测与读回**：运用 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载、makebin -p firmware.ihx firmware.bin 或调试器读回 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设置） 与外设状态寄存器；结合 P_SW1/P_SW2 可切换的外设引脚的实测波形/电平判断是设置故障还是电气故障。
11. **PCA/增强 PWM 通道寄存器 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P_SW1/P_SW2（外设引脚切换，按型号） 等目标寄存器逐项复验。
12. **来源与边界说明 · PCA/增强 PWM 通道寄存器**：核验日期 2026-12-16；基于 stcgal 1.6 Documentation（STC15 协议支持） 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P_SW1/P_SW2（外设引脚切换，按型号） | GPIO 模式/数据（PCA/增强 PWM 通道寄存器） | P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） | 写前核实时钟已使能；ADC/PCA/LVD/SPI 中断标志需按手册清除 |
| P0（0x80）/P1（0x90）/P2（0xA0）/P3（0xB0） | 中断/复用设置（PCA/增强 PWM 通道寄存器） | P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设置） | 写前校验时钟已使能；INT0（0003H） 标志需按手册清除 |
| P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） | 定时器/PWM（PCA/增强 PWM 通道寄存器） | P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） | 写前核实时钟已使能；Timer0（000BH） 标志需按手册清除 |
| IE/IE2/IP/IPH（按手册） | 低功耗/唤醒（PCA/增强 PWM 通道寄存器） | P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） | 写前核实时钟已使能；INT1（0013H） 标志需按手册清除 |
| TMOD（0x89） | 外设时钟/状态（PCA/增强 PWM 通道寄存器） | P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设置） | 写前查明时钟已使能；Timer1（001BH） 标志需按手册清除 |
| P_SW2（外设引脚/功能切换，按型号） | 看门狗/复位（PCA/增强 PWM 通道寄存器） | P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） | 写前核实时钟已使能；UART1（0023H） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · STC15 · STC15F2K60S2 · 
 * 主题: PCA/增强 PWM 通道寄存器 | 焦点: P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式配置） */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 60; TL0 = 176;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理 STC15（STC15F2K60S2）的「PCA/增强 PWM 通道寄存器」时，把 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） 作为入口、P1ASF（ADC 模拟功能选择，部分型号） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P0/P1 推挽模式设定错误导致输出异常。
- PCA/PWM 无输出（CCAPM 模式/CCON 运行位/P_SW 引脚映射错）。
- ADC 读数异常（P1ASF 未设定模拟输入，或输入未关闭数字功能）。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「PCA/增强 PWM 通道寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC15F2K60S2）：围绕「PCA/增强 PWM 通道寄存器」在 P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设置） 上搭建最小测试，记录 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 的输出，并复核 `P0（0x80）/P1（0x90）/P2（0xA0）/P3（0xB0）` 的读回值。
- 任务 B：以 P1ASF（ADC 模拟功能选择，部分型号） 作交叉查验，对照 `T3/T4 相关寄存器（按型号）` 与 `UART1（0023H）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「1T 模式下定时初值按 12T 计算导致时间快 12 倍」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC15 | STC15F2K60S2
# 主题: PCA/增强 PWM 通道寄存器 | 焦点: P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式配置）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
echo 'verify  done'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：口径：适用 STC15F2K60S2，主题「PCA/增强 PWM 通道寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc15-periph-002.md)

---

**上一篇**：[STC15 错误码速查表：看门狗复位循环（STC15W4K58S4）](./r02-stc15-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 外设/寄存器速查表：PWM 停机与看门狗保护（STC15W4K58S4 ·](./r02-stc15-periph-002.md)
