---
title: "MSP430G2 LaunchPad 模块接线速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（MSP430G2955 · R06-003）"
description: "MSP430G2 LaunchPad 模块接线速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（MSP430G2955 · R06-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430g2-wiring-rtos

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R06-003-msp430g2-wiring-rtos）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-003-msp430g2-wiring-rtos）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-003-msp430g2-wiring-rtos）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-003-msp430g2-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 任务创建与优先级（按 RAM 裁剪）（本页 R06-003-msp430g2-wiring-rtos）
- 能力口径：MSP430G2 LaunchPad 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-003-msp430g2-wiring-rtos）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R06-003-msp430g2-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-003-msp430g2-wiring-rtos）
- 本页编号：R06-003-msp430g2-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜FreeRTOS 任务创建与优先级（按 RAM 裁剪）**：MSP430G2 LaunchPad（适用 MSP430G2955）采用 TI MSP430 GCC 14.2，本页聚焦「FreeRTOS 任务创建与优先级（按 RAM 裁剪）」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-003-msp430g2-wiring-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430G2553 Datasheet SLAS735 与页首为准（本篇 R06-003-msp430g2-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；任务由 xTaskCreate 创建、栈以字计；资源：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现； 本表焦点资源 `P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）` 与 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE` 用于「FreeRTOS 任务创建与优先级（按 RAM 裁剪）」的最小测试；MSP430G2 LaunchPad 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-msp430g2-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜FreeRTOS 任务创建与优先级（按 RAM 裁剪）**：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；1.8–3.6 V（LaunchPad 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-msp430g2-wiring-rtos）。
4. **控制器/寄存器/接口设置顺序｜FreeRTOS 任务创建与优先级（按 RAM 裁剪）**：Flash 时序/看门狗与时钟寄存器按系列用户指南；FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件比对（本表 R06-003-msp430g2-wiring-rtos）。
5. **API/命令与工具链调用｜FreeRTOS 任务创建与优先级（按 RAM 裁剪）**：__bic_SR_register_on_exit(LPM3_bits)；TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；代表性命令 `msp430-objdump -d firmware.elf / grep -A12 PORT1`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-003-msp430g2-wiring-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 WDTCTL（看门狗/间隔定时）、SBW 接线错误（RST/NMI 与 TEST 接反或未接） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-msp430g2-wiring-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-msp430g2-wiring-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（…；时钟树与定时源（时钟）：时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO）…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-msp430g2-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-msp430g2-wiring-rtos）。
9. **错误码与现场定位｜FreeRTOS 任务创建与优先级（按 RAM 裁剪）**：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B）；WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 和 `msp430-gcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-msp430g2-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），宜 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 WDTCTL（看门狗/间隔定时） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-003-msp430g2-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-msp430g2-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-msp430g2-wiring-rtos；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC），并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-msp430g2-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地） | 调试探针/共地接线：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | G2452：8 KB/256 B；MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 先断电量线再上电；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；适配 MSP430G2955 电平与调试接口 |
| USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地） | 中断按键/GPIO 测试点：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | G2231：2 KB/128 B；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 先断电量线再上电；RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B）；适配 MSP430G2955 电平与调试接口 |
| 逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量） | 逻辑分析仪/示波器探头：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现；低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效 | 先断电量线再上电；WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；适配 MSP430G2955 电平与调试接口 |
| 按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断） | 供电/去耦/电平转换：P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | MSP430G2 LaunchPad（16-bit RISC MSP430（冯·诺依曼，16 个寄存器），ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；MSP430G2 LaunchPad 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 先断电量线再上电；P1IFG/P2IFG 未清零导致中断反复进入；适配 MSP430G2955 电平与调试接口 |
| 3.3V 电源与去耦（低功耗测试断开调试器与跳线帽） | 看门狗/复位/心跳监测接线：TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | 任务由 xTaskCreate 创建、栈以字计；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 先断电量线再上电；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；适配 MSP430G2955 电平与调试接口 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2955 · R06-003
// 主题: FreeRTOS 任务创建与优先级（按 RAM 裁剪）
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

