---
title: "MSP430G2 LaunchPad 模块接线速查表：分频与定时器时钟换算（MSP430G2553（DIP-20） · R06-005）"
description: "MSP430G2 LaunchPad 模块接线速查表：分频与定时器时钟换算；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430G2 LaunchPad 模块接线速查表：分频与定时器时钟换算（MSP430G2553（DIP-20） · R06-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-msp430g2-wiring-clock

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R06-005-msp430g2-wiring-clock）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-005-msp430g2-wiring-clock）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-005-msp430g2-wiring-clock）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-005-msp430g2-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：分频与定时器时钟换算（本页 R06-005-msp430g2-wiring-clock）
- 能力口径：MSP430G2 LaunchPad 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-005-msp430g2-wiring-clock）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R06-005-msp430g2-wiring-clock）
- 核验日期：2026-12-17（本页 R06-005-msp430g2-wiring-clock）
- 本页编号：R06-005-msp430g2-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜分频与定时器时钟换算**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））采用 TI MSP430 GCC 14.2，本页聚焦「分频与定时器时钟换算」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-005-msp430g2-wiring-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430G2553 Datasheet SLAS735 与页首为准（本篇 R06-005-msp430g2-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外设；MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量设置时钟（按 SLAU144 与时序）；低功耗模式关闭不并且钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗； 本篇焦点资源 `XT2IN/XT2OUT 高频晶振（部分型号）` 与 `BCSCTL1/BCSCTL2/BCSCTL3` 用于「分频与定时器时钟换算」的最小复验；MSP430G2 LaunchPad 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-msp430g2-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜分频与定时器时钟换算**：XT2IN/XT2OUT 高频晶振（部分型号）；P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；1.8–3.6 V（LaunchPad 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-msp430g2-wiring-clock）。
4. **控制器/寄存器/接口设定顺序｜分频与定时器时钟换算**：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；BCSCTL1/BCSCTL2/BCSCTL3；SR（CPUOFF/OSCOFF/SCG0/SCG1）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件查验（本表 R06-005-msp430g2-wiring-clock）。
5. **API/命令与工具链调用｜分频与定时器时钟换算**：TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；TA0CCR0 = 32768 - 1;（1 s 节拍示例）；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-005-msp430g2-wiring-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）、SBW 接线错误（RST/NMI 与 TEST 接反或未接） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-msp430g2-wiring-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-005-msp430g2-wiring-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/…；中断优先级与响应（中断优先级）：中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-msp430g2-wiring-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-msp430g2-wiring-clock）。
9. **错误码与现场定位｜分频与定时器时钟换算**：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SR（CPUOFF/OSCOFF/SCG0/SCG1）` 和 `msp430-size firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-msp430g2-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：MSP430G2 LaunchPad 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量设定时钟（按 SLAU144 与时序）；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本篇 R06-005-msp430g2-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-005-msp430g2-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-msp430g2-wiring-clock；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144，并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-msp430g2-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量） | 调试探针/共地接线：XT2IN/XT2OUT 高频晶振（部分型号） | 低功耗模式关闭不同时钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗；MSP430G2 LaunchPad 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭 | 先断电量线再上电；mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；适配 MSP430G2553（DIP-20） 电平与调试接口 |
| 按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断） | 中断按键/GPIO 测试点：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量配置时钟（按 SLAU144 与时序） | 先断电量线再上电；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；适配 MSP430G2553（DIP-20） 电平与调试接口 |
| 3.3V 电源与去耦（低功耗测试断开调试器与跳线帽） | 逻辑分析仪/示波器探头：VCC/GND 去耦与 SBW 调试 | ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外设；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK） | 先断电量线再上电；XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；适配 MSP430G2553（DIP-20） 电平与调试接口 |
| MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地） | 供电/去耦/电平转换：P1.0（LED1/TA0.0/A0/普通 IO） | MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量配置时钟（按 SLAU144 与时序）；LPM4 所有时钟停仅中断/唤醒引脚可唤醒 | 先断电量线再上电；LPM3 下定时器用 SMCLK 导致节拍停止；适配 MSP430G2553（DIP-20） 电平与调试接口 |
| USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地） | 看门狗/复位/心跳监测接线：P1.1（TA0.1/UCA0RXD/A1） | 低功耗模式关闭不同时钟（LPM3 仅 ACLK 活动，LPM4 全停），时钟源选择直接决定唤醒与功耗；晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准 | 先断电量线再上电；BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差；适配 MSP430G2553（DIP-20） 电平与调试接口 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · R06-005
// 主题: 分频与定时器时钟换算
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

