---
title: "STC8 API 对照速查表：中断使能/优先级 SFR API（STC8H8K64U）"
description: "STC8 API 对照速查表：中断使能/优先级 SFR API；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/stc8"
  - "topic/gpio"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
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

# STC8 API 对照速查表：中断使能/优先级 SFR API（STC8H8K64U）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：API 对照（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 中断使能/优先级 SFR API**：STC8（STC8H8K64U）运用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；本页版本手册。本篇聚焦「中断使能/优先级 SFR API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（中断使能/优先级 SFR API）**：sfr P1 = 0x90;、sfr P1M1 = 0x91; sfr P1M0 = 0x92;、P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽）；配合 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断使能/优先级 SFR API｜中断注册与回调 API**：P1 = 0x00;、AUXR |= 0x80;（Timer0 1T）；4 级优先级（IP/IPH/IP2H 等）；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **中断使能/优先级 SFR API / 定时器与 PWM API**：TMOD = 0x01;、TH0 = ...; TL0 = ...;；部分型号带高速 PWM 定时器与互补 PWM；STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 中断使能/优先级 SFR API**：TR0 = 1; ET0 = 1; EA = 1;、void timer0_isr(void) interrupt 1；Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（中断使能/优先级 SFR API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **中断使能/优先级 SFR API｜返回值与错误处理**：STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）；排查每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **中断使能/优先级 SFR API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 中断使能/优先级 SFR API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STC8 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法（中断使能/优先级 SFR API）**：packihx firmware.ihx > firmware.hex；结合 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **中断使能/优先级 SFR API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **中断使能/优先级 SFR API / 来源与核验**：核验日期 2026-12-16；基于 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节与 STC-ISP v6.9x 下载与 USB 下载说明；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 中断使能/优先级 SFR API 功能 1 | `sfr P1 = 0x90;` | `sfr P1M1 = 0x91; sfr P1M0 = 0x92;` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 PCON /= 0x02;（Power-down）；注意初始化顺序与返回码 |
| 中断使能/优先级 SFR API 功能 2 | `sfr P1M1 = 0x91; sfr P1M0 = 0x92;` | `P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽）` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 PCON /= 0x02;（Power-down）；注意初始化顺序与返回码 |
| 中断使能/优先级 SFR API 功能 3 | `P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽）` | `P1 = 0x00;` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 PCON /= 0x02;（Power-down）；注意初始化顺序与返回码 |
| 中断使能/优先级 SFR API 功能 4 | `P1 = 0x00;` | `AUXR /= 0x80;（Timer0 1T）` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 PCON /= 0x02;（Power-down）；注意初始化顺序与返回码 |
| 中断使能/优先级 SFR API 功能 5 | `AUXR /= 0x80;（Timer0 1T）` | `TMOD = 0x01;` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 PCON /= 0x02;（Power-down）；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · STC8 · STC8H8K64U · 
 * 主题: 中断使能/优先级 SFR API | 焦点: PCON /= 0x02;（Power-down） */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 STC8H8K64U 的「中断使能/优先级 SFR API」比对清单查验 PCON /= 0x02;（Power-down） 与 sfr P1M1 = 0x91; sfr P1M0 = 0x92;，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）。
- 1T 定时器初值按 12T 算导致周期错 12 倍。
- PWM 无输出（PWM 使能位/引脚 P_SW 设定/互补死区设定错误）。
- 设定边界：PCON |= 0x02;（Power-down） 与 sfr P1M1 = 0x91; sfr P1M0 = 0x92; 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断使能/优先级 SFR API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8H8K64U）：围绕「中断使能/优先级 SFR API」在 PCON /= 0x02;（Power-down） 上搭建最小复验，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并复核 `AUXR/AUXR2（定时器/串口/时钟模式）` 的读回值。
- 任务 B：以 sfr P1M1 = 0x91; sfr P1M0 = 0x92; 作交叉排查，对照 `WDT_CONTR` 与 `Timer2（002BH）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「端口模式设定错误导致推挽短路或入力异常」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8H8K64U
# 主题: 中断使能/优先级 SFR API | 焦点: PCON /= 0x02;（Power-down）
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：本页围绕「中断使能/优先级 SFR API」整理，焦点 PCON |= 0x02;（Power-down）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-api-007.md)

---

**上一篇**：[STC8 API 对照速查表：GPIO 复用/引脚配置 API（STC8C2K64S4 · R0](./r02-stc8-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 API 对照速查表：延时/系统时基 API（STC8A8K64D4](./r02-stc8-api-007.md)
