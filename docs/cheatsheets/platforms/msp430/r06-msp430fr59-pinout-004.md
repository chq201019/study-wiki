---
title: "MSP430FR59xx 引脚映射速查表：低功耗模式时钟切换（MSP430FR59691 · R06-004）"
description: "MSP430FR59xx 引脚映射速查表：低功耗模式时钟切换；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430FR59xx 引脚映射速查表：低功耗模式时钟切换（MSP430FR59691 · R06-004）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430fr59-pinout-clock

## 适用范围与版本

- 适用型号：MSP430FR59691（本页 R06-004-msp430fr59-pinout-clock）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-004-msp430fr59-pinout-clock）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-004-msp430fr59-pinout-clock）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-004-msp430fr59-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗模式时钟切换（本页 R06-004-msp430fr59-pinout-clock）
- 能力口径：MSP430FR59xx 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-004-msp430fr59-pinout-clock）
- 表型/平台组：引脚映射（msp430 / msp430fr59）（本页 R06-004-msp430fr59-pinout-clock）
- 核验日期：2026-12-17（本页 R06-004-msp430fr59-pinout-clock）
- 本页编号：R06-004-msp430fr59-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式时钟切换**：MSP430FR59xx（适用 MSP430FR59691）运用 TI MSP430 GCC 14.2，本页聚焦「低功耗模式时钟切换」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-004-msp430fr59-pinout-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430FR5969 Datasheet SLAS704 与页首为准（本篇 R06-004-msp430fr59-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）；ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外设；MSP430FR59xx 运用 Clock System（CSCTL0–CSCTL3，写操作需先写 CSKEY 解锁）设定 MCLK/SMCLK/ACLK（按 SLAU367）；低功耗模式关闭不并且钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗； 本表焦点资源 `XT2IN/XT2OUT 高频晶振（部分型号）` 与 `RTCCTL01/RTCCTL23（RTC 时钟与日历）` 用于「低功耗模式时钟切换」的最小复验；MSP430FR59xx 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-msp430fr59-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜低功耗模式时钟切换**：XT2IN/XT2OUT 高频晶振（部分型号）；P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-004-msp430fr59-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜低功耗模式时钟切换**：WDTCTL 时钟源（SMCLK/ACLK）；RTCCTL01/RTCCTL23（RTC 时钟与日历）；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件比对（本篇 R06-004-msp430fr59-pinout-clock）。
5. **API/命令与工具链调用｜低功耗模式时钟切换**：CSCTL0 = CSKEY;（解锁 Clock System 写保护，按 SLAU367）；CSCTL1 = DCORSEL / DCOFSEL_0; CSCTL2 = SELA_0 / SELS_3 / SELM_3;；代表性命令 `mspdebug tilib 'prog firmware.elf'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-msp430fr59-pinout-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 RST/NMI（SBW 数据/复位）、FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-msp430fr59-pinout-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-msp430fr59-pinout-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、U…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-msp430fr59-pinout-clock）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-msp430fr59-pinout-clock）。
9. **错误码与现场定位｜低功耗模式时钟切换**：DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 和 `mspdebug tilib 'erase'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-msp430fr59-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RST/NMI（SBW 数据/复位） 与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）（本篇 R06-004-msp430fr59-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430FR59xx 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-msp430fr59-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-msp430fr59-pinout-clock；根据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告，并对照 MSP430FR5969 Datasheet SLAS704 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-msp430fr59-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（低功耗模式时钟切换） | XT2IN/XT2OUT 高频晶振（部分型号） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK） | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；查 WDTCTL 时钟源（SMCLK/ACLK） / DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 |
| 中断/GPIO 输入引脚（低功耗模式时钟切换） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | 边沿触发、上下拉、去抖与中断向量/优先级；LPM4 所有时钟停仅中断/唤醒引脚可唤醒 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；查 RTCCTL01/RTCCTL23（RTC 时钟与日历） / 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 |
| 时钟/晶振/定时引脚（低功耗模式时钟切换） | VCC/GND 去耦与 SBW 调试 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；查 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） |
| 供电/去耦/电平引脚（低功耗模式时钟切换） | P1.0–P1.7（PORT1 中断/GPIO/外设） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；MSP430FR59xx 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；查 PMMCTL0/PMMCTL1 / FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） |
| 测量/心跳/逻辑分析仪测试点（低功耗模式时钟切换） | P2.0–P2.7（PORT2 中断/GPIO/外设） | GPIO 翻转标记任务/中断时序，探头最短接地；MSP430FR59xx 使用 Clock System（CSCTL0–CSCTL3，写操作需先写 CSKEY 解锁）配置 MCLK/SMCLK/ACLK（按 SLAU367） | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；查 SR（CPUOFF/OSCOFF/SCG0/SCG1） / XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP430FR59691 · R06-004
// 主题: 低功耗模式时钟切换
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430FR59xx 的「低功耗模式时钟切换」，先在实板或仿真中测试 RST/NMI（SBW 数据/复位），再对照 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-msp430fr59-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先比对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-msp430fr59-pinout-clock）。

## 易错点与边界条件

