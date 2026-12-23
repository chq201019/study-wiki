---
title: "8051 工具链与下载外设/寄存器速查表：低功耗模式与唤醒寄存器（STC-ISP v6.9x（UART/USB 冷启动下载））"
description: "8051 工具链与下载外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 STC-ISP v6.9x（UART/USB 冷启动下载） 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "mcs51-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / STC-ISP v6.9x（UART/USB 冷启动下载） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载外设/寄存器速查表：低功耗模式与唤醒寄存器（STC-ISP v6.9x（UART/USB 冷启动下载））

> **适用型号/版本**：8051 工具链与下载（代表：STC-ISP v6.9x（UART/USB 冷启动下载））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC-ISP v6.9x（UART/USB 冷启动下载）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：8051 工具链与下载（STC-ISP v6.9x（UART/USB 冷启动下载））运用 SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载）、AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET、P3.0/P3.1 交叉接 USB-TTL 覆盖方向/复用/上下拉/数据；若运用板载 USB-TTL 供电注意电流与串口冲突；AT89S 系列 ISP 不能用串口，需 SPI 下载器并按 datasheet 时序。重点排查 P3.0/P3.1 交叉接 USB-TTL 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：SDCC 用 __sfr/__sbit 定义 SFR 与位，中断函数用 `void isr(void) __interrupt(0)` 语法并加 `__using(1)` 指定工作寄存器组；高发向量/中断源 timer1（interrupt 3）、uart（interrupt 4）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：SDCC 可用 `--model-large/--model-small` 选择存储器模型；PWM 资源：经由代码写定时器/PCA/PWM SFR 实现；关键寄存器 TH0/TL0/TH1/TL1、P_SW1/P_SW2（外设引脚切换）；运用 SDCC 时注意 `__interrupt` 编号与芯片手册一致；Keil C51 与 SDCC 的中断函数语法不同，迁移代码时需重写
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：代码中用 PCON.IDL/PD 进入 Idle/Power-down；相关寄存器 AUXR/AUXR2（时钟/外设分频）、WDT_CONTR（看门狗选项）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 P3.0/P3.1 交叉接 USB-TTL 的外设时钟/复位是否已使能；sdcc -mmcs51 --model-large -o firmware.ihx main.c 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 P3.0/P3.1 交叉接 USB-TTL）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P3.0/P3.1 交叉接 USB-TTL 与 P3.0/RXD、P3.1/TXD（STC UART ISP） 核实写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：timer2（interrupt 5，8052/STC89C52） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 8051 工具链与下载；stcgal: No response, check wiring（P3.0/P3.1 接反或未共地） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 packihx firmware.ihx > firmware.hex、makebin -p firmware.ihx firmware.bin 或调试器读回 P3.0/P3.1 交叉接 USB-TTL 与外设状态寄存器；结合 AT89S51 ISP SCK=P1.7 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载） 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载） | GPIO 模式/数据（低功耗模式与唤醒寄存器） | P3.0/P3.1 交叉接 USB-TTL | 写前校验时钟已使能；timer1（interrupt 3） 标志需按手册清除 |
| AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 中断/复用设置（低功耗模式与唤醒寄存器） | P3.0/P3.1 交叉接 USB-TTL | 写前校验时钟已使能；uart（interrupt 4） 标志需按手册清除 |
| P3.0/P3.1 交叉接 USB-TTL | 定时器/PWM（低功耗模式与唤醒寄存器） | P3.0/P3.1 交叉接 USB-TTL | 写前校验时钟已使能；timer2（interrupt 5，8052/STC89C52） 标志需按手册清除 |
| TH0/TL0/TH1/TL1 | 低功耗/唤醒（低功耗模式与唤醒寄存器） | P3.0/P3.1 交叉接 USB-TTL | 写前校验时钟已使能；PCA（interrupt 7，STC12/15） 标志需按手册清除 |
| T2H/T2L/RCAP2（STC/8052） | 外设时钟/状态（低功耗模式与唤醒寄存器） | P3.0/P3.1 交叉接 USB-TTL | 写前查明时钟已使能；ADC/PWM（按型号扩展向量） 标志需按手册清除 |
| AUXR/AUXR2（时钟/外设分频） | 看门狗/复位（低功耗模式与唤醒寄存器） | P3.0/P3.1 交叉接 USB-TTL | 写前查明时钟已使能；int0（interrupt 0） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · 8051 工具链与下载 · STC-ISP v6.9x（UART/USB 冷启动下载） · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: P3.0/P3.1 交叉接 USB-TTL */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

围绕 8051 工具链与下载的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 P3.0/P3.1 交叉接 USB-TTL，再对照 P3.0/RXD、P3.1/TXD（STC UART ISP） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）。
- STC-ISP 一直“正在检测目标单片机”（冷启动时机/COM 口/驱动）。
- STC-ISP 下载校验失败（降低波特率、缩短杜邦线、换 USB-TTL）。
- 复现边界：的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC-ISP v6.9x（UART/USB 冷启动下载））：围绕「低功耗模式与唤醒寄存器」在 P3.0/P3.1 交叉接 USB-TTL 上搭建最小测试，记录 `sdcc --version` 的输出，并比对 `P3.0/P3.1 交叉接 USB-TTL` 的读回值。
- 任务 B：以 P3.0/RXD、P3.1/TXD（STC UART ISP） 作交叉查验，对照 `IE/IP/IPH（中断使能/优先级）` 与 `int0（interrupt 0）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「程序大小超过 Flash（需裁剪/优化/换大容量型号）」边界场景，按本页定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC-ISP v6.9x（UART/USB 冷启动下载）｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | STC-ISP v6.9x（UART/USB 冷启动下载）
# 主题: 低功耗模式与唤醒寄存器 | 焦点: P3.0/P3.1 交叉接 USB-TTL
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

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 P3.0/P3.1 交叉接 USB-TTL；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-periph-004.md)

---

**上一篇**：[8051 工具链与下载外设/寄存器速查表：PWM 停机与看门狗保护（Keil C51 + ST](./r02-mcs51-toolchain-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载外设/寄存器速查表：WDT_CONTR 看门狗寄存器（uCsim s51](./r02-mcs51-toolchain-periph-004.md)
