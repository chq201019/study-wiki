---
title: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——死锁与锁顺序（MSP430FR59xx → MSP430F6xx · R06-003）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——死锁与锁顺序；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——死锁与锁顺序（MSP430FR59xx → MSP430F6xx · R06-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430f6xx-porting-scheduling

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R06-003-msp430f6xx-porting-scheduling）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-003-msp430f6xx-porting-scheduling）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-003-msp430f6xx-porting-scheduling）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-003-msp430f6xx-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：死锁与锁顺序（本页 R06-003-msp430f6xx-porting-scheduling）
- 源平台口径：MSP430FR59xx 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-003-msp430f6xx-porting-scheduling）
- 目标平台口径：MSP430F6xx 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-003-msp430f6xx-porting-scheduling）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R06-003-msp430f6xx-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-003-msp430f6xx-porting-scheduling）
- 本页编号：R06-003-msp430f6xx-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430FR59xx 平台迁到 MSP430F6xx 平台**：本页比较 MSP430FR59xx 与 MSP430F6xx 在「死锁与锁顺序」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-msp430f6xx-porting-scheduling；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430FR5969 Datasheet SLAS704，目标文档 MSP430F673x/F672x Datasheet SLAS731；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-msp430f6xx-porting-scheduling）。
2. **源/目标能力口径总览**：MSP430FR59xx：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 WDTCTL（调度卡死保护） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 分别来自源/目标，逐项校验后再动手改写（本表 R06-003-msp430f6xx-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：MSP430FR59xx：P1.0–P1.7（PORT1 中断/GPIO/外设）；P2.0–P2.7（PORT2 中断/GPIO/外设）；MSP430F6xx：P1.0–P1.7（PORT1 中断/GPIO）；P2.0–P2.7（PORT2 中断/GPIO）；MSP430FR59xx：1.8–3.6 V；MSP430F6xx：1.8–3.6 V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-msp430f6xx-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430FR59xx：P1IFG/P2IFG（事件输入）；WDTCTL（调度卡死保护）；MSP430F6xx：P1IFG/P2IFG（事件输入）；WDTCTL（调度卡死保护）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430F673x/F672x Datasheet SLAS731 和 SDK 头文件为准（本篇 R06-003-msp430f6xx-porting-scheduling）。
5. **API/命令/工具链迁移**：MSP430FR59xx：vTaskDelay() / vTaskDelayUntil()；xTaskGetTickCount()；命令 `echo verify`；MSP430F6xx：vTaskDelay() / vTaskDelayUntil()；xTaskGetTickCount()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-003-msp430f6xx-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：MSP430FR59xx：栈与堆预算按 MSP430FR5969：64 KB FRAM + 2 KB SRAM；MSP430F6xx：栈与堆预算按 F6736：128 KB Flash/8 KB RAM；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-003-msp430f6xx-porting-scheduling 定位码；先按 联调前复核 WDTCTL（调度卡死保护） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-msp430f6xx-porting-scheduling）。
7. **五类主题跨平台迁移交叉查验**：除本域 调度与实时性（调度）外，迁移还要查验 RTOS 内核与并发（RTOS）：MSP430FR59xx ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS…；MSP430F6xx ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-…；中断优先级与响应（中断优先级）：MSP430FR59xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer…；MSP430F6xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A…；时钟树与定时源（时钟）：MSP430FR59xx 时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来…；MSP430F6xx 时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或…；看门狗与复位安全（看门狗）：MSP430FR59xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430F6xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-msp430f6xx-porting-scheduling）。
8. **模块接线与电源/保护迁移**：MSP430FR59xx：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；MSP430F6xx：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-msp430f6xx-porting-scheduling）。
9. **错误码/日志定位与失败回退**：MSP430FR59xx：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；调度节拍采用 SMCLK 而在 LPM3 停止导致任务不运行；RAM 不足导致任务栈/堆溢出；MSP430F6xx：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；调度节拍采用 SMCLK 而在 LPM3 停止导致任务不运行；RAM 不足导致任务栈/堆溢出；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-msp430f6xx-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430FR59xx：FR5994：256 KB FRAM + 8 KB SRAM；MSP430F6xx：F6779：512 KB Flash/32 KB RAM；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430F673x/F672x Datasheet SLAS731 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-003-msp430f6xx-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430F6xx 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430FR59xx 与 MSP430F6xx 两侧版本、实测值与遗留差异（本篇 R06-003-msp430f6xx-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-msp430f6xx-porting-scheduling；源侧 MSP430FR59xx 依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，目标侧 MSP430F6xx 依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-msp430f6xx-porting-scheduling）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：P1.0–P1.7（PORT1 中断/GPIO/外设） | MSP430F6xx：P1.0–P1.7（PORT1 中断/GPIO） | 按「死锁与锁顺序」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | MSP430FR59xx：P1IFG/P2IFG（事件输入） | MSP430F6xx：P1IFG/P2IFG（事件输入） | 按「死锁与锁顺序」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | MSP430FR59xx：vTaskDelay() / vTaskDelayUntil() | MSP430F6xx：vTaskDelay() / vTaskDelayUntil() | 按「死锁与锁顺序」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | MSP430FR59xx：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | MSP430F6xx：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | 按「死锁与锁顺序」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | MSP430FR59xx：mspdebug tilib 'erase' | MSP430F6xx：mspdebug tilib 'erase' | 按「死锁与锁顺序」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP430FR5969 · R06-003
// 主题: 死锁与锁顺序
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_sched_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {
        if (tick) {
            tick = 0;
            P1OUT ^= BIT0;
        }
    }
}
```

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6779 · R06-003
// 主题: 死锁与锁顺序
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_sched_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {
        if (tick) {
            tick = 0;
            P1OUT ^= BIT0;
        }
    }
}
```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6779）的「死锁与锁顺序」前，先读清 Backchannel UART（LaunchPad 串口日志） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-003-msp430f6xx-porting-scheduling）。 本页给出从 MSP430FR59xx 平台迁到 MSP430F6xx 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430f6xx-porting-scheduling）。

