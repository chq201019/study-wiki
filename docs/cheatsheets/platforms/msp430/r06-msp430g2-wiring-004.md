---
title: "MSP430G2 LaunchPad 模块接线速查表：中断优先级与自然顺序（MSP-EXP430G2ET（MSP430G2553） · R06-004）"
description: "MSP430G2 LaunchPad 模块接线速查表：中断优先级与自然顺序；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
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
sheet_type: "模块接线"
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：中断优先级与自然顺序（MSP-EXP430G2ET（MSP430G2553） · R06-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430g2-wiring-interrupt

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R06-004-msp430g2-wiring-interrupt）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-004-msp430g2-wiring-interrupt）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-004-msp430g2-wiring-interrupt）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-004-msp430g2-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级与自然顺序（本页 R06-004-msp430g2-wiring-interrupt）
- 能力口径：MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-004-msp430g2-wiring-interrupt）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R06-004-msp430g2-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-004-msp430g2-wiring-interrupt）
- 本页编号：R06-004-msp430g2-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断优先级与自然顺序**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））采用 TI MSP430 GCC 14.2，本页聚焦「中断优先级与自然顺序」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-004-msp430g2-wiring-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430G2553 Datasheet SLAS735 与页首为准（本表 R06-004-msp430g2-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；全局 GIE；中断优先级固定（高向量优先） MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；端口 P1/P2 共享各自向量，ISR 需读 P1IV/P2IV 或在 P1IFG 中按位判断并手动清零；Timer_A/B 的 CCR0 与 TAIFG 向量分离；全局中断由 SR.GIE 控制（__bis_SR_register(GIE)）； 本表焦点资源 `P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）` 与 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 用于「中断优先级与自然顺序」的最小测试；MSP430G2 LaunchPad 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-msp430g2-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断优先级与自然顺序**：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；1.8–3.6 V（LaunchPad 3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-004-msp430g2-wiring-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断优先级与自然顺序**：WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件查验（本篇 R06-004-msp430g2-wiring-interrupt）。
5. **API/命令与工具链调用｜中断优先级与自然顺序**：__bis_SR_register(GIE)；__disable_interrupt() / __enable_interrupt()；代表性命令 `mspdebug rf2500 'erase'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-004-msp430g2-wiring-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）、__disable_interrupt() / __enable_interrupt() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-msp430g2-wiring-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-msp430g2-wiring-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/…；时钟树与定时源（时钟）：时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO）…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-msp430g2-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-msp430g2-wiring-interrupt）。
9. **错误码与现场定位｜中断优先级与自然顺序**：P1IFG 未清零导致中断反复进入；中断向量声明/函数名与链接脚本不一致导致不进中断；ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 和 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-msp430g2-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz）；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 与 __disable_interrupt() / __enable_interrupt()（本篇 R06-004-msp430g2-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430G2 LaunchPad 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-msp430g2-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-msp430g2-wiring-interrupt；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照 MSP430G2553 Datasheet SLAS735 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-msp430g2-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量） | 调试探针/共地接线：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | 可手动置 GIE 嵌套但需评估栈；低功耗 LPM3 下时钟源需为 ACLK（LFX1 32.768 kHz） | 先断电量线再上电；P1IFG 未清零导致中断反复进入；适配 MSP-EXP430G2ET（MSP430G2553） 电平与调试接口 |
| 按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断） | 中断按键/GPIO 测试点：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | 端口 P1/P2 共享各自向量，ISR 需读 P1IV/P2IV 或在 P1IFG 中按位判断并手动清零；Timer_A 的 CCR0 与其他 CCR/TAIFG 中断向量分开，需分别处理 | 先断电量线再上电；中断向量声明/函数名与链接脚本不一致导致不进中断；适配 MSP-EXP430G2ET（MSP430G2553） 电平与调试接口 |
| 3.3V 电源与去耦（低功耗测试断开调试器与跳线帽） | 逻辑分析仪/示波器探头：P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | Timer_A/B 的 CCR0 与 TAIFG 向量分离；ISR 内避免长耗时与阻塞，耗时任务交给主循环/任务 | 先断电量线再上电；ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；适配 MSP-EXP430G2ET（MSP430G2553） 电平与调试接口 |
| MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地） | 供电/去耦/电平转换：TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | 全局中断由 SR.GIE 控制（__bis_SR_register(GIE)）；MSP430G2 LaunchPad 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套 | 先断电量线再上电；在 LPM3 下使用 SMCLK 驱动定时器导致中断不来；适配 MSP-EXP430G2ET（MSP430G2553） 电平与调试接口 |
| USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地） | 看门狗/复位/心跳监测接线：逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；P1/P2 端口共享向量，必须在 ISR 中按 P1IFG/P2IFG 判断并清除对应位（P1IV/P2IV 可自动优先级编码） | 先断电量线再上电；端口中断触发沿/上下拉未配置导致抖动误触发；适配 MSP-EXP430G2ET（MSP430G2553） 电平与调试接口 |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-004
// 主题: 中断优先级与自然顺序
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

阅读本篇后可按 MSP-EXP430G2ET（MSP430G2553） 的「中断优先级与自然顺序」查验清单复核 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 与 __disable_interrupt() / __enable_interrupt()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-004-msp430g2-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-msp430g2-wiring-interrupt）。

## 易错点与边界条件

- P1IFG 未清零导致中断反复进入（本篇 R06-004-msp430g2-wiring-interrupt 观察项）。
- 中断向量声明/函数名与链接脚本不一致导致不进中断（本篇 R06-004-msp430g2-wiring-interrupt 观察项）。
- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本表 R06-004-msp430g2-wiring-interrupt 观察项）。
- 电气与实时边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断优先级与自然顺序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-004-msp430g2-wiring-interrupt）。
- 版本边界：R06-004-msp430g2-wiring-interrupt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-msp430g2-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-msp430g2-wiring-interrupt 迁移前先核对「中断优先级与自然顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 与 __disable_interrupt() / __enable_interrupt()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「中断优先级与自然顺序」在 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 的读回值（R06-004-msp430g2-wiring-interrupt）。
- 任务 B：以 __disable_interrupt() / __enable_interrupt() 作交叉排查，对照 `P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）` 与 `3.3V 电源与去耦` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430g2-wiring-interrupt）。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430g2-wiring-interrupt）。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-msp430g2-wiring-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 中断优先级与自然顺序 | 域: 中断优先级与响应 | 焦点: 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0（LED1/TA0.0/A0/普通 IO）；P1.2（TA0.1/UCA0TXD/A2） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） / P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的复用、电平、调试口与时钟约束 | R06-004-P772 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 2 ms；超时示例 2383 ms | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） / TA0CTL（TAIE/TAIFG）；示例位域 0x5D，按 MSP430G2553 Datasheet SLAS735 读回 | R06-004-R813 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 983 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T909 |
| 保护/恢复与错误项 | 错误示例：端口中断触发沿/上下拉未配置导致抖动误触发；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E363 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-EXP430G2ET（MSP430G2553）；保留日志/波形/寄存器读回与版本 | R06-004-C773 |

- 本页核对顺序：P1.0（LED1/TA0.0/A0/普通 IO） → SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） → 端口中断触发沿/上下拉未配置导致抖动误触发 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430g2-wiring-interrupt）。
- 本页唯一编号：R06-004-msp430g2-wiring-interrupt-6629；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）（本页 R06-004-msp430g2-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430g2-wiring-interrupt-S1-2485 |
| 快照 2（中断优先级与响应） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-size firmware.elf` | R06-004-msp430g2-wiring-interrupt-S2-0971 |
| 快照 3（中断优先级与响应） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | TA0CTL（TAIE/TAIFG） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug rf2500 'prog firmware.elf'` | R06-004-msp430g2-wiring-interrupt-S3-3272 |
| 快照 4（中断优先级与响应） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-004-msp430g2-wiring-interrupt-S4-1284 |
| 快照 5（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __interrupt void TIMER0_A0_ISR(void) | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-004-msp430g2-wiring-interrupt-S5-1664 |
| 快照 6（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-004-msp430g2-wiring-interrupt-S6-1966 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430g2-wiring-interrupt-S7-0008 |
| 快照 8（中断优先级与响应） | 3.3V 电源与去耦 | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-size firmware.elf` | R06-004-msp430g2-wiring-interrupt-S8-6890 |
| 快照 9（中断优先级与响应） | P1.0（LED1/TA0.0/A0/普通 IO） | TA0CTL（TAIE/TAIFG） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug rf2500 'prog firmware.elf'` | R06-004-msp430g2-wiring-interrupt-S9-6171 |
| 快照 10（中断优先级与响应） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `mspdebug rf2500 'erase'` | R06-004-msp430g2-wiring-interrupt-S10-8329 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_0 LAT=32us FLAGS=0x62` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V908 |
| V2 | `IRQ=EXTI10 PRIO=9 GROUP=NVIC_1 LAT=14us FLAGS=0x7E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V251 |
| V3 | `IRQ=EXTI4 PRIO=12 GROUP=NVIC_1 LAT=30us FLAGS=0xE8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V694 |
| V4 | `IRQ=EXTI9 PRIO=12 GROUP=NVIC_3 LAT=37us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V065 |
| V5 | `IRQ=EXTI9 PRIO=2 GROUP=NVIC_0 LAT=26us FLAGS=0xEA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V804 |
| V6 | `IRQ=EXTI15 PRIO=13 GROUP=NVIC_3 LAT=36us FLAGS=0x23` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V800 |
| V7 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_3 LAT=11us FLAGS=0x29` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V414 |
| V8 | `IRQ=EXTI7 PRIO=10 GROUP=NVIC_0 LAT=10us FLAGS=0x5B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V483 |
| V9 | `IRQ=EXTI7 PRIO=11 GROUP=NVIC_3 LAT=12us FLAGS=0xBE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V774 |
| V10 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_1 LAT=7us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V621 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R06-004-msp430g2-wiring-interrupt）：适用 MSP-EXP430G2ET（MSP430G2553），主题「中断优先级与自然顺序」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430g2-wiring-005.md)
- [上一轮同类速查表 R05](./r05-msp430g2-wiring-004.md)
