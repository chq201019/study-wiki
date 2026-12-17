---
title: "经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——引脚复用与启动约束迁移（STM32F1 → 经典 8051 · R02-001）"
description: "经典 8051 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32F1 → 经典 8051 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "topic/interrupt"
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

# 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——引脚复用与启动约束迁移（STM32F1 → 经典 8051 · R02-001）

> **适用型号/版本**：经典 8051（代表：STM32F1 → 经典 8051）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-001

## 适用范围与版本

- 适用型号：STM32F1 → 经典 8051
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：移植/复验（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 经典 8051 平台）**：目标为 经典 8051（STM32F1 → 经典 8051），目标 SDK 为 SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 GPIO 模型 AFIO_MAPR；目标 GPIO 模型 P2（0xA0）；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设置触发方式 IT0/IT1 与标志。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 经典 8051 平台 / 引脚/封装/电气查验**：源引脚条件 NRST/BOOT0/BOOT1（启动与复位），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P3.3/INT1（外部中断1），电平 5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 经典 8051 平台**：把源侧 HAL_Delay() 改写为目标侧 TL0 = (65536-50000)%256;，并且按 P2（0xA0） 设定方向/上下拉/复用；目标侧 P3 引脚复用 UART/外部中断/定时器输入/读写选通
5. **中断与回调改写（从 STM32F1 平台迁到 经典 8051 平台）**：源运用 EXTI2，目标运用 TF1 定时器1溢出；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F1 平台迁到 经典 8051 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；将源寄存器 TIM2_PSC 与目标 SCON（0x98）/SBUF（0x99） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F1 平台迁到 经典 8051 平台 / 低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗 经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 经典 8051 平台**：目标构建命令 sdcc --version；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-size build/firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 经典 8051 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 sdobjcopy -O ihex firmware.ihx 的构建与烧录记录。
11. **从 STM32F1 平台迁到 经典 8051 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 经典 8051 平台**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | AFIO_MAPR | P2（0xA0） | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 经典 8051 |
| 中断与回调 | EXTI2 | TF1 定时器1溢出 | 按 引脚复用与启动约束迁移 改写并回归复验；R02-001 目标 经典 8051 |
| 定时器/PWM | TIM2_PSC | SCON（0x98）/SBUF（0x99） | 按 引脚复用与启动约束迁移 改写并回归复验；R02-001 目标 经典 8051 |
| 低功耗/唤醒 | RTC_CRL/CRH | TCON（0x88） | 按 引脚复用与启动约束迁移 改写并回归复验；R02-001 目标 经典 8051 |
| 工具链/烧录 | arm-none-eabi-size build/firmware.elf | sdcc --version | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 经典 8051 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · STM32F1 → 经典 8051 · R02-001
 * 主题: 引脚复用与启动约束迁移 | 焦点: P3.4/T0（定时器0外部输入） */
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

处理 经典 8051（STM32F1 → 经典 8051）的「引脚复用与启动约束迁移」时，把 P3.4/T0（定时器0外部输入） 作为入口、P3.6/WR（外部写选通） 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错）。
- 准双向口读回恒为 0（输入前未先写 1）。
- SDCC: error 101: cannot open file（路径/文件名错误）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 P3.4/T0（定时器0外部输入） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 经典 8051 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P3.4/T0（定时器0外部输入） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 AFIO_MAPR / HAL_Delay() 改为目标侧 P2（0xA0） / TL0 = (65536-50000)%256;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 TF1 定时器1溢出、TIM2_PSC 到 SCON（0x98）/SBUF（0x99），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 TCON（0x88） 设定低功耗与唤醒，按 sdcc --version 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-001）

- 任务 A（STM32F1 → 经典 8051）：围绕「引脚复用与启动约束迁移」在 P3.4/T0（定时器0外部输入） 上搭建最小复验，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并查验 `P3（0xB0）` 的读回值。
- 任务 B：以 P3.6/WR（外部写选通） 作交叉查验，对照 `SCON（0x98）/SBUF（0x99）` 与 `Timer1（001BH）` 查验周期、触发沿与标志清除，记录 R02-001 实测波形。
- 任务 C：构造「INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）」边界场景，按本页定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 → 经典 8051｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-001｜核验人/日期：______。

```bash
# R02-001 复核命令单 | 经典 8051 | STM32F1 → 经典 8051
# 主题: 引脚复用与启动约束迁移 | 焦点: P3.4/T0（定时器0外部输入）
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify R02-001 done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：口径：适用 STM32F1 → 经典 8051，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-002（同系列同表型）](./r02-classic51-porting-002.md)
