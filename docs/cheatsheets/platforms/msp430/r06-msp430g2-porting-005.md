---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——队列长度与阻塞超时（MSP430F5525 → MSP430G2 LaunchPad · R06-005）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——队列长度与阻塞超时；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5525 迁到 MSP430G2 LaunchPad——队列长度与阻塞超时（MSP430F5525 → MSP430G2 LaunchPad · R06-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-msp430g2-porting-rtos

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R06-005-msp430g2-porting-rtos）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-005-msp430g2-porting-rtos）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-005-msp430g2-porting-rtos）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-005-msp430g2-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：队列长度与阻塞超时（本页 R06-005-msp430g2-porting-rtos）
- 源平台口径：MSP430F5525 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO）（本页 R06-005-msp430g2-porting-rtos）
- 目标平台口径：MSP430G2 LaunchPad 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-005-msp430g2-porting-rtos）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R06-005-msp430g2-porting-rtos）
- 核验日期：2026-12-17（本页 R06-005-msp430g2-porting-rtos）
- 本页编号：R06-005-msp430g2-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5525 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 MSP430F5525 与 MSP430G2 LaunchPad 在「队列长度与阻塞超时」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-005-msp430g2-porting-rtos；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430F552x Datasheet SLAS590 系列，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-005-msp430g2-porting-rtos）。
2. **源/目标能力口径总览**：MSP430F5525：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 P3.0–P3.7（USCI/GPIO，按 64-pin 引出） 与 RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-005-msp430g2-porting-rtos）。
3. **引脚/调试/电平/供电对照**：MSP430F5525：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）；P1.0–P1.7（PORT1 中断/GPIO）；MSP430G2 LaunchPad：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）；P1.0（LED1/TA0.0/A0/普通 IO）；MSP430F5525：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-msp430g2-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F5525：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；MSP430G2 LaunchPad：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本表 R06-005-msp430g2-porting-rtos）。
5. **API/命令/工具链迁移**：MSP430F5525：xQueueCreate() / xSemaphoreCreateBinary()；__bis_SR_register(GIE)；命令 `echo verify`；MSP430G2 LaunchPad：xQueueCreate() / xSemaphoreCreateBinary()；__bis_SR_register(GIE)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-005-msp430g2-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：MSP430F5525：MSP430F5525 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）），推荐 2–4 个以内短栈任务或改用事件驱动前后台；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），推荐 2–4 个以内短栈任务或改用事件驱动前后台；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-005-msp430g2-porting-rtos 定位码；先按 量产签核前复核 P3.0–P3.7（USCI/GPIO，按 64-pin 引出） 与 RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-005-msp430g2-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：MSP430F5525 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A5/Timer1_A3/Timer2_A…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：MSP430F5525 时钟：ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO），ACLK 通常来自 LFXT1 32.…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：MSP430F5525 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：MSP430F5525 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-005-msp430g2-porting-rtos）。
8. **模块接线与电源/保护迁移**：MSP430F5525：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；MSP430G2 LaunchPad：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-msp430g2-porting-rtos）。
9. **错误码/日志定位与失败回退**：MSP430F5525：P1IFG/P2IFG 未清零导致中断反复进入；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；LPM 唤醒后时钟未恢复导致串口/定时器异常；MSP430G2 LaunchPad：P1IFG/P2IFG 未清零导致中断反复进入；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；LPM 唤醒后时钟未恢复导致串口/定时器异常；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-005-msp430g2-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5525：MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；MSP430G2 LaunchPad：MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-005-msp430g2-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430F5525 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本篇 R06-005-msp430g2-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-msp430g2-porting-rtos；源侧 MSP430F5525 根据 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-msp430g2-porting-rtos）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | MSP430G2 LaunchPad：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | 按「队列长度与阻塞超时」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | MSP430F5525：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | MSP430G2 LaunchPad：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | 按「队列长度与阻塞超时」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | MSP430F5525：xQueueCreate() / xSemaphoreCreateBinary() | MSP430G2 LaunchPad：xQueueCreate() / xSemaphoreCreateBinary() | 按「队列长度与阻塞超时」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | MSP430F5525：P1IFG/P2IFG 未清零导致中断反复进入 | MSP430G2 LaunchPad：P1IFG/P2IFG 未清零导致中断反复进入 | 按「队列长度与阻塞超时」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | MSP430F5525：msp430-size firmware.elf | MSP430G2 LaunchPad：msp430-size firmware.elf | 按「队列长度与阻塞超时」逐项改写并回归；先对照 MSP430F5525 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5525 · MSP430F5525（LQFP-64） · R06-005
// 主题: 队列长度与阻塞超时
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_rtos_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(GIE);
}
```

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-005
// 主题: 队列长度与阻塞超时
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_rtos_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

阅读本篇后可按 MSP-EXP430G2ET（MSP430G2553） 的「队列长度与阻塞超时」排查清单比对 P1.2（TA0.1/UCA0TXD/A2） 与 RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-005-msp430g2-porting-rtos）。 本页给出从 MSP430F5525 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-msp430g2-porting-rtos）。

## 易错点与边界条件

- P1IFG/P2IFG 未清零导致中断反复进入（本篇 R06-005-msp430g2-porting-rtos 观察项）。
- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本表 R06-005-msp430g2-porting-rtos 观察项）。
- LPM 唤醒后时钟未恢复导致串口/定时器异常（本篇 R06-005-msp430g2-porting-rtos 观察项）。
- 电气与实时边界：MSP430F5525：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「队列长度与阻塞超时」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-005-msp430g2-porting-rtos）。
- 版本边界：R06-005-msp430g2-porting-rtos 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-msp430g2-porting-rtos）。

## 从 MSP430F5525 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P1.2（TA0.1/UCA0TXD/A2） 与 RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） 的目标接口差异（R06-005-msp430g2-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 改写为目标侧 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-msp430g2-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xQueueCreate() / xSemaphoreCreateBinary() 改写为目标侧 xQueueCreate() / xSemaphoreCreateBinary()，重写任务/队列/信号量/定时器/中断/看门狗与 P1IFG/P2IFG 未清零导致中断反复进入 的错误恢复（R06-005-msp430g2-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-size firmware.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-msp430g2-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-005-msp430g2-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「队列长度与阻塞超时」在 P1.2（TA0.1/UCA0TXD/A2） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 的读回值（R06-005-msp430g2-porting-rtos）。
- 任务 B：以 RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） 作交叉查验，对照 `WDTCTL（看门狗/间隔定时）` 与 `P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-msp430g2-porting-rtos）。
- 任务 C：构造「WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-005-msp430g2-porting-rtos）。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-msp430g2-porting-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 队列长度与阻塞超时 | 域: RTOS 内核与并发 | 焦点: P1.2（TA0.1/UCA0TXD/A2）
msp430-objdump -d firmware.elf / grep -A12 PORT1
msp430-gcc --version
mspdebug --version
msp430-objdump -d firmware.elf / grep -A10 PORT1
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.3（按键 S2/TA0.2/A3/PORT1 中断）；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） 的复用、电平、调试口与时钟约束 | R06-005-P168 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 5 ms；超时示例 1057 ms | Flash 时序/看门狗与时钟寄存器按系列用户指南 / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x49，按 MSP430F552x Datasheet SLAS590 系列 读回 | R06-005-R889 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2112 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T192 |
| 保护/恢复与错误项 | 错误示例：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E105 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F5525 → MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-005-C512 |

