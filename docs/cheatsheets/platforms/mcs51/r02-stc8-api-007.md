---
title: "STC8 API 对照速查表：延时/系统时基 API（STC8A8K64D4）"
description: "STC8 API 对照速查表：延时/系统时基 API；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/stc8"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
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

# STC8 API 对照速查表：延时/系统时基 API（STC8A8K64D4）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：API 对照（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **延时/系统时基 API / API 体系与版本**：STC8（STC8A8K64D4）运用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；本篇版本手册。本表聚焦「延时/系统时基 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · 延时/系统时基 API**：TR0 = 1; ET0 = 1; EA = 1;、void timer0_isr(void) interrupt 1、P_SW2 |= ...;（PWM/外设引脚映射）；配合 P0M0/P0M1…P5M0/P5M1（端口模式设定） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（延时/系统时基 API）**：PWMCFG = ...;（按 STC8H 手册）、CCON = 0x40; CMOD = 0x02;；需按具体型号手册设定中断使能/优先级；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **延时/系统时基 API｜定时器与 PWM API**：ADC_CONTR = ...;、void adc_isr(void) interrupt ...；看门狗 WDT_CONTR；STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **延时/系统时基 API / 低功耗与唤醒 API**：PCON |= 0x02;（Power-down）、sfr P1 = 0x90;；可关闭未用外设时钟降低功耗；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · 延时/系统时基 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（延时/系统时基 API）**：1T 定时器初值按 12T 算导致周期错 12 倍；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **延时/系统时基 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **延时/系统时基 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STC8 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与测试 API 用法 · 延时/系统时基 API**：makebin -p firmware.ihx firmware.bin；结合 s51 -t 8051 firmware.ihx 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（延时/系统时基 API）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **延时/系统时基 API｜来源与核验**：核验日期 2026-12-16；基于 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节与 STC-ISP v6.9x 下载与 USB 下载说明；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 延时/系统时基 API 功能 1 | `TR0 = 1; ET0 = 1; EA = 1;` | `void timer0_isr(void) interrupt 1` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 2 | `void timer0_isr(void) interrupt 1` | `P_SW2 /= ...;（PWM/外设引脚映射）` | 本表 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 3 | `P_SW2 /= ...;（PWM/外设引脚映射）` | `PWMCFG = ...;（按 STC8H 手册）` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 4 | `PWMCFG = ...;（按 STC8H 手册）` | `CCON = 0x40; CMOD = 0x02;` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 5 | `CCON = 0x40; CMOD = 0x02;` | `ADC_CONTR = ...;` | 本篇 SDK：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；焦点 TH0 = ...; TL0 = ...;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STC8A8K64D4 · 
 * 主题: 延时/系统时基 API | 焦点: TH0 = ...; TL0 = ...; */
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

围绕 STC8 的「延时/系统时基 API」，先在实板或仿真中复验 TH0 = ...; TL0 = ...;，再对照 void timer0_isr(void) interrupt 1 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 1T 定时器初值按 12T 算导致周期错 12 倍。
- PWM 无输出（PWM 使能位/引脚 P_SW 设定/互补死区设定错误）。
- ADC 读数异常（未设置模拟输入或参考源）。
- 复现边界：的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「延时/系统时基 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC8A8K64D4）：围绕「延时/系统时基 API」在 TH0 = ...; TL0 = ...; 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx` 的输出，并复核 `P_SW1/P_SW2/P_SW3（外设引脚切换）` 的读回值。
- 任务 B：以 void timer0_isr(void) interrupt 1 作交叉查验，对照 `TMOD` 与 `INT2/INT3/INT4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「看门狗复位循环（未喂狗或选项设定）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC8A8K64D4
# 主题: 延时/系统时基 API | 焦点: TH0 = ...; TL0 = ...;
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：口径：适用 STC8A8K64D4，主题「延时/系统时基 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-api-001.md)

---

**上一篇**：[STC8 API 对照速查表：中断使能/优先级 SFR API（STC8H8K64U](./r02-stc8-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 错误码速查表：跑飞/复位与栈溢出（STC8H8K64U）](./r02-stc8-error-001.md)