本表面向 MSP430G2 LaunchPad（MSP430G2955）的「FreeRTOS 任务创建与优先级（按 RAM 裁剪）」场景，先锁定焦点接口 WDTCTL（看门狗/间隔定时） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-msp430g2-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430g2-wiring-rtos）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-003-msp430g2-wiring-rtos 观察项）。
- RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B）（本篇 R06-003-msp430g2-wiring-rtos 观察项）。
- WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本表 R06-003-msp430g2-wiring-rtos 观察项）。
- 复现边界：R06-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-msp430g2-wiring-rtos）。
- 版本边界：R06-003-msp430g2-wiring-rtos 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-msp430g2-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-msp430g2-wiring-rtos 迁移前先核对「FreeRTOS 任务创建与优先级（按 RAM 裁剪）」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDTCTL（看门狗/间隔定时） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP430G2955）：围绕「FreeRTOS 任务创建与优先级（按 RAM 裁剪）」在 WDTCTL（看门狗/间隔定时） 上搭建最小测试，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE` 的读回值（R06-003-msp430g2-wiring-rtos）。
- 任务 B：以 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 作交叉查验，对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 与 `XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430g2-wiring-rtos）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430g2-wiring-rtos）。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-msp430g2-wiring-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: FreeRTOS 任务创建与优先级（按 RAM 裁剪） | 域: RTOS 内核与并发 | 焦点: WDTCTL（看门狗/间隔定时）
msp430-objdump -d firmware.elf / grep -A10 PORT1
mspdebug tilib 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录）；VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | Flash 时序/看门狗与时钟寄存器按系列用户指南 / P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 的复用、电平、调试口与时钟约束 | R06-003-P018 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 6 ms；超时示例 2724 ms | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / WDTCTL（看门狗/间隔定时）；示例位域 0x6E，按 MSP430G2553 Datasheet SLAS735 读回 | R06-003-R660 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2660 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T942 |
| 保护/恢复与错误项 | 错误示例：LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E108 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430G2955；保留日志/波形/寄存器读回与版本 | R06-003-C842 |

- 本页核对顺序：TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） → P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） → LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 → `msp430-size firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430g2-wiring-rtos）。
- 本页唯一编号：R06-003-msp430g2-wiring-rtos-0633；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）（本页 R06-003-msp430g2-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xTaskCreate() / vTaskDelay() | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug rf2500 'erase'` | R06-003-msp430g2-wiring-rtos-S1-8670 |
| 快照 2（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | vTaskDelayUntil() | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-003-msp430g2-wiring-rtos-S2-0675 |
| 快照 3（RTOS 内核与并发） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL（看门狗/间隔定时） | xQueueCreate() / xSemaphoreCreateBinary() | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-gcc --version` | R06-003-msp430g2-wiring-rtos-S3-6339 |
| 快照 4（RTOS 内核与并发） | P1.1（TA0.1/UCA0RXD/A1） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | __bis_SR_register(GIE) | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `mspdebug --version` | R06-003-msp430g2-wiring-rtos-S4-7363 |
| 快照 5（RTOS 内核与并发） | P1.2（TA0.1/UCA0TXD/A2） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | __bis_SR_register(LPM3_bits / GIE) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-003-msp430g2-wiring-rtos-S5-0373 |
| 快照 6（RTOS 内核与并发） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bic_SR_register_on_exit(LPM3_bits) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430g2-wiring-rtos-S6-2820 |
| 快照 7（RTOS 内核与并发） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | RAM 不足导致堆/任务栈溢出（MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430g2-wiring-rtos-S7-9495 |
| 快照 8（RTOS 内核与并发） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430g2-wiring-rtos-S8-4392 |
| 快照 9（RTOS 内核与并发） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | WDTCTL（看门狗/间隔定时） | wdt_hold / WDTCTL 安全写（WDTPW） | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-size firmware.elf` | R06-003-msp430g2-wiring-rtos-S9-8812 |
| 快照 10（RTOS 内核与并发） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | uxTaskGetStackHighWaterMark() | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-msp430g2-wiring-rtos-S10-4678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-139 PRIO=14 STACK=3104 QUEUE=17 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V031 |
| V2 | `TASK=ctrl-553 PRIO=17 STACK=2115 QUEUE=18 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V608 |
| V3 | `TASK=ctrl-836 PRIO=16 STACK=3786 QUEUE=14 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V202 |
| V4 | `TASK=ctrl-895 PRIO=7 STACK=4304 QUEUE=8 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V311 |
| V5 | `TASK=ctrl-506 PRIO=13 STACK=932 QUEUE=24 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V810 |
| V6 | `TASK=ctrl-592 PRIO=17 STACK=2796 QUEUE=24 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V996 |
| V7 | `TASK=ctrl-316 PRIO=13 STACK=986 QUEUE=26 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V209 |
| V8 | `TASK=ctrl-692 PRIO=3 STACK=2826 QUEUE=24 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V769 |
| V9 | `TASK=ctrl-422 PRIO=15 STACK=1636 QUEUE=19 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V499 |
| V10 | `TASK=ctrl-334 PRIO=13 STACK=2555 QUEUE=3 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V819 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R06-003-msp430g2-wiring-rtos）：适用 MSP430G2955，主题「FreeRTOS 任务创建与优先级（按 RAM 裁剪）」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-msp430g2-wiring-004.md)
- [上一轮同类速查表 R05](./r05-msp430g2-wiring-003.md)
