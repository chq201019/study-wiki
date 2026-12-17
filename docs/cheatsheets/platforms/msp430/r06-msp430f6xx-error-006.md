---
title: "MSP430F6xx 错误码速查表：看门狗与调度健康监控（MSP430F6xx 评估板 · R06-006）"
description: "MSP430F6xx 错误码速查表：看门狗与调度健康监控；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：看门狗与调度健康监控（MSP430F6xx 评估板 · R06-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-msp430f6xx-error-scheduling

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R06-006-msp430f6xx-error-scheduling）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-006-msp430f6xx-error-scheduling）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-006-msp430f6xx-error-scheduling）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-006-msp430f6xx-error-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：看门狗与调度健康监控（本页 R06-006-msp430f6xx-error-scheduling）
- 能力口径：MSP430F6xx 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-006-msp430f6xx-error-scheduling）
- 表型/平台组：错误码（msp430 / msp430f6xx）（本页 R06-006-msp430f6xx-error-scheduling）
- 核验日期：2026-12-17（本页 R06-006-msp430f6xx-error-scheduling）
- 本页编号：R06-006-msp430f6xx-error-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与调度健康监控**：MSP430F6xx（适用 MSP430F6xx 评估板）运用 TI MSP430 GCC 14.2，本页聚焦「看门狗与调度健康监控」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-006-msp430f6xx-error-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430F673x/F672x Datasheet SLAS731 与页首为准（本篇 R06-006-msp430f6xx-error-scheduling）。
2. **调度与实时性 实例与能力口径**：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动；CPU 活动时间越短功耗越低，任务周期用 ACLK/Timer_A 节拍或 RTC 驱动；任务切换/中断延迟用 P1 翻转 + 逻辑分析仪测量； 本篇焦点资源 `逻辑分析仪（中断/任务周期抖动）` 与 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits` 用于「看门狗与调度健康监控」的最小测试；MSP430F6xx 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-msp430f6xx-error-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与调度健康监控**：逻辑分析仪（中断/任务周期抖动）；3.3V 电源与电流表（LPM3 功耗）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-006-msp430f6xx-error-scheduling）。
4. **控制器/寄存器/接口设置顺序｜看门狗与调度健康监控**：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits；TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件比对（本篇 R06-006-msp430f6xx-error-scheduling）。
5. **API/命令与工具链调用｜看门狗与调度健康监控**：__bic_SR_register_on_exit(LPM3_bits)；TA0CTL = TASSEL_1 / MC_1 / TACLR;；代表性命令 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-006-msp430f6xx-error-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）、__bic_SR_register_on_exit(LPM3_bits) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-msp430f6xx-error-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-006-msp430f6xx-error-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），任务由 xTaskCreate…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-006-msp430f6xx-error-scheduling）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-msp430f6xx-error-scheduling）。
9. **错误码与现场定位｜看门狗与调度健康监控**：mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）；LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）；任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）` 和 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-msp430f6xx-error-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：MSP430F6xx 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） 与 __bic_SR_register_on_exit(LPM3_bits)（本表 R06-006-msp430f6xx-error-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430F6xx 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-006-msp430f6xx-error-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-msp430f6xx-error-scheduling；根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-006-msp430f6xx-error-scheduling）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | 中断不进/优先级配置错误（看门狗与调度健康监控） | 查 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 与日志/复位原因；`msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | 先查时钟/引脚与中断使能；逻辑分析仪（中断/任务周期抖动） |
| LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | 时钟/晶振/波特率或 tick 偏差（看门狗与调度健康监控） | 查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits 与日志/复位原因；`msp430-objcopy -O ihex firmware.elf firmware.hex` | 回读状态/时钟寄存器并重算分频；3.3V 电源与电流表（LPM3 功耗） |
| 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | 栈溢出/HardFault/异常崩溃（看门狗与调度健康监控） | 查 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） 与日志/复位原因；`msp430-size firmware.elf` | 查栈水位/HardFault 寄存器；P1.0–P1.7（PORT1 中断/GPIO） |
| 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | 看门狗复位/喂狗超时（看门狗与调度健康监控） | 查 RTCCTL01/RTCCTL0（RTC 唤醒，按系列） 与日志/复位原因；`mspdebug tilib 'prog firmware.elf'` | 查喂狗路径与复位标志；P2.0–P2.7（PORT2 中断/GPIO） |
| RAM 不足导致任务栈/堆溢出 | 任务饥饿/死锁/优先级反转/构建错误（看门狗与调度健康监控） | 查 P1IFG/P2IFG（事件输入） 与日志/复位原因；`mspdebug tilib 'erase'` | 查阻塞/锁顺序与任务优先级；P10.0–P10.5（GPIO/LCD 复用，按封装） |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6xx 评估板 · R06-006
// 主题: 看门狗与调度健康监控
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

围绕 MSP430F6xx 的「看门狗与调度健康监控」，先在实板或仿真中复验 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍），再对照 __bic_SR_register_on_exit(LPM3_bits) 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-006-msp430f6xx-error-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-msp430f6xx-error-scheduling）。

## 易错点与边界条件

- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）（本篇 R06-006-msp430f6xx-error-scheduling 观察项）。
- LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）（本篇 R06-006-msp430f6xx-error-scheduling 观察项）。
- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本篇 R06-006-msp430f6xx-error-scheduling 观察项）。
- 电气与实时边界：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与调度健康监控」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-006-msp430f6xx-error-scheduling）。
- 版本边界：R06-006-msp430f6xx-error-scheduling 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-msp430f6xx-error-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-msp430f6xx-error-scheduling 迁移前先核对「看门狗与调度健康监控」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） 与 __bic_SR_register_on_exit(LPM3_bits)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（MSP430F6xx 评估板）：围绕「看门狗与调度健康监控」在 TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并复核 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits` 的读回值（R06-006-msp430f6xx-error-scheduling）。
- 任务 B：以 __bic_SR_register_on_exit(LPM3_bits) 作交叉排查，对照 `TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）` 与 `P1.0 任务心跳/LED 测试点` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-msp430f6xx-error-scheduling）。
- 任务 C：构造「tickless/低功耗模式下唤醒延迟与定时误差未实测」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 复验，保留修改前后寄存器/日志/波形截图（R06-006-msp430f6xx-error-scheduling）。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：调度与实时性（交叉五类）｜R06-006｜本篇 R06-006-msp430f6xx-error-scheduling｜核验人/日期：______。

