---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——RTOS 运行统计与追踪（MSP430F5529 → MSP430F6xx · R06-004）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——RTOS 运行统计与追踪；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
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
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 → MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——RTOS 运行统计与追踪（MSP430F5529 → MSP430F6xx · R06-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430f6xx-porting-rtos

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R06-004-msp430f6xx-porting-rtos）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-004-msp430f6xx-porting-rtos）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-004-msp430f6xx-porting-rtos）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-004-msp430f6xx-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-004-msp430f6xx-porting-rtos）
- 源平台口径：MSP430F5529 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-004-msp430f6xx-porting-rtos）
- 目标平台口径：MSP430F6xx 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-004-msp430f6xx-porting-rtos）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R06-004-msp430f6xx-porting-rtos）
- 核验日期：2026-12-17（本页 R06-004-msp430f6xx-porting-rtos）
- 本页编号：R06-004-msp430f6xx-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F5529 平台迁到 MSP430F6xx 平台**：本页比较 MSP430F5529 与 MSP430F6xx 在「RTOS 运行统计与追踪」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-msp430f6xx-porting-rtos；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430F5529 Datasheet SLAS590，目标文档 MSP430F673x/F672x Datasheet SLAS731；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-msp430f6xx-porting-rtos）。
2. **源/目标能力口径总览**：MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 P1IFG/P2IFG 未清零导致中断反复进入 分别来自源/目标，逐项校验后再动手改写（本篇 R06-004-msp430f6xx-porting-rtos）。
3. **引脚/调试/电平/供电对照**：MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设）；P2.0–P2.7（PORT2 中断/GPIO/外设）；MSP430F6xx：P1.0–P1.7（PORT1 中断/GPIO）；P2.0–P2.7（PORT2 中断/GPIO）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；MSP430F6xx：1.8–3.6 V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-msp430f6xx-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F5529：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；MSP430F6xx：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430F673x/F672x Datasheet SLAS731 和 SDK 头文件为准（本表 R06-004-msp430f6xx-porting-rtos）。
5. **API/命令/工具链迁移**：MSP430F5529：xTaskCreate() / vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；MSP430F6xx：xTaskCreate() / vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-004-msp430f6xx-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：MSP430F5529：MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），推荐 2–4 个以内短栈任务或改用事件驱动前后台；MSP430F6xx：MSP430F6xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC），推荐 2–4 个以内短栈任务或改用事件驱动前后台；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-004-msp430f6xx-porting-rtos 定位码；先按 量产签核前复核 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 P1IFG/P2IFG 未清零导致中断反复进入 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-004-msp430f6xx-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；MSP430F6xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A…；时钟树与定时源（时钟）：MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；MSP430F6xx 时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或…；看门狗与复位安全（看门狗）：MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430F6xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430F6xx 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-004-msp430f6xx-porting-rtos）。
8. **模块接线与电源/保护迁移**：MSP430F5529：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；MSP430F6xx：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-004-msp430f6xx-porting-rtos）。
9. **错误码/日志定位与失败回退**：MSP430F5529：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）；PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；RAM 不足导致堆/任务栈溢出（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同））；MSP430F6xx：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）；LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）；RAM 不足导致堆/任务栈溢出（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-004-msp430f6xx-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F5529：MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；MSP430F6xx：MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430F673x/F672x Datasheet SLAS731 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-004-msp430f6xx-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430F6xx 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 MSP430F5529 与 MSP430F6xx 两侧版本、实测值与遗留差异（本表 R06-004-msp430f6xx-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-msp430f6xx-porting-rtos；源侧 MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533，目标侧 MSP430F6xx 依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-msp430f6xx-porting-rtos）。

## 对照表

| 迁移维度 | MSP430F5529 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | MSP430F6xx：P1.0–P1.7（PORT1 中断/GPIO） | 按「RTOS 运行统计与追踪」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | MSP430F5529：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | MSP430F6xx：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | 按「RTOS 运行统计与追踪」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | MSP430F5529：xTaskCreate() / vTaskDelay() | MSP430F6xx：xTaskCreate() / vTaskDelay() | 按「RTOS 运行统计与追踪」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | MSP430F5529：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | MSP430F6xx：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | 按「RTOS 运行统计与追踪」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | MSP430F5529：msp430-objdump -d firmware.elf / grep -A10 PORT1 | MSP430F6xx：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 按「RTOS 运行统计与追踪」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-004
// 主题: RTOS 运行统计与追踪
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

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6xx 评估板 · R06-004
// 主题: RTOS 运行统计与追踪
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

本表面向 MSP430F6xx（MSP430F6xx 评估板）的「RTOS 运行统计与追踪」场景，先锁定焦点接口 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 P1IFG/P2IFG 未清零导致中断反复进入，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-msp430f6xx-porting-rtos）。 本页给出从 MSP430F5529 平台迁到 MSP430F6xx 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-msp430f6xx-porting-rtos）。

## 易错点与边界条件

- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）（本篇 R06-004-msp430f6xx-porting-rtos 观察项）。
- LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）（本表 R06-004-msp430f6xx-porting-rtos 观察项）。
- RAM 不足导致堆/任务栈溢出（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC）（本表 R06-004-msp430f6xx-porting-rtos 观察项）。
- 设定边界：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 P1IFG/P2IFG 未清零导致中断反复进入 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位（本篇 R06-004-msp430f6xx-porting-rtos）。
- 版本边界：R06-004-msp430f6xx-porting-rtos 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-msp430f6xx-porting-rtos）。

