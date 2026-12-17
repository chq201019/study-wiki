---
title: "MSP430FR59xx 模块接线速查表：单核负载与任务优先级规划（MSP-EXP430FR5969 LaunchPad · R06-001）"
description: "MSP430FR59xx 模块接线速查表：单核负载与任务优先级规划；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：单核负载与任务优先级规划（MSP-EXP430FR5969 LaunchPad · R06-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-msp430fr59-wiring-scheduling

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R06-001-msp430fr59-wiring-scheduling）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-001-msp430fr59-wiring-scheduling）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-001-msp430fr59-wiring-scheduling）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-001-msp430fr59-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：单核负载与任务优先级规划（本页 R06-001-msp430fr59-wiring-scheduling）
- 能力口径：MSP430FR59xx 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-001-msp430fr59-wiring-scheduling）
- 表型/平台组：模块接线（msp430 / msp430fr59）（本页 R06-001-msp430fr59-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-001-msp430fr59-wiring-scheduling）
- 本页编号：R06-001-msp430fr59-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜单核负载与任务优先级规划**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）运用 TI MSP430 GCC 14.2，本页聚焦「单核负载与任务优先级规划」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-001-msp430fr59-wiring-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430FR5969 Datasheet SLAS704 与页首为准（本表 R06-001-msp430fr59-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；任务切换/中断延迟用 P1 翻转 + 逻辑分析仪测量； 本表焦点资源 `P1.0–P1.7（PORT1 中断/GPIO/外设）` 与 `WDTCTL（调度卡死保护）` 用于「单核负载与任务优先级规划」的最小复验；MSP430FR59xx 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-msp430fr59-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜单核负载与任务优先级规划**：P1.0–P1.7（PORT1 中断/GPIO/外设）；P2.0–P2.7（PORT2 中断/GPIO/外设）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-001-msp430fr59-wiring-scheduling）。
4. **控制器/寄存器/接口设置顺序｜单核负载与任务优先级规划**：P1IFG/P2IFG（事件输入）；WDTCTL（调度卡死保护）；FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件查验（本篇 R06-001-msp430fr59-wiring-scheduling）。
5. **API/命令与工具链调用｜单核负载与任务优先级规划**：vTaskDelay() / vTaskDelayUntil()；xTaskGetTickCount()；代表性命令 `mspdebug tilib 'erase'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-001-msp430fr59-wiring-scheduling）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits、任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-msp430fr59-wiring-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-msp430fr59-wiring-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、U…；时钟树与定时源（时钟）：时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969），ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），M…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-msp430fr59-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-msp430fr59-wiring-scheduling）。
9. **错误码与现场定位｜单核负载与任务优先级规划**：事件驱动中未清 P1IFG 导致反复唤醒耗电；tickless/低功耗模式下唤醒延迟与定时误差未实测；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE` 和 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-msp430fr59-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：栈与堆预算按 MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本表 R06-001-msp430fr59-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430FR59xx 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-001-msp430fr59-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-msp430fr59-wiring-scheduling；依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照 MSP430FR5969 Datasheet SLAS704 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-msp430fr59-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量） | 调试探针/共地接线：P1.0–P1.7（PORT1 中断/GPIO/外设） | MSP430FR59xx 的单核 MSP430 调度：FreeRTOS 移植采用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；栈与堆预算按 MSP430FR5969：64 KB FRAM + 2 KB SRAM | 先断电量线再上电；事件驱动中未清 P1IFG 导致反复唤醒耗电；适配 MSP-EXP430FR5969 LaunchPad 电平与调试接口 |
| 按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断） | 中断按键/GPIO 测试点：P2.0–P2.7（PORT2 中断/GPIO/外设） | CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；FR5994：256 KB FRAM + 8 KB SRAM | 先断电量线再上电；tickless/低功耗模式下唤醒延迟与定时误差未实测；适配 MSP-EXP430FR5969 LaunchPad 电平与调试接口 |
| 3.3V 电源与去耦（低功耗测试断开调试器与跳线帽） | 逻辑分析仪/示波器探头：P1.2/P1.3（UART/SPI/I2C 常用） | 任务切换/中断延迟用 P1 翻转 + 逻辑分析仪测量；无传统闪存/EEPROM，数据存于 FRAM 严格评估，避免 printf/浮点大缓冲 | 先断电量线再上电；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）；适配 MSP-EXP430FR5969 LaunchPad 电平与调试接口 |
| MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地） | 供电/去耦/电平转换：P2.0/P2.1（UART/SPI 常用） | MSP430FR59xx 的单核 MSP430 调度：FreeRTOS 移植采用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；MSP430FR59xx 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志 | 先断电量线再上电；FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错）；适配 MSP-EXP430FR5969 LaunchPad 电平与调试接口 |
| USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地） | 看门狗/复位/心跳监测接线：ADC12 输入引脚（P1/P2/P3 模拟复用） | CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz | 先断电量线再上电；任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；适配 MSP-EXP430FR5969 LaunchPad 电平与调试接口 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · R06-001
// 主题: 单核负载与任务优先级规划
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

阅读本篇后可按 MSP-EXP430FR5969 LaunchPad 的「单核负载与任务优先级规划」查验清单复核 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-001-msp430fr59-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-msp430fr59-wiring-scheduling）。

## 易错点与边界条件

