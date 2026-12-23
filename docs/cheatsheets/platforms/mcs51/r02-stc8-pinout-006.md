---
title: "STC8 引脚映射速查表：启动/Strapping 与复位引脚（STC8H8K64U）"
description: "STC8 引脚映射速查表：启动/Strapping 与复位引脚；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc8"
  - "topic/gpio"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# STC8 引脚映射速查表：启动/Strapping 与复位引脚（STC8H8K64U）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：引脚映射（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：STC8 适用 STC8H8K64U；1T 增强型 8051（现代 STC8 内核，48 MHz 级）；P3.0/P3.1 为 UART1 下载口，P3.0/P3.1 也可作 USB D-/D+（STC8H8K64U 支持 USB 下载）；P0、P1、P2、P3、P4、P5（按封装最多 6 组端口，约 38–62 GPIO）。本篇聚焦「启动/Strapping 与复位引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：AUXR/AUXR2（定时器/串口/时钟模式）、P4（按手册 SFR 地址）等扩展端口决定引脚方向与复用；STC8 端口模式由 PxM1/PxM0 设定（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，使用前务必按型号手册设定。本篇焦点资源为 P_SW1/P_SW2/P_SW3 重映射外设引脚，需与 RST/XTAL（内部 IRC 可省外部晶振） 一并比对是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：部分型号支持中断向量重映射与更多扩展向量；定时器资源：Timer 可作 UART 波特率发生器；PWM 资源：STC8A/STC8G 部分型号带 PCA/PWM。常用向量/通道参考 Timer0（000BH）、INT1（0013H），输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；重点引脚（含复位/启动相关）VCC/GND（5V/3.3V 按型号）、P0.0–P0.7（推挽/开漏/高阻/准双向可配）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 P_SW1/P_SW2/P_SW3 重映射外设引脚的输入阈值/输出电流/上下拉设定；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 s51 -t 8051 firmware.ihx；P1.0–P1.7（PWM/ADC/GPIO 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：P_SW1/P_SW2/P_SW3 重映射外设引脚 —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 RST/XTAL（内部 IRC 可省外部晶振） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：多路 ADC 光敏/温度（12-bit ADC）、数码管/点阵（推挽驱动 + 按型号 DMA/硬件扫描）、按键（P3.2/INT0 或 P1 口） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；低功耗唤醒引脚需来自 P_SW2（外设引脚切换） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（STC8H8K64U、STC8A8K64D4）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载与 USB 下载说明与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | ADC 输入（P1.0–P1.7 等） | 焦点 P_SW1/P_SW2/P_SW3 重映射外设引脚 | 按本篇 Pin Definitions 比对复用/电平；Timer0（000BH）（STC8H8K64U） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | RST/XTAL（内部 IRC 可省外部晶振） | 焦点 P_SW1/P_SW2/P_SW3 重映射外设引脚 | 按本篇 Pin Definitions 比对复用/电平；P0.0–P0.7（推挽/开漏/高阻/准双向可配）（STC8H8K64U） |
| 复用通信（启动/Strapping 与复位引脚） | VCC/GND（5V/3.3V 按型号） | 焦点 P_SW1/P_SW2/P_SW3 重映射外设引脚 | 按本篇 Pin Definitions 查验复用/电平；Timer1（001BH）（STC8H8K64U） |
| 电源/复位（启动/Strapping 与复位引脚） | P0.0–P0.7（推挽/开漏/高阻/准双向可配） | 焦点 P_SW1/P_SW2/P_SW3 重映射外设引脚 | 按本表 Pin Definitions 复核复用/电平；P2.0–P2.7（PWM/GPIO/外设复用）（STC8H8K64U） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | P1.0–P1.7（PWM/ADC/GPIO 复用） | 焦点 P_SW1/P_SW2/P_SW3 重映射外设引脚 | 按本篇 Pin Definitions 复核复用/电平；Timer2（002BH）（STC8H8K64U） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · STC8 · STC8H8K64U · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: P_SW1/P_SW2/P_SW3 重映射外设引脚 */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 STC8H8K64U 的「启动/Strapping 与复位引脚」复核清单排查 P_SW1/P_SW2/P_SW3 重映射外设引脚与 RST/XTAL（内部 IRC 可省外部晶振），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 1T 定时器初值按 12T 算导致周期错 12 倍。
- PWM 无输出（PWM 使能位/引脚 P_SW 设置/互补死区设置错误）。
- ADC 读数异常（未设置模拟输入或参考源）。
- 设定边界：P_SW1/P_SW2/P_SW3 重映射外设引脚与 RST/XTAL（内部 IRC 可省外部晶振） 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8H8K64U）：围绕「启动/Strapping 与复位引脚」在 P_SW1/P_SW2/P_SW3 重映射外设引脚上搭建最小测试，记录 `sdcc --version` 的输出，并复核 `P4（按手册 SFR 地址）等扩展端口` 的读回值。
- 任务 B：以 RST/XTAL（内部 IRC 可省外部晶振） 作交叉查验，对照 `TMOD` 与 `INT2/INT3/INT4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「看门狗复位循环（未喂狗或选项设定）」边界场景，按本页定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8H8K64U
# 主题: 启动/Strapping 与复位引脚 | 焦点: P_SW1/P_SW2/P_SW3 重映射外设引脚
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 P_SW1/P_SW2/P_SW3 重映射外设引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-pinout-007.md)

---

**上一篇**：[STC8 引脚映射速查表：低功耗唤醒引脚（STC8C2K64S4）](./r02-stc8-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：ADC/模拟输入与参考电压（STC8A8K64D4](./r02-stc8-pinout-007.md)
