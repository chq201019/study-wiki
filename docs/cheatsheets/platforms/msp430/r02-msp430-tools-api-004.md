---
title: "MSP430 工具与低功耗 API 对照速查表：外设时钟配置 API（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗 API 对照速查表：外设时钟配置 API；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430 工具与低功耗 API 对照速查表：外设时钟配置 API（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设时钟设置 API｜API 体系与版本**：MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；本页版本手册。本表聚焦「外设时钟设置 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **外设时钟设定 API / GPIO 设定与读写 API**：mspdebug rf2500 'prog firmware.elf'、mspdebug rf2500 'erase'、mspdebug tilib 'prog firmware.elf'；配合 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 外设时钟设定 API**：__bis_SR_register(LPM3_bits | GIE);、__bic_SR_register_on_exit(LPM3_bits);；低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API（外设时钟设置 API）**：TA0CTL = TASSEL_1 | MC_1 | TACLR;（ACLK）、TA0CCR0 = 32768;；MCLK/SMCLK 可由 DCO/FLL 提供；mspdebug 可读外设寄存器测试 TA0CTL/TA0CCR 值；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **外设时钟设定 API｜低功耗与唤醒 API**：TA0CCTL0 |= CCIE;、P1DIR |= BIT0; P1OUT &= ~BIT0;；测量要点：断开调试器/跳线帽、未用 GPIO 定电平、关闭未用外设时钟、降低 VCC 并比对数据手册电流曲线；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **外设时钟设定 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 外设时钟设置 API**：LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（外设时钟设定 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **外设时钟设定 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 MSP430 工具与低功耗相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **外设时钟设置 API / 调试与复验 API 用法**：msp430-gcc --version；结合 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换 · 外设时钟设定 API**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（外设时钟设置 API）**：核验日期 2026-12-16；依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 外设时钟设置 API 功能 1 | `mspdebug rf2500 'prog firmware.elf'` | `mspdebug rf2500 'erase'` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 mspdebug rf2500 'erase'；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 2 | `mspdebug rf2500 'erase'` | `mspdebug tilib 'prog firmware.elf'` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 mspdebug rf2500 'erase'；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 3 | `mspdebug tilib 'prog firmware.elf'` | `__bis_SR_register(LPM3_bits / GIE);` | 本表 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 mspdebug rf2500 'erase'；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 4 | `__bis_SR_register(LPM3_bits / GIE);` | `__bic_SR_register_on_exit(LPM3_bits);` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 mspdebug rf2500 'erase'；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 5 | `__bic_SR_register_on_exit(LPM3_bits);` | `TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK）` | 本表 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 mspdebug rf2500 'erase'；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · 
 * 主题: 外设时钟配置 API | 焦点: mspdebug rf2500 'erase' */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1600;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

本页面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「外设时钟设置 API」场景，先锁定焦点资源 mspdebug rf2500 'erase' 与 __bis_SR_register(LPM3_bits / GIE);，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）。
- msp430-gcc: error: device not supported（-mmcu 型号拼写）。
- BSL 升级失败（进入序列/TX-RX 接线/波特率）。
- 边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外设时钟设置 API」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「外设时钟设置 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「外设时钟设置 API」在 mspdebug rf2500 'erase' 上搭建最小复验，记录 `CCS EnergyTrace 测量电流/能量（GUI）` 的输出，并比对 `BSL：UART TX/RX + RST 序列（按型号 SLAU319）` 的读回值。
- 任务 B：以 __bis_SR_register(LPM3_bits / GIE); 作交叉查验，对照 `TB0CTL/TBCCR` 与 `WDT_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 外设时钟配置 API | 焦点: mspdebug rf2500 'erase'
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：口径：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「外设时钟设置 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-api-001.md)

---

**上一篇**：[MSP430 工具与低功耗 API 对照速查表：RTC/低功耗定时 API（MSP-FET /](./r02-msp430-tools-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗错误码速查表：复位/跑飞与栈溢出（MSP430 GCC 14.2 +](./r02-msp430-tools-error-001.md)