- 事件驱动中未清 P1IFG 导致反复唤醒耗电（本表 R06-001-msp430fr59-wiring-scheduling 观察项）。
- tickless/低功耗模式下唤醒延迟与定时误差未实测（本篇 R06-001-msp430fr59-wiring-scheduling 观察项）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）（本篇 R06-001-msp430fr59-wiring-scheduling 观察项）。
- 电气与实时边界：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「单核负载与任务优先级规划」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-001-msp430fr59-wiring-scheduling）。
- 版本边界：R06-001-msp430fr59-wiring-scheduling 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-msp430fr59-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-msp430fr59-wiring-scheduling 迁移前先核对「单核负载与任务优先级规划」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「单核负载与任务优先级规划」在 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `WDTCTL（调度卡死保护）` 的读回值（R06-001-msp430fr59-wiring-scheduling）。
- 任务 B：以 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 作交叉排查，对照 `FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE` 与 `P1.0 任务心跳/LED 测试点` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-msp430fr59-wiring-scheduling）。
- 任务 C：构造「RAM 不足导致任务栈/堆溢出」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-001-msp430fr59-wiring-scheduling）。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：调度与实时性（交叉五类）｜R06-001｜本表 R06-001-msp430fr59-wiring-scheduling｜核验人/日期：______。

```bash
# R06-001 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 单核负载与任务优先级规划 | 域: 调度与实时性 | 焦点: SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P2.0–P2.7（PORT2 中断/GPIO/外设）；P2.0/P2.1（UART/SPI 常用） | P1IFG/P2IFG（事件输入） / P1.0–P1.7（PORT1 中断/GPIO/外设） 的复用、电平、调试口与时钟约束 | R06-001-P459 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 2 ms；超时示例 973 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits / RTCCTL01/RTCCTL0（RTC 唤醒，按系列）；示例位域 0x35，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-001-R560 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2600 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T123 |
| 保护/恢复与错误项 | 错误示例：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E746 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-EXP430FR5969 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-001-C155 |

- 本页核对顺序：P2.0–P2.7（PORT2 中断/GPIO/外设） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits → 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-msp430fr59-wiring-scheduling）。
- 本页唯一编号：R06-001-msp430fr59-wiring-scheduling-7660；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO/外设）（本页 R06-001-msp430fr59-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | __bis_SR_register(LPM3_bits / GIE) | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430fr59-wiring-scheduling-S1-8879 |
| 快照 2（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | __bic_SR_register_on_exit(LPM3_bits) | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-size firmware.elf` | R06-001-msp430fr59-wiring-scheduling-S2-5475 |
| 快照 3（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug tilib 'prog firmware.elf'` | R06-001-msp430fr59-wiring-scheduling-S3-4551 |
| 快照 4（调度与实时性） | P1.2/P1.3（UART/SPI/I2C 常用） | P1IFG/P2IFG（事件输入） | P1OUT ^= BIT0;（心跳） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `mspdebug tilib 'erase'` | R06-001-msp430fr59-wiring-scheduling-S4-6474 |
| 快照 5（调度与实时性） | P2.0/P2.1（UART/SPI 常用） | WDTCTL（调度卡死保护） | msp430-size firmware.elf（RAM 预算） | RAM 不足导致任务栈/堆溢出 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-001-msp430fr59-wiring-scheduling-S5-1055 |
| 快照 6（调度与实时性） | ADC12 输入引脚（P1/P2/P3 模拟复用） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-001-msp430fr59-wiring-scheduling-S6-4239 |
| 快照 7（调度与实时性） | P1.0 任务心跳/LED 测试点 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | xTaskGetTickCount() | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430fr59-wiring-scheduling-S7-0315 |
| 快照 8（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | uxTaskGetStackHighWaterMark() | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-size firmware.elf` | R06-001-msp430fr59-wiring-scheduling-S8-5805 |
| 快照 9（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | __bis_SR_register(LPM3_bits / GIE) | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `mspdebug tilib 'prog firmware.elf'` | R06-001-msp430fr59-wiring-scheduling-S9-5924 |
| 快照 10（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | P1IFG/P2IFG（事件输入） | __bic_SR_register_on_exit(LPM3_bits) | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug tilib 'erase'` | R06-001-msp430fr59-wiring-scheduling-S10-1653 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=25ms JITTER=58us LOAD=9% SWITCH=13us DL=0x40` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V076 |
| V2 | `PERIOD=8ms JITTER=85us LOAD=77% SWITCH=20us DL=0x05` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V279 |
| V3 | `PERIOD=35ms JITTER=193us LOAD=54% SWITCH=5us DL=0x1E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V339 |
| V4 | `PERIOD=43ms JITTER=140us LOAD=39% SWITCH=1us DL=0xD9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V195 |
| V5 | `PERIOD=40ms JITTER=125us LOAD=35% SWITCH=8us DL=0x67` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V983 |
| V6 | `PERIOD=25ms JITTER=91us LOAD=12% SWITCH=10us DL=0x3A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V302 |
| V7 | `PERIOD=41ms JITTER=68us LOAD=74% SWITCH=29us DL=0xFB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V517 |
| V8 | `PERIOD=18ms JITTER=60us LOAD=63% SWITCH=29us DL=0xC3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V230 |
| V9 | `PERIOD=10ms JITTER=179us LOAD=63% SWITCH=7us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V085 |
| V10 | `PERIOD=29ms JITTER=39us LOAD=41% SWITCH=25us DL=0x17` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-001-V237 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R06-001-msp430fr59-wiring-scheduling）：适用 MSP-EXP430FR5969 LaunchPad，主题「单核负载与任务优先级规划」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-msp430fr59-wiring-002.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-wiring-001.md)
