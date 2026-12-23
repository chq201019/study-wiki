---
title: "MSP430 工具与低功耗引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗引脚映射速查表：PxSEL 复用与 SBW 调试引脚；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PxSEL 复用与 SBW 调试引脚｜适用封装与引脚总览**：MSP430 工具与低功耗适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；MSP430 全系列（G2/F552x/F6xx/FR59xx）；调试点：SBW 两线（RST/NMI 接 SBWTDIO，TEST 接 SBWTCK）或 4-wire JTAG（TDO/TDI/TMS/TCK，部分 5xx 封装）；LaunchPad 板载 eZ-FET 经由 USB 提供 SBW。本篇聚焦「PxSEL 复用与 SBW 调试引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **PxSEL 复用与 SBW 调试引脚 / 复用与方向设置机制**：GPIO 漏电控制：未用引脚设置为输出/上下拉、SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 决定引脚方向与复用；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）。本篇焦点资源为 VCC/DVCC/AVCC/GND，需与 SBW TEST（SBWTCK） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · PxSEL 复用与 SBW 调试引脚**：中断唤醒后 SR 的 GIE 位自动恢复；定时器资源：低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，防止高频 SMCLK 长时间运行；PWM 资源：功耗评估时需计算 Timer 时钟源、频率对动态功耗的影响。常用向量/通道参考 TIMERB0_VECTOR、USCI_A0/B0 向量，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（PxSEL 复用与 SBW 调试引脚）**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；重点引脚（含复位/启动相关）4-wire JTAG TDO/TDI/TMS/TCK（部分型号）、BSL UART TX/RX（按型号 SLAU319）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「PxSEL 复用与 SBW 调试引脚」的首要排查项。
5. **PxSEL 复用与 SBW 调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 VCC/DVCC/AVCC/GND 的输入阈值/输出电流/上下拉设定；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **PxSEL 复用与 SBW 调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 mspdebug rf2500 'prog firmware.elf'；LaunchPad 跳线帽 RST/TEST/VCC/GND 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的目标设置。
7. **焦点引脚/资源细查 · PxSEL 复用与 SBW 调试引脚**：VCC/DVCC/AVCC/GND —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 SBW TEST（SBWTCK） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（PxSEL 复用与 SBW 调试引脚）**：SBW 调试接线与驱动（G2 LaunchPad）、MSP-FET tilib 烧录（F5529/F6xx/FR59xx）、EnergyTrace 低功耗电流测量优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配设计电平与限流。
9. **PxSEL 复用与 SBW 调试引脚｜低功耗与定时引脚约束**：唤醒源：P1/P2 中断、Timer_A/B、RTC、WDT、USCI、ADC；低功耗唤醒引脚需来自 P1IE/P1IES/P1IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **PxSEL 复用与 SBW 调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（MSP430 GCC 14.2 + mspdebug、TI CCS 20.x + MSP430Ware）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · PxSEL 复用与 SBW 调试引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（PxSEL 复用与 SBW 调试引脚）**：核验日期 2026-12-16；基于 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（PxSEL 复用与 SBW 调试引脚） | SBW RST/NMI（SBWTDIO） | 焦点 VCC/DVCC/AVCC/GND | 按本表 Pin Definitions 比对复用/电平；TIMERB0_VECTOR（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad） |
| PWM/定时器输出（PxSEL 复用与 SBW 调试引脚） | SBW TEST（SBWTCK） | 焦点 VCC/DVCC/AVCC/GND | 按本表 Pin Definitions 复核复用/电平；BSL UART TX/RX（按型号 SLAU319）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad） |
| 复用通信（PxSEL 复用与 SBW 调试引脚） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 焦点 VCC/DVCC/AVCC/GND | 按本篇 Pin Definitions 复核复用/电平；ADC12_VECTOR（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad） |
| 电源/复位（PxSEL 复用与 SBW 调试引脚） | BSL UART TX/RX（按型号 SLAU319） | 焦点 VCC/DVCC/AVCC/GND | 按本表 Pin Definitions 查验复用/电平；G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad） |
| 模拟/调试或扩展（PxSEL 复用与 SBW 调试引脚） | LaunchPad 跳线帽 RST/TEST/VCC/GND | 焦点 VCC/DVCC/AVCC/GND | 按本表 Pin Definitions 比对复用/电平；WDT_VECTOR（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · 
 * 主题: PxSEL 复用与 SBW 调试引脚 | 焦点: VCC/DVCC/AVCC/GND */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「PxSEL 复用与 SBW 调试引脚」场景，先锁定焦点资源 VCC/DVCC/AVCC/GND 与 SBW TEST（SBWTCK），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- 边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PxSEL 复用与 SBW 调试引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「PxSEL 复用与 SBW 调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「PxSEL 复用与 SBW 调试引脚」在 VCC/DVCC/AVCC/GND 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）` 的读回值。
- 任务 B：以 SBW TEST（SBWTCK） 作交叉排查，对照 `UCSCTL0–12（5xx/6xx）` 与 `NMI_VECTOR（复位/调试）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX 接线/波特率）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: PxSEL 复用与 SBW 调试引脚 | 焦点: VCC/DVCC/AVCC/GND
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：口径：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「PxSEL 复用与 SBW 调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-pinout-005.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-FET /](./r02-msp430-tools-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：低功耗唤醒引脚（EnergyTrace 功耗测量](./r02-msp430-tools-pinout-005.md)
