---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——向量表重定位与 Bootloader（MSP430F6xx → MSP430 工具与低功耗 · R06-002）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——向量表重定位与 Bootloader；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx → MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——向量表重定位与 Bootloader（MSP430F6xx → MSP430 工具与低功耗 · R06-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430-tools-porting-interrupt

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R06-002-msp430-tools-porting-interrupt）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-002-msp430-tools-porting-interrupt）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-002-msp430-tools-porting-interrupt）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-002-msp430-tools-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-002-msp430-tools-porting-interrupt）
- 源平台口径：MSP430F6xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-002-msp430-tools-porting-interrupt）
- 目标平台口径：MSP430 工具与低功耗 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-002-msp430-tools-porting-interrupt）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R06-002-msp430-tools-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-msp430-tools-porting-interrupt）
- 本页编号：R06-002-msp430-tools-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台**：本页比较 MSP430F6xx 与 MSP430 工具与低功耗 在「向量表重定位与 Bootloader」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-msp430-tools-porting-interrupt；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，源文档 MSP430F673x/F672x Datasheet SLAS731，目标文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-msp430-tools-porting-interrupt）。
2. **源/目标能力口径总览**：MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430 工具与低功耗：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 TA0CTL（TAIE/TAIFG） 与 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-002-msp430-tools-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：MSP430F6xx：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）；TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留）；MSP430 工具与低功耗：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）；TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留）；MSP430F6xx：1.8–3.6 V；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-msp430-tools-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F6xx：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；MSP430 工具与低功耗：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 和 SDK 头文件为准（本表 R06-002-msp430-tools-porting-interrupt）。
5. **API/命令/工具链迁移**：MSP430F6xx：P1IFG &= ~BIT1;（手动清标志）；TA0CCTL0 /= CCIE; TA0CTL /= TAIE;；命令 `echo verify`；MSP430 工具与低功耗：P1IFG &= ~BIT1;（手动清标志）；TA0CCTL0 /= CCIE; TA0CTL /= TAIE;；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-002-msp430-tools-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：MSP430F6xx：P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；MSP430 工具与低功耗：P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-002-msp430-tools-porting-interrupt 定位码；先按 先复核 TA0CTL（TAIE/TAIFG） 与 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-msp430-tools-porting-interrupt）。
7. **五类主题跨平台迁移交叉复核**：除本域 中断优先级与响应（中断优先级）外，迁移还要复核 RTOS 内核与并发（RTOS）：MSP430F6xx ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-…；MSP430 工具与低功耗 ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 …；时钟树与定时源（时钟）：MSP430F6xx 时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或…；MSP430 工具与低功耗 时钟：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5，ACLK 通常来自 LFXT1 …；看门狗与复位安全（看门狗）：MSP430F6xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430 工具与低功耗 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：MSP430F6xx 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430 工具与低功耗 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-msp430-tools-porting-interrupt）。
8. **模块接线与电源/保护迁移**：MSP430F6xx：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；MSP430 工具与低功耗：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-msp430-tools-porting-interrupt）。
9. **错误码/日志定位与失败回退**：MSP430F6xx：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）；LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）；P1IFG 未清零导致中断反复进入；MSP430 工具与低功耗：mspdebug: Could not find device（SBW 接线/jumper/驱动）；mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；P1IFG 未清零导致中断反复进入；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-002-msp430-tools-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F6xx：低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；MSP430 工具与低功耗：低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-msp430-tools-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430 工具与低功耗 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430F6xx 与 MSP430 工具与低功耗 两侧版本、实测值与遗留差异（本表 R06-002-msp430-tools-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-msp430-tools-porting-interrupt；源侧 MSP430F6xx 根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430 工具与低功耗 根据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-msp430-tools-porting-interrupt）。

## 对照表

| 迁移维度 | MSP430F6xx 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F6xx：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | MSP430 工具与低功耗：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | MSP430F6xx：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | MSP430 工具与低功耗：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | MSP430F6xx：P1IFG &= ~BIT1;（手动清标志） | MSP430 工具与低功耗：P1IFG &= ~BIT1;（手动清标志） | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | MSP430F6xx：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | MSP430 工具与低功耗：mspdebug: Could not find device（SBW 接线/jumper/驱动） | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | MSP430F6xx：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | MSP430 工具与低功耗：mspdebug tilib 'prog firmware.elf' | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6736（100-pin） · R06-002
// 主题: 向量表重定位与 Bootloader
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

### MSP430 工具与低功耗 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · MSP-FET / eZ-FET · R06-002
// 主题: 向量表重定位与 Bootloader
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

