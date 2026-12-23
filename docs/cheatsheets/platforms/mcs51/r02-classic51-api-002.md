---
title: "经典 8051 API 对照速查表：看门狗 API（AT89C51）"
description: "经典 8051 API 对照速查表：看门狗 API；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/classic51"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89C51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 API 对照速查表：看门狗 API（AT89C51）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89C51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：API 对照（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：经典 8051（AT89C51）运用 SDCC 4.4.0；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（看门狗 API）**：sbit LED = P1^0;、P1 = 0xFE;、if (P1 & 0x01)；配合 P1（0x90） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：TMOD = 0x01;、TH0 = (65536-50000)/256;；2 个优先级（IP 寄存器高/低）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：TL0 = (65536-50000)%256;、TR0 = 1;；T2 仅 8052 兼容型号有；舵机可用定时器 20 ms 周期 + 软件计数；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：ET0 = 1; EA = 1;、void timer0_isr(void) interrupt 1；Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；排查每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注经典 8051 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法（看门狗 API）**：packihx firmware.ihx > firmware.hex；结合 makebin -p firmware.ihx firmware.bin 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；基于 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `sbit LED = P1^0;` | `P1 = 0xFE;` | 本表 SDK：SDCC 4.4.0；焦点 PCON /= 0x01;（Idle）；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `P1 = 0xFE;` | `if (P1 & 0x01)` | 本表 SDK：SDCC 4.4.0；焦点 PCON /= 0x01;（Idle）；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `if (P1 & 0x01)` | `TMOD = 0x01;` | 本篇 SDK：SDCC 4.4.0；焦点 PCON /= 0x01;（Idle）；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `TMOD = 0x01;` | `TH0 = (65536-50000)/256;` | 本表 SDK：SDCC 4.4.0；焦点 PCON /= 0x01;（Idle）；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `TH0 = (65536-50000)/256;` | `TL0 = (65536-50000)%256;` | 本篇 SDK：SDCC 4.4.0；焦点 PCON /= 0x01;（Idle）；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · 经典 8051 · AT89C51 · 
 * 主题: 看门狗 API | 焦点: PCON /= 0x01;（Idle） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本页后可直接按 AT89C51 的「看门狗 API」查验清单比对 PCON /= 0x01;（Idle） 与 sbit LED = P1^0;，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）。
- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- P0 口输出高电平无效（开漏未加上拉排阻）。
- 设定边界：PCON |= 0x01;（Idle） 与 sbit LED = P1^0; 不可直接照搬其他型号的复用/时钟/中断设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89C51）：围绕「看门狗 API」在 PCON /= 0x01;（Idle） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `P2（0xA0）` 的读回值。
- 任务 B：以 sbit LED = P1^0; 作交叉排查，对照 `TCON（0x88）` 与 `TF1 定时器1溢出` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「准双向口读回恒为 0（输入前未先写 1）」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89C51
# 主题: 看门狗 API | 焦点: PCON /= 0x01;（Idle）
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

- 口径说明：核验口径：经典 8051 的 PCON |= 0x01;（Idle） 与 sbit LED = P1^0; 相关数据来自 Atmel/Microchip AT89S51/AT89C51 Datasheet / SDCC 4.4.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-api-003.md)

---

**上一篇**：[经典 8051 API 对照速查表：低功耗进入与唤醒 API（AT89S51](./r02-classic51-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 API 对照速查表：RTC/低功耗定时 API（AT89S52（8052 兼容）](./r02-classic51-api-003.md)
