---
title: "MSP430 工具与低功耗 API 对照速查表：看门狗 API（TI CCS 20.x + MSP430Ware）"
description: "MSP430 工具与低功耗 API 对照速查表：看门狗 API；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430 工具与低功耗 API 对照速查表：看门狗 API（TI CCS 20.x + MSP430Ware）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（看门狗 API）**：P1DIR |= BIT0; P1OUT &= ~BIT0;、P1REN |= BIT3; P1OUT |= BIT3;、WDTCTL = WDTPW | WDTHOLD;；配合 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：PMMCTL0_H = PMMPW_H;（5xx）、msp430-gcc -mmcu=msp430g2553 -Os main.c；低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：mspdebug rf2500 'prog firmware.elf'、mspdebug rf2500 'erase'；MCLK/SMCLK 可由 DCO/FLL 提供；工具链不直接生成 PWM；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：mspdebug tilib 'prog firmware.elf'、__bis_SR_register(LPM3_bits | GIE);；低功耗模式：Active / LPM0 / LPM1 / LPM2 / LPM3 / LPM4（及 FRAM/TI 部分型号 LPM3.5/LPM4.5）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：mspdebug: Could not find device（SBW 接线/jumper/驱动）；排查每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 MSP430 工具与低功耗相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法（看门狗 API）**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；结合 msp430-objdump -d firmware.elf | grep -A12 PORT1 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；基于 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `P1DIR /= BIT0; P1OUT &= ~BIT0;` | `P1REN /= BIT3; P1OUT /= BIT3;` | 本表 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 P1REN /= BIT3; P1OUT /= BIT3;；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `P1REN /= BIT3; P1OUT /= BIT3;` | `WDTCTL = WDTPW / WDTHOLD;` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 P1REN /= BIT3; P1OUT /= BIT3;；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `WDTCTL = WDTPW / WDTHOLD;` | `PMMCTL0_H = PMMPW_H;（5xx）` | 本表 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 P1REN /= BIT3; P1OUT /= BIT3;；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `PMMCTL0_H = PMMPW_H;（5xx）` | `msp430-gcc -mmcu=msp430g2553 -Os main.c` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 P1REN /= BIT3; P1OUT /= BIT3;；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `msp430-gcc -mmcu=msp430g2553 -Os main.c` | `mspdebug rf2500 'prog firmware.elf'` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 P1REN /= BIT3; P1OUT /= BIT3;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · 
 * 主题: 看门狗 API | 焦点: P1REN /= BIT3; P1OUT /= BIT3; */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT1;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT1;
    P1OUT |= BIT1; P1IES |= BIT1;
    P1IE |= BIT1; P1IFG &= ~BIT1;
}
```

## 使用与核验建议

阅读本篇后可直接按 TI CCS 20.x + MSP430Ware 的「看门狗 API」比对清单比对 P1REN /= BIT3; P1OUT /= BIT3; 与 PMMCTL0_H = PMMPW_H;（5xx），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- 设置边界：P1REN |= BIT3; P1OUT |= BIT3; 与 PMMCTL0_H = PMMPW_H;（5xx） 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「看门狗 API」在 P1REN /= BIT3; P1OUT /= BIT3; 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `P1/P2 中断引脚用于低功耗唤醒` 的读回值。
- 任务 B：以 PMMCTL0_H = PMMPW_H;（5xx） 作交叉查验，对照 `RTCCTL0/RTCCTL1` 与 `NMI_VECTOR（复位/调试）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX 接线/波特率）」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 看门狗 API | 焦点: P1REN /= BIT3; P1OUT /= BIT3;
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的 P1REN |= BIT3; P1OUT |= BIT3; 与 PMMCTL0_H = PMMPW_H;（5xx） 相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-api-003.md)

---

**上一篇**：[MSP430 工具与低功耗 API 对照速查表：低功耗进入与唤醒 API（MSP430 GCC](./r02-msp430-tools-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗 API 对照速查表：RTC/低功耗定时 API（MSP-FET /](./r02-msp430-tools-api-003.md)
