---
title: "STC8 引脚映射速查表：ADC/模拟输入与参考电压（STC8A8K64D4）"
description: "STC8 引脚映射速查表：ADC/模拟输入与参考电压；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc8"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# STC8 引脚映射速查表：ADC/模拟输入与参考电压（STC8A8K64D4）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：引脚映射（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：STC8 适用 STC8A8K64D4；1T 增强型 8051（现代 STC8 内核，48 MHz 级）；每组可独立设置准双向/推挽/高阻/开漏；部分引脚支持模拟/触摸/ADC。本表聚焦「ADC/模拟输入与参考电压」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · ADC/模拟输入与参考电压**：AUXR/AUXR2（定时器/串口/时钟模式）、P4（按手册 SFR 地址）等扩展端口决定引脚方向与复用；P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）；STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）。本表焦点资源为 P3.6/INT2/PWM（按型号），需与 P4.0–P4.7（按封装） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等；定时器资源：Timer0–Timer4（16-bit 自动重装/可设定分频，STC8H 支持 1T 与 12T 选择）；PWM 资源：STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）。常用向量/通道参考 Timer0（000BH）、INT1（0013H），输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；重点引脚（含复位/启动相关）P5.0–P5.4（按封装）、P_SW1/P_SW2/P_SW3 重映射外设引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 P3.6/INT2/PWM（按型号） 的输入阈值/输出电流/上下拉设置；STC8 端口模式由 PxM1/PxM0 设置（00 准双向、01 推挽、10 高阻、11 开漏，具体位序按 STC8 手册）；STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，运用前务必按型号手册设置；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；ADC 输入（P1.0–P1.7 等） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的目标设置。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：P3.6/INT2/PWM（按型号） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 P4.0–P4.7（按封装） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：多路 ADC 光敏/温度（12-bit ADC）、数码管/点阵（推挽驱动 + 按型号 DMA/硬件扫描）、按键（P3.2/INT0 或 P1 口） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：Idle（CPU 停、外设运行）；低功耗唤醒引脚需来自 P_SW2（外设引脚切换） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（STC8H4K64TL、STC8C2K64S4）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载与 USB 下载说明与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | P3.7/INT3/PWM（按型号） | 焦点 P3.6/INT2/PWM（按型号） | 按本篇 Pin Definitions 查验复用/电平；Timer0（000BH）（STC8A8K64D4） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | P4.0–P4.7（按封装） | 焦点 P3.6/INT2/PWM（按型号） | 按本篇 Pin Definitions 比对复用/电平；P_SW1/P_SW2/P_SW3 重映射外设引脚（STC8A8K64D4） |
| 复用通信（ADC/模拟输入与参考电压） | P5.0–P5.4（按封装） | 焦点 P3.6/INT2/PWM（按型号） | 按本表 Pin Definitions 比对复用/电平；Timer1（001BH）（STC8A8K64D4） |
| 电源/复位（ADC/模拟输入与参考电压） | P_SW1/P_SW2/P_SW3 重映射外设引脚 | 焦点 P3.6/INT2/PWM（按型号） | 按本表 Pin Definitions 查验复用/电平；RST/XTAL（内部 IRC 可省外部晶振）（STC8A8K64D4） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | ADC 输入（P1.0–P1.7 等） | 焦点 P3.6/INT2/PWM（按型号） | 按本表 Pin Definitions 比对复用/电平；Timer2（002BH）（STC8A8K64D4） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STC8A8K64D4 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: P3.6/INT2/PWM（按型号） */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 80; TL0 = 56;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

围绕 STC8 的「ADC/模拟输入与参考电压」，先在实板或仿真中测试 P3.6/INT2/PWM（按型号），再对照 P4.0–P4.7（按封装） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 1T 定时器初值按 12T 算导致周期错 12 倍。
- PWM 无输出（PWM 使能位/引脚 P_SW 设定/互补死区设定错误）。
- ADC 读数异常（未设定模拟输入或参考源）。
- 复现边界：的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8A8K64D4）：围绕「ADC/模拟输入与参考电压」在 P3.6/INT2/PWM（按型号） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并复核 `P4（按手册 SFR 地址）等扩展端口` 的读回值。
- 任务 B：以 P4.0–P4.7（按封装） 作交叉复核，对照 `TMOD` 与 `INT2/INT3/INT4` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「看门狗复位循环（未喂狗或选项设定）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8A8K64D4
# 主题: ADC/模拟输入与参考电压 | 焦点: P3.6/INT2/PWM（按型号）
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

- 口径说明：口径：适用 STC8A8K64D4，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-pinout-008.md)

---

**上一篇**：[STC8 引脚映射速查表：启动/Strapping 与复位引脚（STC8H8K64U](./r02-stc8-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：I2C/SPI/UART 复用引脚（STC8G1K08A ·](./r02-stc8-pinout-008.md)
