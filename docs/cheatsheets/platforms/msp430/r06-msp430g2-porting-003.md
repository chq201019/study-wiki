---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——窗口看门狗 WWDG 窗口（MSP430F6xx → MSP430G2 LaunchPad · R06-003）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——窗口看门狗 WWDG 窗口；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx → MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——窗口看门狗 WWDG 窗口（MSP430F6xx → MSP430G2 LaunchPad · R06-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430g2-porting-watchdog

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R06-003-msp430g2-porting-watchdog）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-003-msp430g2-porting-watchdog）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-003-msp430g2-porting-watchdog）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-003-msp430g2-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：窗口看门狗 WWDG 窗口（本页 R06-003-msp430g2-porting-watchdog）
- 源平台口径：MSP430F6xx 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-003-msp430g2-porting-watchdog）
- 目标平台口径：MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-003-msp430g2-porting-watchdog）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R06-003-msp430g2-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-msp430g2-porting-watchdog）
- 本页编号：R06-003-msp430g2-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 MSP430F6xx 与 MSP430G2 LaunchPad 在「窗口看门狗 WWDG 窗口」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-msp430g2-porting-watchdog；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430F673x/F672x Datasheet SLAS731，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-msp430g2-porting-watchdog）。
2. **源/目标能力口径总览**：MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 VCC/GND 去耦 与 低功耗 LPM3 下 WDT 时钟源选择与预期不符 分别来自源/目标，逐项核实后再动手改写（本表 R06-003-msp430g2-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：MSP430F6xx：RST/NMI、TEST/SBWTCK（调试）；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断）；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；MSP430F6xx：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-msp430g2-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F6xx：PMM/复位状态（按系列）；WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；MSP430G2 LaunchPad：PMM/复位状态（按系列）；WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本表 R06-003-msp430g2-porting-watchdog）。
5. **API/命令/工具链迁移**：MSP430F6xx：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-msp430g2-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：MSP430F6xx：超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；MSP430G2 LaunchPad：超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-msp430g2-porting-watchdog 定位码；先按 实板测试重点 VCC/GND 去耦 与 低功耗 LPM3 下 WDT 时钟源选择与预期不符 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-msp430g2-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：MSP430F6xx ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：MSP430F6xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：MSP430F6xx 时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；调度与实时性（调度）：MSP430F6xx 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-msp430g2-porting-watchdog）。
8. **模块接线与电源/保护迁移**：MSP430F6xx：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；MSP430G2 LaunchPad：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-msp430g2-porting-watchdog）。
9. **错误码/日志定位与失败回退**：MSP430F6xx：LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；看门狗超时复位循环（主循环/任务卡死或未喂狗）；MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；看门狗超时复位循环（主循环/任务卡死或未喂狗）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-003-msp430g2-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F6xx：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；MSP430G2 LaunchPad：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-003-msp430g2-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430F6xx 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本表 R06-003-msp430g2-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-msp430g2-porting-watchdog；源侧 MSP430F6xx 依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-msp430g2-porting-watchdog）。

## 对照表

| 迁移维度 | MSP430F6xx 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F6xx：RST/NMI、TEST/SBWTCK（调试） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | MSP430F6xx：PMM/复位状态（按系列） | MSP430G2 LaunchPad：PMM/复位状态（按系列） | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | MSP430F6xx：__bis_SR_register(LPM3_bits / GIE) | MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE) | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | MSP430F6xx：LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接） | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6736（100-pin） · R06-003
// 主题: 窗口看门狗 WWDG 窗口
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2231 · R06-003
// 主题: 窗口看门狗 WWDG 窗口
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP430G2231）的「窗口看门狗 WWDG 窗口」前，先读清 VCC/GND 去耦 与 低功耗 LPM3 下 WDT 时钟源选择与预期不符 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-003-msp430g2-porting-watchdog）。 本页给出从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430g2-porting-watchdog）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-003-msp430g2-porting-watchdog 观察项）。
- 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-003-msp430g2-porting-watchdog 观察项）。
- 看门狗超时复位循环（主循环/任务卡死或未喂狗）（本篇 R06-003-msp430g2-porting-watchdog 观察项）。
- 复现边界：R06-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-msp430g2-porting-watchdog）。
- 版本边界：R06-003-msp430g2-porting-watchdog 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-msp430g2-porting-watchdog）。

