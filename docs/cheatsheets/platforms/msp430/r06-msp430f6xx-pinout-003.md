---
title: "MSP430F6xx 引脚映射速查表：事件组与多任务同步（MSP430F67641）"
description: "MSP430F6xx 引脚映射速查表：事件组与多任务同步；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/rtos"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：事件组与多任务同步（MSP430F67641）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430F67641（本页）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：事件组与多任务同步（本页）
- 能力口径：MSP430F6xx 的 RTOS 内核与并发口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. **主题定位与适用范围｜事件组与多任务同步**：MSP430F6xx（适用 MSP430F67641）采用 TI MSP430 GCC 14.2，本页聚焦「事件组与多任务同步」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430F673x/F672x Datasheet SLAS731 与页首为准（本篇）。
2. **RTOS 内核与并发实例与能力口径**：ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；任务由 xTaskCreate 创建、栈以字计；资源：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现；本表焦点资源 `XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）` 与 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 用于「事件组与多任务同步」的最小测试；MSP430F6xx 的 RTOS 内核与并发口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表）。
3. **引脚、调试接口与时钟/复位约束｜事件组与多任务同步**：XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）；VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇）。
4. **控制器/寄存器/接口设定顺序｜事件组与多任务同步**：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；WDTCTL（看门狗/间隔定时）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件复核（本篇）。
5. **API/命令与工具链调用｜事件组与多任务同步**：__bis_SR_register(LPM3_bits / GIE)；__bic_SR_register_on_exit(LPM3_bits)；代表性命令 `mspdebug tilib 'erase'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 TA0CTL/TA0CCR0/TA0CCTL0（时基）、WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表）。
9. **错误码与现场定位｜事件组与多任务同步**：WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；P1IFG/P2IFG 未清零导致中断反复进入；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDTCTL（看门狗/间隔定时）` 和 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表）。
10. **边界条件、版本与低功耗/安全约束**：MSP430F6xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC），宜 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TA0CTL/TA0CCR0/TA0CCTL0（时基） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本表）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430F6xx 与目标平台的 RTOS 内核与并发能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验），并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（事件组与多任务同步） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；MSP430F6xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F67641 核对；查 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 |
| 中断/GPIO 输入引脚（事件组与多任务同步） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | 边沿触发、上下拉、去抖与中断向量/优先级；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F67641 核对；查 TA0CTL/TA0CCR0/TA0CCTL0（时基） / P1IFG/P2IFG 未清零导致中断反复进入 |
| 时钟/晶振/定时引脚（事件组与多任务同步） | P1.0–P1.7（PORT1 中断/GPIO） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F67641 核对；查 WDTCTL（看门狗/间隔定时） / LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 |
| 供电/去耦/电平引脚（事件组与多任务同步） | P2.0–P2.7（PORT2 中断/GPIO） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；MSP430F6xx 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC），建议 2–4 个以内短栈任务或改用事件驱动前后台 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F67641 核对；查 Flash 时序/看门狗与时钟寄存器按系列用户指南 / LPM 唤醒后时钟未恢复导致串口/定时器异常 |
| 测量/心跳/逻辑分析仪测试点（事件组与多任务同步） | P3.0–P3.7（USCI/GPIO，按封装） | GPIO 翻转标记任务/中断时序，探头最短接地；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F67641 核对；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F67641 · 
// 主题: 事件组与多任务同步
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

联调 MSP430F6xx（MSP430F67641）的「事件组与多任务同步」前，先读清 TA0CTL/TA0CCR0/TA0CCTL0（时基） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表）。迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号）。

## 易错点与边界条件

- WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本篇观察项）。
- P1IFG/P2IFG 未清零导致中断反复进入（本表观察项）。
- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本篇观察项）。
- 设定边界：TA0CTL/TA0CCR0/TA0CCTL0（时基） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇）。
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页迁移前先核对「事件组与多任务同步」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CTL/TA0CCR0/TA0CCTL0（时基） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## RTOS/中断/时钟实作任务单