- 本页核对顺序：P1.3（按键 S2/TA0.2/A3/PORT1 中断） → Flash 时序/看门狗与时钟寄存器按系列用户指南 → SBW 接线错误（RST/NMI 与 TEST 接反或未接） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-msp430g2-porting-rtos）。
- 本页唯一编号：R06-005-msp430g2-porting-rtos-7254；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）（本页 R06-005-msp430g2-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-msp430g2-porting-rtos-S1-0009 |
| 快照 2（RTOS 内核与并发） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | wdt_hold / WDTCTL 安全写（WDTPW） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-size firmware.elf` | R06-005-msp430g2-porting-rtos-S2-6407 |
| 快照 3（RTOS 内核与并发） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | uxTaskGetStackHighWaterMark() | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'prog firmware.elf'` | R06-005-msp430g2-porting-rtos-S3-0325 |
| 快照 4（RTOS 内核与并发） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xTaskCreate() / vTaskDelay() | RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） | `mspdebug rf2500 'erase'` | R06-005-msp430g2-porting-rtos-S4-6586 |
| 快照 5（RTOS 内核与并发） | P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | vTaskDelayUntil() | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-005-msp430g2-porting-rtos-S5-9546 |
| 快照 6（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | WDTCTL（看门狗/间隔定时） | xQueueCreate() / xSemaphoreCreateBinary() | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-gcc --version` | R06-005-msp430g2-porting-rtos-S6-4630 |
| 快照 7（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | __bis_SR_register(GIE) | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug --version` | R06-005-msp430g2-porting-rtos-S7-7720 |
| 快照 8（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | __bis_SR_register(LPM3_bits / GIE) | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-msp430g2-porting-rtos-S8-6059 |
| 快照 9（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug tilib 'prog firmware.elf'` | R06-005-msp430g2-porting-rtos-S9-1903 |
| 快照 10（RTOS 内核与并发） | P1.0（LED1/TA0.0/A0/普通 IO） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-005-msp430g2-porting-rtos-S10-5559 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-648 PRIO=20 STACK=2946 QUEUE=30 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V379 |
| V2 | `TASK=ctrl-219 PRIO=11 STACK=2356 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V778 |
| V3 | `TASK=ctrl-570 PRIO=9 STACK=3188 QUEUE=3 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V033 |
| V4 | `TASK=ctrl-428 PRIO=13 STACK=4115 QUEUE=19 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V776 |
| V5 | `TASK=ctrl-732 PRIO=12 STACK=4335 QUEUE=26 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V793 |
| V6 | `TASK=ctrl-431 PRIO=8 STACK=1274 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V530 |
| V7 | `TASK=ctrl-207 PRIO=15 STACK=2192 QUEUE=17 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V587 |
| V8 | `TASK=ctrl-154 PRIO=1 STACK=3423 QUEUE=27 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V861 |
| V9 | `TASK=ctrl-140 PRIO=16 STACK=667 QUEUE=9 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V055 |
| V10 | `TASK=ctrl-715 PRIO=16 STACK=329 QUEUE=2 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V169 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-005-msp430g2-porting-rtos）：适用 MSP-EXP430G2ET（MSP430G2553），主题「队列长度与阻塞超时」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-msp430g2-porting-001.md)
- [上一轮同类速查表 R05](./r05-msp430g2-porting-005.md)
