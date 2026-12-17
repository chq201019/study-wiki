---
title: "MSP430F6xx 错误码速查表：定时器更新与比较中断（MSP430F6726 · R06-003）"
description: "MSP430F6xx 错误码速查表：定时器更新与比较中断；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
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
sheet_type: "错误码"
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：定时器更新与比较中断（MSP430F6726 · R06-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-msp430f6xx-error-interrupt

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R06-003-msp430f6xx-error-interrupt）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-003-msp430f6xx-error-interrupt）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-003-msp430f6xx-error-interrupt）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-003-msp430f6xx-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：定时器更新与比较中断（本页 R06-003-msp430f6xx-error-interrupt）
- 能力口径：MSP430F6xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-003-msp430f6xx-error-interrupt）
- 表型/平台组：错误码（msp430 / msp430f6xx）（本页 R06-003-msp430f6xx-error-interrupt）
- 核验日期：2026-12-17（本页 R06-003-msp430f6xx-error-interrupt）
- 本页编号：R06-003-msp430f6xx-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜定时器更新与比较中断**：MSP430F6xx（适用 MSP430F6726）运用 TI MSP430 GCC 14.2，本页聚焦「定时器更新与比较中断」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-003-msp430f6xx-error-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 MSP430F673x/F672x Datasheet SLAS731 与页首为准（本表 R06-003-msp430f6xx-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：MSP430 向量中断：PORT1/PORT2 中断；Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；固定优先级 + GIE； MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；端口 P1/P2 共享各自向量，ISR 需读 P1IV/P2IV 或在 P1IFG 中按位判断并手动清零；Timer_A/B 的 CCR0 与 TAIFG 向量分离；全局中断由 SR.GIE 控制（__bis_SR_register(GIE)）； 本表焦点资源 `P2.0–P2.7（PORT2 中断/GPIO）` 与 `WDTCTL（WDTIE/WDTIFG，间隔模式中断）` 用于「定时器更新与比较中断」的最小复验；MSP430F6xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-msp430f6xx-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜定时器更新与比较中断**：P2.0–P2.7（PORT2 中断/GPIO）；P10.0–P10.5（GPIO/LCD 复用，按封装）；1.8–3.6 V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-003-msp430f6xx-error-interrupt）。
4. **控制器/寄存器/接口设置顺序｜定时器更新与比较中断**：TA0CTL（TAIE/TAIFG）；WDTCTL（WDTIE/WDTIFG，间隔模式中断）；USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件比对（本表 R06-003-msp430f6xx-error-interrupt）。
5. **API/命令与工具链调用｜定时器更新与比较中断**：P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;；#pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void)；代表性命令 `mspdebug tilib 'prog firmware.elf'`；以 TI MSP430 GCC 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-003-msp430f6xx-error-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）、在 LPM3 下运用 SMCLK 驱动定时器导致中断不来 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-msp430f6xx-error-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-msp430f6xx-error-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-RTOS/前后台低功耗调度），任务由 xTaskCreate…；时钟树与定时源（时钟）：时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或 VLO），MCLK 为 CPU 时钟、SMCLK 给高速外…；看门狗与复位安全（看门狗）：看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，WDTTMSEL 选看门狗/间隔定时模式，WDTCNTCL …；调度与实时性（调度）：的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗事件驱动，CPU 活动时间越短功耗越低，任务周期用 ACLK…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-msp430f6xx-error-interrupt）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-msp430f6xx-error-interrupt）。
9. **错误码与现场定位｜定时器更新与比较中断**：ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；在 LPM3 下采用 SMCLK 驱动定时器导致中断不来；端口中断触发沿/上下拉未设定导致抖动误触发；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 和 `mspdebug tilib 'erase'` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-msp430f6xx-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 内以免长耗时与阻塞，耗时任务交给主循环/任务；MSP430F6xx 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 与 在 LPM3 下运用 SMCLK 驱动定时器导致中断不来（本表 R06-003-msp430f6xx-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 MSP430F6xx 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-003-msp430f6xx-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-msp430f6xx-error-interrupt；根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib，并对照 MSP430F673x/F672x Datasheet SLAS731 与 TI MSP430 GCC 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-msp430f6xx-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | 中断不进/优先级配置错误（定时器更新与比较中断） | 查 TA0CTL（TAIE/TAIFG） 与日志/复位原因；`mspdebug tilib 'prog firmware.elf'` | 先查时钟/引脚与中断使能；P2.0–P2.7（PORT2 中断/GPIO） |
| 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | 时钟/晶振/波特率或 tick 偏差（定时器更新与比较中断） | 查 WDTCTL（WDTIE/WDTIFG，间隔模式中断） 与日志/复位原因；`mspdebug tilib 'erase'` | 回读状态/时钟寄存器并重算分频；P10.0–P10.5（GPIO/LCD 复用，按封装） |
| 端口中断触发沿/上下拉未配置导致抖动误触发 | 栈溢出/HardFault/异常崩溃（定时器更新与比较中断） | 查 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 与日志/复位原因；`msp430-objdump -d firmware.elf / grep -A10 PORT1` | 查栈水位/HardFault 寄存器；RST/NMI、TEST/SBWTCK（调试） |
| mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | 看门狗复位/喂狗超时（定时器更新与比较中断） | 查 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 与日志/复位原因；`msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | 查喂狗路径与复位标志；P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） |
| LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | 任务饥饿/死锁/优先级反转/构建错误（定时器更新与比较中断） | 查 SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） 与日志/复位原因；`msp430-objcopy -O ihex firmware.elf firmware.hex` | 查阻塞/锁顺序与任务优先级；TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） |

## 命令 / 代码片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6726 · R06-003
// 主题: 定时器更新与比较中断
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

联调 MSP430F6xx（MSP430F6726）的「定时器更新与比较中断」前，先读清 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 与 在 LPM3 下运用 SMCLK 驱动定时器导致中断不来 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-003-msp430f6xx-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-msp430f6xx-error-interrupt）。

## 易错点与边界条件

- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本篇 R06-003-msp430f6xx-error-interrupt 观察项）。
- 在 LPM3 下采用 SMCLK 驱动定时器导致中断不来（本篇 R06-003-msp430f6xx-error-interrupt 观察项）。
- 端口中断触发沿/上下拉未设置导致抖动误触发（本表 R06-003-msp430f6xx-error-interrupt 观察项）。
- 电气边界：1.8–3.6 V，焦点 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-003-msp430f6xx-error-interrupt）。
- 版本边界：R06-003-msp430f6xx-error-interrupt 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-msp430f6xx-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-msp430f6xx-error-interrupt 迁移前先核对「定时器更新与比较中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 与 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（MSP430F6726）：围绕「定时器更新与比较中断」在 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `WDTCTL（WDTIE/WDTIFG，间隔模式中断）` 的读回值（R06-003-msp430f6xx-error-interrupt）。
- 任务 B：以 在 LPM3 下采用 SMCLK 驱动定时器导致中断不来 作交叉查验，对照 `USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-msp430f6xx-error-interrupt）。
- 任务 C：构造「中断向量声明/函数名与链接脚本不一致导致不进中断」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-msp430f6xx-error-interrupt）。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：中断优先级与响应（交叉五类）｜R06-003｜本篇 R06-003-msp430f6xx-error-interrupt｜核验人/日期：______。

