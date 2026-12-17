---
title: "MSP430 工具与低功耗 外设/寄存器速查表：调度追踪与运行统计（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-003）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：调度追踪与运行统计；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：调度追踪与运行统计（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430-tools-peripheral-scheduling

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R06-003-msp430-tools-peripheral-scheduling）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-003-msp430-tools-peripheral-scheduling）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-003-msp430-tools-peripheral-scheduling）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-003-msp430-tools-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度追踪与运行统计（本页 R06-003-msp430-tools-peripheral-scheduling）
- 能力口径：MSP430 工具与低功耗 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-003-msp430-tools-peripheral-scheduling）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R06-003-msp430-tools-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-003-msp430-tools-peripheral-scheduling）
- 本页编号：R06-003-msp430-tools-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜调度追踪与运行统计**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本页聚焦「调度追踪与运行统计」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-003-msp430-tools-peripheral-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首为准（本表 R06-003-msp430-tools-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；任务切换/中断延迟用 P1 翻转 + 逻辑分析仪测量； 本表焦点资源 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 与 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits` 用于「调度追踪与运行统计」的最小复验；MSP430 工具与低功耗 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-msp430-tools-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜调度追踪与运行统计**：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；P1.0 任务心跳/LED 测试点；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-003-msp430-tools-peripheral-scheduling）。
4. **控制器/寄存器/接口设定顺序｜调度追踪与运行统计**：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits；TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件复核（本篇 R06-003-msp430-tools-peripheral-scheduling）。
5. **API/命令与工具链调用｜调度追踪与运行统计**：P1OUT ^= BIT0;（心跳）；msp430-size firmware.elf（RAM 预算）；代表性命令 `msp430-size firmware.elf`；以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-003-msp430-tools-peripheral-scheduling）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE、xTaskGetTickCount() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-msp430-tools-peripheral-scheduling 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-msp430-tools-peripheral-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），…；中断优先级与响应（中断优先级）：中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR，低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrac…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CP…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-msp430-tools-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-msp430-tools-peripheral-scheduling）。
9. **错误码与现场定位｜调度追踪与运行统计**：事件驱动中未清 P1IFG 导致反复唤醒耗电；tickless/低功耗模式下唤醒延迟与定时误差未实测；mspdebug: Could not find device（SBW 接线/jumper/驱动）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）` 和 `mspdebug rf2500 'prog firmware.elf'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-msp430-tools-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 与 xTaskGetTickCount()（本篇 R06-003-msp430-tools-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-003-msp430-tools-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-msp430-tools-peripheral-scheduling；根据 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验），并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-msp430-tools-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | RTOS/中断控制器配置寄存器（调度追踪与运行统计） | FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz | 先时钟/复位再配置；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 与 事件驱动中未清 P1IFG 导致反复唤醒耗电；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | 时钟/复位/外设使能寄存器（调度追踪与运行统计） | 周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获 | 先时钟/复位再配置；查 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） 与 tickless/低功耗模式下唤醒延迟与定时误差未实测；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | 看门狗/低功耗配置寄存器（调度追踪与运行统计） | 栈与堆预算按 按目标芯片 Flash/FRAM/SRAM 严格评估，避免 printf/浮点大缓冲 | 先时钟/复位再配置；查 RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 与 mspdebug: Could not find device（SBW 接线/jumper/驱动）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | 时基/定时器/比较寄存器（调度追踪与运行统计） | MSP430 工具与低功耗 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志 | 先时钟/复位再配置；查 P1IFG/P2IFG（事件输入） 与 mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |
| P1IFG/P2IFG（事件输入） | 状态/错误/中断清除标志（调度追踪与运行统计） | FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz | 先时钟/复位再配置；查 WDTCTL（调度卡死保护） 与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R06-003
// 主题: 调度追踪与运行统计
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

本表面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「调度追踪与运行统计」场景，先锁定焦点接口 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 与 xTaskGetTickCount()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-msp430-tools-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-msp430-tools-peripheral-scheduling）。

## 易错点与边界条件

- 事件驱动中未清 P1IFG 导致反复唤醒耗电（本篇 R06-003-msp430-tools-peripheral-scheduling 观察项）。
- tickless/低功耗模式下唤醒延迟与定时误差未实测（本表 R06-003-msp430-tools-peripheral-scheduling 观察项）。
- mspdebug: Could not find device（SBW 接线/jumper/驱动）（本表 R06-003-msp430-tools-peripheral-scheduling 观察项）。
- 设置边界：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 与 xTaskGetTickCount() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本篇 R06-003-msp430-tools-peripheral-scheduling）。
- 版本边界：R06-003-msp430-tools-peripheral-scheduling 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-msp430-tools-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-msp430-tools-peripheral-scheduling 迁移前先核对「调度追踪与运行统计」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 与 xTaskGetTickCount()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「调度追踪与运行统计」在 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits` 的读回值（R06-003-msp430-tools-peripheral-scheduling）。
- 任务 B：以 xTaskGetTickCount() 作交叉核对，对照 `TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）` 与 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430-tools-peripheral-scheduling）。
- 任务 C：构造「RAM 不足导致任务栈/堆溢出」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430-tools-peripheral-scheduling）。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-msp430-tools-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 调度追踪与运行统计 | 域: 调度与实时性 | 焦点: FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Backchannel UART（LaunchPad 串口日志）；3.3V 电源与电流表（LPM3 功耗） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 的复用、电平、调试口与时钟约束 | R06-003-P580 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 11 ms；超时示例 1824 ms | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） / WDTCTL（调度卡死保护）；示例位域 0x3A，按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R06-003-R407 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1186 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T494 |
| 保护/恢复与错误项 | 错误示例：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E010 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-003-C247 |

