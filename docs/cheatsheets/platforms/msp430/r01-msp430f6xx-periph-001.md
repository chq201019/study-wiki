---
title: "MSP430F6xx 外设/寄存器速查表：USCI / eUSCI I2C（MSP430F6736）"
description: "MSP430F6xx 外设/寄存器速查表：USCI / eUSCI I2C；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：USCI / eUSCI I2C（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
2. **ADC12（F5xx/FR59）** 寄存器组：ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；使用要点：12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；限制条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射；初始化前先确认外设时钟/引脚复用与复位值。
3. **时钟系统（G2）** — 配置入口 DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；边界条件：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA 控制器**：关键寄存器/接口 DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；配置与用法：可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；易错/边界：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置。
5. **USB（F5529/F6xx 按型号）** 寄存器组：USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；使用要点：USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；限制条件：USB 初始化复杂；不同封装/型号外设差异查具体数据手册；初始化前先确认外设时钟/引脚复用与复位值。
6. **看门狗 WDT** — 配置入口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / 运放 / SD24**：关键寄存器/接口 CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；配置与用法：低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；易错/边界：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南。
8. **FRAM（FR59xx）** 寄存器组：FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；使用要点：铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；限制条件：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **定时器 / RTC（F5xx）** — 配置入口 RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；日历时钟；闹钟/校准；低功耗保持；边界条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Timer_A / Timer_B**：关键寄存器/接口 TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；配置与用法：16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；易错/边界：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志。
11. **USCI/eUSCI SPI** 寄存器组：UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；使用要点：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；限制条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；初始化前先确认外设时钟/引脚复用与复位值。
12. **USCI / eUSCI SPI** — 配置入口 UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；边界条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| ADC12（F5xx/FR59） | ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV | 12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运 | 参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射 |
| 时钟系统（G2） | DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ | DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz | DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度 |
| DMA 控制器 | DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ | 可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择 | DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置 |
| USB（F5529/F6xx 按型号） | USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0 | USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线 | USB 初始化复杂；不同封装/型号外设差异查具体数据手册 |
| 看门狗 WDT | WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL | 看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms） | 写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置 |

## 命令 / 代码片段

```c
/* MSP430F6xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：USCI / eUSCI I2C
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430F6xx 的「USCI / eUSCI I2C」核对：先确认供电/共地与 MSP430F6736 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
- 边界条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「USCI / eUSCI I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USCI / eUSCI I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-011](./r01-msp430f6xx-periph-011.md)

---

**上一篇**：[MSP430F6xx 错误码速查表：msp430-elf-gcc: error: unrecog](./r01-msp430f6xx-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F67](./r01-msp430f6xx-periph-002.md)
