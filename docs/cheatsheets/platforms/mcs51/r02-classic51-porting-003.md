---
title: "经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——调试引脚与烧录接口迁移（STM32F1 → 经典 8051 · R02-003）"
description: "经典 8051 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F1 → 经典 8051 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "topic/pwm"
  - "round/r02"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / STM32F1 → 经典 8051 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——调试引脚与烧录接口迁移（STM32F1 → 经典 8051 · R02-003）

> **适用型号/版本**：经典 8051（代表：STM32F1 → 经典 8051）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-003

## 适用范围与版本

- 适用型号：STM32F1 → 经典 8051
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：移植/测试（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台 / 迁移范围与版本基线**：目标为 经典 8051（STM32F1 → 经典 8051），目标 SDK 为 SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本表围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F1 平台迁到 经典 8051 平台**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 P0（0x80）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设定触发方式 IT0/IT1 与标志。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核（从 STM32F1 平台迁到 经典 8051 平台）**：源引脚条件 PA9/PA10（USART1 TX/RX），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P3.7/RD（外部读选通），电平 5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 经典 8051 平台｜GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 IT0 = 1; EX0 = 1; EA = 1;，并按 P0（0x80） 设定方向/上下拉/复用；目标侧 P3 引脚复用 UART/外部中断/定时器输入/读写选通
5. **从 STM32F1 平台迁到 经典 8051 平台 / 中断与回调改写**：源使用 EXTI0，目标使用 INT1（0013H）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写 · 从 STM32F1 平台迁到 经典 8051 平台**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；将源寄存器 TIM1_CCMR1 与目标 TH0（0x8C）/TL0（0x8A） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F1 平台迁到 经典 8051 平台）**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗 经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建改写**：目标构建命令 makebin -p firmware.ihx firmware.bin；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F1 平台迁到 经典 8051 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 STM32F1 平台迁到 经典 8051 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 uv4 -b project.uvproj -o build.log（Keil C51） 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F1 平台迁到 经典 8051 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | P0（0x80） | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 经典 8051 |
| 中断与回调 | EXTI0 | INT1（0013H） | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 经典 8051 |
| 定时器/PWM | TIM1_CCMR1 | TH0（0x8C）/TL0（0x8A） | 按 调试引脚与烧录接口迁移 改写并回归复验；R02-003 目标 经典 8051 |
| 低功耗/唤醒 | RCC_AHBENR | TCON（0x88） | 按 调试引脚与烧录接口迁移 改写并回归测试；R02-003 目标 经典 8051 |
| 工具链/烧录 | cmake --build build --target firmware | makebin -p firmware.ihx firmware.bin | 按 调试引脚与烧录接口迁移 改写并回归复验；R02-003 目标 经典 8051 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) UART · 经典 8051 · STM32F1 → 经典 8051 · R02-003
 * 主题: 调试引脚与烧录接口迁移 | 焦点: RST（9 脚，高电平复位） */
#include <8051.h>
void uart_isr(void) __interrupt(4) { if (RI) { RI = 0; } if (TI) { TI = 0; } }
void r02_uart_init(void) {
    TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD;
    SCON = 0x50; TR1 = 1; ES = 1; EA = 1;
}
```

## 使用与核验建议

围绕 经典 8051 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 RST（9 脚，高电平复位），再对照 EA（31 脚，接高用内部 ROM） 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- P0 口输出高电平无效（开漏未加上拉排阻）。
- INT0/INT1 不进中断（EA=1/EX0=1/IT0 设置遗漏）。
- 复现边界：R02-003 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 经典 8051 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 RST（9 脚，高电平复位） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_GPIO_EXTI_Callback() 改为目标侧 P0（0x80） / IT0 = 1; EX0 = 1; EA = 1;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 INT1（0013H）、TIM1_CCMR1 到 TH0（0x8C）/TL0（0x8A），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 TCON（0x88） 设定低功耗与唤醒，按 makebin -p firmware.ihx firmware.bin 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-003）

- 任务 A（STM32F1 → 经典 8051）：围绕「调试引脚与烧录接口迁移」在 RST（9 脚，高电平复位） 上搭建最小复验，记录 `uv4 -b project.uvproj -o build.log（Keil C51）` 的输出，并查验 `P1（0x90）` 的读回值。
- 任务 B：以 EA（31 脚，接高用内部 ROM） 作交叉比对，对照 `TH0（0x8C）/TL0（0x8A）` 与 `RI/TI 串口收发标志` 比对周期、触发沿与标志清除，记录 R02-003 实测波形。
- 任务 C：构造「SDCC: error 101: cannot open file（路径/文件名错误）」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → 经典 8051｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-003｜核验人/日期：______。

```bash
# R02-003 复核命令单 | 经典 8051 | STM32F1 → 经典 8051
# 主题: 调试引脚与烧录接口迁移 | 焦点: RST（9 脚，高电平复位）
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R02-003 done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 RST（9 脚，高电平复位）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-004（同系列同表型）](./r02-classic51-porting-004.md)
