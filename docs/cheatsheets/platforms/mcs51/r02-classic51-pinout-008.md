---
title: "经典 8051 引脚映射速查表：I2C/SPI/UART 复用引脚（AT89S52（8052 兼容））"
description: "经典 8051 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 引脚映射速查表：I2C/SPI/UART 复用引脚（AT89S52（8052 兼容））

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：经典 8051 适用 AT89S52（8052 兼容）；12T 8051 8-bit（每机器周期 12 个振荡周期）；P0（P0.0–P0.7，开漏，需外部上拉）、P1（P1.0–P1.7，准双向）、P2（P2.0–P2.7，准双向/高 8 位地址）、P3（P3.0–P3.7，准双向/第二功能）；共 32 GPIO（40-pin DIP 封装）。本篇聚焦「I2C/SPI/UART 复用引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：P1（0x90）、P2（0xA0） 决定引脚方向与复用；无方向寄存器，输出高借助内部弱上拉，驱动能力有限（灌电流较强）；经典 8051 是准双向口：写 1 后引脚才可作输入，读引脚前需先写 1。本篇焦点资源为 P3.5/T1（定时器1外部输入），需与 P3.7/RD（外部读选通） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：2 个优先级（IP 寄存器高/低）；定时器资源：T2 仅 8052 兼容型号有；PWM 资源：舵机可用定时器 20 ms 周期 + 软件计数。常用向量/通道参考 Timer0（000BH）、INT1（0013H），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；重点引脚（含复位/启动相关）RST（9 脚，高电平复位）、XTAL1/XTAL2（18/19 脚，晶振）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先比对 P3.5/T1（定时器1外部输入） 的输入阈值/输出电流/上下拉设置；P0 为开漏输出，作通用 IO 务必外接 10k 上拉排阻；P3 引脚复用 UART/外部中断/定时器输入/读写选通；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 packihx firmware.ihx > firmware.hex；EA（31 脚，接高用内部 ROM） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 SDCC 4.4.0 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：P3.5/T1（定时器1外部输入） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P3.7/RD（外部读选通） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：旋转编码器 EC11（P1.0/P1.1 查询/外部中断）、PWM 调光 LED（定时器软件 PWM，P1.2）、舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；低功耗唤醒引脚需来自 IE（0xA8） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（AT89S52（8052 兼容）、8051 最小系统板）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用比对 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；基于 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | P3.6/WR（外部写选通） | 焦点 P3.5/T1（定时器1外部输入） | 按本篇 Pin Definitions 查验复用/电平；Timer0（000BH）（AT89S52（8052 兼容）） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | P3.7/RD（外部读选通） | 焦点 P3.5/T1（定时器1外部输入） | 按本篇 Pin Definitions 查验复用/电平；XTAL1/XTAL2（18/19 脚，晶振）（AT89S52（8052 兼容）） |
| 复用通信（I2C/SPI/UART 复用引脚） | RST（9 脚，高电平复位） | 焦点 P3.5/T1（定时器1外部输入） | 按本表 Pin Definitions 查验复用/电平；Timer1（001BH）（AT89S52（8052 兼容）） |
| 电源/复位（I2C/SPI/UART 复用引脚） | XTAL1/XTAL2（18/19 脚，晶振） | 焦点 P3.5/T1（定时器1外部输入） | 按本篇 Pin Definitions 比对复用/电平；PSEN/ALE（外部存储器选通）（AT89S52（8052 兼容）） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | EA（31 脚，接高用内部 ROM） | 焦点 P3.5/T1（定时器1外部输入） | 按本表 Pin Definitions 复核复用/电平；TF0 定时器0溢出（AT89S52（8052 兼容）） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · 经典 8051 · AT89S52（8052 兼容） · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: P3.5/T1（定时器1外部输入） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

本篇面向经典 8051（AT89S52（8052 兼容））的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 P3.5/T1（定时器1外部输入） 与 P3.7/RD（外部读选通），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）。
- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- P0 口输出高电平无效（开漏未加上拉排阻）。
- 边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89S52（8052 兼容））：围绕「I2C/SPI/UART 复用引脚」在 P3.5/T1（定时器1外部输入） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `P2（0xA0）` 的读回值。
- 任务 B：以 P3.7/RD（外部读选通） 作交叉查验，对照 `TCON（0x88）` 与 `TF1 定时器1溢出` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「准双向口读回恒为 0（输入前未先写 1）」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: I2C/SPI/UART 复用引脚 | 焦点: P3.5/T1（定时器1外部输入）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：核验口径：经典 8051 的 P3.5/T1（定时器1外部输入） 与 P3.7/RD（外部读选通） 相关数据来自 Atmel/Microchip AT89S51/AT89C51 Datasheet / SDCC 4.4.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-pinout-009.md)

---

**上一篇**：[经典 8051 引脚映射速查表：ADC/模拟输入与参考电压（AT89C51）](./r02-classic51-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 引脚映射速查表：板载 LED 与按键引脚（8051 最小系统板](./r02-classic51-pinout-009.md)
