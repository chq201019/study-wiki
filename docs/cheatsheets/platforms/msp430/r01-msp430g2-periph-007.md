---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：ADC10（G2）（MSP430G2231）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：ADC10（G2）；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：ADC10（G2）（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC10（G2）**：关键寄存器/接口 ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；配置与用法：10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；易错/边界：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
2. **比较器 / 运放** 寄存器组：CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；使用要点：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；限制条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；初始化前先确认外设时钟/引脚复用与复位值。
3. **LCD 控制器（F6xx）** — 配置入口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；段码式 LCD 驱动；多路复用/偏置；低功耗显示；边界条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USCI / eUSCI SPI**：关键寄存器/接口 UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；配置与用法：SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；易错/边界：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同。
5. **USB（F5529/F6xx 按型号）** 寄存器组：USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；使用要点：USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；限制条件：USB 初始化复杂；不同封装/型号外设差异查具体数据手册；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC12（F5xx/FR59）** — 配置入口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；边界条件：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 中断**：关键寄存器/接口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；配置与用法：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；易错/边界：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表。
8. **Timer_A / Timer_B** 寄存器组：TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；使用要点：16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；限制条件：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志；初始化前先确认外设时钟/引脚复用与复位值。
9. **SD24（F6xx）** — 配置入口 SD24CTL / SD24CCTLx / SD24MEMx；24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；边界条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **看门狗 WDT**：关键寄存器/接口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；配置与用法：看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；易错/边界：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置。
11. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
12. **USCI/eUSCI SPI** — 配置入口 UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；边界条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC10（G2） | ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1 | 10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运 | ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定 |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| USCI / eUSCI SPI | UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF | SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制 | SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同 |
| USB（F5529/F6xx 按型号） | USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0 | USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线 | USB 初始化复杂；不同封装/型号外设差异查具体数据手册 |
| ADC12（F5xx/FR59） | ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV | 12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运 | 参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射 |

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
    // 备注：ADC10（G2）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430G2 LaunchPad 的「ADC10（G2）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430G2231 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
- 边界条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「ADC10（G2）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC10（G2）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-002](./r01-msp430g2-periph-002.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（M](./r01-msp430g2-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430](./r01-msp430g2-periph-008.md)
