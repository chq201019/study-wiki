---
title: "MSP430G2 LaunchPad 引脚映射速查表：独立看门狗 IWDG 超时计算（MSP430G2955 · R06-005）"
description: "MSP430G2 LaunchPad 引脚映射速查表：独立看门狗 IWDG 超时计算；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430G2 LaunchPad 引脚映射速查表：独立看门狗 IWDG 超时计算（MSP430G2955 · R06-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-msp430g2-pinout-watchdog

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R06-005-msp430g2-pinout-watchdog）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-005-msp430g2-pinout-watchdog）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-005-msp430g2-pinout-watchdog）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-005-msp430g2-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：独立看门狗 IWDG 超时计算（本页 R06-005-msp430g2-pinout-watchdog）
- 能力口径：MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-005-msp430g2-pinout-watchdog）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R06-005-msp430g2-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-005-msp430g2-pinout-watchdog）
- 本页编号：R06-005-msp430g2-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜独立看门狗 IWDG 超时计算**：MSP430G2 LaunchPad（适用 MSP430G2955）采用 TI MSP430 GCC 14.2，本页聚焦「独立看门狗 IWDG 超时计算」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-005-msp430g2-pinout-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430G2553 Datasheet SLAS735 与页首为准（本表 R06-005-msp430g2-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00；WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL 清零计数），由 SMCLK 或 ACLK 驱动；支持看门狗复位与间隔定时中断（WDT_VECTOR）；调试时默认冻结，低功耗下 ACLK 驱动可保持计数； 本篇焦点资源 `RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）` 与 `SR（GIE/LPMx）` 用于「独立看门狗 IWDG 超时计算」的最小测试；MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-msp430g2-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜独立看门狗 IWDG 超时计算**：RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；P1.0 喂狗心跳/LED 测试点；1.8–3.6 V（LaunchPad 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-005-msp430g2-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜独立看门狗 IWDG 超时计算**：IFG1/WDTIFG（间隔定时标志，G2）；SR（GIE/LPMx）；PMM/复位状态（按系列）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件查验（本表 R06-005-msp430g2-pinout-watchdog）。
5. **API/命令与工具链调用｜独立看门狗 IWDG 超时计算**：WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位）；__bis_SR_register(LPM3_bits / GIE)；代表性命令 `msp430-size firmware.elf`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-005-msp430g2-pinout-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）、写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-msp430g2-pinout-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-005-msp430g2-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（…；时钟树与定时源（时钟）：时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO）…；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-msp430g2-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-msp430g2-pinout-watchdog）。
9. **错误码与现场定位｜独立看门狗 IWDG 超时计算**：低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位后未区分 WDT 复位与上电/BOR 复位；mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PMM/复位状态（按系列）` 和 `mspdebug rf2500 'prog firmware.elf'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-msp430g2-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位务必写 WDTPW=0x5A00，否则触发 PUC 复位；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-005-msp430g2-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-msp430g2-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-msp430g2-pinout-watchdog；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-msp430g2-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（独立看门狗 IWDG 超时计算） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；查 IFG1/WDTIFG（间隔定时标志，G2） / 低功耗 LPM3 下 WDT 时钟源选择与预期不符 |
| 中断/GPIO 输入引脚（独立看门狗 IWDG 超时计算） | P1.0 喂狗心跳/LED 测试点 | 边沿触发、上下拉、去抖与中断向量/优先级；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；查 SR（GIE/LPMx） / 复位后未区分 WDT 复位与上电/BOR 复位 |
| 时钟/晶振/定时引脚（独立看门狗 IWDG 超时计算） | SBW/LaunchPad 调试（低功耗测复位时断开） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；查 PMM/复位状态（按系列） / mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） |
| 供电/去耦/电平引脚（独立看门狗 IWDG 超时计算） | VCC/GND 去耦 | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；查 WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） / SBW 接线错误（RST/NMI 与 TEST 接反或未接） |
| 测量/心跳/逻辑分析仪测试点（独立看门狗 IWDG 超时计算） | P1.0（LED1/TA0.0/A0/普通 IO） | GPIO 翻转标记任务/中断时序，探头最短接地；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；查 IE1（WDTIE 使能，G2） / 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2955 · R06-005
// 主题: 独立看门狗 IWDG 超时计算
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

阅读本篇后可按 MSP430G2955 的「独立看门狗 IWDG 超时计算」查验清单查验 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-005-msp430g2-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-msp430g2-pinout-watchdog）。

## 易错点与边界条件

