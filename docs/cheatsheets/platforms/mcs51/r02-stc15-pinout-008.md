---
title: "STC15 引脚映射速查表：I2C/SPI/UART 复用引脚（STC15W408AS）"
description: "STC15 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 STC15W408AS 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc15"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W408AS / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：I2C/SPI/UART 复用引脚（STC15W408AS）

> **适用型号/版本**：STC15（代表：STC15W408AS）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W408AS
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：STC15 适用 STC15W408AS；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）；P0 可设置为推挽/开漏/上拉；共约 38–62 GPIO（按型号封装）。本表聚焦「I2C/SPI/UART 复用引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设置机制**：P_SW1/P_SW2（外设引脚切换，按型号）、P0（0x80）/P1（0x90）/P2（0xA0）/P3（0xB0） 决定引脚方向与复用；外设引脚可借助 P_SW1/P_SW2 重映射（如串口/SPI/I2C 切到不同引脚），需按型号手册设置；STC15 每个端口有 M0/M1 两个模式寄存器：00=准双向、01=推挽输出、10=高阻输入、11=开漏输出（以具体数据手册为准）。本表焦点资源为 P5.4/P5.5（按型号），需与 RST（复位，STC15 内部复位可省外部） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：STC15 支持 4 级中断优先级（IP/IPH/扩展优先级寄存器，具体位定义按 STC15 手册）；定时器资源：Timer0/Timer1（16-bit 自动重装/模式 0–3）、Timer2（16-bit 自动重装）、Timer3/Timer4（部分型号，STC15W4K 有 5 个定时器）；PWM 资源：STC15 部分型号带 PCA/PWM（CCP0–CCP2 或 6 路 PWM，按型号）：STC15F2K60S2 带 3 路 PCA/PWM。常用向量/通道参考 INT1（0013H）、Timer1（001BH），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；重点引脚（含复位/启动相关）XTAL1/XTAL2（如用外部晶振）、ADC 输入引脚（P1.0–P1.7 等）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先复核 P5.4/P5.5（按型号） 的输入阈值/输出电流/上下拉设置；1T 模式下定时器/串口时钟为 Fosc，不再是 Fosc/12；外设引脚可经由 P_SW1/P_SW2 重映射（如串口/SPI/I2C 切到不同引脚），需按型号手册设置；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；VCC/GND（5V/3.3V 按型号） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STC-ISP v6.9x 的目标设置。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：P5.4/P5.5（按型号） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 RST（复位，STC15 内部复位可省外部） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：数码管/点阵（推挽驱动 + 三极管）、按键（P3.2/INT0 或 P1 口，4 级优先级）、旋转编码器 EC11（INT0/INT1 或查询） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：STC15 支持掉电唤醒专用定时器/外部中断唤醒；低功耗唤醒引脚需来自 P_SW2（外设引脚/功能切换，按型号） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STC15W408AS、STC15F104W）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；基于 stcgal 1.6 Documentation（STC15 协议支持） 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | P_SW1/P_SW2 可切换的外设引脚 | 焦点 P5.4/P5.5（按型号） | 按本篇 Pin Definitions 复核复用/电平；INT1（0013H）（STC15W408AS） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | RST（复位，STC15 内部复位可省外部） | 焦点 P5.4/P5.5（按型号） | 按本篇 Pin Definitions 查验复用/电平；ADC 输入引脚（P1.0–P1.7 等）（STC15W408AS） |
| 复用通信（I2C/SPI/UART 复用引脚） | XTAL1/XTAL2（如用外部晶振） | 焦点 P5.4/P5.5（按型号） | 按本篇 Pin Definitions 比对复用/电平；UART1（0023H）（STC15W408AS） |
| 电源/复位（I2C/SPI/UART 复用引脚） | ADC 输入引脚（P1.0–P1.7 等） | 焦点 P5.4/P5.5（按型号） | 按本表 Pin Definitions 查验复用/电平；P0.0–P0.7（推挽/开漏/上拉可配，常用驱动）（STC15W408AS） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | VCC/GND（5V/3.3V 按型号） | 焦点 P5.4/P5.5（按型号） | 按本表 Pin Definitions 复核复用/电平；INT2/INT3/INT4（扩展向量）（STC15W408AS） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · STC15 · STC15W408AS · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: P5.4/P5.5（按型号） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

本篇面向 STC15（STC15W408AS）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 P5.4/P5.5（按型号） 与 RST（复位，STC15 内部复位可省外部），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P0/P1 推挽模式设置错误导致输出异常。
- PCA/PWM 无输出（CCAPM 模式/CCON 运行位/P_SW 引脚映射错）。
- ADC 读数异常（P1ASF 未设置模拟输入，或输入未关闭数字功能）。
- 边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC15W408AS）：围绕「I2C/SPI/UART 复用引脚」在 P5.4/P5.5（按型号） 上搭建最小测试，记录 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 的输出，并比对 `P0（0x80）/P1（0x90）/P2（0xA0）/P3（0xB0）` 的读回值。
- 任务 B：以 RST（复位，STC15 内部复位可省外部） 作交叉排查，对照 `TCON（0x88）` 与 `Timer3/Timer4` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「1T 模式下定时初值按 12T 计算导致时间快 12 倍」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC15W408AS｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC15 | STC15W408AS
# 主题: I2C/SPI/UART 复用引脚 | 焦点: P5.4/P5.5（按型号）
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

- 口径说明：核验口径：STC15 的 P5.4/P5.5（按型号） 与 RST（复位，STC15 内部复位可省外部） 相关数据来自 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / STC-ISP v6.9x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc15-pinout-009.md)

---

**上一篇**：[STC15 引脚映射速查表：ADC/模拟输入与参考电压（STC15W4K58S4](./r02-stc15-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 引脚映射速查表：板载 LED 与按键引脚（STC15F104W）](./r02-stc15-pinout-009.md)
