---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：USCI / eUSCI I2C（MSP430G2553IN20）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：USCI / eUSCI I2C；适用 MSP430G2553IN20 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：USCI / eUSCI I2C（MSP430G2553IN20）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2553IN20）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553IN20（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
2. **Flash 控制器（F5xx 等）** 寄存器组：FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；使用要点：段擦除/块擦除/字节写；Flash 时钟分频；保护位；限制条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC12（F5xx/FR59）** — 配置入口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；边界条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SD24（F6xx）**：关键寄存器/接口 SD24CTL / SD24CCTLx / SD24MEMx；配置与用法：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；易错/边界：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
5. **USCI/eUSCI I2C** 寄存器组：UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；使用要点：I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；限制条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；初始化前先确认外设时钟/引脚复用与复位值。
6. **Timer_A / Timer_B** — 配置入口 TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；边界条件：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USCI/eUSCI SPI**：关键寄存器/接口 UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；配置与用法：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；易错/边界：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误。
8. **低功耗模式** 寄存器组：LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；使用要点：关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；限制条件：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC10 / ADC12** — 配置入口 G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；边界条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **时钟系统（G2）**：关键寄存器/接口 DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；配置与用法：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；易错/边界：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度。
11. **GPIO 中断** 寄存器组：PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；使用要点：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；限制条件：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表；初始化前先确认外设时钟/引脚复用与复位值。
12. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| Flash 控制器（F5xx 等） | FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动 | 段擦除/块擦除/字节写；Flash 时钟分频；保护位 | 写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中 |
| ADC12（F5xx/FR59） | ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV | 12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运 | 参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射 |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| USCI/eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF | I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失 | 需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B |
| Timer_A / Timer_B | TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx | 16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式 | Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志 |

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
    // 备注：USCI / eUSCI I2C
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430G2 LaunchPad 的「USCI / eUSCI I2C」核对：先确认供电/共地与 MSP430G2553IN20 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
- 边界条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「USCI / eUSCI I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USCI / eUSCI I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-007](./r01-msp430g2-periph-007.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：USB（F5529/F6xx 按型号）](./r01-msp430g2-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2E](./r01-msp430g2-periph-005.md)