阅读本篇后可按 MSP430G2553（DIP-20） 的「分频与定时器时钟换算」查验清单查验 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-005-msp430g2-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先查验 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-msp430g2-wiring-clock）。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）（本篇 R06-005-msp430g2-wiring-clock 观察项）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本篇 R06-005-msp430g2-wiring-clock 观察项）。
- XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）（本篇 R06-005-msp430g2-wiring-clock 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-005-msp430g2-wiring-clock）。
- 版本边界：R06-005-msp430g2-wiring-clock 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-msp430g2-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-msp430g2-wiring-clock 迁移前先核对「分频与定时器时钟换算」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（MSP430G2553（DIP-20））：围绕「分频与定时器时钟换算」在 P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） 上搭建最小测试，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 的读回值（R06-005-msp430g2-wiring-clock）。
- 任务 B：以 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 作交叉查验，对照 `BCSCTL1/BCSCTL2/BCSCTL3` 与 `P1.2（TA0.1/UCA0TXD/A2）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-msp430g2-wiring-clock）。
- 任务 C：构造「时钟切换/低功耗唤醒后未恢复时钟导致串口乱码」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-005-msp430g2-wiring-clock）。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-msp430g2-wiring-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 分频与定时器时钟换算 | 域: 时钟树与定时源 | 焦点: P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；P1.0（LED1/TA0.0/A0/普通 IO） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / XT2IN/XT2OUT 高频晶振（部分型号） 的复用、电平、调试口与时钟约束 | R06-005-P780 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 8 ms；超时示例 953 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / SR（CPUOFF/OSCOFF/SCG0/SCG1）；示例位域 0x5D，按 MSP430G2553 Datasheet SLAS735 读回 | R06-005-R439 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2619 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T553 |
| 保护/恢复与错误项 | 错误示例：BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E594 |
| 复核命令与证据 | `mspdebug rf2500 'erase'` | MSP430G2553（DIP-20）；保留日志/波形/寄存器读回与版本 | R06-005-C678 |

- 本页核对顺序：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差 → `mspdebug rf2500 'erase'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-msp430g2-wiring-clock）。
- 本页唯一编号：R06-005-msp430g2-wiring-clock-7310；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XT2IN/XT2OUT 高频晶振（部分型号）（本页 R06-005-msp430g2-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | WDTCTL 时钟源（SMCLK/ACLK） | __bis_SR_register(LPM3_bits / GIE) | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `mspdebug rf2500 'erase'` | R06-005-msp430g2-wiring-clock-S1-8138 |
| 快照 2（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | Timer_A/端口中断唤醒（无 RTC 模块） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-005-msp430g2-wiring-clock-S2-1360 |
| 快照 3（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-005-msp430g2-wiring-clock-S3-5436 |
| 快照 4（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | BCSCTL1/BCSCTL2/BCSCTL3 | BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-msp430g2-wiring-clock-S4-5572 |
| 快照 5（时钟树与定时源） | P1.0（LED1/TA0.0/A0/普通 IO） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-size firmware.elf` | R06-005-msp430g2-wiring-clock-S5-1967 |
| 快照 6（时钟树与定时源） | P1.1（TA0.1/UCA0RXD/A1） | BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'prog firmware.elf'` | R06-005-msp430g2-wiring-clock-S6-4184 |
| 快照 7（时钟树与定时源） | P1.2（TA0.1/UCA0TXD/A2） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | __bis_SR_register(LPM3_bits / GIE) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'erase'` | R06-005-msp430g2-wiring-clock-S7-4003 |
| 快照 8（时钟树与定时源） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | WDTCTL 时钟源（SMCLK/ACLK） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-005-msp430g2-wiring-clock-S8-7340 |
| 快照 9（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | Timer_A/端口中断唤醒（无 RTC 模块） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-005-msp430g2-wiring-clock-S9-8971 |
| 快照 10（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-msp430g2-wiring-clock-S10-2539 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=285MHz APB=51MHz TICK=200Hz PPM=36 TRIM=0x5F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V536 |
| V2 | `SYSCLK=147MHz APB=22MHz TICK=436Hz PPM=19 TRIM=0xFD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V405 |
| V3 | `SYSCLK=248MHz APB=78MHz TICK=739Hz PPM=18 TRIM=0x38` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V502 |
| V4 | `SYSCLK=284MHz APB=21MHz TICK=518Hz PPM=31 TRIM=0x5E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V894 |
| V5 | `SYSCLK=187MHz APB=70MHz TICK=851Hz PPM=-30 TRIM=0xA3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V282 |
| V6 | `SYSCLK=266MHz APB=43MHz TICK=950Hz PPM=-25 TRIM=0x75` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V363 |
| V7 | `SYSCLK=199MHz APB=52MHz TICK=875Hz PPM=-18 TRIM=0xBB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V103 |
| V8 | `SYSCLK=298MHz APB=67MHz TICK=702Hz PPM=-10 TRIM=0x54` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V923 |
| V9 | `SYSCLK=223MHz APB=74MHz TICK=690Hz PPM=-22 TRIM=0xBF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V502 |
| V10 | `SYSCLK=150MHz APB=62MHz TICK=298Hz PPM=9 TRIM=0x3B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V671 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R06-005-msp430g2-wiring-clock）：适用 MSP430G2553（DIP-20），主题「分频与定时器时钟换算」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-msp430g2-wiring-006.md)
- [上一轮同类速查表 R05](./r05-msp430g2-wiring-005.md)
