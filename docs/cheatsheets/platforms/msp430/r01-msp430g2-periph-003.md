---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP430G2231）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：USB（F5529/F6xx 按型号）；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB（F5529/F6xx 按型号）**：关键寄存器/接口 USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；配置与用法：USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；易错/边界：USB 初始化复杂；不同封装/型号外设差异查具体数据手册。
2. **USCI/eUSCI SPI** 寄存器组：UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；使用要点：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；限制条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；初始化前先确认外设时钟/引脚复用与复位值。
3. **LCD 控制器（F6xx）** — 配置入口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；段码式 LCD 驱动；多路复用/偏置；低功耗显示；边界条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **WDT / 复位**：关键寄存器/接口 WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；配置与用法：上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；易错/边界：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位。
5. **ADC10 / ADC12** 寄存器组：G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；使用要点：10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；限制条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；初始化前先确认外设时钟/引脚复用与复位值。
6. **定时器 / RTC（F5xx）** — 配置入口 RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；日历时钟；闹钟/校准；低功耗保持；边界条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **时钟系统**：关键寄存器/接口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；配置与用法：DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；易错/边界：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同。
8. **时钟系统（G2）** 寄存器组：DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；使用要点：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；限制条件：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度；初始化前先确认外设时钟/引脚复用与复位值。
9. **比较器 / 运放** — 配置入口 CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；模拟比较器可低功耗监测阈值；内置运放用于传感器放大；边界条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC12（F5xx/FR59）**：关键寄存器/接口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；配置与用法：12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；易错/边界：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射。
11. **USCI（G2）/ eUSCI（F5xx+）UART** 寄存器组：UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF；使用要点：异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式；限制条件：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表；初始化前先确认外设时钟/引脚复用与复位值。
12. **USCI/eUSCI I2C** — 配置入口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；边界条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USB（F5529/F6xx 按型号） | USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0 | USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线 | USB 初始化复杂；不同封装/型号外设差异查具体数据手册 |
| USCI/eUSCI SPI | UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF | SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制 | 与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| WDT / 复位 | WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL） | 上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查 | WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位 |
| ADC10 / ADC12 | G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL | 10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配 | 输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存 |
| 定时器 / RTC（F5xx） | RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B | 日历时钟；闹钟/校准；低功耗保持 | RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电 |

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
    // 备注：USB（F5529/F6xx 按型号）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430G2 LaunchPad 的「USB（F5529/F6xx 按型号）」往往牵涉时钟、复用与电平三处约束，MSP430G2231 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：USB 初始化复杂；不同封装/型号外设差异查具体数据手册。
- 边界条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「USB（F5529/F6xx 按型号）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB（F5529/F6xx 按型号）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-005](./r01-msp430g2-periph-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：比较器 / 运放 / SD24（MSP](./r01-msp430g2-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：USCI / eUSCI I2C（MS](./r01-msp430g2-periph-004.md)