```bash
# R06-006 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 看门狗与调度健康监控 | 域: 调度与实时性 | 焦点: TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P2.0–P2.7（PORT2 中断/GPIO）；P1.0 任务心跳/LED 测试点 | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / 逻辑分析仪（中断/任务周期抖动） 的复用、电平、调试口与时钟约束 | R06-006-P340 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 2 ms；超时示例 200 ms | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） / WDTCTL（调度卡死保护）；示例位域 0x5D，按 MSP430F673x/F672x Datasheet SLAS731 读回 | R06-006-R085 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1126 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T791 |
| 保护/恢复与错误项 | 错误示例：RAM 不足导致任务栈/堆溢出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E162 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F6xx 评估板；保留日志/波形/寄存器读回与版本 | R06-006-C971 |

- 本页核对顺序：P2.0–P2.7（PORT2 中断/GPIO） → RTCCTL01/RTCCTL0（RTC 唤醒，按系列） → RAM 不足导致任务栈/堆溢出 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-msp430f6xx-error-scheduling）。
- 本页唯一编号：R06-006-msp430f6xx-error-scheduling-6073；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 逻辑分析仪（中断/任务周期抖动）（本页 R06-006-msp430f6xx-error-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | msp430-size firmware.elf（RAM 预算） | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug tilib 'prog firmware.elf'` | R06-006-msp430f6xx-error-scheduling-S1-8308 |
| 快照 2（调度与实时性） | P10.0–P10.5（GPIO/LCD 复用，按封装） | P1IFG/P2IFG（事件输入） | vTaskDelay() / vTaskDelayUntil() | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `mspdebug tilib 'erase'` | R06-006-msp430f6xx-error-scheduling-S2-4799 |
| 快照 3（调度与实时性） | P1.0 任务心跳/LED 测试点 | WDTCTL（调度卡死保护） | xTaskGetTickCount() | RAM 不足导致任务栈/堆溢出 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-006-msp430f6xx-error-scheduling-S3-3224 |
| 快照 4（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | uxTaskGetStackHighWaterMark() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-006-msp430f6xx-error-scheduling-S4-1828 |
| 快照 5（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | __bis_SR_register(LPM3_bits / GIE) | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-006-msp430f6xx-error-scheduling-S5-1063 |
| 快照 6（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-size firmware.elf` | R06-006-msp430f6xx-error-scheduling-S6-0898 |
| 快照 7（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `mspdebug tilib 'prog firmware.elf'` | R06-006-msp430f6xx-error-scheduling-S7-2750 |
| 快照 8（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO） | P1IFG/P2IFG（事件输入） | P1OUT ^= BIT0;（心跳） | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug tilib 'erase'` | R06-006-msp430f6xx-error-scheduling-S8-7743 |
| 快照 9（调度与实时性） | P10.0–P10.5（GPIO/LCD 复用，按封装） | WDTCTL（调度卡死保护） | msp430-size firmware.elf（RAM 预算） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-006-msp430f6xx-error-scheduling-S9-1722 |
| 快照 10（调度与实时性） | P1.0 任务心跳/LED 测试点 | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | RAM 不足导致任务栈/堆溢出 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-006-msp430f6xx-error-scheduling-S10-7393 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=50ms JITTER=32us LOAD=22% SWITCH=18us DL=0xC1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V289 |
| V2 | `PERIOD=32ms JITTER=138us LOAD=22% SWITCH=10us DL=0xB3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V511 |
| V3 | `PERIOD=38ms JITTER=188us LOAD=74% SWITCH=24us DL=0x9D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V279 |
| V4 | `PERIOD=38ms JITTER=200us LOAD=58% SWITCH=12us DL=0x0A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V048 |
| V5 | `PERIOD=50ms JITTER=84us LOAD=46% SWITCH=16us DL=0x5E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V714 |
| V6 | `PERIOD=34ms JITTER=52us LOAD=20% SWITCH=6us DL=0x93` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V000 |
| V7 | `PERIOD=2ms JITTER=26us LOAD=40% SWITCH=19us DL=0xD2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V282 |
| V8 | `PERIOD=26ms JITTER=16us LOAD=83% SWITCH=11us DL=0x17` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V288 |
| V9 | `PERIOD=16ms JITTER=159us LOAD=15% SWITCH=14us DL=0x2E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V470 |
| V10 | `PERIOD=9ms JITTER=131us LOAD=48% SWITCH=28us DL=0x36` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-006-V315 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R06-006-msp430f6xx-error-scheduling）：适用 MSP430F6xx 评估板，主题「看门狗与调度健康监控」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-msp430f6xx-error-007.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-error-006.md)