## 从 MSP430F5529 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5529 与 MSP430F6xx 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 P1IFG/P2IFG 未清零导致中断反复进入 的目标接口差异（R06-004-msp430f6xx-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 改写为目标侧 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-msp430f6xx-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskCreate() / vTaskDelay() 改写为目标侧 xTaskCreate() / vTaskDelay()，重写任务/队列/信号量/定时器/中断/看门狗与 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 的错误恢复（R06-004-msp430f6xx-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-msp430f6xx-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430F6xx 版本、实测数据与遗留差异（R06-004-msp430f6xx-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP430F6xx 评估板）：围绕「RTOS 运行统计与追踪」在 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 的输出，并比对 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 的读回值（R06-004-msp430f6xx-porting-rtos）。
- 任务 B：以 P1IFG/P2IFG 未清零导致中断反复进入 作交叉排查，对照 `WDTCTL（看门狗/间隔定时）` 与 `P6.0–P6.7（ADC12/SD24 输入/GPIO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430f6xx-porting-rtos）。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致串口/定时器异常」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430f6xx-porting-rtos）。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本篇 R06-004-msp430f6xx-porting-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P5.0–P5.7（GPIO/LCD 段码复用）；P7.0–P7.7（GPIO/LCD 复用） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / P1.0–P1.7（PORT1 中断/GPIO） 的复用、电平、调试口与时钟约束 | R06-004-P541 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 17 ms；超时示例 2624 ms | Flash 时序/看门狗与时钟寄存器按系列用户指南 / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x28，按 MSP430F5529 Datasheet SLAS590 读回 | R06-004-R391 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1866 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T237 |
| 保护/恢复与错误项 | 错误示例：P1IFG/P2IFG 未清零导致中断反复进入；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E252 |
| 复核命令与证据 | `msp430-gcc --version` | MSP430F5529 → MSP430F6xx；保留日志/波形/寄存器读回与版本 | R06-004-C967 |

- 本页核对顺序：P5.0–P5.7（GPIO/LCD 段码复用） → Flash 时序/看门狗与时钟寄存器按系列用户指南 → P1IFG/P2IFG 未清零导致中断反复进入 → `msp430-gcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430f6xx-porting-rtos）。
- 本页唯一编号：R06-004-msp430f6xx-porting-rtos-8135；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO）（本页 R06-004-msp430f6xx-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P6.0–P6.7（ADC12/SD24 输入/GPIO） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | __bic_SR_register_on_exit(LPM3_bits) | RAM 不足导致堆/任务栈溢出（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-004-msp430f6xx-porting-rtos-S1-5246 |
| 快照 2（RTOS 内核与并发） | P7.0–P7.7（GPIO/LCD 复用） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-004-msp430f6xx-porting-rtos-S2-3824 |
| 快照 3（RTOS 内核与并发） | P8.0–P8.7（GPIO/LCD/SD24 复用） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430f6xx-porting-rtos-S3-9534 |
| 快照 4（RTOS 内核与并发） | P9.0–P9.7（GPIO/LCD/SD24 复用） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | wdt_hold / WDTCTL 安全写（WDTPW） | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-size firmware.elf` | R06-004-msp430f6xx-porting-rtos-S4-5756 |
| 快照 5（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | uxTaskGetStackHighWaterMark() | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430f6xx-porting-rtos-S5-0200 |
| 快照 6（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | WDTCTL（看门狗/间隔定时） | xTaskCreate() / vTaskDelay() | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `mspdebug tilib 'erase'` | R06-004-msp430f6xx-porting-rtos-S6-2526 |
| 快照 7（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | vTaskDelayUntil() | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | R06-004-msp430f6xx-porting-rtos-S7-3982 |
| 快照 8（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xQueueCreate() / xSemaphoreCreateBinary() | RAM 不足导致堆/任务栈溢出（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC） | `mspdebug rf2500 'prog firmware.elf'` | R06-004-msp430f6xx-porting-rtos-S8-3386 |
| 快照 9（RTOS 内核与并发） | P1.0–P1.7（PORT1 中断/GPIO） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(GIE) | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc --version` | R06-004-msp430f6xx-porting-rtos-S9-5332 |
| 快照 10（RTOS 内核与并发） | P2.0–P2.7（PORT2 中断/GPIO） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | __bis_SR_register(LPM3_bits / GIE) | P1IFG/P2IFG 未清零导致中断反复进入 | `mspdebug --version` | R06-004-msp430f6xx-porting-rtos-S10-3837 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-536 PRIO=16 STACK=959 QUEUE=4 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V029 |
| V2 | `TASK=ctrl-275 PRIO=20 STACK=2672 QUEUE=13 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V439 |
| V3 | `TASK=ctrl-159 PRIO=13 STACK=1471 QUEUE=22 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V444 |
| V4 | `TASK=ctrl-852 PRIO=12 STACK=2958 QUEUE=18 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V105 |
| V5 | `TASK=ctrl-591 PRIO=11 STACK=3898 QUEUE=24 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V636 |
| V6 | `TASK=ctrl-570 PRIO=7 STACK=444 QUEUE=28 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V860 |
| V7 | `TASK=ctrl-986 PRIO=13 STACK=3282 QUEUE=10 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V766 |
| V8 | `TASK=ctrl-812 PRIO=7 STACK=1156 QUEUE=19 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V962 |
| V9 | `TASK=ctrl-246 PRIO=9 STACK=3063 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V423 |
| V10 | `TASK=ctrl-648 PRIO=8 STACK=1122 QUEUE=11 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V995 |

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R06-004-msp430f6xx-porting-rtos）：适用 MSP430F6xx 评估板，主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430f6xx-porting-005.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-porting-004.md)
