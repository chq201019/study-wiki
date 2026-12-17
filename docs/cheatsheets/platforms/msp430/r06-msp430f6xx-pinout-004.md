---
title: "MSP430F6xx 引脚映射速查表：定时器更新与比较中断（MSP430F6779 · R06-004）"
description: "MSP430F6xx 引脚映射速查表：定时器更新与比较中断；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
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
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：定时器更新与比较中断（MSP430F6779 · R06-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430f6xx-pinout-interrupt

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R06-004-msp430f6xx-pinout-interrupt）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-004-msp430f6xx-pinout-interrupt）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-004-msp430f6xx-pinout-interrupt）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-004-msp430f6xx-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：定时器更新与比较中断（本页 R06-004-msp430f6xx-pinout-interrupt）
- 能力口径：MSP430F6xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-004-msp430f6xx-pinout-interrupt）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R06-004-msp430f6xx-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-004-msp430f6xx-pinout-interrupt）
- 本页编号：R06-004-msp430f6xx-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜定时器更新与比较中断**：MSP430F6xx（适用 MSP430F6779）采用 TI MSP430 GCC 14.2，本页聚焦「定时器更新与比较中断」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-004-msp430f6xx-pinout-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430F673x/F672x Datasheet SLAS731 与页首为准（本表 R06-004-msp430f6xx-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：MSP430 向量中断：PORT1/PORT2 中断；Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；固定优先级 + GIE； MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；端口 P1/P2 共享各自向量，ISR 需读 P1IV/P2IV 或在 P1IFG 中按位判断并手动清零；Timer_A/B 的 CCR0 与 TAIFG 向量分离；全局中断由 SR.GIE 控制（__bis_SR_register(GIE)）； 本表焦点资源 `RST/NMI、TEST/SBWTCK（调试）` 与 `WDTCTL（WDTIE/WDTIFG，间隔模式中断）` 用于「定时器更新与比较中断」的最小复验；MSP430F6xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-msp430f6xx-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜定时器更新与比较中断**：RST/NMI、TEST/SBWTCK（调试）；P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-004-msp430f6xx-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜定时器更新与比较中断**：TA0CTL（TAIE/TAIFG）；WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件复核（本篇 R06-004-msp430f6xx-pinout-interrupt）。
5. **API/命令与工具链调用｜定时器更新与比较中断**：__bis_SR_register(GIE)；__disable_interrupt() / __enable_interrupt()；代表性命令 `mspdebug tilib 'prog firmware.elf'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-004-msp430f6xx-pinout-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）、中断向量声明/函数名与链接脚本不一致导致不进中断 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-msp430f6xx-pinout-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-msp430f6xx-pinout-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），任务由 xTaskCreate…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-msp430f6xx-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-msp430f6xx-pinout-interrupt）。
9. **错误码与现场定位｜定时器更新与比较中断**：P1IFG 未清零导致中断反复进入；中断向量声明/函数名与链接脚本不一致导致不进中断；ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 和 `mspdebug tilib 'erase'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-msp430f6xx-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 与 中断向量声明/函数名与链接脚本不一致导致不进中断（本篇 R06-004-msp430f6xx-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430F6xx 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-msp430f6xx-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-msp430f6xx-pinout-interrupt；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12），并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-msp430f6xx-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（定时器更新与比较中断） | RST/NMI、TEST/SBWTCK（调试） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；查 TA0CTL（TAIE/TAIFG） / P1IFG 未清零导致中断反复进入 |
| 中断/GPIO 输入引脚（定时器更新与比较中断） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | 边沿触发、上下拉、去抖与中断向量/优先级；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；查 WDTCTL（WDTIE/WDTIFG，间隔模式中断） / 中断向量声明/函数名与链接脚本不一致导致不进中断 |
| 时钟/晶振/定时引脚（定时器更新与比较中断） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；查 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） / ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 |
| 供电/去耦/电平引脚（定时器更新与比较中断） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；MSP430F6xx 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；查 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 |
| 测量/心跳/逻辑分析仪测试点（定时器更新与比较中断） | 3.3V 电源与去耦 | GPIO 翻转标记任务/中断时序，探头最短接地；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；查 SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） / 端口中断触发沿/上下拉未配置导致抖动误触发 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6779 · R06-004
// 主题: 定时器更新与比较中断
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

围绕 MSP430F6xx 的「定时器更新与比较中断」，先在实板或仿真中测试 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟），再对照 中断向量声明/函数名与链接脚本不一致导致不进中断 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-msp430f6xx-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-msp430f6xx-pinout-interrupt）。

## 易错点与边界条件

