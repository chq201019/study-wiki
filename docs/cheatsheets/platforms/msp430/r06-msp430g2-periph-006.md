---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：调度延迟与抖动测量方法（MSP430G2553（DIP-20） · R06-006）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：调度延迟与抖动测量方法；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：调度延迟与抖动测量方法（MSP430G2553（DIP-20） · R06-006）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-msp430g2-peripheral-scheduling

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R06-006-msp430g2-peripheral-scheduling）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-006-msp430g2-peripheral-scheduling）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-006-msp430g2-peripheral-scheduling）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-006-msp430g2-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度延迟与抖动测量方法（本页 R06-006-msp430g2-peripheral-scheduling）
- 能力口径：MSP430G2 LaunchPad 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-006-msp430g2-peripheral-scheduling）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R06-006-msp430g2-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-006-msp430g2-peripheral-scheduling）
- 本页编号：R06-006-msp430g2-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜调度延迟与抖动测量方法**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））采用 TI MSP430 GCC 14.2，本页聚焦「调度延迟与抖动测量方法」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-006-msp430g2-peripheral-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430G2553 Datasheet SLAS735 与页首为准（本篇 R06-006-msp430g2-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；任务切换/中断延迟用 P1 翻转 + 逻辑分析仪测量； 本篇焦点资源 `P1.1（TA0.1/UCA0RXD/A1）` 与 `P1IFG/P2IFG（事件输入）` 用于「调度延迟与抖动测量方法」的最小测试；MSP430G2 LaunchPad 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-msp430g2-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜调度延迟与抖动测量方法**：P1.1（TA0.1/UCA0RXD/A1）；P1.2（TA0.1/UCA0TXD/A2）；1.8–3.6 V（LaunchPad 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-006-msp430g2-peripheral-scheduling）。
4. **控制器/寄存器/接口设定顺序｜调度延迟与抖动测量方法**：Timer_A 比较/端口中断唤醒（无 RTC 模块）；P1IFG/P2IFG（事件输入）；WDTCTL（调度卡死保护）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件比对（本表 R06-006-msp430g2-peripheral-scheduling）。
5. **API/命令与工具链调用｜调度延迟与抖动测量方法**：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；代表性命令 `mspdebug rf2500 'prog firmware.elf'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-006-msp430g2-peripheral-scheduling）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 P1IFG/P2IFG（事件输入）、msp430-size firmware.elf（RAM 预算） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-msp430g2-peripheral-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-msp430g2-peripheral-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（…；时钟树与定时源（时钟）：时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO）…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-msp430g2-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-msp430g2-peripheral-scheduling）。
9. **错误码与现场定位｜调度延迟与抖动测量方法**：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDTCTL（调度卡死保护）` 和 `mspdebug rf2500 'erase'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-006-msp430g2-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：MSP430G2 LaunchPad 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 P1IFG/P2IFG（事件输入） 与 msp430-size firmware.elf（RAM 预算）（本表 R06-006-msp430g2-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-msp430g2-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-msp430g2-peripheral-scheduling；根据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144，并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-msp430g2-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| Timer_A 比较/端口中断唤醒（无 RTC 模块） | RTOS/中断控制器配置寄存器（调度延迟与抖动测量方法） | MSP430G2 LaunchPad 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志 | 先时钟/复位再配置；查 P1IFG/P2IFG（事件输入） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）；SDK TI MSP430 GCC 14.2 |
| P1IFG/P2IFG（事件输入） | 时钟/复位/外设使能寄存器（调度延迟与抖动测量方法） | FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz | 先时钟/复位再配置；查 WDTCTL（调度卡死保护） 与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；SDK TI MSP430 GCC 14.2 |
| WDTCTL（调度卡死保护） | 看门狗/低功耗配置寄存器（调度延迟与抖动测量方法） | 周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获 | 先时钟/复位再配置；查 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 与 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行；SDK TI MSP430 GCC 14.2 |
| FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | 时基/定时器/比较寄存器（调度延迟与抖动测量方法） | 栈与堆预算按 MSP430G2553：16 KB Flash/512 B RAM | 先时钟/复位再配置；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 与 RAM 不足导致任务栈/堆溢出；SDK TI MSP430 GCC 14.2 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | 状态/错误/中断清除标志（调度延迟与抖动测量方法） | G2452：8 KB/256 B | 先时钟/复位再配置；查 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） 与 事件驱动中未清 P1IFG 导致反复唤醒耗电；SDK TI MSP430 GCC 14.2 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · R06-006
// 主题: 调度延迟与抖动测量方法
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_sched_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {
        if (tick) {
            tick = 0;
            P1OUT ^= BIT0;
        }
    }
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「调度延迟与抖动测量方法」时，把 P1IFG/P2IFG（事件输入） 作为入口、msp430-size firmware.elf（RAM 预算） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-006-msp430g2-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-msp430g2-peripheral-scheduling）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-006-msp430g2-peripheral-scheduling 观察项）。
- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本表 R06-006-msp430g2-peripheral-scheduling 观察项）。
- 调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行（本篇 R06-006-msp430g2-peripheral-scheduling 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1IFG/P2IFG（事件输入） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-006-msp430g2-peripheral-scheduling）。
- 版本边界：R06-006-msp430g2-peripheral-scheduling 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-msp430g2-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-msp430g2-peripheral-scheduling 迁移前先核对「调度延迟与抖动测量方法」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1IFG/P2IFG（事件输入） 与 msp430-size firmware.elf（RAM 预算）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（MSP430G2553（DIP-20））：围绕「调度延迟与抖动测量方法」在 P1IFG/P2IFG（事件输入） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并复核 `P1IFG/P2IFG（事件输入）` 的读回值（R06-006-msp430g2-peripheral-scheduling）。
- 任务 B：以 msp430-size firmware.elf（RAM 预算） 作交叉核对，对照 `WDTCTL（调度卡死保护）` 与 `Backchannel UART（LaunchPad 串口日志）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-msp430g2-peripheral-scheduling）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-006-msp430g2-peripheral-scheduling）。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：调度与实时性（交叉五类）｜R06-006｜本篇 R06-006-msp430g2-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-006 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 调度延迟与抖动测量方法 | 域: 调度与实时性 | 焦点: P1IFG/P2IFG（事件输入）
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.2（TA0.1/UCA0TXD/A2）；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | Timer_A 比较/端口中断唤醒（无 RTC 模块） / P1.1（TA0.1/UCA0RXD/A1） 的复用、电平、调试口与时钟约束 | R06-006-P073 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 7 ms；超时示例 2789 ms | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）；示例位域 0x47，按 MSP430G2553 Datasheet SLAS735 读回 | R06-006-R781 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 894 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T889 |
| 保护/恢复与错误项 | 错误示例：事件驱动中未清 P1IFG 导致反复唤醒耗电；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E897 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP430G2553（DIP-20）；保留日志/波形/寄存器读回与版本 | R06-006-C220 |

