---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——看门狗复位后的状态恢复（MSP430F5525 → MSP430FR59xx · R06-003）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——看门狗复位后的状态恢复；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——看门狗复位后的状态恢复（MSP430F5525 → MSP430FR59xx · R06-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430fr59-porting-watchdog

## 适用范围与版本

- 适用型号：MSP430FR59691（本页 R06-003-msp430fr59-porting-watchdog）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-003-msp430fr59-porting-watchdog）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-003-msp430fr59-porting-watchdog）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-003-msp430fr59-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-003-msp430fr59-porting-watchdog）
- 源平台口径：MSP430F5525 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO）（本页 R06-003-msp430fr59-porting-watchdog）
- 目标平台口径：MSP430FR59xx 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-003-msp430fr59-porting-watchdog）
- 表型/平台组：移植/验证（msp430 / msp430fr59）（本页 R06-003-msp430fr59-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-msp430fr59-porting-watchdog）
- 本页编号：R06-003-msp430fr59-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5525 平台迁到 MSP430FR59xx 平台**：本页比较 MSP430F5525 与 MSP430FR59xx 在「看门狗复位后的状态恢复」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-msp430fr59-porting-watchdog；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430F552x Datasheet SLAS590 系列，目标文档 MSP430FR5969 Datasheet SLAS704；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-msp430fr59-porting-watchdog）。
2. **源/目标能力口径总览**：MSP430F5525：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430FR59xx：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 SFRIE1（WDTIE 使能） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 分别来自源/目标，逐项查明后再动手改写（本表 R06-003-msp430fr59-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：MSP430F5525：VCC/GND 去耦；P1.0–P1.7（PORT1 中断/GPIO）；MSP430FR59xx：P1.0 喂狗心跳/LED 测试点；SBW/LaunchPad 调试（低功耗测复位时断开）；MSP430F5525：1.8–3.6 V；MSP430FR59xx：1.8–3.6 V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-msp430fr59-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F5525：WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；SFRIE1（WDTIE 使能）；MSP430FR59xx：WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；SFRIE1（WDTIE 使能）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430FR5969 Datasheet SLAS704 和 SDK 头文件为准（本表 R06-003-msp430fr59-porting-watchdog）。
5. **API/命令/工具链迁移**：MSP430F5525：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；MSP430FR59xx：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-003-msp430fr59-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：MSP430F5525：超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；MSP430FR59xx：超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-003-msp430fr59-porting-watchdog 定位码；先按 先复核 SFRIE1（WDTIE 使能） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-msp430fr59-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：MSP430F5525 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO））运行 FreeRTOS MSP430 社区/…；MSP430FR59xx ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS…；中断优先级与响应（中断优先级）：MSP430F5525 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A5/Timer1_A3/Timer2_A…；MSP430FR59xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer…；时钟树与定时源（时钟）：MSP430F5525 时钟：ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO），ACLK 通常来自 LFXT1 32.…；MSP430FR59xx 时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来…；调度与实时性（调度）：MSP430F5525 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430FR59xx 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-msp430fr59-porting-watchdog）。
8. **模块接线与电源/保护迁移**：MSP430F5525：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；MSP430FR59xx：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-msp430fr59-porting-watchdog）。
9. **错误码/日志定位与失败回退**：MSP430F5525：按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；看门狗超时复位循环（主循环/任务卡死或未喂狗）；MSP430FR59xx：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；看门狗超时复位循环（主循环/任务卡死或未喂狗）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-003-msp430fr59-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5525：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；MSP430FR59xx：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430FR5969 Datasheet SLAS704 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-msp430fr59-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430FR59xx 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430F5525 与 MSP430FR59xx 两侧版本、实测值与遗留差异（本篇 R06-003-msp430fr59-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-msp430fr59-porting-watchdog；源侧 MSP430F5525 根据 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430FR59xx 根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-msp430fr59-porting-watchdog）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：VCC/GND 去耦 | MSP430FR59xx：P1.0 喂狗心跳/LED 测试点 | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | MSP430F5525：WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | MSP430FR59xx：WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | MSP430F5525：__bis_SR_register(LPM3_bits / GIE) | MSP430FR59xx：__bis_SR_register(LPM3_bits / GIE) | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | MSP430F5525：按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同） | MSP430FR59xx：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | MSP430F5525：mspdebug tilib 'prog firmware.elf' | MSP430FR59xx：mspdebug tilib 'prog firmware.elf' | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5525 · MSP430F5525（LQFP-64） · R06-003
// 主题: 看门狗复位后的状态恢复
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

### MSP430FR59xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP430FR59691 · R06-003
// 主题: 看门狗复位后的状态恢复
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

本表面向 MSP430FR59xx（MSP430FR59691）的「看门狗复位后的状态恢复」场景，先锁定焦点接口 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-003-msp430fr59-porting-watchdog）。 本页给出从 MSP430F5525 平台迁到 MSP430FR59xx 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430fr59-porting-watchdog）。

## 易错点与边界条件

- FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）（本表 R06-003-msp430fr59-porting-watchdog 观察项）。
- 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-003-msp430fr59-porting-watchdog 观察项）。
- 看门狗超时复位循环（主循环/任务卡死或未喂狗）（本篇 R06-003-msp430fr59-porting-watchdog 观察项）。
- 电气边界：MSP430F5525：1.8–3.6 V；MSP430FR59xx：1.8–3.6 V，焦点 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-003-msp430fr59-porting-watchdog）。
- 版本边界：R06-003-msp430fr59-porting-watchdog 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-msp430fr59-porting-watchdog）。

