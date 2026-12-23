---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Timer_A / Timer_B**：关键寄存器/接口 TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；配置与用法：16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；易错/边界：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异。
2. **看门狗 WDT** 寄存器组：WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；使用要点：看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；限制条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC10 / ADC12** — 配置入口 G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；边界条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA 控制器**：关键寄存器/接口 DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；配置与用法：可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；易错/边界：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置。
5. **比较器 / 运放** 寄存器组：CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；使用要点：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；限制条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC10（G2）** — 配置入口 ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；边界条件：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **时钟系统（G2）**：关键寄存器/接口 DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；配置与用法：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；易错/边界：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度。
8. **FRAM（FR59xx）** 寄存器组：FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；使用要点：铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；限制条件：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **USCI/eUSCI I2C** — 配置入口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；边界条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
11. **SYS / 复位 / 中断** 寄存器组：SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；使用要点：复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；限制条件：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序；初始化前先确认外设时钟/引脚复用与复位值。
12. **Flash 控制器（F5xx 等）** — 配置入口 FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；段擦除/块擦除/字节写；Flash 时钟分频；保护位；边界条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Timer_A / Timer_B | TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似 | 16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源 | 输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异 |
| 看门狗 WDT | WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL | 看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms） | 写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置 |
| ADC10 / ADC12 | G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL | 10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配 | 输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存 |
| DMA 控制器 | DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ | 可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择 | DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置 |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |
| ADC10（G2） | ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1 | 10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运 | ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定 |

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
    // 备注：Timer_A / Timer_B
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430G2 LaunchPad 的「Timer_A / Timer_B」问题时，先对照本表确认 MSP-EXP430G2ET (MSP430G2553) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异。
- 边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「Timer_A / Timer_B」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Timer_A / Timer_B」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-011](./r01-msp430g2-periph-011.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：CCS 调试器连接失败/固件更新（MSP43](./r01-msp430g2-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：比较器 / 运放 / SD24（MSP](./r01-msp430g2-periph-002.md)