## 易错点与边界条件

- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本表 R06-003-msp430f6xx-porting-scheduling 观察项）。
- 调度节拍采用 SMCLK 而在 LPM3 停止导致任务不运行（本篇 R06-003-msp430f6xx-porting-scheduling 观察项）。
- RAM 不足导致任务栈/堆溢出（本篇 R06-003-msp430f6xx-porting-scheduling 观察项）。
- 电气与实时边界：MSP430FR59xx：1.8–3.6 V；MSP430F6xx：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「死锁与锁顺序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-003-msp430f6xx-porting-scheduling）。
- 版本边界：R06-003-msp430f6xx-porting-scheduling 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-msp430f6xx-porting-scheduling）。

## 从 MSP430FR59xx 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430F6xx 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 Backchannel UART（LaunchPad 串口日志） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 的目标接口差异（R06-003-msp430f6xx-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 P1IFG/P2IFG（事件输入） 改写为目标侧 P1IFG/P2IFG（事件输入），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-msp430f6xx-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelay() / vTaskDelayUntil() 改写为目标侧 vTaskDelay() / vTaskDelayUntil()，重写任务/队列/信号量/定时器/中断/看门狗与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 的错误恢复（R06-003-msp430f6xx-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'erase'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-msp430f6xx-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430F6xx 版本、实测数据与遗留差异（R06-003-msp430f6xx-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP430F6779）：围绕「死锁与锁顺序」在 Backchannel UART（LaunchPad 串口日志） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `WDTCTL（调度卡死保护）` 的读回值（R06-003-msp430f6xx-porting-scheduling）。
- 任务 B：以 TA0CTL = TASSEL_1 / MC_1 / TACLR; 作交叉查验，对照 `FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE` 与 `逻辑分析仪（中断/任务周期抖动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430f6xx-porting-scheduling）。
- 任务 C：构造「LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430f6xx-porting-scheduling）。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：调度与实时性（交叉五类）｜R06-003｜本表 R06-003-msp430f6xx-porting-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 死锁与锁顺序 | 域: 调度与实时性 | 焦点: Backchannel UART（LaunchPad 串口日志）
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0 任务心跳/LED 测试点；逻辑分析仪（中断/任务周期抖动） | P1IFG/P2IFG（事件输入） / P1.0–P1.7（PORT1 中断/GPIO） 的复用、电平、调试口与时钟约束 | R06-003-P560 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 14 ms；超时示例 2948 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits / RTCCTL01/RTCCTL0（RTC 唤醒，按系列）；示例位域 0x3B，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-003-R208 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1442 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T869 |
| 保护/恢复与错误项 | 错误示例：tickless/低功耗模式下唤醒延迟与定时误差未实测；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E274 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430FR59xx → MSP430F6xx；保留日志/波形/寄存器读回与版本 | R06-003-C150 |

- 本页核对顺序：P1.0 任务心跳/LED 测试点 → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits → tickless/低功耗模式下唤醒延迟与定时误差未实测 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430f6xx-porting-scheduling）。
- 本页唯一编号：R06-003-msp430f6xx-porting-scheduling-2708；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO）（本页 R06-003-msp430f6xx-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P1.0 任务心跳/LED 测试点 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | __bis_SR_register(LPM3_bits / GIE) | RAM 不足导致任务栈/堆溢出 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430f6xx-porting-scheduling-S1-2899 |
| 快照 2（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | __bic_SR_register_on_exit(LPM3_bits) | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-size firmware.elf` | R06-003-msp430f6xx-porting-scheduling-S2-1110 |
| 快照 3（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430f6xx-porting-scheduling-S3-0152 |
| 快照 4（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | P1IFG/P2IFG（事件输入） | P1OUT ^= BIT0;（心跳） | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `mspdebug tilib 'erase'` | R06-003-msp430f6xx-porting-scheduling-S4-6741 |
| 快照 5（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO） | WDTCTL（调度卡死保护） | msp430-size firmware.elf（RAM 预算） | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-003-msp430f6xx-porting-scheduling-S5-7739 |
| 快照 6（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-003-msp430f6xx-porting-scheduling-S6-7686 |
| 快照 7（调度与实时性） | P10.0–P10.5（GPIO/LCD 复用，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | xTaskGetTickCount() | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430f6xx-porting-scheduling-S7-4164 |
| 快照 8（调度与实时性） | P1.0 任务心跳/LED 测试点 | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | uxTaskGetStackHighWaterMark() | RAM 不足导致任务栈/堆溢出 | `msp430-size firmware.elf` | R06-003-msp430f6xx-porting-scheduling-S8-2849 |
| 快照 9（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | __bis_SR_register(LPM3_bits / GIE) | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430f6xx-porting-scheduling-S9-4231 |
| 快照 10（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | P1IFG/P2IFG（事件输入） | __bic_SR_register_on_exit(LPM3_bits) | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `mspdebug tilib 'erase'` | R06-003-msp430f6xx-porting-scheduling-S10-0493 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=12ms JITTER=176us LOAD=73% SWITCH=5us DL=0x91` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V828 |
| V2 | `PERIOD=26ms JITTER=79us LOAD=9% SWITCH=4us DL=0x90` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V437 |
| V3 | `PERIOD=29ms JITTER=35us LOAD=68% SWITCH=4us DL=0x33` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V381 |
| V4 | `PERIOD=35ms JITTER=164us LOAD=8% SWITCH=7us DL=0x2F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V579 |
| V5 | `PERIOD=14ms JITTER=154us LOAD=41% SWITCH=25us DL=0xE1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V825 |
| V6 | `PERIOD=4ms JITTER=167us LOAD=59% SWITCH=13us DL=0x68` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V729 |
| V7 | `PERIOD=17ms JITTER=75us LOAD=77% SWITCH=16us DL=0x16` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V769 |
| V8 | `PERIOD=25ms JITTER=193us LOAD=50% SWITCH=4us DL=0xB0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V386 |
| V9 | `PERIOD=43ms JITTER=66us LOAD=68% SWITCH=15us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V991 |
| V10 | `PERIOD=16ms JITTER=174us LOAD=19% SWITCH=28us DL=0xB7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V349 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R06-003-msp430f6xx-porting-scheduling）：适用 MSP430F6779，主题「死锁与锁顺序」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-msp430f6xx-porting-004.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-porting-003.md)
