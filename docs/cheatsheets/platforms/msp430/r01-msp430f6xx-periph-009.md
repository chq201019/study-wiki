---
title: "MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6736）"
description: "MSP430F6xx 外设/寄存器速查表：ADC10（G2）；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC10（G2）**：关键寄存器/接口 ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；配置与用法：10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；易错/边界：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
2. **WDT / 复位** 寄存器组：WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；使用要点：上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；限制条件：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC10 / ADC12** — 配置入口 G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；边界条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **JTAG / SBW 调试**：关键寄存器/接口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；配置与用法：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；易错/边界：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
5. **时钟系统（G2）** 寄存器组：DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；使用要点：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；限制条件：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度；初始化前先确认外设时钟/引脚复用与复位值。
6. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **低功耗模式**：关键寄存器/接口 LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；配置与用法：关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；易错/边界：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED。
8. **Timer_A / Timer_B** 寄存器组：TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；使用要点：16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；限制条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；初始化前先确认外设时钟/引脚复用与复位值。
9. **看门狗 WDT** — 配置入口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB（F5529/F6xx 按型号）**：关键寄存器/接口 USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；配置与用法：USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；易错/边界：USB 初始化复杂；不同封装/型号外设差异查具体数据手册。
11. **USCI/eUSCI I2C** 寄存器组：UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；使用要点：I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；限制条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；初始化前先确认外设时钟/引脚复用与复位值。
12. **ADC12（F5xx/FR59）** — 配置入口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；边界条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC10（G2） | ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1 | 10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运 | ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定 |
| WDT / 复位 | WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL） | 上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查 | WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位 |
| ADC10 / ADC12 | G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL | 10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配 | 输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存 |
| JTAG / SBW 调试 | JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI | F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置 | SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流 |
| 时钟系统（G2） | DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ | DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz | DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度 |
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
    // 备注：ADC10（G2）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430F6xx 的「ADC10（G2）」核对：先确认供电/共地与 MSP430F6736 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
- 边界条件：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「ADC10（G2）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC10（G2）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-006](./r01-msp430f6xx-periph-006.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP430F](./r01-msp430f6xx-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：USCI / eUSCI SPI（MSP430F677](./r01-msp430f6xx-periph-010.md)