联调 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「向量表重定位与 Bootloader」前，先读清 TA0CTL（TAIE/TAIFG） 与 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-002-msp430-tools-porting-interrupt）。 本页给出从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-msp430-tools-porting-interrupt）。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）（本表 R06-002-msp430-tools-porting-interrupt 观察项）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）（本表 R06-002-msp430-tools-porting-interrupt 观察项）。
- P1IFG 未清零导致中断反复进入（本篇 R06-002-msp430-tools-porting-interrupt 观察项）。
- 电气与实时边界：MSP430F6xx：1.8–3.6 V；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「向量表重定位与 Bootloader」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-002-msp430-tools-porting-interrupt）。
- 版本边界：R06-002-msp430-tools-porting-interrupt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-msp430-tools-porting-interrupt）。

## 从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F6xx 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TA0CTL（TAIE/TAIFG） 与 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 的目标接口差异（R06-002-msp430-tools-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 改写为目标侧 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-msp430-tools-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 P1IFG &= ~BIT1;（手动清标志） 改写为目标侧 P1IFG &= ~BIT1;（手动清标志），重写任务/队列/信号量/定时器/中断/看门狗与 mspdebug: Could not find device（SBW 接线/jumper/驱动） 的错误恢复（R06-002-msp430-tools-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-msp430-tools-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R06-002-msp430-tools-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（MSP-FET / eZ-FET）：围绕「向量表重定位与 Bootloader」在 TA0CTL（TAIE/TAIFG） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并查验 `SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）` 的读回值（R06-002-msp430-tools-porting-interrupt）。
- 任务 B：以 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 作交叉核对，对照 `TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV` 与 `SBW TEST（SBWTCK）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430-tools-porting-interrupt）。
- 任务 C：构造「端口中断触发沿/上下拉未设定导致抖动误触发」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430-tools-porting-interrupt）。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-msp430-tools-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: TA0CTL（TAIE/TAIFG）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc --version
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留）；3.3V 电源与去耦 | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） 的复用、电平、调试口与时钟约束 | R06-002-P524 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 16 ms；超时示例 2948 ms | TA0CTL（TAIE/TAIFG） / USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；示例位域 0x6E，按 MSP430F673x/F672x Datasheet SLAS731 读回 | R06-002-R911 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1018 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T582 |
| 保护/恢复与错误项 | 错误示例：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E552 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430F6xx → MSP430 工具与低功耗；保留日志/波形/寄存器读回与版本 | R06-002-C590 |

- 本页核对顺序：TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） → TA0CTL（TAIE/TAIFG） → ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430-tools-porting-interrupt）。
- 本页唯一编号：R06-002-msp430-tools-porting-interrupt-7255；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）（本页 R06-002-msp430-tools-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | TA0CTL（TAIE/TAIFG） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430-tools-porting-interrupt-S1-1116 |
| 快照 2（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-size firmware.elf` | R06-002-msp430-tools-porting-interrupt-S2-2934 |
| 快照 3（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430-tools-porting-interrupt-S3-8358 |
| 快照 4（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430-tools-porting-interrupt-S4-3925 |
| 快照 5（中断优先级与响应） | 3.3V 电源与去耦 | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-002-msp430-tools-porting-interrupt-S5-5957 |
| 快照 6（中断优先级与响应） | SBW RST/NMI（SBWTDIO） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-002-msp430-tools-porting-interrupt-S6-0168 |
| 快照 7（中断优先级与响应） | SBW TEST（SBWTCK） | TA0CTL（TAIE/TAIFG） | __interrupt void TIMER0_A0_ISR(void) | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-msp430-tools-porting-interrupt-S7-4203 |
| 快照 8（中断优先级与响应） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430-tools-porting-interrupt-S8-3707 |
| 快照 9（中断优先级与响应） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-size firmware.elf` | R06-002-msp430-tools-porting-interrupt-S9-9782 |
| 快照 10（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430-tools-porting-interrupt-S10-2361 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_2 LAT=35us FLAGS=0x5B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V535 |
| V2 | `IRQ=EXTI8 PRIO=9 GROUP=NVIC_0 LAT=35us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V535 |
| V3 | `IRQ=EXTI2 PRIO=5 GROUP=NVIC_0 LAT=10us FLAGS=0xC4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V110 |
| V4 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_1 LAT=14us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V877 |
| V5 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_1 LAT=31us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V891 |
| V6 | `IRQ=EXTI5 PRIO=8 GROUP=NVIC_0 LAT=22us FLAGS=0x3E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V463 |
| V7 | `IRQ=EXTI9 PRIO=9 GROUP=NVIC_1 LAT=25us FLAGS=0x15` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V227 |
| V8 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_2 LAT=43us FLAGS=0xA4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V390 |
| V9 | `IRQ=EXTI1 PRIO=13 GROUP=NVIC_0 LAT=35us FLAGS=0x40` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V315 |
| V10 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_0 LAT=47us FLAGS=0xB3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V245 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明

- 口径说明（R06-002-msp430-tools-porting-interrupt）：适用 MSP-FET / eZ-FET，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430-tools-porting-003.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-porting-002.md)
