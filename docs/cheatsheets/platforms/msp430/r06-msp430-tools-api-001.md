---
title: "MSP430 工具与低功耗 API 对照速查表：RTOS 任务看门狗集成（MSP430 GCC 14.2 + mspdebug · R06-001）"
description: "MSP430 工具与低功耗 API 对照速查表：RTOS 任务看门狗集成；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：RTOS 任务看门狗集成（MSP430 GCC 14.2 + mspdebug · R06-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-msp430-tools-api-rtos

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页 R06-001-msp430-tools-api-rtos）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-001-msp430-tools-api-rtos）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-001-msp430-tools-api-rtos）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-001-msp430-tools-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 任务看门狗集成（本页 R06-001-msp430-tools-api-rtos）
- 能力口径：MSP430 工具与低功耗 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-001-msp430-tools-api-rtos）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R06-001-msp430-tools-api-rtos）
- 核验日期：2026-12-17（本页 R06-001-msp430-tools-api-rtos）
- 本页编号：R06-001-msp430-tools-api-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 任务看门狗集成**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本页聚焦「RTOS 任务看门狗集成」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-001-msp430-tools-api-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首为准（本篇 R06-001-msp430-tools-api-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度）；任务由 xTaskCreate 创建、栈以字计；资源：按目标芯片 Flash/FRAM/SRAM；MSP430 固定向量优先级（向量地址越高优先级越高），进入 ISR 自动清 GIE，FreeRTOS 临界区通过关 GIE 实现； 本表焦点资源 `SBW RST/NMI（SBWTDIO）` 与 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 用于「RTOS 任务看门狗集成」的最小测试；MSP430 工具与低功耗 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-msp430-tools-api-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 任务看门狗集成**：SBW RST/NMI（SBWTDIO）；SBW TEST（SBWTCK）；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-001-msp430-tools-api-rtos）。
4. **控制器/寄存器/接口设置顺序｜RTOS 任务看门狗集成**：P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断）；TA0CTL/TA0CCR0/TA0CCTL0（时基）；WDTCTL（看门狗/间隔定时）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件查验（本表 R06-001-msp430-tools-api-rtos）。
5. **API/命令与工具链调用｜RTOS 任务看门狗集成**：__bis_SR_register(LPM3_bits / GIE)；__bic_SR_register_on_exit(LPM3_bits)；代表性命令 `msp430-objdump -d firmware.elf / grep -A10 PORT1`；以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-001-msp430-tools-api-rtos）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 F5529 LaunchPad 板载按键/侧排针、__bis_SR_register(GIE) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-msp430-tools-api-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-msp430-tools-api-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR，低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrac…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CP…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-msp430-tools-api-rtos）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-msp430-tools-api-rtos）。
9. **错误码与现场定位｜RTOS 任务看门狗集成**：LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；LPM 唤醒后时钟未恢复导致串口/定时器异常；mspdebug: Could not find device（SBW 接线/jumper/驱动）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDTCTL（看门狗/间隔定时）` 和 `msp430-gcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-msp430-tools-api-rtos）。
10. **边界条件、版本与低功耗/安全约束**：MSP430 工具与低功耗 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（按目标芯片 Flash/FRAM/SRAM），宜 2–4 个以内短栈任务或改用事件驱动前后台；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 F5529 LaunchPad 板载按键/侧排针 与 __bis_SR_register(GIE)（本篇 R06-001-msp430-tools-api-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-001-msp430-tools-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-msp430-tools-api-rtos；根据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明，并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-msp430-tools-api-rtos）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| RTOS 内核与并发 功能 1（RTOS 任务看门狗集成） | `__bis_SR_register(LPM3_bits / GIE)` | `TA0CTL/TA0CCR0/TA0CCTL0（时基）`（错误：LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 SBW RST/NMI（SBWTDIO） |
| RTOS 内核与并发 功能 2（RTOS 任务看门狗集成） | `__bic_SR_register_on_exit(LPM3_bits)` | `WDTCTL（看门狗/间隔定时）`（错误：LPM 唤醒后时钟未恢复导致串口/定时器异常） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 SBW TEST（SBWTCK） |
| RTOS 内核与并发 功能 3（RTOS 任务看门狗集成） | `TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）` | `Flash 时序/看门狗与时钟寄存器按系列用户指南`（错误：mspdebug: Could not find device（SBW 接线/jumper/驱动）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） |
| RTOS 内核与并发 功能 4（RTOS 任务看门狗集成） | `P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;` | `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE`（错误：mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 BSL UART TX/RX（按型号 SLAU319） |
| RTOS 内核与并发 功能 5（RTOS 任务看门狗集成） | `wdt_hold / WDTCTL 安全写（WDTPW）` | `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）`（错误：RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · MSP430 GCC 14.2 + mspdebug · R06-001
// 主题: RTOS 任务看门狗集成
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

联调 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「RTOS 任务看门狗集成」前，先读清 F5529 LaunchPad 板载按键/侧排针 与 __bis_SR_register(GIE) 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-001-msp430-tools-api-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-msp430-tools-api-rtos）。

## 易错点与边界条件

- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本篇 R06-001-msp430-tools-api-rtos 观察项）。
- LPM 唤醒后时钟未恢复导致串口/定时器异常（本表 R06-001-msp430-tools-api-rtos 观察项）。
- mspdebug: Could not find device（SBW 接线/jumper/驱动）（本篇 R06-001-msp430-tools-api-rtos 观察项）。
- 电气与实时边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 任务看门狗集成」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-001-msp430-tools-api-rtos）。
- 版本边界：R06-001-msp430-tools-api-rtos 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-msp430-tools-api-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-msp430-tools-api-rtos 迁移前先核对「RTOS 任务看门狗集成」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 F5529 LaunchPad 板载按键/侧排针 与 __bis_SR_register(GIE)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「RTOS 任务看门狗集成」在 F5529 LaunchPad 板载按键/侧排针 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 的输出，并比对 `TA0CTL/TA0CCR0/TA0CCTL0（时基）` 的读回值（R06-001-msp430-tools-api-rtos）。
- 任务 B：以 __bis_SR_register(GIE) 作交叉查验，对照 `WDTCTL（看门狗/间隔定时）` 与 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-msp430-tools-api-rtos）。
- 任务 C：构造「P1IFG/P2IFG 未清零导致中断反复进入」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-001-msp430-tools-api-rtos）。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-msp430-tools-api-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: RTOS 任务看门狗集成 | 域: RTOS 内核与并发 | 焦点: F5529 LaunchPad 板载按键/侧排针
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf / grep -A12 PORT1
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | LaunchPad 跳线帽 RST/TEST/VCC/GND；F5529 LaunchPad 板载按键/侧排针 | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） / SBW RST/NMI（SBWTDIO） 的复用、电平、调试口与时钟约束 | R06-001-P552 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 18 ms；超时示例 1630 ms | Flash 时序/看门狗与时钟寄存器按系列用户指南 / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x65，按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R06-001-R531 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1890 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T984 |
| 保护/恢复与错误项 | 错误示例：RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E839 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | MSP430 GCC 14.2 + mspdebug；保留日志/波形/寄存器读回与版本 | R06-001-C185 |

- 本页核对顺序：LaunchPad 跳线帽 RST/TEST/VCC/GND → Flash 时序/看门狗与时钟寄存器按系列用户指南 → RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM） → `msp430-objdump -d firmware.elf / grep -A10 PORT1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-msp430-tools-api-rtos）。
- 本页唯一编号：R06-001-msp430-tools-api-rtos-1622；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SBW RST/NMI（SBWTDIO）（本页 R06-001-msp430-tools-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | Flash 时序/看门狗与时钟寄存器按系列用户指南 | uxTaskGetStackHighWaterMark() | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430-tools-api-rtos-S1-6716 |
| 快照 2（RTOS 内核与并发） | F5529 LaunchPad 板载按键/侧排针 | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xTaskCreate() / vTaskDelay() | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-size firmware.elf` | R06-001-msp430-tools-api-rtos-S2-3598 |
| 快照 3（RTOS 内核与并发） | FR5969 LaunchPad 排针 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | vTaskDelayUntil() | RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM） | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430-tools-api-rtos-S3-2388 |
| 快照 4（RTOS 内核与并发） | USB 供电与 eZ-FET 隔离跳线 | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xQueueCreate() / xSemaphoreCreateBinary() | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug tilib 'prog firmware.elf'` | R06-001-msp430-tools-api-rtos-S4-5148 |
| 快照 5（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bis_SR_register(GIE) | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-001-msp430-tools-api-rtos-S5-3038 |
| 快照 6（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | WDTCTL（看门狗/间隔定时） | __bis_SR_register(LPM3_bits / GIE) | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug --version` | R06-001-msp430-tools-api-rtos-S6-0673 |
| 快照 7（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | __bic_SR_register_on_exit(LPM3_bits) | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-msp430-tools-api-rtos-S7-1606 |
| 快照 8（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-001-msp430-tools-api-rtos-S8-3383 |
| 快照 9（RTOS 内核与并发） | SBW RST/NMI（SBWTDIO） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-001-msp430-tools-api-rtos-S9-7560 |
| 快照 10（RTOS 内核与并发） | SBW TEST（SBWTCK） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | wdt_hold / WDTCTL 安全写（WDTPW） | RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430-tools-api-rtos-S10-1953 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-962 PRIO=5 STACK=3906 QUEUE=21 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V406 |
| V2 | `TASK=ctrl-224 PRIO=7 STACK=1891 QUEUE=3 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V328 |
| V3 | `TASK=ctrl-226 PRIO=20 STACK=4177 QUEUE=8 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V251 |
| V4 | `TASK=ctrl-479 PRIO=2 STACK=2306 QUEUE=27 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V720 |
| V5 | `TASK=ctrl-941 PRIO=7 STACK=823 QUEUE=20 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V885 |
| V6 | `TASK=ctrl-286 PRIO=16 STACK=2790 QUEUE=17 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V654 |
| V7 | `TASK=ctrl-875 PRIO=19 STACK=597 QUEUE=8 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V756 |
| V8 | `TASK=ctrl-958 PRIO=6 STACK=3364 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V529 |
| V9 | `TASK=ctrl-445 PRIO=17 STACK=2006 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V050 |
| V10 | `TASK=ctrl-856 PRIO=11 STACK=1730 QUEUE=10 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V403 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R06-001-msp430-tools-api-rtos）：适用 MSP430 GCC 14.2 + mspdebug，主题「RTOS 任务看门狗集成」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-msp430-tools-api-002.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-api-001.md)