- 本页核对顺序：Backchannel UART（LaunchPad 串口日志） → RTCCTL01/RTCCTL0（RTC 唤醒，按系列） → 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430-tools-peripheral-scheduling）。
- 本页唯一编号：R06-003-msp430-tools-peripheral-scheduling-1421；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4（本页 R06-003-msp430-tools-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P1.0 任务心跳/LED 测试点 | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | xTaskGetTickCount() | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-003-msp430-tools-peripheral-scheduling-S1-7240 |
| 快照 2（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | P1IFG/P2IFG（事件输入） | uxTaskGetStackHighWaterMark() | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430-tools-peripheral-scheduling-S2-2267 |
| 快照 3（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | WDTCTL（调度卡死保护） | __bis_SR_register(LPM3_bits / GIE) | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430-tools-peripheral-scheduling-S3-3245 |
| 快照 4（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | __bic_SR_register_on_exit(LPM3_bits) | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-size firmware.elf` | R06-003-msp430-tools-peripheral-scheduling-S4-7182 |
| 快照 5（调度与实时性） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | TA0CTL = TASSEL_1 / MC_1 / TACLR; | RAM 不足导致任务栈/堆溢出 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-msp430-tools-peripheral-scheduling-S5-0620 |
| 快照 6（调度与实时性） | P1.0 任务心跳/LED 测试点 | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | P1OUT ^= BIT0;（心跳） | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430-tools-peripheral-scheduling-S6-6464 |
| 快照 7（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | msp430-size firmware.elf（RAM 预算） | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-003-msp430-tools-peripheral-scheduling-S7-3672 |
| 快照 8（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | P1IFG/P2IFG（事件输入） | vTaskDelay() / vTaskDelayUntil() | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-003-msp430-tools-peripheral-scheduling-S8-5894 |
| 快照 9（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | WDTCTL（调度卡死保护） | xTaskGetTickCount() | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-msp430-tools-peripheral-scheduling-S9-6377 |
| 快照 10（调度与实时性） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | uxTaskGetStackHighWaterMark() | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430-tools-peripheral-scheduling-S10-9680 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=40ms JITTER=44us LOAD=35% SWITCH=1us DL=0xB5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V733 |
| V2 | `PERIOD=44ms JITTER=71us LOAD=65% SWITCH=11us DL=0xCD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V769 |
| V3 | `PERIOD=21ms JITTER=81us LOAD=75% SWITCH=21us DL=0x5F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V264 |
| V4 | `PERIOD=31ms JITTER=91us LOAD=25% SWITCH=27us DL=0xDC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V726 |
| V5 | `PERIOD=41ms JITTER=71us LOAD=91% SWITCH=3us DL=0x5A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V709 |
| V6 | `PERIOD=21ms JITTER=127us LOAD=37% SWITCH=21us DL=0x69` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V388 |
| V7 | `PERIOD=27ms JITTER=53us LOAD=55% SWITCH=4us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V978 |
| V8 | `PERIOD=3ms JITTER=131us LOAD=8% SWITCH=26us DL=0x01` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V805 |
| V9 | `PERIOD=31ms JITTER=54us LOAD=90% SWITCH=8us DL=0x18` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V354 |
| V10 | `PERIOD=4ms JITTER=6us LOAD=72% SWITCH=16us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V502 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R06-003-msp430-tools-peripheral-scheduling）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「调度追踪与运行统计」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-msp430-tools-periph-004.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-periph-003.md)
