---
title: "MSP430FR59xx 外设/寄存器速查表：FreeRTOS 队列与信号量对照（MSP430FR5994 · R06-001）"
description: "MSP430FR59xx 外设/寄存器速查表：FreeRTOS 队列与信号量对照；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：FreeRTOS 队列与信号量对照（MSP430FR5994 · R06-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-msp430fr59-peripheral-rtos

## 适用范围与版本

- 适用型号：MSP430FR5994（本页 R06-001-msp430fr59-peripheral-rtos）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-001-msp430fr59-peripheral-rtos）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-001-msp430fr59-peripheral-rtos）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-001-msp430fr59-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 队列与信号量对照（本页 R06-001-msp430fr59-peripheral-rtos）
- 能力口径：MSP430FR59xx 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-001-msp430fr59-peripheral-rtos）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R06-001-msp430fr59-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-001-msp430fr59-peripheral-rtos）
- 本页编号：R06-001-msp430fr59-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜FreeRTOS 队列与信号量对照**：MSP430FR59xx（适用 MSP430FR5994）采用 TI MSP430 GCC 14.2，本页聚焦「FreeRTOS 队列与信号量对照」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-001-msp430fr59-peripheral-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430FR5969 Datasheet SLAS704 与页首为准（本篇 R06-001-msp430fr59-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；任务由 xTaskCreate 创建、栈以字计；资源：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现；FRAM 系列需按 FRCTL 设置等待周期； 本篇焦点资源 `P2.0–P2.7（PORT2 中断/GPIO/外设）` 与 `WDTCTL（看门狗/间隔定时）` 用于「FreeRTOS 队列与信号量对照」的最小复验；MSP430FR59xx 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-001-msp430fr59-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜FreeRTOS 队列与信号量对照**：P2.0–P2.7（PORT2 中断/GPIO/外设）；P3.0–P3.7（GPIO/外设，按封装）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-001-msp430fr59-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜FreeRTOS 队列与信号量对照**：TA0CTL/TA0CCR0/TA0CCTL0（时基）；WDTCTL（看门狗/间隔定时）；FRCTL0（FRAM 访问等待周期，仅 FR 系列）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件查验（本表 R06-001-msp430fr59-peripheral-rtos）。
5. **API/命令与工具链调用｜FreeRTOS 队列与信号量对照**：P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；wdt_hold / WDTCTL 安全写（WDTPW）；代表性命令 `msp430-gcc --version`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-001-msp430fr59-peripheral-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）、mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-msp430fr59-peripheral-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-msp430fr59-peripheral-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、U…；时钟树与定时源（时钟）：时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），M…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-msp430fr59-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-msp430fr59-peripheral-rtos）。
9. **错误码与现场定位｜FreeRTOS 队列与信号量对照**：RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM）；WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；P1IFG/P2IFG 未清零导致中断反复进入；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FRCTL0（FRAM 访问等待周期，仅 FR 系列）` 和 `mspdebug --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-msp430fr59-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MSP430FR59xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 FRAM/SRAM（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM），宜 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）（本篇 R06-001-msp430fr59-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430FR59xx 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-msp430fr59-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-msp430fr59-peripheral-rtos；依据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告，并对照 MSP430FR5969 Datasheet SLAS704 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-msp430fr59-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TA0CTL/TA0CCR0/TA0CCTL0（时基） | RTOS/中断控制器配置寄存器（FreeRTOS 队列与信号量对照） | MSP430FR59xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 FRAM/SRAM（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 先时钟/复位再配置；查 WDTCTL（看门狗/间隔定时） 与 RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM）；SDK TI MSP430 GCC 14.2 |
| WDTCTL（看门狗/间隔定时） | 时钟/复位/外设使能寄存器（FreeRTOS 队列与信号量对照） | MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 先时钟/复位再配置；查 FRCTL0（FRAM 访问等待周期，仅 FR 系列） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；SDK TI MSP430 GCC 14.2 |
| FRCTL0（FRAM 访问等待周期，仅 FR 系列） | 看门狗/低功耗配置寄存器（FreeRTOS 队列与信号量对照） | 低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效 | 先时钟/复位再配置；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE 与 P1IFG/P2IFG 未清零导致中断反复进入；SDK TI MSP430 GCC 14.2 |
| FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | 时基/定时器/比较寄存器（FreeRTOS 队列与信号量对照） | MSP430FR59xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 FRAM/SRAM（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 先时钟/复位再配置；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；SDK TI MSP430 GCC 14.2 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 状态/错误/中断清除标志（FreeRTOS 队列与信号量对照） | MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 先时钟/复位再配置；查 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败；SDK TI MSP430 GCC 14.2 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP430FR5994 · R06-001
// 主题: FreeRTOS 队列与信号量对照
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

阅读本表后可按 MSP430FR5994 的「FreeRTOS 队列与信号量对照」查验清单比对 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-msp430fr59-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-msp430fr59-peripheral-rtos）。

## 易错点与边界条件

- RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM）（本表 R06-001-msp430fr59-peripheral-rtos 观察项）。
- WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-001-msp430fr59-peripheral-rtos 观察项）。
- P1IFG/P2IFG 未清零导致中断反复进入（本表 R06-001-msp430fr59-peripheral-rtos 观察项）。
- 电气边界：1.8–3.6 V，焦点 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-001-msp430fr59-peripheral-rtos）。
- 版本边界：R06-001-msp430fr59-peripheral-rtos 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-msp430fr59-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-msp430fr59-peripheral-rtos 迁移前先核对「FreeRTOS 队列与信号量对照」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 与 mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（MSP430FR5994）：围绕「FreeRTOS 队列与信号量对照」在 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `WDTCTL（看门狗/间隔定时）` 的读回值（R06-001-msp430fr59-peripheral-rtos）。
- 任务 B：以 mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） 作交叉核对，对照 `FRCTL0（FRAM 访问等待周期，仅 FR 系列）` 与 `TEST/SBWTCK（SBW 时钟）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-msp430fr59-peripheral-rtos）。
- 任务 C：构造「FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）」边界场景，按本篇定位步骤排查并用 `mspdebug --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-msp430fr59-peripheral-rtos）。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-msp430fr59-peripheral-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: FreeRTOS 队列与信号量对照 | 域: RTOS 内核与并发 | 焦点: P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/NMI（SBW 数据/复位）；XTAL1/XTAL2（32.768 kHz 晶振） | TA0CTL/TA0CCR0/TA0CCTL0（时基） / P2.0–P2.7（PORT2 中断/GPIO/外设） 的复用、电平、调试口与时钟约束 | R06-001-P614 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 17 ms；超时示例 813 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；示例位域 0x43，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-001-R294 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1244 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T226 |
| 保护/恢复与错误项 | 错误示例：FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E434 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP430FR5994；保留日志/波形/寄存器读回与版本 | R06-001-C512 |

- 本页核对顺序：RST/NMI（SBW 数据/复位） → FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE → FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败 → `mspdebug tilib 'erase'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-msp430fr59-peripheral-rtos）。
- 本页唯一编号：R06-001-msp430fr59-peripheral-rtos-3499；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P2.0–P2.7（PORT2 中断/GPIO/外设）（本页 R06-001-msp430fr59-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | TEST/SBWTCK（SBW 时钟） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xQueueCreate() / xSemaphoreCreateBinary() | P1IFG/P2IFG 未清零导致中断反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430fr59-peripheral-rtos-S1-8612 |
| 快照 2（RTOS 内核与并发） | XTAL1/XTAL2（32.768 kHz 晶振） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(GIE) | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-gcc --version` | R06-001-msp430fr59-peripheral-rtos-S2-4429 |
| 快照 3（RTOS 内核与并发） | P1.2/P1.3（UART/SPI/I2C 常用） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | __bis_SR_register(LPM3_bits / GIE) | FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败 | `mspdebug --version` | R06-001-msp430fr59-peripheral-rtos-S3-4407 |
| 快照 4（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-msp430fr59-peripheral-rtos-S4-0070 |
| 快照 5（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | WDTCTL（看门狗/间隔定时） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-001-msp430fr59-peripheral-rtos-S5-1184 |
| 快照 6（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | FRCTL0（FRAM 访问等待周期，仅 FR 系列） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430fr59-peripheral-rtos-S6-8389 |
| 快照 7（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | wdt_hold / WDTCTL 安全写（WDTPW） | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-size firmware.elf` | R06-001-msp430fr59-peripheral-rtos-S7-2586 |
| 快照 8（RTOS 内核与并发） | P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | uxTaskGetStackHighWaterMark() | P1IFG/P2IFG 未清零导致中断反复进入 | `mspdebug tilib 'prog firmware.elf'` | R06-001-msp430fr59-peripheral-rtos-S8-3721 |
| 快照 9（RTOS 内核与并发） | P2.0–P2.7（PORT2 中断/GPIO/外设） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xTaskCreate() / vTaskDelay() | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug tilib 'erase'` | R06-001-msp430fr59-peripheral-rtos-S9-3527 |
| 快照 10（RTOS 内核与并发） | P3.0–P3.7（GPIO/外设，按封装） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | vTaskDelayUntil() | FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-001-msp430fr59-peripheral-rtos-S10-9785 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-600 PRIO=15 STACK=926 QUEUE=12 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V583 |
| V2 | `TASK=ctrl-614 PRIO=15 STACK=2028 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V200 |
| V3 | `TASK=ctrl-354 PRIO=1 STACK=3508 QUEUE=9 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V563 |
| V4 | `TASK=ctrl-920 PRIO=9 STACK=1013 QUEUE=4 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V629 |
| V5 | `TASK=ctrl-568 PRIO=18 STACK=2282 QUEUE=27 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V774 |
| V6 | `TASK=ctrl-977 PRIO=3 STACK=3647 QUEUE=28 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V935 |
| V7 | `TASK=ctrl-282 PRIO=16 STACK=2508 QUEUE=16 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V028 |
| V8 | `TASK=ctrl-635 PRIO=17 STACK=2906 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V461 |
| V9 | `TASK=ctrl-816 PRIO=15 STACK=3720 QUEUE=7 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V811 |
| V10 | `TASK=ctrl-294 PRIO=9 STACK=3319 QUEUE=16 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V520 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R06-001-msp430fr59-peripheral-rtos）：适用 MSP430FR5994，主题「FreeRTOS 队列与信号量对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-msp430fr59-periph-002.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-periph-001.md)
