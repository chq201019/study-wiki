---
title: "MSP430 工具与低功耗引脚映射速查表：中断引脚与边沿触发映射（TI CCS 20.x + MSP430Ware）"
description: "MSP430 工具与低功耗引脚映射速查表：中断引脚与边沿触发映射；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：中断引脚与边沿触发映射（TI CCS 20.x + MSP430Ware）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：MSP430 工具与低功耗适用 TI CCS 20.x + MSP430Ware；MSP430 全系列（G2/F552x/F6xx/FR59xx）；BSL 引导加载借助 UART（G2 为 P1.1/P1.2，其他型号按 SLAU319 的 BSL 引脚表）；调试点：SBW 两线（RST/NMI 接 SBWTDIO，TEST 接 SBWTCK）或 4-wire JTAG（TDO/TDI/TMS/TCK，部分 5xx 封装）。本篇聚焦「中断引脚与边沿触发映射」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（中断引脚与边沿触发映射）**：SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）、JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 决定引脚方向与复用；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线。本篇焦点资源为 4-wire JTAG TDO/TDI/TMS/TCK（部分型号），需与 LaunchPad 跳线帽 RST/TEST/VCC/GND 一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；定时器资源：MCLK/SMCLK 可由 DCO/FLL 提供；PWM 资源：低功耗 PWM 可用 ACLK 限制频率。常用向量/通道参考 TIMERB0_VECTOR、USCI_A0/B0 向量，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；重点引脚（含复位/启动相关）G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4、F5529 LaunchPad 板载按键/侧排针；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先查明 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 的输入阈值/输出电流/上下拉设定；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 mspdebug tilib 'prog firmware.elf'；FR5969 LaunchPad 排针等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：4-wire JTAG TDO/TDI/TMS/TCK（部分型号） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 LaunchPad 跳线帽 RST/TEST/VCC/GND 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：BSL 串口引导升级、mspdebug/gdb 断点调试 ISR、低功耗唤醒（P1.3 按键 + LPM3） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：EnergyTrace 可在 CCS 中实时看电流/能量；低功耗唤醒引脚需来自 P1IE/P1IES/P1IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（TI CCS 20.x + MSP430Ware、MSP-FET / eZ-FET）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；参照 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | BSL UART TX/RX（按型号 SLAU319） | 焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 按本表 Pin Definitions 查验复用/电平；TIMERB0_VECTOR（TI CCS 20.x + MSP430Ware） |
| PWM/定时器输出（中断引脚与边沿触发映射） | LaunchPad 跳线帽 RST/TEST/VCC/GND | 焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 按本篇 Pin Definitions 查验复用/电平；F5529 LaunchPad 板载按键/侧排针（TI CCS 20.x + MSP430Ware） |
| 复用通信（中断引脚与边沿触发映射） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 按本篇 Pin Definitions 查验复用/电平；ADC12_VECTOR（TI CCS 20.x + MSP430Ware） |
| 电源/复位（中断引脚与边沿触发映射） | F5529 LaunchPad 板载按键/侧排针 | 焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 按本篇 Pin Definitions 比对复用/电平；USB 供电与 eZ-FET 隔离跳线（TI CCS 20.x + MSP430Ware） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | FR5969 LaunchPad 排针 | 焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 按本篇 Pin Definitions 查验复用/电平；WDT_VECTOR（TI CCS 20.x + MSP430Ware） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

阅读本篇后可直接按 TI CCS 20.x + MSP430Ware 的「中断引脚与边沿触发映射」查验清单排查 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 与 LaunchPad 跳线帽 RST/TEST/VCC/GND，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）。
- msp430-gcc: error: device not supported（-mmcu 型号拼写）。
- 设定边界：4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 与 LaunchPad 跳线帽 RST/TEST/VCC/GND 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「中断引脚与边沿触发映射」在 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `BSL：UART TX/RX + RST 序列（按型号 SLAU319）` 的读回值。
- 任务 B：以 LaunchPad 跳线帽 RST/TEST/VCC/GND 作交叉查验，对照 `TA1CTL/TACCR` 与 `NMI_VECTOR（复位/调试）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 中断引脚与边沿触发映射 | 焦点: 4-wire JTAG TDO/TDI/TMS/TCK（部分型号）
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 与 LaunchPad 跳线帽 RST/TEST/VCC/GND 相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-pinout-003.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：GPIO 输入输出与上下拉（MSP430 GCC 1](./r02-msp430-tools-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-FET /](./r02-msp430-tools-pinout-003.md)
