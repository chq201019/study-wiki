---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430G2553IN20）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）；适用 MSP430G2553IN20 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553IN20 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430G2553IN20）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2553IN20）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553IN20（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **FRAM（FR59xx）**：关键寄存器/接口 FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；配置与用法：铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；易错/边界：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同。
2. **ADC10 / ADC12** 寄存器组：G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；使用要点：10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；限制条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；初始化前先确认外设时钟/引脚复用与复位值。
3. **FRAM / Flash** — 配置入口 FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；边界条件：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **LCD 控制器（F6xx）**：关键寄存器/接口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；配置与用法：段码式 LCD 驱动；多路复用/偏置；低功耗显示；易错/边界：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新。
5. **JTAG / SBW 调试** 寄存器组：JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；使用要点：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；限制条件：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流；初始化前先确认外设时钟/引脚复用与复位值。
6. **Timer_A / Timer_B** — 配置入口 TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；边界条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **DMA / 低功耗**：关键寄存器/接口 DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；配置与用法：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；易错/边界：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电。
8. **GPIO** 寄存器组：PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；使用要点：端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；限制条件：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断；初始化前先确认外设时钟/引脚复用与复位值。
9. **WDT / 复位** — 配置入口 WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；边界条件：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB（F5529/F6xx 按型号）**：关键寄存器/接口 USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；配置与用法：USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；易错/边界：USB 初始化复杂；不同封装/型号外设差异查具体数据手册。
11. **USCI/eUSCI SPI** 寄存器组：UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；使用要点：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；限制条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；初始化前先确认外设时钟/引脚复用与复位值。
12. **USCI / eUSCI I2C** — 配置入口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；边界条件：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| FRAM（FR59xx） | FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU | 铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH | 写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同 |
| ADC10 / ADC12 | G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL | 10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配 | 输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存 |
| FRAM / Flash | FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx） | FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除 | FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| JTAG / SBW 调试 | JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI | F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置 | SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流 |
| Timer_A / Timer_B | TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似 | 16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源 | 输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异 |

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
    // 备注：FRAM（FR59xx）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

用于 MSP430G2 LaunchPad 项目评审时，可按「FRAM（FR59xx）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP430G2553IN20 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同。
- 边界条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「FRAM（FR59xx）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「FRAM（FR59xx）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-004](./r01-msp430g2-periph-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：ADC10（G2）（MSP430G22](./r01-msp430g2-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2E](./r01-msp430g2-periph-009.md)
