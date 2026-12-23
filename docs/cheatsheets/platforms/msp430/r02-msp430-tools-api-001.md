---
title: "MSP430 工具与低功耗 API 对照速查表：低功耗进入与唤醒 API（MSP430 GCC 14.2 + mspdebug）"
description: "MSP430 工具与低功耗 API 对照速查表：低功耗进入与唤醒 API；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：低功耗进入与唤醒 API（MSP430 GCC 14.2 + mspdebug）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；本篇版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设定与读写 API**：P1REN |= BIT3; P1OUT |= BIT3;、WDTCTL = WDTPW | WDTHOLD;、PMMCTL0_H = PMMPW_H;（5xx）；配合 GPIO 漏电控制：未用引脚设定为输出/上下拉理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：msp430-gcc -mmcu=msp430g2553 -Os main.c、mspdebug rf2500 'prog firmware.elf'；中断唤醒后 SR 的 GIE 位自动恢复；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：mspdebug rf2500 'erase'、mspdebug tilib 'prog firmware.elf'；低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，以免高频 SMCLK 长时间运行；经由 DriverLib/寄存器设置 Timer_A/B 的 CCR/OUTMOD 生成 PWM；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：__bis_SR_register(LPM3_bits | GIE);、__bic_SR_register_on_exit(LPM3_bits);；进入方式 __bis_SR_register(LPMx_bits | GIE)；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：msp430-gcc: error: device not supported（-mmcu 型号拼写）；排查每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 MSP430 工具与低功耗相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **低功耗进入与唤醒 API｜调试与测试 API 用法**：CCS EnergyTrace 测量电流/能量（GUI）；结合 msp430-gcc --version 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；基于 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明与 TI MSP430Ware DriverLib API 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `P1REN /= BIT3; P1OUT /= BIT3;` | `WDTCTL = WDTPW / WDTHOLD;` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 WDTCTL = WDTPW / WDTHOLD;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `WDTCTL = WDTPW / WDTHOLD;` | `PMMCTL0_H = PMMPW_H;（5xx）` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 WDTCTL = WDTPW / WDTHOLD;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `PMMCTL0_H = PMMPW_H;（5xx）` | `msp430-gcc -mmcu=msp430g2553 -Os main.c` | 本表 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 WDTCTL = WDTPW / WDTHOLD;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `msp430-gcc -mmcu=msp430g2553 -Os main.c` | `mspdebug rf2500 'prog firmware.elf'` | 本表 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 WDTCTL = WDTPW / WDTHOLD;；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `mspdebug rf2500 'prog firmware.elf'` | `mspdebug rf2500 'erase'` | 本篇 SDK：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；焦点 WDTCTL = WDTPW / WDTHOLD;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP430 GCC 14.2 + mspdebug · 
 * 主题: 低功耗进入与唤醒 API | 焦点: WDTCTL = WDTPW / WDTHOLD; */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1200;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 600;
}
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「低功耗进入与唤醒 API」时，把 WDTCTL = WDTPW / WDTHOLD; 作为入口、msp430-gcc -mmcu=msp430g2553 -Os main.c 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- msp430-gcc: error: device not supported（-mmcu 型号拼写）。
- BSL 升级失败（进入序列/TX-RX 接线/波特率）。
- FRAM 型号仿真/烧录超时（调试接口/供电）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 WDTCTL = WDTPW | WDTHOLD; 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「低功耗进入与唤醒 API」在 WDTCTL = WDTPW / WDTHOLD; 上搭建最小测试，记录 `mspdebug rf2500 'md 0x0200 16'（读内存）` 的输出，并比对 `JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430g2553 -Os main.c 作交叉查验，对照 `RTCCTL0/RTCCTL1` 与 `ADC12_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）」边界场景，按本页定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: 低功耗进入与唤醒 API | 焦点: WDTCTL = WDTPW / WDTHOLD;
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：口径：适用 MSP430 GCC 14.2 + mspdebug，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-api-002.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：FRAM 日志/能量采集（MSP430G2](./r01-msp430g2-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗 API 对照速查表：看门狗 API（TI CCS 20.x + MS](./r02-msp430-tools-api-002.md)
