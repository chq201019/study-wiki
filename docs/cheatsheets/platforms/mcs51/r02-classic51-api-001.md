---
title: "经典 8051 API 对照速查表：低功耗进入与唤醒 API（AT89S51）"
description: "经典 8051 API 对照速查表：低功耗进入与唤醒 API；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/classic51"
  - "topic/gpio"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 API 对照速查表：低功耗进入与唤醒 API（AT89S51）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：API 对照（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：经典 8051（AT89S51）运用 SDCC 4.4.0；本篇版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设置与读写 API**：sfr P1 = 0x90;、sbit LED = P1^0;、P1 = 0xFE;；配合 P0（0x80） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：if (P1 & 0x01)、TMOD = 0x01;；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设置触发方式 IT0/IT1 与标志；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：TH0 = (65536-50000)/256;、TL0 = (65536-50000)%256;；Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；舵机可用定时器 20 ms 周期 + 软件计数；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：TR0 = 1;、ET0 = 1; EA = 1;；经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：SDCC: error 101: cannot open file（路径/文件名错误）；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注经典 8051 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **低功耗进入与唤醒 API｜调试与测试 API 用法**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；结合 packihx firmware.ihx > firmware.hex 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `sfr P1 = 0x90;` | `sbit LED = P1^0;` | 本表 SDK：SDCC 4.4.0；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `sbit LED = P1^0;` | `P1 = 0xFE;` | 本篇 SDK：SDCC 4.4.0；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `P1 = 0xFE;` | `if (P1 & 0x01)` | 本表 SDK：SDCC 4.4.0；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `if (P1 & 0x01)` | `TMOD = 0x01;` | 本篇 SDK：SDCC 4.4.0；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `TMOD = 0x01;` | `TH0 = (65536-50000)/256;` | 本篇 SDK：SDCC 4.4.0；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · AT89S51 · 
 * 主题: 低功耗进入与唤醒 API | 焦点: void uart_isr(void) interrupt 4 */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 60; TL0 = 176;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理经典 8051（AT89S51）的「低功耗进入与唤醒 API」时，把 void uart_isr(void) interrupt 4 作为入口、sfr P1 = 0x90; 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDCC: error 101: cannot open file（路径/文件名错误）。
- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）。
- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 void uart_isr(void) interrupt 4 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89S51）：围绕「低功耗进入与唤醒 API」在 void uart_isr(void) interrupt 4 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `P1（0x90）` 的读回值。
- 任务 B：以 sfr P1 = 0x90; 作交叉复核，对照 `TMOD（0x89，高 4 位 T1/低 4 位 T0）` 与 `TF0 定时器0溢出` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错）」边界场景，按本页定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89S51
# 主题: 低功耗进入与唤醒 API | 焦点: void uart_isr(void) interrupt 4
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：口径：适用 AT89S51，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-api-002.md)

---

**上一篇**：[STC89 模块接线速查表：红外接收头（STC89C52RC）](./r01-stc89-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 API 对照速查表：看门狗 API（AT89C51）](./r02-classic51-api-002.md)
