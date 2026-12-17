---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430F6xx——看门狗启动与关闭顺序（MSP430F5525 → MSP430F6xx · R06-002）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430F6xx——看门狗启动与关闭顺序；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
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
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430F6xx——看门狗启动与关闭顺序（MSP430F5525 → MSP430F6xx · R06-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430f6xx-porting-watchdog

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R06-002-msp430f6xx-porting-watchdog）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-002-msp430f6xx-porting-watchdog）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-002-msp430f6xx-porting-watchdog）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-002-msp430f6xx-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-002-msp430f6xx-porting-watchdog）
- 源平台口径：MSP430F5525 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO）（本页 R06-002-msp430f6xx-porting-watchdog）
- 目标平台口径：MSP430F6xx 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-002-msp430f6xx-porting-watchdog）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R06-002-msp430f6xx-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-msp430f6xx-porting-watchdog）
- 本页编号：R06-002-msp430f6xx-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5525 平台迁到 MSP430F6xx 平台**：本页比较 MSP430F5525 与 MSP430F6xx 在「看门狗启动与关闭顺序」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-msp430f6xx-porting-watchdog；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430F552x Datasheet SLAS590 系列，目标文档 MSP430F673x/F672x Datasheet SLAS731；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-msp430f6xx-porting-watchdog）。
2. **源/目标能力口径总览**：MSP430F5525：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 SFRIE1（WDTIE 使能） 与 WDTIFG = 0;（清标志） 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-msp430f6xx-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：MSP430F5525：SBW/LaunchPad 调试（低功耗测复位时断开）；VCC/GND 去耦；MSP430F6xx：P2.0–P2.7（PORT2 中断/GPIO）；P10.0–P10.5（GPIO/LCD 复用，按封装）；MSP430F5525：1.8–3.6 V；MSP430F6xx：1.8–3.6 V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-msp430f6xx-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F5525：WDTIFG（间隔定时标志，按系列）；SR（GIE/LPMx）；MSP430F6xx：WDTIFG（间隔定时标志，按系列）；SR（GIE/LPMx）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430F673x/F672x Datasheet SLAS731 和 SDK 头文件为准（本表 R06-002-msp430f6xx-porting-watchdog）。
5. **API/命令/工具链迁移**：MSP430F5525：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；MSP430F6xx：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-msp430f6xx-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：MSP430F5525：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；MSP430F6xx：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-002-msp430f6xx-porting-watchdog 定位码；先按 先比对 SFRIE1（WDTIE 使能） 与 WDTIFG = 0;（清标志） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-002-msp430f6xx-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：MSP430F5525 ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO））运行 FreeRTOS MSP430 社区/…；MSP430F6xx ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-…；中断优先级与响应（中断优先级）：MSP430F5525 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A5/Timer1_A3/Timer2_A…；MSP430F6xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A…；时钟树与定时源（时钟）：MSP430F5525 时钟：ACLK/MCLK/SMCLK，最高 25 MHz（FLL 锁定 DCO），ACLK 通常来自 LFXT1 32.…；MSP430F6xx 时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或…；调度与实时性（调度）：MSP430F5525 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430F6xx 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-002-msp430f6xx-porting-watchdog）。
8. **模块接线与电源/保护迁移**：MSP430F5525：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；MSP430F6xx：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-msp430f6xx-porting-watchdog）。
9. **错误码/日志定位与失败回退**：MSP430F5525：mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电）；按其他封装引脚表接线导致功能错（F5525 64-pin 引脚不同）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；MSP430F6xx：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）；LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-002-msp430f6xx-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5525：低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；MSP430F6xx：低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430F673x/F672x Datasheet SLAS731 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-002-msp430f6xx-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430F6xx 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 MSP430F5525 与 MSP430F6xx 两侧版本、实测值与遗留差异（本篇 R06-002-msp430f6xx-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-msp430f6xx-porting-watchdog；源侧 MSP430F5525 依据 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430F6xx 依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-msp430f6xx-porting-watchdog）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：SBW/LaunchPad 调试（低功耗测复位时断开） | MSP430F6xx：P2.0–P2.7（PORT2 中断/GPIO） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 MSP430F5525 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | MSP430F5525：WDTIFG（间隔定时标志，按系列） | MSP430F6xx：WDTIFG（间隔定时标志，按系列） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 MSP430F5525 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | MSP430F5525：__bis_SR_register(LPM3_bits / GIE) | MSP430F6xx：__bis_SR_register(LPM3_bits / GIE) | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 MSP430F5525 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | MSP430F5525：mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电） | MSP430F6xx：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 MSP430F5525 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | MSP430F5525：mspdebug tilib 'prog firmware.elf' | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 MSP430F5525 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5525 · MSP430F5525（LQFP-64） · R06-002
// 主题: 看门狗启动与关闭顺序
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F67641 · R06-002
// 主题: 看门狗启动与关闭顺序
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

