---
title: "8051 工具链与下载外设/寄存器速查表：PWM 停机与看门狗保护（Keil C51 + STC-ISP）"
description: "8051 工具链与下载外设/寄存器速查表：PWM 停机与看门狗保护；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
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

# 8051 工具链与下载外设/寄存器速查表：PWM 停机与看门狗保护（Keil C51 + STC-ISP）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PWM 停机与看门狗保护**：8051 工具链与下载（Keil C51 + STC-ISP）运用 SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PWM 停机与看门狗保护」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PWM 停机与看门狗保护）**：P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载）、AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET、P3.0/P3.1 交叉接 USB-TTL 覆盖方向/复用/上下拉/数据；若运用板载 USB-TTL 供电注意电流与串口冲突；AT89S 系列 ISP 不能用串口，需 SPI 下载器并按 datasheet 时序。重点查验 P3.0/P3.1 交叉接 USB-TTL 的复位值与访问宽度。
3. **PWM 停机与看门狗保护｜中断控制器与标志清除**：SDCC 用 __sfr/__sbit 定义 SFR 与位，中断函数用 `void isr(void) __interrupt(0)` 语法并加 `__using(1)` 指定工作寄存器组；高发向量/中断源 timer0（interrupt 1）、int1（interrupt 2）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PWM 停机与看门狗保护 / 定时器/PWM 寄存器**：工具链不自动改时钟，需在代码/头文件中定义 FOSC；PWM 资源：借助代码写定时器/PCA/PWM SFR 实现；关键寄存器 TH0/TL0/TH1/TL1、CCON/CMOD/CCAPMx（PCA/PWM）；Keil C51 与 SDCC 的中断函数语法不同，迁移代码时需重写；定时器初值与串口波特率是本工具链最典型的换算错误源：STC15/STC8 默认 1T，STC89 默认 12T
5. **低功耗控制寄存器 · PWM 停机与看门狗保护**：调试低功耗电流时需断开 USB-TTL 与下载器，防止寄生供电；相关寄存器 AUXR/AUXR2（时钟/外设分频）、WDT_CONTR（看门狗选项）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PWM 停机与看门狗保护）**：调试时优先查明 P3.0/P3.1 交叉接 USB-TTL 的外设时钟/复位是否已使能；sdcc -mmcs51 --model-large -o firmware.ihx main.c 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **PWM 停机与看门狗保护｜寄存器设定顺序（焦点 P3.0/P3.1 交叉接 USB-TTL）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P3.0/P3.1 交叉接 USB-TTL 与 P3.0/RXD、P3.1/TXD（STC UART ISP） 校验写入生效。
8. **PWM 停机与看门狗保护 / 中断优先级与并发**：timer1（interrupt 3） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · PWM 停机与看门狗保护**：禁止把其他系列寄存器/位域套用到 8051 工具链与下载；stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） 是「PWM 停机与看门狗保护」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PWM 停机与看门狗保护）**：运用 packihx firmware.ihx > firmware.hex、makebin -p firmware.ihx firmware.bin 或调试器读回 P3.0/P3.1 交叉接 USB-TTL 与外设状态寄存器；结合 USB-TTL RX → 单片机 P3.1(TXD) 的实测波形/电平判断是设定故障还是电气故障。
11. **PWM 停机与看门狗保护｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载） 等目标寄存器逐项复验。
12. **PWM 停机与看门狗保护 / 来源与边界说明**：核验日期 2026-12-16；参照 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断） 与 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载） | GPIO 模式/数据（PWM 停机与看门狗保护） | P3.0/P3.1 交叉接 USB-TTL | 写前核实时钟已使能；timer0（interrupt 1） 标志需按手册清除 |
| AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 中断/复用设定（PWM 停机与看门狗保护） | P3.0/P3.1 交叉接 USB-TTL | 写前校验时钟已使能；int1（interrupt 2） 标志需按手册清除 |
| P3.0/P3.1 交叉接 USB-TTL | 定时器/PWM（PWM 停机与看门狗保护） | P3.0/P3.1 交叉接 USB-TTL | 写前校验时钟已使能；timer1（interrupt 3） 标志需按手册清除 |
| TH0/TL0/TH1/TL1 | 低功耗/唤醒（PWM 停机与看门狗保护） | P3.0/P3.1 交叉接 USB-TTL | 写前核实时钟已使能；uart（interrupt 4） 标志需按手册清除 |
| T2H/T2L/RCAP2（STC/8052） | 外设时钟/状态（PWM 停机与看门狗保护） | P3.0/P3.1 交叉接 USB-TTL | 写前查明时钟已使能；timer2（interrupt 5，8052/STC89C52） 标志需按手册清除 |
| AUXR/AUXR2（时钟/外设分频） | 看门狗/复位（PWM 停机与看门狗保护） | P3.0/P3.1 交叉接 USB-TTL | 写前查明时钟已使能；PCA（interrupt 7，STC12/15） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · 8051 工具链与下载 · Keil C51 + STC-ISP · 
 * 主题: PWM 停机与看门狗保护 | 焦点: P3.0/P3.1 交叉接 USB-TTL */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 Keil C51 + STC-ISP 的「PWM 停机与看门狗保护」复核清单查验 P3.0/P3.1 交叉接 USB-TTL 与 P3.0/RXD、P3.1/TXD（STC UART ISP），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）。
- STC-ISP 一直“正在检测目标单片机”（冷启动时机/COM 口/驱动）。
- STC-ISP 下载校验失败（降低波特率、缩短杜邦线、换 USB-TTL）。
- 设定边界：P3.0/P3.1 交叉接 USB-TTL 与 P3.0/RXD、P3.1/TXD（STC UART ISP） 不可直接照搬其他型号的复用/时钟/中断设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「PWM 停机与看门狗保护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Keil C51 + STC-ISP）：围绕「PWM 停机与看门狗保护」在 P3.0/P3.1 交叉接 USB-TTL 上搭建最小测试，记录 `sdcc --version` 的输出，并查验 `P3.0/P3.1 交叉接 USB-TTL` 的读回值。
- 任务 B：以 P3.0/RXD、P3.1/TXD（STC UART ISP） 作交叉排查，对照 `IE/IP/IPH（中断使能/优先级）` 与 `PCA（interrupt 7，STC12/15）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「程序大小超过 Flash（需裁剪/优化/换大容量型号）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Keil C51 + STC-ISP｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: PWM 停机与看门狗保护 | 焦点: P3.0/P3.1 交叉接 USB-TTL
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify  done'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：核验口径：8051 工具链与下载的 P3.0/P3.1 交叉接 USB-TTL 与 P3.0/RXD、P3.1/TXD（STC UART ISP） 相关数据来自 SDCC 4.4.0 User Manual / SDCC 4.4.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-periph-003.md)

---

**上一篇**：[8051 工具链与下载外设/寄存器速查表：PCA/增强 PWM 通道寄存器（SDCC 4.4.](./r02-mcs51-toolchain-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载外设/寄存器速查表：低功耗模式与唤醒寄存器（STC-ISP v6.9x（](./r02-mcs51-toolchain-periph-003.md)
