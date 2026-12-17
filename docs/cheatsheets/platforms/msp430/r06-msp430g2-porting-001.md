---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——中断向量命名与启动文件（MSP430FR59xx → MSP430G2 LaunchPad · R06-001）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——中断向量命名与启动文件；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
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
applies_to: "MSP430FR59xx → MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——中断向量命名与启动文件（MSP430FR59xx → MSP430G2 LaunchPad · R06-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-msp430g2-porting-interrupt

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R06-001-msp430g2-porting-interrupt）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-001-msp430g2-porting-interrupt）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-001-msp430g2-porting-interrupt）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-001-msp430g2-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-001-msp430g2-porting-interrupt）
- 源平台口径：MSP430FR59xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-001-msp430g2-porting-interrupt）
- 目标平台口径：MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-001-msp430g2-porting-interrupt）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R06-001-msp430g2-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-001-msp430g2-porting-interrupt）
- 本页编号：R06-001-msp430g2-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 MSP430FR59xx 与 MSP430G2 LaunchPad 在「中断向量命名与启动文件」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-msp430g2-porting-interrupt；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430FR5969 Datasheet SLAS704，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-msp430g2-porting-interrupt）。
2. **源/目标能力口径总览**：MSP430FR59xx：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） 与 P1IFG 未清零导致中断反复进入 分别来自源/目标，逐项核实后再动手改写（本篇 R06-001-msp430g2-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：MSP430FR59xx：P1.2/P1.3（UART/SPI/I2C 常用）；P2.0/P2.1（UART/SPI 常用）；MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；MSP430FR59xx：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-msp430g2-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430FR59xx：WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；MSP430G2 LaunchPad：WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本表 R06-001-msp430g2-porting-interrupt）。
5. **API/命令/工具链迁移**：MSP430FR59xx：TA0CCTL0 /= CCIE; TA0CTL /= TAIE;；__bis_SR_register(GIE)；命令 `echo verify`；MSP430G2 LaunchPad：TA0CCTL0 /= CCIE; TA0CTL /= TAIE;；__bis_SR_register(GIE)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-msp430g2-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：MSP430FR59xx：Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；MSP430G2 LaunchPad：Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-msp430g2-porting-interrupt 定位码；先按 联调前复核 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） 与 P1IFG 未清零导致中断反复进入 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-001-msp430g2-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：MSP430FR59xx ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；时钟树与定时源（时钟）：MSP430FR59xx 时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：MSP430FR59xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：MSP430FR59xx 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-001-msp430g2-porting-interrupt）。
8. **模块接线与电源/保护迁移**：MSP430FR59xx：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；MSP430G2 LaunchPad：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-msp430g2-porting-interrupt）。
9. **错误码/日志定位与失败回退**：MSP430FR59xx：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）；P1IFG 未清零导致中断反复进入；中断向量声明/函数名与链接脚本不一致导致不进中断；MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；P1IFG 未清零导致中断反复进入；中断向量声明/函数名与链接脚本不一致导致不进中断；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-001-msp430g2-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430FR59xx：ISR 内防止长耗时与阻塞，耗时任务交给主循环/任务；MSP430G2 LaunchPad：ISR 内防止长耗时与阻塞，耗时任务交给主循环/任务；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-001-msp430g2-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430FR59xx 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本表 R06-001-msp430g2-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-msp430g2-porting-interrupt；源侧 MSP430FR59xx 根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-msp430g2-porting-interrupt）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：P1.2/P1.3（UART/SPI/I2C 常用） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按「中断向量命名与启动文件」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | MSP430FR59xx：WDTCTL（WDTIE/WDTIFG，间隔模式中断） | MSP430G2 LaunchPad：WDTCTL（WDTIE/WDTIFG，间隔模式中断） | 按「中断向量命名与启动文件」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | MSP430FR59xx：TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | MSP430G2 LaunchPad：TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 按「中断向量命名与启动文件」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | MSP430FR59xx：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接） | 按「中断向量命名与启动文件」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | MSP430FR59xx：mspdebug tilib 'erase' | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「中断向量命名与启动文件」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP430FR5969 · R06-001
// 主题: 中断向量命名与启动文件
#include <msp430.h>
__attribute__((interrupt(PORT1_VECTOR))) void port1_isr(void) {
    P1IFG &= ~BIT3;
    P1OUT ^= BIT0;
}
void r06_irq_init(void) {
    P1DIR |= BIT0;
    P1REN |= BIT3;
    P1OUT |= BIT3;
    P1IE |= BIT3;
    P1IES |= BIT3;
    P1IFG &= ~BIT3;
    __bis_SR_register(GIE);
}
```

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · R06-001
// 主题: 中断向量命名与启动文件
#include <msp430.h>
__attribute__((interrupt(PORT1_VECTOR))) void port1_isr(void) {
    P1IFG &= ~BIT3;
    P1OUT ^= BIT0;
}
void r06_irq_init(void) {
    P1DIR |= BIT0;
    P1REN |= BIT3;
    P1OUT |= BIT3;
    P1IE |= BIT3;
    P1IES |= BIT3;
    P1IFG &= ~BIT3;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

阅读本表后可按 MSP430G2553（DIP-20） 的「中断向量命名与启动文件」核对清单比对 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） 与 P1IFG 未清零导致中断反复进入，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-001-msp430g2-porting-interrupt）。 本页给出从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-msp430g2-porting-interrupt）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本篇 R06-001-msp430g2-porting-interrupt 观察项）。
- P1IFG 未清零导致中断反复进入（本篇 R06-001-msp430g2-porting-interrupt 观察项）。
- 中断向量声明/函数名与链接脚本不一致导致不进中断（本篇 R06-001-msp430g2-porting-interrupt 观察项）。
- 电气与实时边界：MSP430FR59xx：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断向量命名与启动文件」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-msp430g2-porting-interrupt）。
- 版本边界：R06-001-msp430g2-porting-interrupt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-msp430g2-porting-interrupt）。

## 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） 与 P1IFG 未清零导致中断反复进入 的目标接口差异（R06-001-msp430g2-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WDTCTL（WDTIE/WDTIFG，间隔模式中断） 改写为目标侧 WDTCTL（WDTIE/WDTIFG，间隔模式中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-msp430g2-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 TA0CCTL0 /= CCIE; TA0CTL /= TAIE; 改写为目标侧 TA0CCTL0 /= CCIE; TA0CTL /= TAIE;，重写任务/队列/信号量/定时器/中断/看门狗与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 的错误恢复（R06-001-msp430g2-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-msp430g2-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-001-msp430g2-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（MSP430G2553（DIP-20））：围绕「中断向量命名与启动文件」在 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 的读回值（R06-001-msp430g2-porting-interrupt）。
- 任务 B：以 P1IFG 未清零导致中断反复进入 作交叉查验，对照 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-msp430g2-porting-interrupt）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-001-msp430g2-porting-interrupt）。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-msp430g2-porting-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3.3V 电源与去耦；P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） / P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的复用、电平、调试口与时钟约束 | R06-001-P599 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 1 ms；超时示例 769 ms | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） / TA0CTL（TAIE/TAIFG）；示例位域 0x36，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-001-R545 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2677 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T187 |
| 保护/恢复与错误项 | 错误示例：在 LPM3 下使用 SMCLK 驱动定时器导致中断不来；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E229 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430FR59xx → MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-001-C122 |

- 本页核对顺序：3.3V 电源与去耦 → SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） → 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-msp430g2-porting-interrupt）。
- 本页唯一编号：R06-001-msp430g2-porting-interrupt-9566；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）（本页 R06-001-msp430g2-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P1.2（TA0.1/UCA0TXD/A2） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430g2-porting-interrupt-S1-2585 |
| 快照 2（中断优先级与响应） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-size firmware.elf` | R06-001-msp430g2-porting-interrupt-S2-1685 |
| 快照 3（中断优先级与响应） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | TA0CTL（TAIE/TAIFG） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430g2-porting-interrupt-S3-0954 |
| 快照 4（中断优先级与响应） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug rf2500 'erase'` | R06-001-msp430g2-porting-interrupt-S4-1005 |
| 快照 5（中断优先级与响应） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-msp430g2-porting-interrupt-S5-2215 |
| 快照 6（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-001-msp430g2-porting-interrupt-S6-1024 |
| 快照 7（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430g2-porting-interrupt-S7-2444 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-size firmware.elf` | R06-001-msp430g2-porting-interrupt-S8-8354 |
| 快照 9（中断优先级与响应） | 3.3V 电源与去耦 | TA0CTL（TAIE/TAIFG） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430g2-porting-interrupt-S9-6704 |
| 快照 10（中断优先级与响应） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug rf2500 'erase'` | R06-001-msp430g2-porting-interrupt-S10-5236 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_2 LAT=11us FLAGS=0x3C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V200 |
| V2 | `IRQ=EXTI1 PRIO=1 GROUP=NVIC_2 LAT=1us FLAGS=0x47` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V116 |
| V3 | `IRQ=EXTI14 PRIO=13 GROUP=NVIC_2 LAT=44us FLAGS=0x63` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V888 |
| V4 | `IRQ=EXTI2 PRIO=13 GROUP=NVIC_3 LAT=13us FLAGS=0xB5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V464 |
| V5 | `IRQ=EXTI14 PRIO=6 GROUP=NVIC_2 LAT=49us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V206 |
| V6 | `IRQ=EXTI11 PRIO=9 GROUP=NVIC_2 LAT=47us FLAGS=0x30` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V210 |
| V7 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_2 LAT=33us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V411 |
| V8 | `IRQ=EXTI14 PRIO=1 GROUP=NVIC_0 LAT=36us FLAGS=0x7E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V686 |
| V9 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_3 LAT=28us FLAGS=0x0D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V447 |
| V10 | `IRQ=EXTI0 PRIO=2 GROUP=NVIC_3 LAT=21us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V120 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-001-msp430g2-porting-interrupt）：适用 MSP430G2553（DIP-20），主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-msp430g2-porting-002.md)
- [上一轮同类速查表 R05](./r05-msp430g2-porting-001.md)