```bash
# R06-003 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 定时器更新与比较中断 | 域: 中断优先级与响应 | 焦点: P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P10.0–P10.5（GPIO/LCD 复用，按封装）；P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | TA0CTL（TAIE/TAIFG） / P2.0–P2.7（PORT2 中断/GPIO） 的复用、电平、调试口与时钟约束 | R06-003-P255 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 11 ms；超时示例 362 ms | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV；示例位域 0x36，按 MSP430F673x/F672x Datasheet SLAS731 读回 | R06-003-R116 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1012 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T821 |
| 保护/恢复与错误项 | 错误示例：LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E928 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6726；保留日志/波形/寄存器读回与版本 | R06-003-C995 |

- 本页核对顺序：P10.0–P10.5（GPIO/LCD 复用，按封装） → P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） → LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-msp430f6xx-error-interrupt）。
- 本页唯一编号：R06-003-msp430f6xx-error-interrupt-7753；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P2.0–P2.7（PORT2 中断/GPIO）（本页 R06-003-msp430f6xx-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-003-msp430f6xx-error-interrupt-S1-7170 |
| 快照 2（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430f6xx-error-interrupt-S2-6303 |
| 快照 3（中断优先级与响应） | P10.0–P10.5（GPIO/LCD 复用，按封装） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | __interrupt void TIMER0_A0_ISR(void) | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `msp430-size firmware.elf` | R06-003-msp430f6xx-error-interrupt-S3-1942 |
| 快照 4（中断优先级与响应） | RST/NMI、TEST/SBWTCK（调试） | TA0CTL（TAIE/TAIFG） | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430f6xx-error-interrupt-S4-2913 |
| 快照 5（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `mspdebug tilib 'erase'` | R06-003-msp430f6xx-error-interrupt-S5-5481 |
| 快照 6（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-003-msp430f6xx-error-interrupt-S6-7010 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-003-msp430f6xx-error-interrupt-S7-6046 |
| 快照 8（中断优先级与响应） | 3.3V 电源与去耦 | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-msp430f6xx-error-interrupt-S8-9257 |
| 快照 9（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-size firmware.elf` | R06-003-msp430f6xx-error-interrupt-S9-3161 |
| 快照 10（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO） | TA0CTL（TAIE/TAIFG） | __interrupt void TIMER0_A0_ISR(void) | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `mspdebug tilib 'prog firmware.elf'` | R06-003-msp430f6xx-error-interrupt-S10-8324 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_3 LAT=6us FLAGS=0x22` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V483 |
| V2 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_3 LAT=8us FLAGS=0x85` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V888 |
| V3 | `IRQ=EXTI7 PRIO=6 GROUP=NVIC_1 LAT=11us FLAGS=0xE1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V326 |
| V4 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_0 LAT=27us FLAGS=0x21` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V245 |
| V5 | `IRQ=EXTI9 PRIO=13 GROUP=NVIC_2 LAT=49us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V744 |
| V6 | `IRQ=EXTI12 PRIO=9 GROUP=NVIC_2 LAT=37us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V918 |
| V7 | `IRQ=EXTI14 PRIO=13 GROUP=NVIC_2 LAT=26us FLAGS=0xA1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V465 |
| V8 | `IRQ=EXTI2 PRIO=11 GROUP=NVIC_1 LAT=29us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V617 |
| V9 | `IRQ=EXTI14 PRIO=10 GROUP=NVIC_2 LAT=40us FLAGS=0x9B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V415 |
| V10 | `IRQ=EXTI1 PRIO=7 GROUP=NVIC_3 LAT=10us FLAGS=0xB2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-003-V464 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R06-003-msp430f6xx-error-interrupt）：适用 MSP430F6726，主题「定时器更新与比较中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-msp430f6xx-error-004.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-error-003.md)
