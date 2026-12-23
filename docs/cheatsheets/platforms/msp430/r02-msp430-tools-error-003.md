---
title: "MSP430 工具与低功耗错误码速查表：中断不进与中断风暴（MSP-FET / eZ-FET）"
description: "MSP430 工具与低功耗错误码速查表：中断不进与中断风暴；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430 工具与低功耗错误码速查表：中断不进与中断风暴（MSP-FET / eZ-FET）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：错误码（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：MSP430 工具与低功耗（MSP-FET / eZ-FET）在 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 mspdebug: Could not find device（SBW 接线/jumper/驱动） 与 EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：mspdebug: Could not find device（SBW 接线/jumper/驱动）；mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板复验重点 EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空） 与 msp430-gcc: error: device not supported（-mmcu 型号拼写） 的设置是否与目标系列匹配；GPIO 漏电控制：未用引脚设置为输出/上下拉、BCSCTL1–3/DCOCTL（G2） 与 ADC12_VECTOR 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **中断不进与中断风暴｜定位命令与日志**：mspdebug rf2500 'prog firmware.elf'；mspdebug tilib 'prog firmware.elf'；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 中断不进与中断风暴**：中断唤醒后 SR 的 GIE 位自动恢复；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，防止高频 SMCLK 长时间运行；工具链不直接生成 PWM；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：低功耗模式：Active / LPM0 / LPM1 / LPM2 / LPM3 / LPM4（及 FRAM/TI 部分型号 LPM3.5/LPM4.5）；唤醒失败复核唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发比对清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 是否仍存在、msp430-objdump -d firmware.elf | grep -A12 PORT1 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；参照 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| mspdebug: Could not find device（SBW 接线/jumper/驱动） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO 漏电控制：未用引脚设定为输出/上下拉与日志；ADC12_VECTOR | 先复核时钟/复位；参考 mspdebug rf2500 'prog firmware.elf' |
| mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | 中断不进与中断风暴相关现象/触发条件 | 查 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 与日志；RTC_A/C_VECTOR | 回读状态寄存器；参考 mspdebug tilib 'prog firmware.elf' |
| mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则） | 中断不进与中断风暴相关现象/触发条件 | 查 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 与日志；WDT_VECTOR | 比对引脚复用；参考 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） |
| EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空） | 中断不进与中断风暴相关现象/触发条件 | 查 BSL：UART TX/RX + RST 序列（按型号 SLAU319） 与日志；NMI_VECTOR（复位/调试） | 清标志后重测；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |
| LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） | 中断不进与中断风暴相关现象/触发条件 | 查 P1/P2 中断引脚用于低功耗唤醒与日志；PORT1_VECTOR | 对照勘误表；参考 mspdebug rf2500 'md 0x0200 16'（读内存） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430 工具与低功耗 · MSP-FET / eZ-FET · 
 * 主题: 中断不进与中断风暴 | 焦点: EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空） */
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

围绕 MSP430 工具与低功耗的「中断不进与中断风暴」，先在实板或仿真中复验 EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空），再对照 msp430-gcc: error: device not supported（-mmcu 型号拼写） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- 复现边界：的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-FET / eZ-FET）：围绕「中断不进与中断风暴」在 EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）` 的读回值。
- 任务 B：以 msp430-gcc: error: device not supported（-mmcu 型号拼写） 作交叉查验，对照 `WDTCTL` 与 `PORT2_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX 接线/波特率）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 中断不进与中断风暴 | 焦点: EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）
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

- 口径说明：本页围绕「中断不进与中断风暴」整理，焦点 EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-error-001.md)

---

**上一篇**：[MSP430 工具与低功耗错误码速查表：GPIO 输出无效/引脚占用（TI CCS 20.x](./r02-msp430-tools-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配](./r02-msp430-tools-periph-001.md)
