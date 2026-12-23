---
title: "MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6638）"
description: "MSP430F6xx 外设/寄存器速查表：ADC10（G2）；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC10（G2）**：关键寄存器/接口 ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；配置与用法：10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；易错/边界：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
2. **比较器 / 运放 / SD24** 寄存器组：CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；使用要点：低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；限制条件：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南；初始化前先确认外设时钟/引脚复用与复位值。
3. **USCI/eUSCI SPI** — 配置入口 UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；边界条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC12（F5xx/FR59）**：关键寄存器/接口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；配置与用法：12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；易错/边界：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射。
5. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
6. **USCI / eUSCI UART** — 配置入口 G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；边界条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 中断**：关键寄存器/接口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；配置与用法：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；易错/边界：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表。
8. **USCI / eUSCI I2C** 寄存器组：UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；使用要点：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；限制条件：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用；初始化前先确认外设时钟/引脚复用与复位值。
9. **USCI / eUSCI SPI** — 配置入口 UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；边界条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SD24（F6xx）**：关键寄存器/接口 SD24CTL / SD24CCTLx / SD24MEMx；配置与用法：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；易错/边界：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
11. **LCD 控制器（F6xx）** 寄存器组：LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；使用要点：段码式 LCD 驱动；多路复用/偏置；低功耗显示；限制条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；初始化前先确认外设时钟/引脚复用与复位值。
12. **Timer_A / Timer_B** — 配置入口 TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；边界条件：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC10（G2） | ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1 | 10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运 | ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定 |
| 比较器 / 运放 / SD24 | CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx） | 低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等） | 模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南 |
| USCI/eUSCI SPI | UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF | SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制 | 与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误 |
| ADC12（F5xx/FR59） | ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV | 12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运 | 参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射 |
| DMA / 低功耗 | DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5） | DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域 | 唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电 |
| USCI / eUSCI UART | G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV | F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA | G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码 |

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

在 MSP430F6638 上落实「ADC10（G2）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
- 边界条件：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南。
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
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-010](./r01-msp430f6xx-periph-010.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：USCI / eUSCI SPI（MSP430F677](./r01-msp430f6xx-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：P2.0–P2.7（MSP430F6736](./r01-msp430f6xx-pinout-001.md)