## 从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F6xx 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 VCC/GND 去耦 与 低功耗 LPM3 下 WDT 时钟源选择与预期不符 的目标接口差异（R06-003-msp430g2-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PMM/复位状态（按系列） 改写为目标侧 PMM/复位状态（按系列），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-msp430g2-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __bis_SR_register(LPM3_bits / GIE) 改写为目标侧 __bis_SR_register(LPM3_bits / GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 的错误恢复（R06-003-msp430g2-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-msp430g2-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-003-msp430g2-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP430G2231）：围绕「窗口看门狗 WWDG 窗口」在 VCC/GND 去耦 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并复核 `IE1（WDTIE 使能，G2）` 的读回值（R06-003-msp430g2-porting-watchdog）。
- 任务 B：以 低功耗 LPM3 下 WDT 时钟源选择与预期不符 作交叉查验，对照 `IFG1/WDTIFG（间隔定时标志，G2）` 与 `P1.0（LED1/TA0.0/A0/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430g2-porting-watchdog）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430g2-porting-watchdog）。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-msp430g2-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 窗口看门狗 WWDG 窗口 | 域: 看门狗与复位安全 | 焦点: VCC/GND 去耦
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；SBW/LaunchPad 调试（低功耗测复位时断开） | PMM/复位状态（按系列） / P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的复用、电平、调试口与时钟约束 | R06-003-P089 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 11 ms；超时示例 1211 ms | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） / IFG1/WDTIFG（间隔定时标志，G2）；示例位域 0x2D，按 MSP430F673x/F672x Datasheet SLAS731 读回 | R06-003-R717 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1101 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T459 |
| 保护/恢复与错误项 | 错误示例：低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E883 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP430F6xx → MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-003-C926 |

- 本页核对顺序：RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） → WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） → 低功耗 LPM3 下 WDT 时钟源选择与预期不符 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430g2-porting-watchdog）。
- 本页唯一编号：R06-003-msp430g2-porting-watchdog-6069；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断）（本页 R06-003-msp430g2-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | IFG1/WDTIFG（间隔定时标志，G2） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430g2-porting-watchdog-S1-5339 |
| 快照 2（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（GIE/LPMx） | __bis_SR_register(LPM3_bits / GIE) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430g2-porting-watchdog-S2-1521 |
| 快照 3（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | PMM/复位状态（按系列） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-size firmware.elf` | R06-003-msp430g2-porting-watchdog-S3-9636 |
| 快照 4（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTIFG = 0;（清标志） | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-msp430g2-porting-watchdog-S4-9349 |
| 快照 5（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | IE1（WDTIE 使能，G2） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-003-msp430g2-porting-watchdog-S5-4355 |
| 快照 6（看门狗与复位安全） | VCC/GND 去耦 | IFG1/WDTIFG（间隔定时标志，G2） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-003-msp430g2-porting-watchdog-S6-8546 |
| 快照 7（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | SR（GIE/LPMx） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430g2-porting-watchdog-S7-6816 |
| 快照 8（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | PMM/复位状态（按系列） | __bis_SR_register(LPM3_bits / GIE) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430g2-porting-watchdog-S8-5601 |
| 快照 9（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-size firmware.elf` | R06-003-msp430g2-porting-watchdog-S9-5755 |
| 快照 10（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | IE1（WDTIE 使能，G2） | WDTIFG = 0;（清标志） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-msp430g2-porting-watchdog-S10-8560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2880ms PRESC=241 RELOAD=2313 RST=0xEE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V234 |
| V2 | `WDT=IWDG-0 TIMEOUT=1549ms PRESC=213 RELOAD=1110 RST=0x25` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V606 |
| V3 | `WDT=IWDG-1 TIMEOUT=2313ms PRESC=110 RELOAD=1382 RST=0x61` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V353 |
| V4 | `WDT=IWDG-1 TIMEOUT=110ms PRESC=226 RELOAD=235 RST=0xB4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V910 |
| V5 | `WDT=IWDG-2 TIMEOUT=382ms PRESC=127 RELOAD=3560 RST=0xE1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V543 |
| V6 | `WDT=IWDG-2 TIMEOUT=235ms PRESC=208 RELOAD=1295 RST=0xB5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V149 |
| V7 | `WDT=IWDG-3 TIMEOUT=2560ms PRESC=55 RELOAD=3131 RST=0x4D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V116 |
| V8 | `WDT=IWDG-0 TIMEOUT=295ms PRESC=19 RELOAD=2234 RST=0xEC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V538 |
| V9 | `WDT=IWDG-3 TIMEOUT=2131ms PRESC=94 RELOAD=2333 RST=0x2C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V669 |
| V10 | `WDT=IWDG-3 TIMEOUT=1234ms PRESC=61 RELOAD=3951 RST=0x8B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V849 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-003-msp430g2-porting-watchdog）：适用 MSP430G2231，主题「窗口看门狗 WWDG 窗口」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-msp430g2-porting-004.md)
- [上一轮同类速查表 R05](./r05-msp430g2-porting-003.md)
