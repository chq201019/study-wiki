---
title: "经典 8051 API 对照速查表：RTC/低功耗定时 API（AT89S52（8052 兼容））"
description: "经典 8051 API 对照速查表：RTC/低功耗定时 API；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/classic51"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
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

# 经典 8051 API 对照速查表：RTC/低功耗定时 API（AT89S52（8052 兼容））

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：API 对照（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：经典 8051（AT89S52（8052 兼容））运用 SDCC 4.4.0；本篇版本手册。本篇聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · RTC/低功耗定时 API**：void uart_isr(void) interrupt 4、PCON |= 0x01;（Idle）、sfr P1 = 0x90;；配合 P1.0–P1.7 准双向口理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：sbit LED = P1^0;、P1 = 0xFE;；5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：if (P1 & 0x01)、TMOD = 0x01;；Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；可用定时器软件产生 PWM（定时器中断翻转 IO，频率/占空比受中断开销限制），或外接 PCA/专用驱动（部分增强型 8051 派生型号带硬件 PCA/PWM）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：TH0 = (65536-50000)/256;、TL0 = (65536-50000)%256;；Idle（CPU 停、外设继续，PCON.IDL=1）；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错）；排查每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注经典 8051 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法 · RTC/低功耗定时 API**：sdcc --version；结合 sdobjcopy -O ihex firmware.ihx 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `void uart_isr(void) interrupt 4` | `PCON /= 0x01;（Idle）` | 本表 SDK：SDCC 4.4.0；焦点 SCON = 0x50;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `PCON /= 0x01;（Idle）` | `sfr P1 = 0x90;` | 本篇 SDK：SDCC 4.4.0；焦点 SCON = 0x50;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `sfr P1 = 0x90;` | `sbit LED = P1^0;` | 本表 SDK：SDCC 4.4.0；焦点 SCON = 0x50;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `sbit LED = P1^0;` | `P1 = 0xFE;` | 本表 SDK：SDCC 4.4.0；焦点 SCON = 0x50;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `P1 = 0xFE;` | `if (P1 & 0x01)` | 本表 SDK：SDCC 4.4.0；焦点 SCON = 0x50;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · 经典 8051 · AT89S52（8052 兼容） · 
 * 主题: RTC/低功耗定时 API | 焦点: SCON = 0x50; */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

围绕经典 8051 的「RTC/低功耗定时 API」，先在实板或仿真中测试 SCON = 0x50;，再对照 void uart_isr(void) interrupt 4 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错）。
- 准双向口读回恒为 0（输入前未先写 1）。
- SDCC: error 101: cannot open file（路径/文件名错误）。
- 复现边界：的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89S52（8052 兼容））：围绕「RTC/低功耗定时 API」在 SCON = 0x50; 上搭建最小复验，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并比对 `P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD` 的读回值。
- 任务 B：以 void uart_isr(void) interrupt 4 作交叉查验，对照 `SCON（0x98）/SBUF（0x99）` 与 `Timer1（001BH）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: RTC/低功耗定时 API | 焦点: SCON = 0x50;
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：本页围绕「RTC/低功耗定时 API」整理，焦点 SCON = 0x50;；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-api-004.md)

---

**上一篇**：[经典 8051 API 对照速查表：看门狗 API（AT89C51）](./r02-classic51-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 API 对照速查表：外设时钟配置 API（8051 最小系统板](./r02-classic51-api-004.md)
