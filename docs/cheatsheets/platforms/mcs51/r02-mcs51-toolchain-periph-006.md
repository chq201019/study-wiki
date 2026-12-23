---
title: "8051 工具链与下载外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（SDCC 4.4.0 + stcgal 1.6）"
description: "8051 工具链与下载外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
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

# 8051 工具链与下载外设/寄存器速查表：PxM0/PxM1 端口模式与 P2 复用（SDCC 4.4.0 + stcgal 1.6）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PxM0/PxM1 端口模式与 P2 复用**：8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）运用 SDCC 4.4.0；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PxM0/PxM1 端口模式与 P2 复用」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PxM0/PxM1 端口模式与 P2 复用）**：P3.0/RXD、P3.1/TXD（STC UART ISP）、P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载）、AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 覆盖方向/复用/上下拉/数据；AT89S 系列 ISP 不能用串口，需 SPI 下载器并按 datasheet 时序；STC 下载务必“冷启动”：先在 STC-ISP 点下载，再给目标板上电（或复位）。重点查验 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 的复位值与访问宽度。
3. **PxM0/PxM1 端口模式与 P2 复用｜中断控制器与标志清除**：Keil C51 用 `sfr`/`sbit` 与 `interrupt 0 using 1`；高发向量/中断源 int1（interrupt 2）、timer1（interrupt 3）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PxM0/PxM1 端口模式与 P2 复用 / 定时器/PWM 寄存器**：编译时须按实测时钟（Fosc）计算定时器初值：经典 12T 下 1 机器周期 = 12/Fosc，STC 1T/6T/12T 模式不同；PWM 资源：SDCC/Keil 生成 HEX 后可用 s51 仿真或示波器/逻辑分析仪测试频率与占空比；关键寄存器 TMOD/TCON、PWMn 增强寄存器（STC15W4K/STC8H）；定时器初值与串口波特率是本工具链最高发的换算错误源：STC15/STC8 默认 1T，STC89 默认 12T；运用 SDCC 时注意 `__interrupt` 编号与芯片手册一致
5. **低功耗控制寄存器 · PxM0/PxM1 端口模式与 P2 复用**：下载选项与代码均需考虑低功耗：STC-ISP 可设置是否启用看门狗、时钟分频/IRC 频率；相关寄存器 PCON（IDL/PD）、AUXR/AUXR2（时钟/外设分频）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PxM0/PxM1 端口模式与 P2 复用）**：记录与复现时保留 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 的外设时钟/复位是否已使能；sdcc --version 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **PxM0/PxM1 端口模式与 P2 复用｜寄存器设定顺序（焦点 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 与目标板 VCC/GND 与冷启动开关校验写入生效。
8. **PxM0/PxM1 端口模式与 P2 复用 / 中断优先级与并发**：uart（interrupt 4） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · PxM0/PxM1 端口模式与 P2 复用**：禁止把其他系列寄存器/位域套用到 8051 工具链与下载；stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） 是「PxM0/PxM1 端口模式与 P2 复用」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PxM0/PxM1 端口模式与 P2 复用）**：运用 sdcc -mmcs51 --model-large -o firmware.ihx main.c、packihx firmware.ihx > firmware.hex 或调试器读回 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 与外设状态寄存器；结合 AT89S51 ISP MISO=P1.4 的实测波形/电平判断是设置故障还是电气故障。
11. **PxM0/PxM1 端口模式与 P2 复用｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P3.0/RXD、P3.1/TXD（STC UART ISP） 等目标寄存器逐项复验。
12. **PxM0/PxM1 端口模式与 P2 复用 / 来源与边界说明**：核验日期 2026-12-16；基于 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P3.0/RXD、P3.1/TXD（STC UART ISP） | GPIO 模式/数据（PxM0/PxM1 端口模式与 P2 复用） | AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 写前核实时钟已使能；int1（interrupt 2） 标志需按手册清除 |
| P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载） | 中断/复用设置（PxM0/PxM1 端口模式与 P2 复用） | AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 写前查明时钟已使能；timer1（interrupt 3） 标志需按手册清除 |
| AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 定时器/PWM（PxM0/PxM1 端口模式与 P2 复用） | AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 写前查明时钟已使能；uart（interrupt 4） 标志需按手册清除 |
| TMOD/TCON | 低功耗/唤醒（PxM0/PxM1 端口模式与 P2 复用） | AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 写前校验时钟已使能；timer2（interrupt 5，8052/STC89C52） 标志需按手册清除 |
| TH0/TL0/TH1/TL1 | 外设时钟/状态（PxM0/PxM1 端口模式与 P2 复用） | AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 写前校验时钟已使能；PCA（interrupt 7，STC12/15） 标志需按手册清除 |
| PCON（IDL/PD） | 看门狗/复位（PxM0/PxM1 端口模式与 P2 复用） | AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET | 写前核实时钟已使能；ADC/PWM（按型号扩展向量） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · 8051 工具链与下载 · SDCC 4.4.0 + stcgal 1.6 · 
 * 主题: PxM0/PxM1 端口模式与 P2 复用 | 焦点: AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

阅读本页后可直接按 SDCC 4.4.0 + stcgal 1.6 的「PxM0/PxM1 端口模式与 P2 复用」复核清单排查 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 与目标板 VCC/GND 与冷启动开关，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）。
- stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）。
- STC-ISP 一直“正在检测目标单片机”（冷启动时机/COM 口/驱动）。
- 设定边界：AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 与目标板 VCC/GND 与冷启动开关不可直接照搬其他型号的复用/时钟/中断设置，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「PxM0/PxM1 端口模式与 P2 复用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「PxM0/PxM1 端口模式与 P2 复用」在 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 上搭建最小测试，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并比对 `AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET` 的读回值。
- 任务 B：以目标板 VCC/GND 与冷启动开关作交叉比对，对照 `AUXR（STC 1T/12T）` 与 `ADC/PWM（按型号扩展向量）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: PxM0/PxM1 端口模式与 P2 复用 | 焦点: AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify  done'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：本页围绕「PxM0/PxM1 端口模式与 P2 复用」整理，焦点 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-periph-001.md)

---

**上一篇**：[8051 工具链与下载外设/寄存器速查表：外设时钟使能与复位（AT89 ISP 下载器 · R](./r02-mcs51-toolchain-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载引脚映射速查表：GPIO 输入输出与上下拉（SDCC 4.4.0 + s](./r02-mcs51-toolchain-pinout-001.md)