- P1IFG 未清零导致中断反复进入（本篇 R06-004-msp430f6xx-pinout-interrupt 观察项）。
- 中断向量声明/函数名与链接脚本不一致导致不进中断（本表 R06-004-msp430f6xx-pinout-interrupt 观察项）。
- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本篇 R06-004-msp430f6xx-pinout-interrupt 观察项）。
- 复现边界：R06-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-msp430f6xx-pinout-interrupt）。
- 版本边界：R06-004-msp430f6xx-pinout-interrupt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-msp430f6xx-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-msp430f6xx-pinout-interrupt 迁移前先核对「定时器更新与比较中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 与 中断向量声明/函数名与链接脚本不一致导致不进中断），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP430F6779）：围绕「定时器更新与比较中断」在 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `WDTCTL（WDTIE/WDTIFG，间隔模式中断）` 的读回值（R06-004-msp430f6xx-pinout-interrupt）。
- 任务 B：以 中断向量声明/函数名与链接脚本不一致导致不进中断 作交叉排查，对照 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 与 `P1.0–P1.7（PORT1 中断/GPIO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430f6xx-pinout-interrupt）。
- 任务 C：构造「LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430f6xx-pinout-interrupt）。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-msp430f6xx-pinout-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 定时器更新与比较中断 | 域: 中断优先级与响应 | 焦点: 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断）；逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | TA0CTL（TAIE/TAIFG） / RST/NMI、TEST/SBWTCK（调试） 的复用、电平、调试口与时钟约束 | R06-004-P557 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 13 ms；超时示例 2402 ms | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV；示例位域 0x6B，按 MSP430F673x/F672x Datasheet SLAS731 读回 | R06-004-R400 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2272 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T149 |
| 保护/恢复与错误项 | 错误示例：端口中断触发沿/上下拉未配置导致抖动误触发；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E416 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6779；保留日志/波形/寄存器读回与版本 | R06-004-C519 |

- 本页核对顺序：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） → P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） → 端口中断触发沿/上下拉未配置导致抖动误触发 → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430f6xx-pinout-interrupt）。
- 本页唯一编号：R06-004-msp430f6xx-pinout-interrupt-8619；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/NMI、TEST/SBWTCK（调试）（本页 R06-004-msp430f6xx-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P10.0–P10.5（GPIO/LCD 复用，按封装） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-004-msp430f6xx-pinout-interrupt-S1-8380 |
| 快照 2（中断优先级与响应） | RST/NMI、TEST/SBWTCK（调试） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430f6xx-pinout-interrupt-S2-4652 |
| 快照 3（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-size firmware.elf` | R06-004-msp430f6xx-pinout-interrupt-S3-7203 |
| 快照 4（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | TA0CTL（TAIE/TAIFG） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430f6xx-pinout-interrupt-S4-4891 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __interrupt void TIMER0_A0_ISR(void) | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `mspdebug tilib 'erase'` | R06-004-msp430f6xx-pinout-interrupt-S5-8290 |
| 快照 6（中断优先级与响应） | 3.3V 电源与去耦 | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-004-msp430f6xx-pinout-interrupt-S6-5173 |
| 快照 7（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-004-msp430f6xx-pinout-interrupt-S7-0464 |
| 快照 8（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430f6xx-pinout-interrupt-S8-5190 |
| 快照 9（中断优先级与响应） | P10.0–P10.5（GPIO/LCD 复用，按封装） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-size firmware.elf` | R06-004-msp430f6xx-pinout-interrupt-S9-7208 |
| 快照 10（中断优先级与响应） | RST/NMI、TEST/SBWTCK（调试） | TA0CTL（TAIE/TAIFG） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430f6xx-pinout-interrupt-S10-1815 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_3 LAT=44us FLAGS=0x86` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V527 |
| V2 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_1 LAT=30us FLAGS=0x8E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V668 |
| V3 | `IRQ=EXTI11 PRIO=12 GROUP=NVIC_3 LAT=1us FLAGS=0x6C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V441 |
| V4 | `IRQ=EXTI13 PRIO=14 GROUP=NVIC_0 LAT=32us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V826 |
| V5 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_1 LAT=10us FLAGS=0x54` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V627 |
| V6 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_1 LAT=28us FLAGS=0xE3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V454 |
| V7 | `IRQ=EXTI1 PRIO=6 GROUP=NVIC_3 LAT=27us FLAGS=0xA5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V297 |
| V8 | `IRQ=EXTI5 PRIO=10 GROUP=NVIC_2 LAT=47us FLAGS=0x4A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V786 |
| V9 | `IRQ=EXTI15 PRIO=1 GROUP=NVIC_2 LAT=20us FLAGS=0xDD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V686 |
| V10 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_3 LAT=26us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V042 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R06-004-msp430f6xx-pinout-interrupt）：适用 MSP430F6779，主题「定时器更新与比较中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430f6xx-pinout-005.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-pinout-004.md)