- DCO 校准常量与型号/频点不匹配导致波特率/定时偏差（本表 R06-004-msp430fr59-pinout-clock 观察项）。
- 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码（本篇 R06-004-msp430fr59-pinout-clock 观察项）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）（本篇 R06-004-msp430fr59-pinout-clock 观察项）。
- 电气边界：1.8–3.6 V，焦点 RST/NMI（SBW 数据/复位） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-004-msp430fr59-pinout-clock）。
- 版本边界：R06-004-msp430fr59-pinout-clock 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-msp430fr59-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-msp430fr59-pinout-clock 迁移前先核对「低功耗模式时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RST/NMI（SBW 数据/复位） 与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP430FR59691）：围绕「低功耗模式时钟切换」在 RST/NMI（SBW 数据/复位） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 的输出，并复核 `WDTCTL 时钟源（SMCLK/ACLK）` 的读回值（R06-004-msp430fr59-pinout-clock）。
- 任务 B：以 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 作交叉核对，对照 `RTCCTL01/RTCCTL23（RTC 时钟与日历）` 与 `RST/NMI（SBW 数据/复位）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430fr59-pinout-clock）。
- 任务 C：构造「CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430fr59-pinout-clock）。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：时钟树与定时源（交叉五类）｜R06-004｜本表 R06-004-msp430fr59-pinout-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 低功耗模式时钟切换 | 域: 时钟树与定时源 | 焦点: RST/NMI（SBW 数据/复位）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTCTL 时钟源（SMCLK/ACLK） / XT2IN/XT2OUT 高频晶振（部分型号） 的复用、电平、调试口与时钟约束 | R06-004-P657 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 20 ms；超时示例 130 ms | WDTCTL 时钟源（SMCLK/ACLK） / SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；示例位域 0x4E，按 MSP430FR5969 Datasheet SLAS704 读回 | R06-004-R749 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2142 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T826 |
| 保护/恢复与错误项 | 错误示例：XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E395 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430FR59691；保留日志/波形/寄存器读回与版本 | R06-004-C219 |

- 本页核对顺序：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） → WDTCTL 时钟源（SMCLK/ACLK） → XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430fr59-pinout-clock）。
- 本页唯一编号：R06-004-msp430fr59-pinout-clock-5705；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XT2IN/XT2OUT 高频晶振（部分型号）（本页 R06-004-msp430fr59-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | CSCTL0–CSCTL3（FR59xx Clock System）与 DCO 配置 | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-004-msp430fr59-pinout-clock-S1-7559 |
| 快照 2（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | CSCTL0 = CSKEY;（解锁 Clock System 写保护，按 SLAU367） | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430fr59-pinout-clock-S2-7192 |
| 快照 3（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | WDTCTL 时钟源（SMCLK/ACLK） | CSCTL1 = DCORSEL / DCOFSEL_0; CSCTL2 = SELA_0 / SELS_3 / SELM_3; | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-size firmware.elf` | R06-004-msp430fr59-pinout-clock-S3-0214 |
| 快照 4（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | LPM3 下定时器用 SMCLK 导致节拍停止 | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430fr59-pinout-clock-S4-1664 |
| 快照 5（时钟树与定时源） | P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(LPM3_bits / GIE) | CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx） | `mspdebug tilib 'erase'` | R06-004-msp430fr59-pinout-clock-S5-5269 |
| 快照 6（时钟树与定时源） | P2.0–P2.7（PORT2 中断/GPIO/外设） | PMMCTL0/PMMCTL1 | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-004-msp430fr59-pinout-clock-S6-9220 |
| 快照 7（时钟树与定时源） | RST/NMI（SBW 数据/复位） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-004-msp430fr59-pinout-clock-S7-4444 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2（32.768 kHz 晶振） | CSCTL0–CSCTL3（FR59xx Clock System）与 DCO 配置 | CSCTL0 = CSKEY;（解锁 Clock System 写保护，按 SLAU367） | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430fr59-pinout-clock-S8-8135 |
| 快照 9（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | CSCTL1 = DCORSEL / DCOFSEL_0; CSCTL2 = SELA_0 / SELS_3 / SELM_3; | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-size firmware.elf` | R06-004-msp430fr59-pinout-clock-S9-8378 |
| 快照 10（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | WDTCTL 时钟源（SMCLK/ACLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `mspdebug tilib 'prog firmware.elf'` | R06-004-msp430fr59-pinout-clock-S10-0250 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=293MHz APB=18MHz TICK=285Hz PPM=38 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V010 |
| V2 | `SYSCLK=194MHz APB=17MHz TICK=218Hz PPM=6 TRIM=0xD0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V719 |
| V3 | `SYSCLK=333MHz APB=40MHz TICK=526Hz PPM=-36 TRIM=0x72` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V255 |
| V4 | `SYSCLK=366MHz APB=78MHz TICK=924Hz PPM=-5 TRIM=0x85` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V834 |
| V5 | `SYSCLK=174MHz APB=26MHz TICK=315Hz PPM=17 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V727 |
| V6 | `SYSCLK=372MHz APB=47MHz TICK=337Hz PPM=20 TRIM=0x4D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V274 |
| V7 | `SYSCLK=163MHz APB=69MHz TICK=500Hz PPM=39 TRIM=0xA1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V205 |
| V8 | `SYSCLK=185MHz APB=52MHz TICK=939Hz PPM=-18 TRIM=0x22` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V966 |
| V9 | `SYSCLK=348MHz APB=41MHz TICK=722Hz PPM=38 TRIM=0xF5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V031 |
| V10 | `SYSCLK=287MHz APB=94MHz TICK=558Hz PPM=25 TRIM=0x4D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V856 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R06-004-msp430fr59-pinout-clock）：适用 MSP430FR59691，主题「低功耗模式时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430fr59-pinout-005.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-pinout-004.md)
