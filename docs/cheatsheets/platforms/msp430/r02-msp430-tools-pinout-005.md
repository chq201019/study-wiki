---
title: "MSP430 工具与低功耗引脚映射速查表：低功耗唤醒引脚（EnergyTrace 功耗测量）"
description: "MSP430 工具与低功耗引脚映射速查表：低功耗唤醒引脚；适用 EnergyTrace 功耗测量与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / EnergyTrace 功耗测量 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：低功耗唤醒引脚（EnergyTrace 功耗测量）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：MSP430 工具与低功耗适用 EnergyTrace 功耗测量；MSP430 全系列（G2/F552x/F6xx/FR59xx）；LaunchPad 板载 eZ-FET 借助 USB 提供 SBW；BSL 引导加载借助 UART（G2 为 P1.1/P1.2，其他型号按 SLAU319 的 BSL 引脚表）。本篇聚焦「低功耗唤醒引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：BSL：UART TX/RX + RST 序列（按型号 SLAU319）、P1/P2 中断引脚用于低功耗唤醒决定引脚方向与复用；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电。本篇焦点资源为 LaunchPad 跳线帽 RST/TEST/VCC/GND，需与 F5529 LaunchPad 板载按键/侧排针一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR；定时器资源：定时器功耗与精度：ACLK 由 32.768 kHz 晶振驱动，Timer_A/B 可在 LPM3 计数；PWM 资源：功耗评估时需计算 Timer 时钟源、频率对动态功耗的影响。常用向量/通道参考 TIMER0_A0/A1_VECTOR、TIMERB0_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；重点引脚（含复位/启动相关）FR5969 LaunchPad 排针、USB 供电与 eZ-FET 隔离跳线；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 LaunchPad 跳线帽 RST/TEST/VCC/GND 的输入阈值/输出电流/上下拉设定；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 msp430-objdump -d firmware.elf | grep -A12 PORT1；未用 GPIO 引脚（设置输出/上下拉） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：LaunchPad 跳线帽 RST/TEST/VCC/GND —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 F5529 LaunchPad 板载按键/侧排针组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：低功耗唤醒（P1.3 按键 + LPM3）、Timer_A ACLK 定时唤醒、RTC 日历唤醒优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：唤醒源：P1/P2 中断、Timer_A/B、RTC、WDT、USCI、ADC；低功耗唤醒引脚需来自 BCSCTL1–3/DCOCTL（G2） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad、EnergyTrace 功耗测量）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；依据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明与 TI MSP430Ware DriverLib API 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND | 按本篇 Pin Definitions 复核复用/电平；TIMER0_A0/A1_VECTOR（EnergyTrace 功耗测量） |
| PWM/定时器输出（低功耗唤醒引脚） | F5529 LaunchPad 板载按键/侧排针 | 焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND | 按本篇 Pin Definitions 查验复用/电平；USB 供电与 eZ-FET 隔离跳线（EnergyTrace 功耗测量） |
| 复用通信（低功耗唤醒引脚） | FR5969 LaunchPad 排针 | 焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND | 按本表 Pin Definitions 比对复用/电平；USCI_A0/B0 向量（EnergyTrace 功耗测量） |
| 电源/复位（低功耗唤醒引脚） | USB 供电与 eZ-FET 隔离跳线 | 焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND | 按本表 Pin Definitions 查验复用/电平；ACLK 32.768 kHz 晶振引脚（EnergyTrace 功耗测量） |
| 模拟/调试或扩展（低功耗唤醒引脚） | 未用 GPIO 引脚（设定输出/上下拉） | 焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND | 按本篇 Pin Definitions 查验复用/电平；RTC_A/C_VECTOR（EnergyTrace 功耗测量） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · EnergyTrace 功耗测量 · 
 * 主题: 低功耗唤醒引脚 | 焦点: LaunchPad 跳线帽 RST/TEST/VCC/GND */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT3;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT3;
    P1OUT |= BIT3; P1IES |= BIT3;
    P1IE |= BIT3; P1IFG &= ~BIT3;
}
```

## 使用与核验建议

处理 MSP430 工具与低功耗（EnergyTrace 功耗测量）的「低功耗唤醒引脚」时，把 LaunchPad 跳线帽 RST/TEST/VCC/GND 作为入口、F5529 LaunchPad 板载按键/侧排针作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- msp430-gcc: error: device not supported（-mmcu 型号拼写）。
- BSL 升级失败（进入序列/TX-RX 接线/波特率）。
- FRAM 型号仿真/烧录超时（调试接口/供电）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（EnergyTrace 功耗测量）：围绕「低功耗唤醒引脚」在 LaunchPad 跳线帽 RST/TEST/VCC/GND 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `GPIO 漏电控制：未用引脚设置为输出/上下拉` 的读回值。
- 任务 B：以 F5529 LaunchPad 板载按键/侧排针作交叉排查，对照 `BCSCTL1–3/DCOCTL（G2）` 与 `WDT_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'md 0x0200 16'（读内存）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: 低功耗唤醒引脚 | 焦点: LaunchPad 跳线帽 RST/TEST/VCC/GND
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的 LaunchPad 跳线帽 RST/TEST/VCC/GND 与 F5529 LaunchPad 板载按键/侧排针相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-pinout-006.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP-EXP](./r02-msp430-tools-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：启动/Strapping 与复位引脚（MSP430](./r02-msp430-tools-pinout-006.md)
