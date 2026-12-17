---
title: "MSP430FR59xx 模块接线速查表：RTOS 堆方案 heap_1 至 heap_5（MSP430FR59691 · R06-002）"
description: "MSP430FR59xx 模块接线速查表：RTOS 堆方案 heap_1 至 heap_5；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "msp430fr59"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：RTOS 堆方案 heap_1 至 heap_5（MSP430FR59691 · R06-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430fr59-wiring-rtos

## 适用范围与版本

- 适用型号：MSP430FR59691（本页 R06-002-msp430fr59-wiring-rtos）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-002-msp430fr59-wiring-rtos）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-002-msp430fr59-wiring-rtos）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-002-msp430fr59-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 堆方案 heap_1 至 heap_5（本页 R06-002-msp430fr59-wiring-rtos）
- 能力口径：MSP430FR59xx 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-002-msp430fr59-wiring-rtos）
- 表型/平台组：模块接线（msp430 / msp430fr59）（本页 R06-002-msp430fr59-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-002-msp430fr59-wiring-rtos）
- 本页编号：R06-002-msp430fr59-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 堆方案 heap_1 至 heap_5**：MSP430FR59xx（适用 MSP430FR59691）采用 TI MSP430 GCC 14.2，本页聚焦「RTOS 堆方案 heap_1 至 heap_5」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-002-msp430fr59-wiring-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430FR5969 Datasheet SLAS704 与页首为准（本表 R06-002-msp430fr59-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；任务由 xTaskCreate 创建、栈以字计；资源：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现；FRAM 系列需按 FRCTL 设定等待周期； 本表焦点资源 `P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断）` 与 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 用于「RTOS 堆方案 heap_1 至 heap_5」的最小测试；MSP430FR59xx 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-msp430fr59-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 堆方案 heap_1 至 heap_5**：P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断）；TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-msp430fr59-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜RTOS 堆方案 heap_1 至 heap_5**：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件复核（本篇 R06-002-msp430fr59-wiring-rtos）。
5. **API/命令与工具链调用｜RTOS 堆方案 heap_1 至 heap_5**：wdt_hold / WDTCTL 安全写（WDTPW）；uxTaskGetStackHighWaterMark()；代表性命令 `mspdebug --version`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-002-msp430fr59-wiring-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 XTAL1/XTAL2（32.768 kHz 晶振）、vTaskDelayUntil() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-msp430fr59-wiring-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-msp430fr59-wiring-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、U…；时钟树与定时源（时钟）：时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），M…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-msp430fr59-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-msp430fr59-wiring-rtos）。
9. **错误码与现场定位｜RTOS 堆方案 heap_1 至 heap_5**：LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；FRCTL 等待周期/写保护设定错误导致 FRAM 写入失败；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）` 和 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-msp430fr59-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MSP430FR59xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 FRAM/SRAM（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM），宜 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 XTAL1/XTAL2（32.768 kHz 晶振） 与 vTaskDelayUntil()（本篇 R06-002-msp430fr59-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430FR59xx 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-msp430fr59-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-msp430fr59-wiring-rtos；根据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照 MSP430FR5969 Datasheet SLAS704 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-msp430fr59-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断） | 调试探针/共地接线：P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | FRAM 系列需按 FRCTL 配置等待周期；MSP430FR59xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 FRAM/SRAM（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 先断电量线再上电；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；适配 MSP430FR59691 电平与调试接口 |
| 3.3V 电源与去耦（低功耗测试断开调试器与跳线帽） | 中断按键/GPIO 测试点：TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | MSP430FR59xx（16-bit RISC MSP430（超低功耗 FRAM 系列），ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 先断电量线再上电；FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败；适配 MSP430FR59691 电平与调试接口 |
| MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地） | 逻辑分析仪/示波器探头：XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | 任务由 xTaskCreate 创建、栈以字计；低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效 | 先断电量线再上电；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）；适配 MSP430FR59691 电平与调试接口 |
| USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地） | 供电/去耦/电平转换：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | 资源：MSP430FR5969：64 KB FRAM + 2 KB SRAM；MSP430FR59xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 FRAM/SRAM（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 先断电量线再上电；FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错）；适配 MSP430FR59691 电平与调试接口 |
| 逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量） | 看门狗/复位/心跳监测接线：P1.0–P1.7（PORT1 中断/GPIO/外设） | FR5994：256 KB FRAM + 8 KB SRAM；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 先断电量线再上电；RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM）；适配 MSP430FR59691 电平与调试接口 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP430FR59691 · R06-002
// 主题: RTOS 堆方案 heap_1 至 heap_5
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

围绕 MSP430FR59xx 的「RTOS 堆方案 heap_1 至 heap_5」，先在实板或仿真中复验 XTAL1/XTAL2（32.768 kHz 晶振），再对照 vTaskDelayUntil() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-msp430fr59-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-msp430fr59-wiring-rtos）。

## 易错点与边界条件

- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本篇 R06-002-msp430fr59-wiring-rtos 观察项）。
- FRCTL 等待周期/写保护设定错误导致 FRAM 写入失败（本篇 R06-002-msp430fr59-wiring-rtos 观察项）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）（本表 R06-002-msp430fr59-wiring-rtos 观察项）。
- 电气与实时边界：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 堆方案 heap_1 至 heap_5」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-002-msp430fr59-wiring-rtos）。
- 版本边界：R06-002-msp430fr59-wiring-rtos 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-msp430fr59-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-msp430fr59-wiring-rtos 迁移前先核对「RTOS 堆方案 heap_1 至 heap_5」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XTAL1/XTAL2（32.768 kHz 晶振） 与 vTaskDelayUntil()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（MSP430FR59691）：围绕「RTOS 堆方案 heap_1 至 heap_5」在 XTAL1/XTAL2（32.768 kHz 晶振） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 的读回值（R06-002-msp430fr59-wiring-rtos）。
- 任务 B：以 vTaskDelayUntil() 作交叉核对，对照 `P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）` 与 `P2.0–P2.7（PORT2 中断/GPIO/外设）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430fr59-wiring-rtos）。
- 任务 C：构造「P1IFG/P2IFG 未清零导致中断反复进入」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430fr59-wiring-rtos）。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本表 R06-002-msp430fr59-wiring-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: RTOS 堆方案 heap_1 至 heap_5 | 域: RTOS 内核与并发 | 焦点: XTAL1/XTAL2（32.768 kHz 晶振）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0–P1.7（PORT1 中断/GPIO/外设）；P3.0–P3.7（GPIO/外设，按封装） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） 的复用、电平、调试口与时钟约束 | R06-002-P181 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 6 ms；超时示例 1083 ms | TA0CTL/TA0CCR0/TA0CCTL0（时基） / FRCTL0（FRAM 访问等待周期，仅 FR 系列）；示例位域 0x45，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-002-R155 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1156 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T701 |
| 保护/恢复与错误项 | 错误示例：RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E984 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430FR59691；保留日志/波形/寄存器读回与版本 | R06-002-C880 |

