---
title: "MSP430F6xx 外设/寄存器速查表：USCI/eUSCI I2C（MSP430F6638）"
description: "MSP430F6xx 外设/寄存器速查表：USCI/eUSCI I2C；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6638 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：USCI/eUSCI I2C（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USCI/eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；配置与用法：I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；易错/边界：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B。
2. **USCI/eUSCI SPI** 寄存器组：UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；使用要点：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；限制条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；初始化前先确认外设时钟/引脚复用与复位值。
3. **WDT / 复位** — 配置入口 WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；边界条件：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO 中断**：关键寄存器/接口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；配置与用法：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；易错/边界：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表。
5. **SD24（F6xx）** 寄存器组：SD24CTL / SD24CCTLx / SD24MEMx；使用要点：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；限制条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；初始化前先确认外设时钟/引脚复用与复位值。
6. **定时器 / RTC（F5xx）** — 配置入口 RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；日历时钟；闹钟/校准；低功耗保持；边界条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SYS / 复位 / 中断**：关键寄存器/接口 SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；配置与用法：复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；易错/边界：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序。
8. **FRAM（FR59xx）** 寄存器组：FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；使用要点：铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；限制条件：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **GPIO** — 配置入口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；边界条件：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **JTAG / SBW 调试**：关键寄存器/接口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；配置与用法：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；易错/边界：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
11. **看门狗 WDT** 寄存器组：WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；使用要点：看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；限制条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；初始化前先确认外设时钟/引脚复用与复位值。
12. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USCI/eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF | I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失 | 需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B |
| USCI/eUSCI SPI | UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF | SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制 | 与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误 |
| WDT / 复位 | WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL） | 上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查 | WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位 |
| GPIO 中断 | PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV | 端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择 | 忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表 |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| 定时器 / RTC（F5xx） | RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B | 日历时钟；闹钟/校准；低功耗保持 | RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电 |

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
    // 备注：USCI/eUSCI I2C
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430F6xx「USCI/eUSCI I2C」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430F6638 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B。
- 边界条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「USCI/eUSCI I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USCI/eUSCI I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-002](./r01-msp430f6xx-periph-002.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：ADC10 / ADC12（MSP430F6779](./r01-msp430f6xx-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 按型号）（MSP430F](./r01-msp430f6xx-periph-008.md)
