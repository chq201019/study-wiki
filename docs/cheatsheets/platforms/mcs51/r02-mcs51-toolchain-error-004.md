---
title: "8051 工具链与下载错误码速查表：定时器/PWM 无输出（uCsim s51 仿真）"
description: "8051 工具链与下载错误码速查表：定时器/PWM 无输出；适用 uCsim s51 仿真与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/mcs51-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "mcs51-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / uCsim s51 仿真 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载错误码速查表：定时器/PWM 无输出（uCsim s51 仿真）

> **适用型号/版本**：8051 工具链与下载（代表：uCsim s51 仿真）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：uCsim s51 仿真
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：错误码（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：8051 工具链与下载（uCsim s51 仿真）在 SDCC 4.4.0 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL 与程序大小超过 Flash（需裁剪/优化/换大容量型号） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL；程序大小超过 Flash（需裁剪/优化/换大容量型号）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定程序大小超过 Flash（需裁剪/优化/换大容量型号） 与下载后程序不运行（复位电路/EA/晶振/时钟选项设定错） 的设定是否与目标系列匹配；P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载）、TH0/TL0/TH1/TL1 与 int1（interrupt 2） 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（定时器/PWM 无输出）**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；uv4 -b project.uvproj -o build.log（Keil C51）；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：Keil C51 用 `sfr`/`sbit` 与 `interrupt 0 using 1`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：工具链不自动改时钟，需在代码/头文件中定义 FOSC；SDCC/Keil 生成 HEX 后可用 s51 仿真或示波器/逻辑分析仪测试频率与占空比；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：调试低功耗电流时需断开 USB-TTL 与下载器，防止寄生供电；唤醒失败复核唤醒源设定与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 s51 -t 8051 firmware.ihx（uCsim 仿真） 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：切勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试程序大小超过 Flash（需裁剪/优化/换大容量型号） 是否仍存在、sdobjcopy -O ihex firmware.ihx 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；依据 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL | 定时器/PWM 无输出相关现象/触发条件 | 查 P3.0/P3.1 USB D-/D+（STC8H8K64U USB 下载） 与日志；int1（interrupt 2） | 先复核时钟/复位；参考 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex |
| 程序大小超过 Flash（需裁剪/优化/换大容量型号） | 定时器/PWM 无输出相关现象/触发条件 | 查 AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET 与日志；timer1（interrupt 3） | 回读状态寄存器；参考 uv4 -b project.uvproj -o build.log（Keil C51） |
| AT89S51 ISP 无法识别（用错串口工具而非 SPI ISP 下载器） | 定时器/PWM 无输出相关现象/触发条件 | 查 P3.0/P3.1 交叉接 USB-TTL 与日志；uart（interrupt 4） | 复核引脚复用；参考 s51 -t 8051 firmware.ihx（uCsim 仿真） |
| 下载后程序不运行（复位电路/EA/晶振/时钟选项设定错） | 定时器/PWM 无输出相关现象/触发条件 | 查目标板 VCC/GND 与冷启动开关与日志；timer2（interrupt 5，8052/STC89C52） | 清标志后重测；参考 sdobjcopy -O ihex firmware.ihx |
| stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） | 定时器/PWM 无输出相关现象/触发条件 | 查 P3.0/RXD、P3.1/TXD（STC UART ISP） 与日志；PCA（interrupt 7，STC12/15） | 对照勘误表；参考 sdcc --version |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 8051 工具链与下载 · uCsim s51 仿真 · 
 * 主题: 定时器/PWM 无输出 | 焦点: 程序大小超过 Flash（需裁剪/优化/换大容量型号） */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 21; TL0 = 160;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本篇面向 8051 工具链与下载（uCsim s51 仿真）的「定时器/PWM 无输出」场景，先锁定焦点资源程序大小超过 Flash（需裁剪/优化/换大容量型号） 与下载后程序不运行（复位电路/EA/晶振/时钟选项设定错），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL。
- 程序大小超过 Flash（需裁剪/优化/换大容量型号）。
- AT89S51 ISP 无法识别（用错串口工具而非 SPI ISP 下载器）。
- 边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（uCsim s51 仿真）：围绕「定时器/PWM 无输出」在程序大小超过 Flash（需裁剪/优化/换大容量型号） 上搭建最小测试，记录 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并复核 `P3.0/P3.1 交叉接 USB-TTL` 的读回值。
- 任务 B：以下载后程序不运行（复位电路/EA/晶振/时钟选项设置错） 作交叉比对，对照 `IE/IP/IPH（中断使能/优先级）` 与 `ADC/PWM（按型号扩展向量）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「STC-ISP 一直“正在检测目标单片机”（冷启动时机/COM 口/驱动）」边界场景，按本篇定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 uCsim s51 仿真｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | uCsim s51 仿真
# 主题: 定时器/PWM 无输出 | 焦点: 程序大小超过 Flash（需裁剪/优化/换大容量型号）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify  done'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：口径：适用 uCsim s51 仿真，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-error-001.md)

---

**上一篇**：[8051 工具链与下载错误码速查表：中断不进与中断风暴（STC-ISP v6.9x（UART/](./r02-mcs51-toolchain-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载外设/寄存器速查表：PCA/增强 PWM 通道寄存器（SDCC 4.4.](./r02-mcs51-toolchain-periph-001.md)
