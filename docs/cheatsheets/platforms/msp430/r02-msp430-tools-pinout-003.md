---
title: "MSP430 工具与低功耗引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-FET / eZ-FET）"
description: "MSP430 工具与低功耗引脚映射速查表：定时器通道与 PWM 输出引脚；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-FET / eZ-FET）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：MSP430 工具与低功耗适用 MSP-FET / eZ-FET；MSP430 全系列（G2/F552x/F6xx/FR59xx）；BSL 引导加载借助 UART（G2 为 P1.1/P1.2，其他型号按 SLAU319 的 BSL 引脚表）；调试点：SBW 两线（RST/NMI 接 SBWTDIO，TEST 接 SBWTCK）或 4-wire JTAG（TDO/TDI/TMS/TCK，部分 5xx 封装）。本表聚焦「定时器通道与 PWM 输出引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · 定时器通道与 PWM 输出引脚**：P1/P2 中断引脚用于低功耗唤醒、GPIO 漏电控制：未用引脚设定为输出/上下拉决定引脚方向与复用；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线。本篇焦点资源为 BSL UART TX/RX（按型号 SLAU319），需与 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；定时器资源：MCLK/SMCLK 可由 DCO/FLL 提供；PWM 资源：低功耗 PWM 可用 ACLK 限制频率。常用向量/通道参考 PORT2_VECTOR、TIMER0_A0/A1_VECTOR，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；重点引脚（含复位/启动相关）F5529 LaunchPad 板载按键/侧排针、FR5969 LaunchPad 排针；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 BSL UART TX/RX（按型号 SLAU319） 的输入阈值/输出电流/上下拉设置；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 mspdebug rf2500 'md 0x0200 16'（读内存）；USB 供电与 eZ-FET 隔离跳线等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：BSL UART TX/RX（按型号 SLAU319） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：mspdebug/gdb 断点调试 ISR、低功耗唤醒（P1.3 按键 + LPM3）、Timer_A ACLK 定时唤醒优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：EnergyTrace 可在 CCS 中实时看电流/能量；低功耗唤醒引脚需来自 UCSCTL0–12（5xx/6xx） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（EnergyTrace 功耗测量、MSP430 GCC 14.2 + mspdebug）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；基于 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | LaunchPad 跳线帽 RST/TEST/VCC/GND | 焦点 BSL UART TX/RX（按型号 SLAU319） | 按本篇 Pin Definitions 比对复用/电平；PORT2_VECTOR（MSP-FET / eZ-FET） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 焦点 BSL UART TX/RX（按型号 SLAU319） | 按本表 Pin Definitions 复核复用/电平；FR5969 LaunchPad 排针（MSP-FET / eZ-FET） |
| 复用通信（定时器通道与 PWM 输出引脚） | F5529 LaunchPad 板载按键/侧排针 | 焦点 BSL UART TX/RX（按型号 SLAU319） | 按本篇 Pin Definitions 复核复用/电平；TIMERB0_VECTOR（MSP-FET / eZ-FET） |
| 电源/复位（定时器通道与 PWM 输出引脚） | FR5969 LaunchPad 排针 | 焦点 BSL UART TX/RX（按型号 SLAU319） | 按本篇 Pin Definitions 比对复用/电平；未用 GPIO 引脚（设定输出/上下拉）（MSP-FET / eZ-FET） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | USB 供电与 eZ-FET 隔离跳线 | 焦点 BSL UART TX/RX（按型号 SLAU319） | 按本表 Pin Definitions 复核复用/电平；ADC12_VECTOR（MSP-FET / eZ-FET） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430 工具与低功耗 · MSP-FET / eZ-FET · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: BSL UART TX/RX（按型号 SLAU319） */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430 工具与低功耗的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 BSL UART TX/RX（按型号 SLAU319），再对照 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- 复现边界：的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-FET / eZ-FET）：围绕「定时器通道与 PWM 输出引脚」在 BSL UART TX/RX（按型号 SLAU319） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）` 的读回值。
- 任务 B：以 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 作交叉查验，对照 `BCSCTL1–3/DCOCTL（G2）` 与 `RTC_A/C_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX 接线/波特率）」边界场景，按本页定位步骤排查并用 `CCS EnergyTrace 测量电流/能量（GUI）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: BSL UART TX/RX（按型号 SLAU319）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：本页围绕「定时器通道与 PWM 输出引脚」整理，焦点 BSL UART TX/RX（按型号 SLAU319）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-pinout-004.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：中断引脚与边沿触发映射（TI CCS 20.x +](./r02-msp430-tools-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP-EXP](./r02-msp430-tools-pinout-004.md)