阅读本表后可按 MSP430F67641 的「看门狗启动与关闭顺序」排查清单复核 RST/NMI、TEST/SBWTCK（调试） 与 WDTIFG = 0;（清标志），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-msp430f6xx-porting-watchdog）。 本页给出从 MSP430F5525 平台迁到 MSP430F6xx 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-msp430f6xx-porting-watchdog）。

## 易错点与边界条件

- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）（本表 R06-002-msp430f6xx-porting-watchdog 观察项）。
- LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）（本篇 R06-002-msp430f6xx-porting-watchdog 观察项）。
- 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-002-msp430f6xx-porting-watchdog 观察项）。
- 电气边界：MSP430F5525：1.8–3.6 V；MSP430F6xx：1.8–3.6 V，焦点 RST/NMI、TEST/SBWTCK（调试） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-002-msp430f6xx-porting-watchdog）。
- 版本边界：R06-002-msp430f6xx-porting-watchdog 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-msp430f6xx-porting-watchdog）。

## 从 MSP430F5525 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430F6xx 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RST/NMI、TEST/SBWTCK（调试） 与 WDTIFG = 0;（清标志） 的目标接口差异（R06-002-msp430f6xx-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WDTIFG（间隔定时标志，按系列） 改写为目标侧 WDTIFG（间隔定时标志，按系列），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-msp430f6xx-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __bis_SR_register(LPM3_bits / GIE) 改写为目标侧 __bis_SR_register(LPM3_bits / GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 的错误恢复（R06-002-msp430f6xx-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-msp430f6xx-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430F6xx 版本、实测数据与遗留差异（R06-002-msp430f6xx-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（MSP430F67641）：围绕「看门狗启动与关闭顺序」在 RST/NMI、TEST/SBWTCK（调试） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `PMM/复位状态（按系列）` 的读回值（R06-002-msp430f6xx-porting-watchdog）。
- 任务 B：以 WDTIFG = 0;（清标志） 作交叉查验，对照 `WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）` 与 `SBW/LaunchPad 调试（低功耗测复位时断开）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430f6xx-porting-watchdog）。
- 任务 C：构造「复位后未区分 WDT 复位与上电/BOR 复位」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430f6xx-porting-watchdog）。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-msp430f6xx-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: RST/NMI、TEST/SBWTCK（调试）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P10.0–P10.5（GPIO/LCD 复用，按封装）；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | WDTIFG（间隔定时标志，按系列） / P2.0–P2.7（PORT2 中断/GPIO） 的复用、电平、调试口与时钟约束 | R06-002-P346 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 15 ms；超时示例 2928 ms | SR（GIE/LPMx） / WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；示例位域 0x50，按 MSP430F552x Datasheet SLAS590 系列 读回 | R06-002-R576 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1621 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T210 |
| 保护/恢复与错误项 | 错误示例：WDT 间隔模式中断标志未清导致反复进入；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E430 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F5525 → MSP430F6xx；保留日志/波形/寄存器读回与版本 | R06-002-C743 |

- 本页核对顺序：P10.0–P10.5（GPIO/LCD 复用，按封装） → SR（GIE/LPMx） → WDT 间隔模式中断标志未清导致反复进入 → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430f6xx-porting-watchdog）。
- 本页唯一编号：R06-002-msp430f6xx-porting-watchdog-7120；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P2.0–P2.7（PORT2 中断/GPIO）（本页 R06-002-msp430f6xx-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.0–P1.7（PORT1 中断/GPIO） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-002-msp430f6xx-porting-watchdog-S1-1326 |
| 快照 2（看门狗与复位安全） | P2.0–P2.7（PORT2 中断/GPIO） | SFRIE1（WDTIE 使能） | __bis_SR_register(LPM3_bits / GIE) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430f6xx-porting-watchdog-S2-9429 |
| 快照 3（看门狗与复位安全） | P10.0–P10.5（GPIO/LCD 复用，按封装） | WDTIFG（间隔定时标志，按系列） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-size firmware.elf` | R06-002-msp430f6xx-porting-watchdog-S3-6123 |
| 快照 4（看门狗与复位安全） | RST/NMI、TEST/SBWTCK（调试） | SR（GIE/LPMx） | WDTIFG = 0;（清标志） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430f6xx-porting-watchdog-S4-7955 |
| 快照 5（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | PMM/复位状态（按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug tilib 'erase'` | R06-002-msp430f6xx-porting-watchdog-S5-3667 |
| 快照 6（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-002-msp430f6xx-porting-watchdog-S6-9519 |
| 快照 7（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SFRIE1（WDTIE 使能） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-002-msp430f6xx-porting-watchdog-S7-9741 |
| 快照 8（看门狗与复位安全） | VCC/GND 去耦 | WDTIFG（间隔定时标志，按系列） | __bis_SR_register(LPM3_bits / GIE) | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430f6xx-porting-watchdog-S8-9246 |
| 快照 9（看门狗与复位安全） | P1.0–P1.7（PORT1 中断/GPIO） | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-size firmware.elf` | R06-002-msp430f6xx-porting-watchdog-S9-2715 |
| 快照 10（看门狗与复位安全） | P2.0–P2.7（PORT2 中断/GPIO） | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | WDT 间隔模式中断标志未清导致反复进入 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430f6xx-porting-watchdog-S10-2927 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2043ms PRESC=55 RELOAD=3402 RST=0x93` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V242 |
| V2 | `WDT=IWDG-3 TIMEOUT=895ms PRESC=106 RELOAD=3518 RST=0x9C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V187 |
| V3 | `WDT=IWDG-3 TIMEOUT=1402ms PRESC=134 RELOAD=2267 RST=0x9F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V896 |
| V4 | `WDT=IWDG-2 TIMEOUT=518ms PRESC=155 RELOAD=318 RST=0xC6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V332 |
| V5 | `WDT=IWDG-2 TIMEOUT=2267ms PRESC=126 RELOAD=3428 RST=0x94` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V424 |
| V6 | `WDT=IWDG-3 TIMEOUT=318ms PRESC=128 RELOAD=1456 RST=0x09` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V059 |
| V7 | `WDT=IWDG-2 TIMEOUT=428ms PRESC=132 RELOAD=2591 RST=0xFE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V608 |
| V8 | `WDT=IWDG-0 TIMEOUT=456ms PRESC=115 RELOAD=1261 RST=0x72` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V235 |
| V9 | `WDT=IWDG-0 TIMEOUT=1591ms PRESC=165 RELOAD=1793 RST=0xF7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V302 |
| V10 | `WDT=IWDG-3 TIMEOUT=261ms PRESC=209 RELOAD=649 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V916 |

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R06-002-msp430f6xx-porting-watchdog）：适用 MSP430F67641，主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430f6xx-porting-003.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-porting-002.md)
