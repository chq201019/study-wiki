---
title: "MSP430F6xx 外设/寄存器速查表：JTAG / SBW 调试（MSP430F6638）"
description: "MSP430F6xx 外设/寄存器速查表：JTAG / SBW 调试；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：JTAG / SBW 调试（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **JTAG / SBW 调试**：关键寄存器/接口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；配置与用法：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；易错/边界：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
2. **ADC12（F5xx/FR59）** 寄存器组：ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；使用要点：12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；限制条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射；初始化前先确认外设时钟/引脚复用与复位值。
3. **USCI / eUSCI SPI** — 配置入口 UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；边界条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
5. **UCS（F5xx/FR59）** 寄存器组：UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2；使用要点：统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志；限制条件：初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算；初始化前先确认外设时钟/引脚复用与复位值。
6. **Flash 控制器（F5xx 等）** — 配置入口 FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；段擦除/块擦除/字节写；Flash 时钟分频；保护位；边界条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / 运放**：关键寄存器/接口 CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；配置与用法：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；易错/边界：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南。
8. **SD24（F6xx）** 寄存器组：SD24CTL / SD24CCTLx / SD24MEMx；使用要点：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；限制条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；初始化前先确认外设时钟/引脚复用与复位值。
9. **USCI/eUSCI I2C** — 配置入口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；边界条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **时钟系统（G2）**：关键寄存器/接口 DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；配置与用法：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；易错/边界：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度。
11. **USCI / eUSCI UART** 寄存器组：G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；使用要点：F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；限制条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO 中断** — 配置入口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；边界条件：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| JTAG / SBW 调试 | JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI | F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置 | SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流 |
| ADC12（F5xx/FR59） | ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV | 12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运 | 参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射 |
| USCI / eUSCI SPI | UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF | SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制 | SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同 |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| UCS（F5xx/FR59） | UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2 | 统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志 | 初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算 |
| Flash 控制器（F5xx 等） | FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动 | 段擦除/块擦除/字节写；Flash 时钟分频；保护位 | 写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中 |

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
    // 备注：JTAG / SBW 调试
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

在 MSP430F6638 上落实「JTAG / SBW 调试」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
- 边界条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「JTAG / SBW 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「JTAG / SBW 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-005](./r01-msp430f6xx-periph-005.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F67](./r01-msp430f6xx-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：GPIO（MSP430F67791](./r01-msp430f6xx-periph-004.md)
