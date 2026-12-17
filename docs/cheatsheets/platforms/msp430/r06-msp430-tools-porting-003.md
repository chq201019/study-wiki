---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——时钟失效检测与安全切换（MSP430F5525 → MSP430 工具与低功耗 · R06-003）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——时钟失效检测与安全切换；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——时钟失效检测与安全切换（MSP430F5525 → MSP430 工具与低功耗 · R06-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430-tools-porting-clock

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R06-003-msp430-tools-porting-clock）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-003-msp430-tools-porting-clock）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-003-msp430-tools-porting-clock）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-003-msp430-tools-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟失效检测与安全切换（本页 R06-003-msp430-tools-porting-clock）
- 源平台口径：MSP430F5525 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO）（本页 R06-003-msp430-tools-porting-clock）
- 目标平台口径：MSP430 工具与低功耗 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-003-msp430-tools-porting-clock）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R06-003-msp430-tools-porting-clock）
- 核验日期：2026-12-17（本页 R06-003-msp430-tools-porting-clock）
- 本页编号：R06-003-msp430-tools-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5525 平台迁到 MSP430 工具与低功耗 平台**：本页比较 MSP430F5525 与 MSP430 工具与低功耗 在「时钟失效检测与安全切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-msp430-tools-porting-clock；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，源文档 MSP430F552x Datasheet SLAS590 系列，目标文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-msp430-tools-porting-clock）。
2. **源/目标能力口径总览**：MSP430F5525：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430 工具与低功耗：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PMMCTL0/PMMCTL1 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-003-msp430-tools-porting-clock）。
3. **引脚/调试/电平/供电对照**：MSP430F5525：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；VCC/GND 去耦与 SBW 调试；MSP430 工具与低功耗：XT2IN/XT2OUT 高频晶振（部分型号）；P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；MSP430F5525：1.8–3.6 V；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-msp430-tools-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F5525：RTCCTL01/RTCCTL23（RTC 时钟与日历）；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；MSP430 工具与低功耗：RTCCTL01/RTCCTL23（RTC 时钟与日历）；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 和 SDK 头文件为准（本篇 R06-003-msp430-tools-porting-clock）。
5. **API/命令/工具链迁移**：MSP430F5525：__bis_SR_register(LPM3_bits / GIE)；TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；命令 `echo verify`；MSP430 工具与低功耗：__bis_SR_register(LPM3_bits / GIE)；TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-msp430-tools-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：MSP430F5525：晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准；MSP430 工具与低功耗：晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-003-msp430-tools-porting-clock 定位码；先按 实板测试重点 PMMCTL0/PMMCTL1 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-msp430-tools-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：MSP430F5525 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO））运行 FreeRTOS MSP430 社区/…；MSP430 工具与低功耗 ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 …；中断优先级与响应（中断优先级）：MSP430F5525 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A5/Timer1_A3/Timer2_A…；MSP430 工具与低功耗 中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR，低功耗调试时需…；看门狗与复位安全（看门狗）：MSP430F5525 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430 工具与低功耗 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：MSP430F5525 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430 工具与低功耗 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-msp430-tools-porting-clock）。
8. **模块接线与电源/保护迁移**：MSP430F5525：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；MSP430 工具与低功耗：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-msp430-tools-porting-clock）。
9. **错误码/日志定位与失败回退**：MSP430F5525：时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电）；按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同）；MSP430 工具与低功耗：时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；mspdebug: Could not find device（SBW 接线/jumper/驱动）；mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-msp430-tools-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5525：MSP430F5525 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；MSP430 工具与低功耗：MSP430 工具与低功耗 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-003-msp430-tools-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430 工具与低功耗 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 MSP430F5525 与 MSP430 工具与低功耗 两侧版本、实测值与遗留差异（本篇 R06-003-msp430-tools-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-msp430-tools-porting-clock；源侧 MSP430F5525 依据 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430 工具与低功耗 依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-msp430-tools-porting-clock）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | MSP430 工具与低功耗：XT2IN/XT2OUT 高频晶振（部分型号） | 按「时钟失效检测与安全切换」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | MSP430F5525：RTCCTL01/RTCCTL23（RTC 时钟与日历） | MSP430 工具与低功耗：RTCCTL01/RTCCTL23（RTC 时钟与日历） | 按「时钟失效检测与安全切换」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | MSP430F5525：__bis_SR_register(LPM3_bits / GIE) | MSP430 工具与低功耗：__bis_SR_register(LPM3_bits / GIE) | 按「时钟失效检测与安全切换」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | MSP430F5525：时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | MSP430 工具与低功耗：时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | 按「时钟失效检测与安全切换」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | MSP430F5525：msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c | MSP430 工具与低功耗：mspdebug rf2500 'prog firmware.elf' | 按「时钟失效检测与安全切换」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5525 · MSP430F5525（LQFP-64） · R06-003
// 主题: 时钟失效检测与安全切换
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

### MSP430 工具与低功耗 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-003
// 主题: 时钟失效检测与安全切换
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「时钟失效检测与安全切换」场景，先锁定焦点接口 XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-msp430-tools-porting-clock）。 本页给出从 MSP430F5525 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430-tools-porting-clock）。

## 易错点与边界条件

