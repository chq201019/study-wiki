---
title: "MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入（MSP430G2 LaunchPad）（MSP430G2452）"
description: "MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入（MSP430G2 LaunchPad）；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入（MSP430G2 LaunchPad）（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入（MSP430G2 LaunchPad）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P2.0**（GPIO / TA1.1 / A8 / CA8 / UCB0 按型号）：可作片选或普通 GPIO；注意 G2452 等型号端口功能差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **时钟** 支持 DCOCTL / BCSCTL1–3 / CALDCO_1MHZ；边界条件：DCO 校准值保存在 Flash 信息段；注意 ACLK 来源与 LFXT1 失效标志；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Timer_A**：复用/功能为 TA0CTL / TA0CCTL / TA0CCR / TA0R；电气与使用约束：16-bit 定时器 TA0/TA1（G2553）；SMCLK 默认约 1MHz。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **RST/NMI**（复位 / NMI / SBWTCK（TEST））：SBW 调试需要 RST/NMI 与 TEST 两线；复位脚复用需谨慎；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P1.0** 支持 GPIO / TA0CLK / ACLK / A0 / CA0 / LED1（G2 LaunchPad）；边界条件：3.3V 逻辑；LaunchPad LED1 低/高电平点亮按板卡 revision 核对，串联限流电阻；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P1.2**：复用/功能为 GPIO / TA0.1 / A2 / CA2 / UCA0TXD；电气与使用约束：UART A0 TX / PWM TA0.1；串口 9600/115200 需 SMCLK 与 BRR/MCTL 匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash/PSRAM/存储占用（MSP430G2 LaunchPad）**（16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（MSP430G2 LaunchPad）** 支持 1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **看门狗 WDT+**：复用/功能为 WDTCTL（WDTPW=0x5A00，写错立即复位）；电气与使用约束：上电默认 WDT 开启；程序开头需 `WDTCTL = WDTPW | WDTHOLD` 或定时喂狗。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **USCI_A0 / B0**（UCA0CTL/BR/MCTL/TXBUF/RXBUF；UCB0CTL/I2C/SPI）：G2553 中文档通常 UCA0 用于 UART、UCB0 用于 SPI/I2C；Interrupt 向量不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **串口/总线默认引脚（MSP430G2 LaunchPad）** 支持 UART TX=P1.2（UCA0TXD）、RX=P1.1（UCA0RXD）；I2C SDA=P1.7（USCI_B0 SDA）、SCL=P1.6（USCI_B0 SCL）；SPI MOSI=P1.7（UCB0SIMO）、SCK=P1.5（UCB0CLK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/模拟输入（MSP430G2 LaunchPad） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| P2.0 | GPIO / TA1.1 / A8 / CA8 / UCB0 按型号 | 可作片选或普通 GPIO；注意 G2452 等型号端口功能差异 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| 时钟 | DCOCTL / BCSCTL1–3 / CALDCO_1MHZ | DCO 校准值保存在 Flash 信息段；注意 ACLK 来源与 LFXT1 失效标志 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| Timer_A | TA0CTL / TA0CCTL / TA0CCR / TA0R | 16-bit 定时器 TA0/TA1（G2553）；SMCLK 默认约 1MHz | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| RST/NMI | 复位 / NMI / SBWTCK（TEST） | SBW 调试需要 RST/NMI 与 TEST 两线；复位脚复用需谨慎 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| P1.0 | GPIO / TA0CLK / ACLK / A0 / CA0 / LED1（G2 LaunchPad） | 3.3V 逻辑；LaunchPad LED1 低/高电平点亮按板卡 revision 核对，串联限流电阻 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430G2 LaunchPad MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：ADC/模拟输入（MSP430G2 LaunchPad）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430G2 LaunchPad 的「ADC/模拟输入（MSP430G2 LaunchPad）」问题时，先对照本表确认 MSP430G2452 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：可作片选或普通 GPIO；注意 G2452 等型号端口功能差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「ADC/模拟输入（MSP430G2 LaunchPad）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/模拟输入（MSP430G2 LaunchPad）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430g2-pinout-001](./r01-msp430g2-pinout-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：电气与驱动能力（MSP430G2 Laun](./r01-msp430g2-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：PWM/定时器资源（MSP430G2 La](./r01-msp430g2-pinout-007.md)
