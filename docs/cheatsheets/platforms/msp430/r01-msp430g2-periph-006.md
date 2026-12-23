---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（MSP430G2452）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Timer_A / Timer_B**：关键寄存器/接口 TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；配置与用法：16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；易错/边界：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志。
2. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
3. **Timer_A / Timer_B** — 配置入口 TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；边界条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC10 / ADC12**：关键寄存器/接口 G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；配置与用法：10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；易错/边界：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存。
5. **SYS / 复位 / 中断** 寄存器组：SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；使用要点：复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；限制条件：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序；初始化前先确认外设时钟/引脚复用与复位值。
6. **看门狗 WDT** — 配置入口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **WDT / 复位**：关键寄存器/接口 WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；配置与用法：上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；易错/边界：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位。
8. **DMA 控制器** 寄存器组：DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；使用要点：可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；限制条件：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置；初始化前先确认外设时钟/引脚复用与复位值。
9. **定时器 / RTC（F5xx）** — 配置入口 RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；日历时钟；闹钟/校准；低功耗保持；边界条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SD24（F6xx）**：关键寄存器/接口 SD24CTL / SD24CCTLx / SD24MEMx；配置与用法：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；易错/边界：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
11. **FRAM / Flash** 寄存器组：FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；使用要点：FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；限制条件：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断；初始化前先确认外设时钟/引脚复用与复位值。
12. **USCI / eUSCI SPI** — 配置入口 UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；边界条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Timer_A / Timer_B | TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx | 16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式 | Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志 |
| DMA / 低功耗 | DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5） | DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域 | 唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电 |
| Timer_A / Timer_B | TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似 | 16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源 | 输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异 |
| ADC10 / ADC12 | G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL | 10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配 | 输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存 |
| SYS / 复位 / 中断 | SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation | 复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理 | 读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序 |
| 看门狗 WDT | WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL | 看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms） | 写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置 |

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
    // 备注：Timer_A / Timer_B
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

在 MSP430G2452 上落实「Timer_A / Timer_B」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志。
- 边界条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「Timer_A / Timer_B」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Timer_A / Timer_B」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-011](./r01-msp430g2-periph-011.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2E](./r01-msp430g2-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：ADC10（G2）（MSP430G22](./r01-msp430g2-periph-007.md)
