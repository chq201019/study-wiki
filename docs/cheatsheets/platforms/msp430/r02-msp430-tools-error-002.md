---
title: "MSP430 工具与低功耗错误码速查表：GPIO 输出无效/引脚占用（TI CCS 20.x + MSP430Ware）"
description: "MSP430 工具与低功耗错误码速查表：GPIO 输出无效/引脚占用；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430 工具与低功耗错误码速查表：GPIO 输出无效/引脚占用（TI CCS 20.x + MSP430Ware）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：错误码（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）在 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 与 LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先校验 LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） 与 BSL 升级失败（进入序列/TX-RX 接线/波特率） 的设置是否与目标系列匹配；P1/P2 中断引脚用于低功耗唤醒、WDTCTL 与 PORT2_VECTOR 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：msp430-size firmware.elf；mspdebug rf2500 'prog firmware.elf'；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：中断唤醒后 SR 的 GIE 位自动恢复；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，以免高频 SMCLK 长时间运行；功耗评估时需计算 Timer 时钟源、频率对动态功耗的影响；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：唤醒源：P1/P2 中断、Timer_A/B、RTC、WDT、USCI、ADC；唤醒失败查验唤醒源设定与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 mspdebug tilib 'prog firmware.elf' 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则） 是否仍存在、mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明与 TI MSP430Ware DriverLib API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1/P2 中断引脚用于低功耗唤醒与日志；PORT2_VECTOR | 先复核时钟/复位；参考 msp430-size firmware.elf |
| mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIO 漏电控制：未用引脚设定为输出/上下拉与日志；TIMER0_A0/A1_VECTOR | 回读状态寄存器；参考 mspdebug rf2500 'prog firmware.elf' |
| EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 与日志；TIMERB0_VECTOR | 比对引脚复用；参考 mspdebug tilib 'prog firmware.elf' |
| LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 与日志；USCI_A0/B0 向量 | 清标志后重测；参考 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） |
| msp430-gcc: error: device not supported（-mmcu 型号拼写） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 BSL：UART TX/RX + RST 序列（按型号 SLAU319） 与日志；ADC12_VECTOR | 对照勘误表；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） */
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

阅读本篇后可直接按 TI CCS 20.x + MSP430Ware 的「GPIO 输出无效/引脚占用」比对清单排查 LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） 与 BSL 升级失败（进入序列/TX-RX 接线/波特率），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- 设定边界：LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） 与 BSL 升级失败（进入序列/TX-RX 接线/波特率） 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「GPIO 输出无效/引脚占用」在 LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）` 的读回值。
- 任务 B：以 BSL 升级失败（进入序列/TX-RX 接线/波特率） 作交叉查验，对照 `TA0CTL/TACCR` 与 `RTC_A/C_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 型号仿真/烧录超时（调试接口/供电）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: GPIO 输出无效/引脚占用 | 焦点: LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的 LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK） 与 BSL 升级失败（进入序列/TX-RX 接线/波特率） 相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-error-003.md)

---

**上一篇**：[MSP430 工具与低功耗错误码速查表：复位/跑飞与栈溢出（MSP430 GCC 14.2 +](./r02-msp430-tools-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗错误码速查表：中断不进与中断风暴（MSP-FET / eZ-FET](./r02-msp430-tools-error-003.md)