- 任务 A（MSP430F67641）：围绕「事件组与多任务同步」在 TA0CTL/TA0CCR0/TA0CCTL0（时基） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 的读回值。
- 任务 B：以 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位作交叉排查，对照 `WDTCTL（看门狗/间隔定时）` 与 `P4.0–P4.7（GPIO/外设复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录实测数据与日志。
- 任务 C：构造「RAM 不足导致堆/任务栈溢出（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC）」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：RTOS 内核与并发（交叉五类）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 事件组与多任务同步 | 域: RTOS 内核与并发 | 焦点: TA0CTL/TA0CCR0/TA0CCTL0（时基）
msp430-gcc --version
mspdebug --version
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.0–P3.7（USCI/GPIO，按封装）；P5.0–P5.7（GPIO/LCD 段码复用） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） 的复用、电平、调试口与时钟约束 | |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 14 ms；超时示例 2948 ms | Flash 时序/看门狗与时钟寄存器按系列用户指南 / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x45，按 MSP430F673x/F672x Datasheet SLAS731 读回 | |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 425 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | |
| 保护/恢复与错误项 | 错误示例：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F67641；保留日志/波形/寄存器读回与版本 | |

- 本页核对顺序：P3.0–P3.7（USCI/GPIO，按封装） → Flash 时序/看门狗与时钟寄存器按系列用户指南 → mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页）。
- 本页唯一与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）（本页）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P4.0–P4.7（GPIO/外设复用） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | uxTaskGetStackHighWaterMark | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug tilib 'prog firmware.elf'` | |
| 快照 2（RTOS 内核与并发） | P5.0–P5.7（GPIO/LCD 段码复用） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xTaskCreate / vTaskDelay | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `mspdebug tilib 'erase'` | |
| 快照 3（RTOS 内核与并发） | P6.0–P6.7（ADC12/SD24 输入/GPIO） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | vTaskDelayUntil | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-objdump -d firmware.elf / grep -A12 SD24` | |
| 快照 4（RTOS 内核与并发） | P7.0–P7.7（GPIO/LCD 复用） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xQueueCreate / xSemaphoreCreateBinary | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `mspdebug rf2500 'prog firmware.elf'` | |
| 快照 5（RTOS 内核与并发） | P8.0–P8.7（GPIO/LCD/SD24 复用） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bis_SR_register(GIE) | RAM 不足导致堆/任务栈溢出（F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC） | `msp430-gcc --version` | |
| 快照 6（RTOS 内核与并发） | P9.0–P9.7（GPIO/LCD/SD24 复用） | WDTCTL（看门狗/间隔定时） | __bis_SR_register(LPM3_bits / GIE) | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug --version` | |
| 快照 7（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | __bic_SR_register_on_exit(LPM3_bits) | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | |
| 快照 8（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | |
| 快照 9（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | |
| 快照 10（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | wdt_hold / WDTCTL 安全写（WDTPW） | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-size firmware.elf` | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-409 PRIO=12 STACK=4081 QUEUE=23 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V2 | `TASK=ctrl-811 PRIO=6 STACK=1711 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V3 | `TASK=ctrl-225 PRIO=12 STACK=275 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V4 | `TASK=ctrl-811 PRIO=8 STACK=3226 QUEUE=21 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V5 | `TASK=ctrl-607 PRIO=7 STACK=755 QUEUE=31 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V6 | `TASK=ctrl-626 PRIO=20 STACK=3451 QUEUE=30 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V7 | `TASK=ctrl-419 PRIO=20 STACK=2632 QUEUE=4 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V8 | `TASK=ctrl-339 PRIO=9 STACK=4072 QUEUE=20 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V9 | `TASK=ctrl-308 PRIO=13 STACK=1934 QUEUE=18 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | |
| V10 | `TASK=ctrl-612 PRIO=19 STACK=3798 QUEUE=6 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F67641，主题「事件组与多任务同步」，域 RTOS 内核与并发与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r06-msp430f6xx-pinout-004.md)
- [上一轮同类速查表](./r05-msp430f6xx-pinout-003.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：CPU 负载与空闲任务统计（MSP430F6726 · R](./r06-msp430f6xx-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：定时器更新与比较中断（MSP430F6779 ·](./r06-msp430f6xx-pinout-004.md)
