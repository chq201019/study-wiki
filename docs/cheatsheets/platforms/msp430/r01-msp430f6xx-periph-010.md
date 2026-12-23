---
title: "MSP430F6xx 外设/寄存器速查表：USCI / eUSCI SPI（MSP430F6779）"
description: "MSP430F6xx 外设/寄存器速查表：USCI / eUSCI SPI；适用 MSP430F6779 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：USCI / eUSCI SPI（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6779）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USCI / eUSCI SPI**：关键寄存器/接口 UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；配置与用法：SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；易错/边界：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同。
2. **时钟系统（G2）** 寄存器组：DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；使用要点：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；限制条件：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度；初始化前先确认外设时钟/引脚复用与复位值。
3. **LCD 控制器（F6xx）** — 配置入口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；段码式 LCD 驱动；多路复用/偏置；低功耗显示；边界条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
5. **低功耗模式** 寄存器组：LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；使用要点：关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；限制条件：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED；初始化前先确认外设时钟/引脚复用与复位值。
6. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USB（F5529/F6xx 按型号）**：关键寄存器/接口 USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；配置与用法：USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；易错/边界：USB 初始化复杂；不同封装/型号外设差异查具体数据手册。
8. **SD24（F6xx）** 寄存器组：SD24CTL / SD24CCTLx / SD24MEMx；使用要点：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；限制条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；初始化前先确认外设时钟/引脚复用与复位值。
9. **JTAG / SBW 调试** — 配置入口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；边界条件：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Timer_A / Timer_B**：关键寄存器/接口 TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；配置与用法：16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；易错/边界：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志。
11. **USCI / eUSCI UART** 寄存器组：G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；使用要点：F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；限制条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO** — 配置入口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；边界条件：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USCI / eUSCI SPI | UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF | SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制 | SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同 |
| 时钟系统（G2） | DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ | DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz | DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| 低功耗模式 | LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5） | 关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源 | 唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED |
| 时钟系统 | G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7） | DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置 | LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同 |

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
    // 备注：USCI / eUSCI SPI
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430F6xx 的「USCI / eUSCI SPI」检查单：硬件上先查 MSP430F6779 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同。
- 边界条件：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「USCI / eUSCI SPI」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USCI / eUSCI SPI」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-008](./r01-msp430f6xx-periph-008.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6736](./r01-msp430f6xx-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6638](./r01-msp430f6xx-periph-011.md)