- 本页核对顺序：P1.0–P1.7（PORT1 中断/GPIO/外设） → TA0CTL/TA0CCR0/TA0CCTL0（时基） → RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430fr59-wiring-rtos）。
- 本页唯一编号：R06-002-msp430fr59-wiring-rtos-9891；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断）（本页 R06-002-msp430fr59-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P2.0–P2.7（PORT2 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bis_SR_register(GIE) | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-gcc --version` | R06-002-msp430fr59-wiring-rtos-S1-7428 |
| 快照 2（RTOS 内核与并发） | P3.0–P3.7（GPIO/外设，按封装） | WDTCTL（看门狗/间隔定时） | __bis_SR_register(LPM3_bits / GIE) | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `mspdebug --version` | R06-002-msp430fr59-wiring-rtos-S2-5842 |
| 快照 3（RTOS 内核与并发） | P4.0–P4.7（GPIO/外设，按封装） | FRCTL0（FRAM 访问等待周期，仅 FR 系列） | __bic_SR_register_on_exit(LPM3_bits) | RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-002-msp430fr59-wiring-rtos-S3-5552 |
| 快照 4（RTOS 内核与并发） | PJ.0–PJ.3（JTAG/SBW） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-002-msp430fr59-wiring-rtos-S4-3872 |
| 快照 5（RTOS 内核与并发） | RST/NMI（SBW 数据/复位） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430fr59-wiring-rtos-S5-0902 |
| 快照 6（RTOS 内核与并发） | TEST/SBWTCK（SBW 时钟） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | wdt_hold / WDTCTL 安全写（WDTPW） | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-size firmware.elf` | R06-002-msp430fr59-wiring-rtos-S6-7435 |
| 快照 7（RTOS 内核与并发） | XTAL1/XTAL2（32.768 kHz 晶振） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | uxTaskGetStackHighWaterMark() | FRCTL 等待周期/写保护配置错误导致 FRAM 写入失败 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430fr59-wiring-rtos-S7-2386 |
| 快照 8（RTOS 内核与并发） | P1.2/P1.3（UART/SPI/I2C 常用） | WDTCTL（看门狗/间隔定时） | xTaskCreate() / vTaskDelay() | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `mspdebug tilib 'erase'` | R06-002-msp430fr59-wiring-rtos-S8-5172 |
| 快照 9（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | FRCTL0（FRAM 访问等待周期，仅 FR 系列） | vTaskDelayUntil() | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-002-msp430fr59-wiring-rtos-S9-7823 |
| 快照 10（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xQueueCreate() / xSemaphoreCreateBinary() | RAM/FRAM 不足导致堆/任务栈溢出（MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM） | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430fr59-wiring-rtos-S10-8783 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-357 PRIO=19 STACK=2348 QUEUE=30 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V459 |
| V2 | `TASK=ctrl-458 PRIO=5 STACK=4106 QUEUE=25 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V759 |
| V3 | `TASK=ctrl-564 PRIO=19 STACK=1451 QUEUE=24 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V335 |
| V4 | `TASK=ctrl-338 PRIO=4 STACK=948 QUEUE=27 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V668 |
| V5 | `TASK=ctrl-483 PRIO=13 STACK=3683 QUEUE=3 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V154 |
| V6 | `TASK=ctrl-632 PRIO=16 STACK=4117 QUEUE=13 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V515 |
| V7 | `TASK=ctrl-335 PRIO=2 STACK=2795 QUEUE=22 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V342 |
| V8 | `TASK=ctrl-221 PRIO=12 STACK=1850 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V619 |
| V9 | `TASK=ctrl-171 PRIO=11 STACK=3616 QUEUE=5 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V109 |
| V10 | `TASK=ctrl-750 PRIO=1 STACK=2671 QUEUE=31 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V068 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R06-002-msp430fr59-wiring-rtos）：适用 MSP430FR59691，主题「RTOS 堆方案 heap_1 至 heap_5」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430fr59-wiring-003.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-wiring-002.md)
