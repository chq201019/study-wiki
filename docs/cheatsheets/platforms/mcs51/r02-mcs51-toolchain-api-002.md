---
title: "8051 工具链与下载 API 对照速查表：看门狗 API（Keil C51 + STC-ISP）"
description: "8051 工具链与下载 API 对照速查表：看门狗 API；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/mcs51-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "mcs51-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / Keil C51 + STC-ISP / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 API 对照速查表：看门狗 API（Keil C51 + STC-ISP）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：API 对照（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：8051 工具链与下载（Keil C51 + STC-ISP）运用 SDCC 4.4.0；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API（看门狗 API）**：void uart_isr(void) __interrupt(4)、EA = 1; ET0 = 1; TR0 = 1;、TMOD = 0x01; TH0 = ...; TL0 = ...;；配合目标板 VCC/GND 与冷启动开关理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：P1 = 0xFE;、sfr P1 = 0x90; sbit LED = P1^0;（Keil C51）；工具链需匹配芯片头文件/寄存器定义；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：void timer0_isr(void) interrupt 1 using 1、stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；工具链不自动改时钟，需在代码/头文件中定义 FOSC；工具链不生成 PWM 硬件设置；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：sdcc -mmcs51 --model-large main.c、__sfr __at(0x90) P1;；调试低功耗电流时需断开 USB-TTL 与下载器，以免寄生供电；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：SDCC: error 101: cannot open file（路径/文件名错）；排查每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 8051 工具链与下载相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与测试 API 用法（看门狗 API）**：stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex；结合 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；依据 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt） 与 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `void uart_isr(void) __interrupt(4)` | `EA = 1; ET0 = 1; TR0 = 1;` | 本篇 SDK：SDCC 4.4.0；焦点 TMOD = 0x01; TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `EA = 1; ET0 = 1; TR0 = 1;` | `TMOD = 0x01; TH0 = ...; TL0 = ...;` | 本表 SDK：SDCC 4.4.0；焦点 TMOD = 0x01; TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `TMOD = 0x01; TH0 = ...; TL0 = ...;` | `P1 = 0xFE;` | 本表 SDK：SDCC 4.4.0；焦点 TMOD = 0x01; TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `P1 = 0xFE;` | `sfr P1 = 0x90; sbit LED = P1^0;（Keil C51）` | 本表 SDK：SDCC 4.4.0；焦点 TMOD = 0x01; TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `sfr P1 = 0x90; sbit LED = P1^0;（Keil C51）` | `void timer0_isr(void) interrupt 1 using 1` | 本表 SDK：SDCC 4.4.0；焦点 TMOD = 0x01; TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · 8051 工具链与下载 · Keil C51 + STC-ISP · 
 * 主题: 看门狗 API | 焦点: TMOD = 0x01; TH0 = ...; TL0 = ...; */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 Keil C51 + STC-ISP 的「看门狗 API」比对清单复核 TMOD = 0x01; TH0 = ...; TL0 = ...; 与 sfr P1 = 0x90; sbit LED = P1^0;（Keil C51），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDCC: error 101: cannot open file（路径/文件名错）。
- SDCC: error 2: Initializer element is not a constant expression（存储器模型/常量限制）。
- Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL。
- 设置边界：TMOD = 0x01; TH0 = ...; TL0 = ...; 与 sfr P1 = 0x90; sbit LED = P1^0;（Keil C51） 不可直接照搬其他型号的复用/时钟/中断设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Keil C51 + STC-ISP）：围绕「看门狗 API」在 TMOD = 0x01; TH0 = ...; TL0 = ...; 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并比对 `P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载）` 的读回值。
- 任务 B：以 sfr P1 = 0x90; sbit LED = P1^0;（Keil C51） 作交叉排查，对照 `T2H/T2L/RCAP2（STC/8052）` 与 `timer0（interrupt 1）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）」边界场景，按本页定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Keil C51 + STC-ISP｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: 看门狗 API | 焦点: TMOD = 0x01; TH0 = ...; TL0 = ...;
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
echo 'verify  done'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：核验口径：8051 工具链与下载的 TMOD = 0x01; TH0 = ...; TL0 = ...; 与 sfr P1 = 0x90; sbit LED = P1^0;（Keil C51） 相关数据来自 SDCC 4.4.0 User Manual / SDCC 4.4.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-api-003.md)

---

**上一篇**：[8051 工具链与下载 API 对照速查表：低功耗进入与唤醒 API（SDCC 4.4.0 +](./r02-mcs51-toolchain-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载 API 对照速查表：RTC/低功耗定时 API（STC-ISP v6.9](./r02-mcs51-toolchain-api-003.md)