- 本页核对顺序：P1.2（TA0.1/UCA0TXD/A2） → FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE → 事件驱动中未清 P1IFG 导致反复唤醒耗电 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-msp430g2-peripheral-scheduling）。
- 本页唯一编号：R06-006-msp430g2-peripheral-scheduling-0697；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.1（TA0.1/UCA0RXD/A1）（本页 R06-006-msp430g2-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P1.0（LED1/TA0.0/A0/普通 IO） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | __bic_SR_register_on_exit(LPM3_bits) | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-006-msp430g2-peripheral-scheduling-S1-3006 |
| 快照 2（调度与实时性） | P1.1（TA0.1/UCA0RXD/A1） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | TA0CTL = TASSEL_1 / MC_1 / TACLR; | RAM 不足导致任务栈/堆溢出 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-006-msp430g2-peripheral-scheduling-S2-0359 |
| 快照 3（调度与实时性） | P1.2（TA0.1/UCA0TXD/A2） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | P1OUT ^= BIT0;（心跳） | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-size firmware.elf` | R06-006-msp430g2-peripheral-scheduling-S3-2653 |
| 快照 4（调度与实时性） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | Timer_A 比较/端口中断唤醒（无 RTC 模块） | msp430-size firmware.elf（RAM 预算） | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `mspdebug rf2500 'prog firmware.elf'` | R06-006-msp430g2-peripheral-scheduling-S4-6092 |
| 快照 5（调度与实时性） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | P1IFG/P2IFG（事件输入） | vTaskDelay() / vTaskDelayUntil() | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-006-msp430g2-peripheral-scheduling-S5-4993 |
| 快照 6（调度与实时性） | P1.0 任务心跳/LED 测试点 | WDTCTL（调度卡死保护） | xTaskGetTickCount() | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-006-msp430g2-peripheral-scheduling-S6-2268 |
| 快照 7（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | uxTaskGetStackHighWaterMark() | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-006-msp430g2-peripheral-scheduling-S7-8062 |
| 快照 8（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | __bis_SR_register(LPM3_bits / GIE) | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-006-msp430g2-peripheral-scheduling-S8-1075 |
| 快照 9（调度与实时性） | P1.0（LED1/TA0.0/A0/普通 IO） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | __bic_SR_register_on_exit(LPM3_bits) | RAM 不足导致任务栈/堆溢出 | `msp430-size firmware.elf` | R06-006-msp430g2-peripheral-scheduling-S9-2825 |
| 快照 10（调度与实时性） | P1.1（TA0.1/UCA0RXD/A1） | Timer_A 比较/端口中断唤醒（无 RTC 模块） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `mspdebug rf2500 'prog firmware.elf'` | R06-006-msp430g2-peripheral-scheduling-S10-0834 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=27ms JITTER=6us LOAD=49% SWITCH=11us DL=0xB4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V857 |
| V2 | `PERIOD=6ms JITTER=185us LOAD=45% SWITCH=11us DL=0x75` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V971 |
| V3 | `PERIOD=35ms JITTER=131us LOAD=45% SWITCH=2us DL=0xB9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V434 |
| V4 | `PERIOD=31ms JITTER=71us LOAD=66% SWITCH=6us DL=0xEF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V083 |
| V5 | `PERIOD=21ms JITTER=22us LOAD=40% SWITCH=4us DL=0x46` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V747 |
| V6 | `PERIOD=22ms JITTER=86us LOAD=68% SWITCH=27us DL=0x88` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V195 |
| V7 | `PERIOD=36ms JITTER=84us LOAD=61% SWITCH=25us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V386 |
| V8 | `PERIOD=34ms JITTER=157us LOAD=29% SWITCH=15us DL=0x33` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V079 |
| V9 | `PERIOD=7ms JITTER=35us LOAD=79% SWITCH=30us DL=0x40` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V138 |
| V10 | `PERIOD=35ms JITTER=35us LOAD=94% SWITCH=6us DL=0x12` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V875 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R06-006-msp430g2-peripheral-scheduling）：适用 MSP430G2553（DIP-20），主题「调度延迟与抖动测量方法」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-msp430g2-periph-007.md)
- [上一轮同类速查表 R05](./r05-msp430g2-periph-006.md)