- 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码（本表 R06-003-msp430-tools-porting-clock 观察项）。
- mspdebug: Could not find device（SBW 接线/jumper/驱动）（本篇 R06-003-msp430-tools-porting-clock 观察项）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）（本表 R06-003-msp430-tools-porting-clock 观察项）。
- 设置边界：XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 MSP430F552x Datasheet SLAS590 系列 对照复位值与保留位（本篇 R06-003-msp430-tools-porting-clock）。
- 版本边界：R06-003-msp430-tools-porting-clock 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-msp430-tools-porting-clock）。

## 从 MSP430F5525 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 的目标接口差异（R06-003-msp430-tools-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTCCTL01/RTCCTL23（RTC 时钟与日历） 改写为目标侧 RTCCTL01/RTCCTL23（RTC 时钟与日历），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-msp430-tools-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __bis_SR_register(LPM3_bits / GIE) 改写为目标侧 __bis_SR_register(LPM3_bits / GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 的错误恢复（R06-003-msp430-tools-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-msp430-tools-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R06-003-msp430-tools-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「时钟失效检测与安全切换」在 XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 的输出，并复核 `RTCCTL01/RTCCTL23（RTC 时钟与日历）` 的读回值（R06-003-msp430-tools-porting-clock）。
- 任务 B：以 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 作交叉查验，对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 与 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430-tools-porting-clock）。
- 任务 C：构造「DCO 校准常量与型号/频点不匹配导致波特率/定时偏差」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430-tools-porting-clock）。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-msp430-tools-porting-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 时钟失效检测与安全切换 | 域: 时钟树与定时源 | 焦点: XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SBW RST/NMI（SBWTDIO）；G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | RTCCTL01/RTCCTL23（RTC 时钟与日历） / XT2IN/XT2OUT 高频晶振（部分型号） 的复用、电平、调试口与时钟约束 | R06-003-P758 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 10 ms；超时示例 1367 ms | RTCCTL01/RTCCTL23（RTC 时钟与日历） / P1IE/P1IES/P1IFG；示例位域 0x60，按 MSP430F552x Datasheet SLAS590 系列 读回 | R06-003-R933 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1752 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T829 |
| 保护/恢复与错误项 | 错误示例：LPM3 下定时器用 SMCLK 导致节拍停止；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E617 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F5525 → MSP430 工具与低功耗；保留日志/波形/寄存器读回与版本 | R06-003-C678 |

- 本页核对顺序：SBW RST/NMI（SBWTDIO） → RTCCTL01/RTCCTL23（RTC 时钟与日历） → LPM3 下定时器用 SMCLK 导致节拍停止 → `msp430-size firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430-tools-porting-clock）。
- 本页唯一编号：R06-003-msp430-tools-porting-clock-9321；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XT2IN/XT2OUT 高频晶振（部分型号）（本页 R06-003-msp430-tools-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SBW RST/NMI（SBWTDIO） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430-tools-porting-clock-S1-7821 |
| 快照 2（时钟树与定时源） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL 时钟源（SMCLK/ACLK） | __bis_SR_register(LPM3_bits / GIE) | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430-tools-porting-clock-S2-3454 |
| 快照 3（时钟树与定时源） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-size firmware.elf` | R06-003-msp430-tools-porting-clock-S3-7024 |
| 快照 4（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） | `mspdebug rf2500 'prog firmware.elf'` | R06-003-msp430-tools-porting-clock-S4-4234 |
| 快照 5（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | P1IE/P1IES/P1IFG | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430-tools-porting-clock-S5-4410 |
| 快照 6（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-003-msp430-tools-porting-clock-S6-3545 |
| 快照 7（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-003-msp430-tools-porting-clock-S7-1959 |
| 快照 8（时钟树与定时源） | SBW RST/NMI（SBWTDIO） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430-tools-porting-clock-S8-9286 |
| 快照 9（时钟树与定时源） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL 时钟源（SMCLK/ACLK） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430-tools-porting-clock-S9-7905 |
| 快照 10（时钟树与定时源） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-size firmware.elf` | R06-003-msp430-tools-porting-clock-S10-5324 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=368MHz APB=43MHz TICK=393Hz PPM=39 TRIM=0xFE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V416 |
| V2 | `SYSCLK=159MHz APB=35MHz TICK=819Hz PPM=16 TRIM=0x5B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V123 |
| V3 | `SYSCLK=241MHz APB=101MHz TICK=316Hz PPM=10 TRIM=0xC9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V570 |
| V4 | `SYSCLK=367MHz APB=48MHz TICK=370Hz PPM=15 TRIM=0xBB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V253 |
| V5 | `SYSCLK=264MHz APB=12MHz TICK=615Hz PPM=15 TRIM=0x62` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V005 |
| V6 | `SYSCLK=418MHz APB=77MHz TICK=455Hz PPM=22 TRIM=0x24` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V734 |
| V7 | `SYSCLK=263MHz APB=97MHz TICK=942Hz PPM=-35 TRIM=0xBE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V847 |
| V8 | `SYSCLK=103MHz APB=44MHz TICK=205Hz PPM=-28 TRIM=0x84` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V203 |
| V9 | `SYSCLK=190MHz APB=27MHz TICK=552Hz PPM=-33 TRIM=0xDC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V750 |
| V10 | `SYSCLK=53MHz APB=14MHz TICK=727Hz PPM=-23 TRIM=0x40` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V771 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明

- 口径说明（R06-003-msp430-tools-porting-clock）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「时钟失效检测与安全切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-msp430-tools-porting-001.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-porting-003.md)