## 从 MSP430F5525 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430FR59xx 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 的目标接口差异（R06-003-msp430fr59-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） 改写为目标侧 WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-msp430fr59-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __bis_SR_register(LPM3_bits / GIE) 改写为目标侧 __bis_SR_register(LPM3_bits / GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） 的错误恢复（R06-003-msp430fr59-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-msp430fr59-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430FR59xx 版本、实测数据与遗留差异（R06-003-msp430fr59-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP430FR59691）：围绕「看门狗复位后的状态恢复」在 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 的输出，并查验 `WDTIFG（间隔定时标志，按系列）` 的读回值（R06-003-msp430fr59-porting-watchdog）。
- 任务 B：以 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 作交叉排查，对照 `SR（GIE/LPMx）` 与 `RST/NMI（SBW 数据/复位）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430fr59-porting-watchdog）。
- 任务 C：构造「mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430fr59-porting-watchdog）。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-msp430fr59-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SBW/LaunchPad 调试（低功耗测复位时断开）；P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） / P1.0 喂狗心跳/LED 测试点 的复用、电平、调试口与时钟约束 | R06-003-P561 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 12 ms；超时示例 1689 ms | SFRIE1（WDTIE 使能） / SR（GIE/LPMx）；示例位域 0x69，按 MSP430F552x Datasheet SLAS590 系列 读回 | R06-003-R059 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1745 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T667 |
| 保护/恢复与错误项 | 错误示例：低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E741 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430F5525 → MSP430FR59xx；保留日志/波形/寄存器读回与版本 | R06-003-C663 |

- 本页核对顺序：SBW/LaunchPad 调试（低功耗测复位时断开） → SFRIE1（WDTIE 使能） → 低功耗 LPM3 下 WDT 时钟源选择与预期不符 → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430fr59-porting-watchdog）。
- 本页唯一编号：R06-003-msp430fr59-porting-watchdog-6203；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0 喂狗心跳/LED 测试点（本页 R06-003-msp430fr59-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | SR（GIE/LPMx） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-003-msp430fr59-porting-watchdog-S1-7975 |
| 快照 2（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | PMM/复位状态（按系列） | __bis_SR_register(LPM3_bits / GIE) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430fr59-porting-watchdog-S2-6137 |
| 快照 3（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-size firmware.elf` | R06-003-msp430fr59-porting-watchdog-S3-9106 |
| 快照 4（看门狗与复位安全） | VCC/GND 去耦 | SFRIE1（WDTIE 使能） | WDTIFG = 0;（清标志） | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430fr59-porting-watchdog-S4-0553 |
| 快照 5（看门狗与复位安全） | P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTIFG（间隔定时标志，按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `mspdebug tilib 'erase'` | R06-003-msp430fr59-porting-watchdog-S5-4938 |
| 快照 6（看门狗与复位安全） | P2.0–P2.7（PORT2 中断/GPIO/外设） | SR（GIE/LPMx） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-003-msp430fr59-porting-watchdog-S6-3899 |
| 快照 7（看门狗与复位安全） | RST/NMI（SBW 数据/复位） | PMM/复位状态（按系列） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-003-msp430fr59-porting-watchdog-S7-3284 |
| 快照 8（看门狗与复位安全） | P1.2/P1.3（UART/SPI/I2C 常用） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | __bis_SR_register(LPM3_bits / GIE) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430fr59-porting-watchdog-S8-0968 |
| 快照 9（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | SFRIE1（WDTIE 使能） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-size firmware.elf` | R06-003-msp430fr59-porting-watchdog-S9-7671 |
| 快照 10（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | WDTIFG（间隔定时标志，按系列） | WDTIFG = 0;（清标志） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430fr59-porting-watchdog-S10-0393 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2386ms PRESC=4 RELOAD=3375 RST=0x01` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V395 |
| V2 | `WDT=IWDG-2 TIMEOUT=2560ms PRESC=175 RELOAD=898 RST=0xB5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V763 |
| V3 | `WDT=IWDG-0 TIMEOUT=1375ms PRESC=230 RELOAD=1722 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V830 |
| V4 | `WDT=IWDG-3 TIMEOUT=1898ms PRESC=86 RELOAD=1806 RST=0xDB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V498 |
| V5 | `WDT=IWDG-2 TIMEOUT=722ms PRESC=102 RELOAD=3571 RST=0x0A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V654 |
| V6 | `WDT=IWDG-2 TIMEOUT=1806ms PRESC=39 RELOAD=1976 RST=0xF0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V438 |
| V7 | `WDT=IWDG-2 TIMEOUT=2571ms PRESC=140 RELOAD=1773 RST=0x88` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V690 |
| V8 | `WDT=IWDG-3 TIMEOUT=1976ms PRESC=241 RELOAD=3439 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V878 |
| V9 | `WDT=IWDG-0 TIMEOUT=2773ms PRESC=255 RELOAD=1362 RST=0x65` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V643 |
| V10 | `WDT=IWDG-1 TIMEOUT=2439ms PRESC=182 RELOAD=1422 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V170 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367

- 口径说明（R06-003-msp430fr59-porting-watchdog）：适用 MSP430FR59691，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-msp430fr59-porting-001.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-porting-003.md)
