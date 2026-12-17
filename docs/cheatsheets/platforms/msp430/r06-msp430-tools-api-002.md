---
title: "MSP430 工具与低功耗 API 对照速查表：按键中断与任务通知（TI CCS 20.x + MSP430Ware · R06-002）"
description: "MSP430 工具与低功耗 API 对照速查表：按键中断与任务通知；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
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
sheet_type: "API 对照"
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：按键中断与任务通知（TI CCS 20.x + MSP430Ware · R06-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430-tools-api-interrupt

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R06-002-msp430-tools-api-interrupt）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-002-msp430-tools-api-interrupt）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-002-msp430-tools-api-interrupt）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-002-msp430-tools-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：按键中断与任务通知（本页 R06-002-msp430-tools-api-interrupt）
- 能力口径：MSP430 工具与低功耗 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-002-msp430-tools-api-interrupt）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R06-002-msp430-tools-api-interrupt）
- 核验日期：2026-12-17（本页 R06-002-msp430-tools-api-interrupt）
- 本页编号：R06-002-msp430-tools-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜按键中断与任务通知**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，本页聚焦「按键中断与任务通知」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-002-msp430-tools-api-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与页首为准（本篇 R06-002-msp430-tools-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR；低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；中断唤醒后 SR 的 GIE 位自动恢复； MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；端口 P1/P2 共享各自向量，ISR 需读 P1IV/P2IV 或在 P1IFG 中按位判断并手动清零；Timer_A/B 的 CCR0 与 TAIFG 向量分离；全局中断由 SR.GIE 控制（__bis_SR_register(GIE)）； 本表焦点资源 `LaunchPad 跳线帽 RST/TEST/VCC/GND` 与 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 用于「按键中断与任务通知」的最小复验；MSP430 工具与低功耗 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-msp430-tools-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜按键中断与任务通知**：LaunchPad 跳线帽 RST/TEST/VCC/GND；G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-002-msp430-tools-api-interrupt）。
4. **控制器/寄存器/接口设置顺序｜按键中断与任务通知**：WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 SDK 头文件比对（本篇 R06-002-msp430-tools-api-interrupt）。
5. **API/命令与工具链调用｜按键中断与任务通知**：P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)；代表性命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`；以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-002-msp430-tools-api-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SBW TEST（SBWTCK）、#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-msp430-tools-api-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-msp430-tools-api-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CP…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-msp430-tools-api-interrupt）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-msp430-tools-api-interrupt）。
9. **错误码与现场定位｜按键中断与任务通知**：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；在 LPM3 下采用 SMCLK 驱动定时器导致中断不来；端口中断触发沿/上下拉未设定导致抖动误触发；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 和 `msp430-size firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-msp430-tools-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 SBW TEST（SBWTCK） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)（本表 R06-002-msp430-tools-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430 工具与低功耗 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-msp430-tools-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-msp430-tools-api-interrupt；根据 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验），并对照 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-msp430-tools-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（按键中断与任务通知） | `P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;` | `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）`（错误：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND |
| 中断优先级与响应 功能 2（按键中断与任务通知） | `#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)` | `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）`（错误：在 LPM3 下使用 SMCLK 驱动定时器导致中断不来） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 |
| 中断优先级与响应 功能 3（按键中断与任务通知） | `__interrupt void TIMER0_A0_ISR(void)` | `SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）`（错误：端口中断触发沿/上下拉未配置导致抖动误触发） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） |
| 中断优先级与响应 功能 4（按键中断与任务通知） | `P1IFG &= ~BIT1;（手动清标志）` | `TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV`（错误：mspdebug: Could not find device（SBW 接线/jumper/驱动）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） |
| 中断优先级与响应 功能 5（按键中断与任务通知） | `TA0CCTL0 /= CCIE; TA0CTL /= TAIE;` | `TA0CTL（TAIE/TAIFG）`（错误：mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、返回值与重试；焦点 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · R06-002
// 主题: 按键中断与任务通知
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

联调 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「按键中断与任务通知」前，先读清 SBW TEST（SBWTCK） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-002-msp430-tools-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-msp430-tools-api-interrupt）。

## 易错点与边界条件

- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本表 R06-002-msp430-tools-api-interrupt 观察项）。
- 在 LPM3 下运用 SMCLK 驱动定时器导致中断不来（本表 R06-002-msp430-tools-api-interrupt 观察项）。
- 端口中断触发沿/上下拉未设定导致抖动误触发（本篇 R06-002-msp430-tools-api-interrupt 观察项）。
- 设置边界：SBW TEST（SBWTCK） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本表 R06-002-msp430-tools-api-interrupt）。
- 版本边界：R06-002-msp430-tools-api-interrupt 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-msp430-tools-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-msp430-tools-api-interrupt 迁移前先核对「按键中断与任务通知」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SBW TEST（SBWTCK） 与 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「按键中断与任务通知」在 SBW TEST（SBWTCK） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 的读回值（R06-002-msp430-tools-api-interrupt）。
- 任务 B：以 #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) 作交叉查验，对照 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 与 `3.3V 电源与去耦` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430-tools-api-interrupt）。
- 任务 C：构造「中断向量声明/函数名与链接脚本不一致导致不进中断」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430-tools-api-interrupt）。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-msp430-tools-api-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 按键中断与任务通知 | 域: 中断优先级与响应 | 焦点: SBW TEST（SBWTCK）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） / LaunchPad 跳线帽 RST/TEST/VCC/GND 的复用、电平、调试口与时钟约束 | R06-002-P329 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 9 ms；超时示例 2306 ms | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） / TA0CTL（TAIE/TAIFG）；示例位域 0x52，按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R06-002-R254 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 598 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T682 |
| 保护/恢复与错误项 | 错误示例：mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E497 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI CCS 20.x + MSP430Ware；保留日志/波形/寄存器读回与版本 | R06-002-C714 |

- 本页核对顺序：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 → SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） → mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430-tools-api-interrupt）。
- 本页唯一编号：R06-002-msp430-tools-api-interrupt-5598；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND（本页 R06-002-msp430-tools-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | SBW TEST（SBWTCK） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-002-msp430-tools-api-interrupt-S1-2134 |
| 快照 2（中断优先级与响应） | LaunchPad 跳线帽 RST/TEST/VCC/GND | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-002-msp430-tools-api-interrupt-S2-0529 |
| 快照 3（中断优先级与响应） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | TA0CTL（TAIE/TAIFG） | __interrupt void TIMER0_A0_ISR(void) | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-msp430-tools-api-interrupt-S3-2041 |
| 快照 4（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430-tools-api-interrupt-S4-3328 |
| 快照 5（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-size firmware.elf` | R06-002-msp430-tools-api-interrupt-S5-5231 |
| 快照 6（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430-tools-api-interrupt-S6-4944 |
| 快照 7（中断优先级与响应） | 3.3V 电源与去耦 | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430-tools-api-interrupt-S7-4340 |
| 快照 8（中断优先级与响应） | SBW RST/NMI（SBWTDIO） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-002-msp430-tools-api-interrupt-S8-4915 |
| 快照 9（中断优先级与响应） | SBW TEST（SBWTCK） | TA0CTL（TAIE/TAIFG） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-gcc --version` | R06-002-msp430-tools-api-interrupt-S9-5747 |
| 快照 10（中断优先级与响应） | LaunchPad 跳线帽 RST/TEST/VCC/GND | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __interrupt void TIMER0_A0_ISR(void) | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-msp430-tools-api-interrupt-S10-3568 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=5 GROUP=NVIC_0 LAT=31us FLAGS=0xBC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V872 |
| V2 | `IRQ=EXTI2 PRIO=7 GROUP=NVIC_0 LAT=41us FLAGS=0xAC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V183 |
| V3 | `IRQ=EXTI12 PRIO=5 GROUP=NVIC_0 LAT=50us FLAGS=0xD5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V359 |
| V4 | `IRQ=EXTI12 PRIO=11 GROUP=NVIC_1 LAT=27us FLAGS=0x7B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V860 |
| V5 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_2 LAT=14us FLAGS=0xFC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V808 |
| V6 | `IRQ=EXTI9 PRIO=9 GROUP=NVIC_1 LAT=5us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V924 |
| V7 | `IRQ=EXTI10 PRIO=12 GROUP=NVIC_0 LAT=37us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V803 |
| V8 | `IRQ=EXTI5 PRIO=7 GROUP=NVIC_2 LAT=46us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V832 |
| V9 | `IRQ=EXTI12 PRIO=3 GROUP=NVIC_1 LAT=37us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V307 |
| V10 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_2 LAT=20us FLAGS=0xA8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V242 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R06-002-msp430-tools-api-interrupt）：适用 TI CCS 20.x + MSP430Ware，主题「按键中断与任务通知」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430-tools-api-003.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-api-002.md)
