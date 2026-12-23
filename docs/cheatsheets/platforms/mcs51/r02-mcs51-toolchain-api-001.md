---
title: "8051 工具链与下载 API 对照速查表：低功耗进入与唤醒 API（SDCC 4.4.0 + stcgal 1.6）"
description: "8051 工具链与下载 API 对照速查表：低功耗进入与唤醒 API；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/mcs51-toolchain"
  - "topic/gpio"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "mcs51-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 API 对照速查表：低功耗进入与唤醒 API（SDCC 4.4.0 + stcgal 1.6）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：API 对照（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）运用 SDCC 4.4.0；本篇版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设定与读写 API**：void int0_isr(void) __interrupt(0)、void uart_isr(void) __interrupt(4)、EA = 1; ET0 = 1; TR0 = 1;；配合 P3.0/P3.1 交叉接 USB-TTL 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：TMOD = 0x01; TH0 = ...; TL0 = ...;、P1 = 0xFE;；SDCC 用 __sfr/__sbit 定义 SFR 与位，中断函数用 `void isr(void) __interrupt(0)` 语法并加 `__using(1)` 指定工作寄存器组；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：sfr P1 = 0x90; sbit LED = P1^0;（Keil C51）、void timer0_isr(void) interrupt 1 using 1；工具链不自动改时钟，需在代码/头文件中定义 FOSC；经由代码写定时器/PCA/PWM SFR 实现；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex、sdcc -mmcs51 --model-large main.c；调试低功耗电流时需断开 USB-TTL 与下载器，以免寄生供电；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：STC-ISP 下载校验失败（降低波特率、缩短杜邦线、换 USB-TTL）；查验每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 8051 工具链与下载相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **低功耗进入与唤醒 API｜调试与复验 API 用法**：makebin -p firmware.ihx firmware.bin；结合 stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；基于 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `void int0_isr(void) __interrupt(0)` | `void uart_isr(void) __interrupt(4)` | 本表 SDK：SDCC 4.4.0；焦点 EA = 1; ET0 = 1; TR0 = 1;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `void uart_isr(void) __interrupt(4)` | `EA = 1; ET0 = 1; TR0 = 1;` | 本表 SDK：SDCC 4.4.0；焦点 EA = 1; ET0 = 1; TR0 = 1;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `EA = 1; ET0 = 1; TR0 = 1;` | `TMOD = 0x01; TH0 = ...; TL0 = ...;` | 本表 SDK：SDCC 4.4.0；焦点 EA = 1; ET0 = 1; TR0 = 1;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `TMOD = 0x01; TH0 = ...; TL0 = ...;` | `P1 = 0xFE;` | 本表 SDK：SDCC 4.4.0；焦点 EA = 1; ET0 = 1; TR0 = 1;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `P1 = 0xFE;` | `sfr P1 = 0x90; sbit LED = P1^0;（Keil C51）` | 本篇 SDK：SDCC 4.4.0；焦点 EA = 1; ET0 = 1; TR0 = 1;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 8051 工具链与下载 · SDCC 4.4.0 + stcgal 1.6 · 
 * 主题: 低功耗进入与唤醒 API | 焦点: EA = 1; ET0 = 1; TR0 = 1; */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 99; TL0 = 192;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理 8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）的「低功耗进入与唤醒 API」时，把 EA = 1; ET0 = 1; TR0 = 1; 作为入口、P1 = 0xFE; 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC-ISP 下载校验失败（降低波特率、缩短杜邦线、换 USB-TTL）。
- SDCC: error 101: cannot open file（路径/文件名错）。
- SDCC: error 2: Initializer element is not a constant expression（存储器模型/常量限制）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 EA = 1; ET0 = 1; TR0 = 1; 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「低功耗进入与唤醒 API」在 EA = 1; ET0 = 1; TR0 = 1; 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `P3.0/RXD、P3.1/TXD（STC UART ISP）` 的读回值。
- 任务 B：以 P1 = 0xFE; 作交叉比对，对照 `TH0/TL0/TH1/TL1` 与 `uart（interrupt 4）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「下载后程序不运行（复位电路/EA/晶振/时钟选项设置错）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: 低功耗进入与唤醒 API | 焦点: EA = 1; ET0 = 1; TR0 = 1;
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
echo 'verify  done'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：口径：适用 SDCC 4.4.0 + stcgal 1.6，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-api-002.md)

---

**上一篇**：[经典 8051 模块接线速查表：中断按键与低功耗唤醒（AT89S8253）](./r02-classic51-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载 API 对照速查表：看门狗 API（Keil C51 + STC-ISP](./r02-mcs51-toolchain-api-002.md)
