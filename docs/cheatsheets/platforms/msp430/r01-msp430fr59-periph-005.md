---
title: "MSP430FR59xx 外设/寄存器速查表：GPIO（MSP430FR5969）"
description: "MSP430FR59xx 外设/寄存器速查表：GPIO；适用 MSP430FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：GPIO（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO**：关键寄存器/接口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；配置与用法：端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；易错/边界：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断。
2. **Timer_A / Timer_B** 寄存器组：TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；使用要点：16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；限制条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；初始化前先确认外设时钟/引脚复用与复位值。
3. **看门狗 WDT** — 配置入口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA / 低功耗**：关键寄存器/接口 DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；配置与用法：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；易错/边界：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电。
5. **USCI（G2）/ eUSCI（F5xx+）UART** 寄存器组：UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF；使用要点：异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式；限制条件：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表；初始化前先确认外设时钟/引脚复用与复位值。
6. **SD24（F6xx）** — 配置入口 SD24CTL / SD24CCTLx / SD24MEMx；24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；边界条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
8. **LCD 控制器（F6xx）** 寄存器组：LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；使用要点：段码式 LCD 驱动；多路复用/偏置；低功耗显示；限制条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；初始化前先确认外设时钟/引脚复用与复位值。
9. **Flash 控制器（F5xx 等）** — 配置入口 FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；段擦除/块擦除/字节写；Flash 时钟分频；保护位；边界条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **比较器 / 运放 / SD24**：关键寄存器/接口 CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；配置与用法：低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；易错/边界：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南。
11. **USCI / eUSCI UART** 寄存器组：G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；使用要点：F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；限制条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；初始化前先确认外设时钟/引脚复用与复位值。
12. **USB（F5529/F6xx 按型号）** — 配置入口 USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；边界条件：USB 初始化复杂；不同封装/型号外设差异查具体数据手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO | PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV | 端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能 | G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断 |
| Timer_A / Timer_B | TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似 | 16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源 | 输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异 |
| 看门狗 WDT | WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL | 看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms） | 写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置 |
| DMA / 低功耗 | DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5） | DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域 | 唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电 |
| USCI（G2）/ eUSCI（F5xx+）UART | UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF | 异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式 | BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表 |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |

## 命令 / 代码片段

```c
/* MSP430FR59xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：GPIO
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430FR59xx「GPIO」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430FR5969 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断。
- 边界条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「GPIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430fr59-periph-002](./r01-msp430fr59-periph-002.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：SD24（F6xx）（MSP430FR5949](./r01-msp430fr59-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：RST/NMI / TEST（MSP430FR5969](./r01-msp430fr59-pinout-001.md)