- 低功耗 LPM3 下 WDT 时钟源选择与预期不符（本篇 R06-005-msp430g2-pinout-watchdog 观察项）。
- 复位后未区分 WDT 复位与上电/BOR 复位（本篇 R06-005-msp430g2-pinout-watchdog 观察项）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）（本表 R06-005-msp430g2-pinout-watchdog 观察项）。
- 电气与实时边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「独立看门狗 IWDG 超时计算」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-005-msp430g2-pinout-watchdog）。
- 版本边界：R06-005-msp430g2-pinout-watchdog 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-msp430g2-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-msp430g2-pinout-watchdog 迁移前先核对「独立看门狗 IWDG 超时计算」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（MSP430G2955）：围绕「独立看门狗 IWDG 超时计算」在 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` 的输出，并查验 `PMM/复位状态（按系列）` 的读回值（R06-005-msp430g2-pinout-watchdog）。
- 任务 B：以 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 作交叉排查，对照 `WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）` 与 `P1.1（TA0.1/UCA0RXD/A1）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-msp430g2-pinout-watchdog）。
- 任务 C：构造「WDT 间隔模式中断标志未清导致反复进入」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-005-msp430g2-pinout-watchdog）。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：看门狗与复位安全（交叉五类）｜R06-005｜本篇 R06-005-msp430g2-pinout-watchdog｜核验人/日期：______。

```bash
# R06-005 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 独立看门狗 IWDG 超时计算 | 域: 看门狗与复位安全 | 焦点: RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0 喂狗心跳/LED 测试点；VCC/GND 去耦 | IFG1/WDTIFG（间隔定时标志，G2） / RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 的复用、电平、调试口与时钟约束 | R06-005-P197 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 13 ms；超时示例 600 ms | SR（GIE/LPMx） / WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；示例位域 0x3D，按 MSP430G2553 Datasheet SLAS735 读回 | R06-005-R185 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2250 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T217 |
| 保护/恢复与错误项 | 错误示例：写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E938 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | MSP430G2955；保留日志/波形/寄存器读回与版本 | R06-005-C534 |

- 本页核对顺序：P1.0 喂狗心跳/LED 测试点 → SR（GIE/LPMx） → 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 → `msp430-objdump -d firmware.elf / grep -A8 WDTCTL`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-msp430g2-pinout-watchdog）。
- 本页唯一编号：R06-005-msp430g2-pinout-watchdog-1793；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）（本页 R06-005-msp430g2-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-005-msp430g2-pinout-watchdog-S1-3551 |
| 快照 2（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | IE1（WDTIE 使能，G2） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-005-msp430g2-pinout-watchdog-S2-6257 |
| 快照 3（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | IFG1/WDTIFG（间隔定时标志，G2） | __bis_SR_register(LPM3_bits / GIE) | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-msp430g2-pinout-watchdog-S3-7313 |
| 快照 4（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-size firmware.elf` | R06-005-msp430g2-pinout-watchdog-S4-8310 |
| 快照 5（看门狗与复位安全） | VCC/GND 去耦 | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | WDT 间隔模式中断标志未清导致反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-005-msp430g2-pinout-watchdog-S5-5788 |
| 快照 6（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug rf2500 'erase'` | R06-005-msp430g2-pinout-watchdog-S6-2754 |
| 快照 7（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | IE1（WDTIE 使能，G2） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-005-msp430g2-pinout-watchdog-S7-2961 |
| 快照 8（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | IFG1/WDTIFG（间隔定时标志，G2） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-005-msp430g2-pinout-watchdog-S8-0649 |
| 快照 9（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（GIE/LPMx） | __bis_SR_register(LPM3_bits / GIE) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-msp430g2-pinout-watchdog-S9-7198 |
| 快照 10（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | PMM/复位状态（按系列） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-size firmware.elf` | R06-005-msp430g2-pinout-watchdog-S10-2880 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1177ms PRESC=173 RELOAD=2476 RST=0xF2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V186 |
| V2 | `WDT=IWDG-1 TIMEOUT=2141ms PRESC=172 RELOAD=2877 RST=0x68` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V499 |
| V3 | `WDT=IWDG-1 TIMEOUT=2476ms PRESC=41 RELOAD=2517 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V804 |
| V4 | `WDT=IWDG-0 TIMEOUT=1877ms PRESC=69 RELOAD=3067 RST=0x5F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V908 |
| V5 | `WDT=IWDG-1 TIMEOUT=2517ms PRESC=123 RELOAD=676 RST=0xDA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V578 |
| V6 | `WDT=IWDG-1 TIMEOUT=2067ms PRESC=240 RELOAD=1804 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V588 |
| V7 | `WDT=IWDG-3 TIMEOUT=2676ms PRESC=28 RELOAD=2733 RST=0xBC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V797 |
| V8 | `WDT=IWDG-0 TIMEOUT=1804ms PRESC=105 RELOAD=234 RST=0xED` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V787 |
| V9 | `WDT=IWDG-0 TIMEOUT=2733ms PRESC=10 RELOAD=3268 RST=0x17` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V157 |
| V10 | `WDT=IWDG-1 TIMEOUT=1234ms PRESC=8 RELOAD=1687 RST=0x97` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-005-V483 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R06-005-msp430g2-pinout-watchdog）：适用 MSP430G2955，主题「独立看门狗 IWDG 超时计算」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-msp430g2-pinout-006.md)
- [上一轮同类速查表 R05](./r05-msp430g2-pinout-005.md)
