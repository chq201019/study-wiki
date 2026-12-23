---
title: "MSP430 工具与低功耗外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗外设/寄存器速查表：USB（F5529/F6xx 等）；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430 工具与低功耗外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB（F5529/F6xx 等）**：关键寄存器/接口 USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x；配置与用法：USB 2.0 Full-Speed；端点/缓冲区描述符；易错/边界：仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD。
2. **SD24（F6xx）** 寄存器组：SD24CTL / SD24CCTLx / SD24MEMx；使用要点：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；限制条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；初始化前先确认外设时钟/引脚复用与复位值。
3. **LCD 控制器（F6xx）** — 配置入口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；段码式 LCD 驱动；多路复用/偏置；低功耗显示；边界条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Flash 控制器（F5xx 等）**：关键寄存器/接口 FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；配置与用法：段擦除/块擦除/字节写；Flash 时钟分频；保护位；易错/边界：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中。
5. **USCI（G2）/ eUSCI（F5xx+）UART** 寄存器组：UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF；使用要点：异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式；限制条件：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表；初始化前先确认外设时钟/引脚复用与复位值。
6. **时钟系统（G2）** — 配置入口 DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；边界条件：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / 运放 / SD24**：关键寄存器/接口 CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；配置与用法：低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；易错/边界：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南。
8. **ADC10 / ADC12** 寄存器组：G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；使用要点：10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；限制条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；初始化前先确认外设时钟/引脚复用与复位值。
9. **DMA 控制器** — 配置入口 DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；边界条件：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
11. **定时器 / RTC（F5xx）** 寄存器组：RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；使用要点：日历时钟；闹钟/校准；低功耗保持；限制条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；初始化前先确认外设时钟/引脚复用与复位值。
12. **USB（F5529/F6xx 按型号）** — 配置入口 USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0、USBIEPBCT_0；USB 2.0 Full-Speed；配置端点/缓冲区描述符；需要稳定 3.3V 与正确 D+/D- 走线；边界条件：USB 初始化复杂；不同封装/型号外设差异查具体数据手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USB（F5529/F6xx 等） | USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x | USB 2.0 Full-Speed；端点/缓冲区描述符 | 仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| Flash 控制器（F5xx 等） | FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动 | 段擦除/块擦除/字节写；Flash 时钟分频；保护位 | 写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中 |
| USCI（G2）/ eUSCI（F5xx+）UART | UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF | 异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式 | BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表 |
| 时钟系统（G2） | DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ | DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz | DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度 |

## 命令 / 代码片段

```c
/* MSP430 工具与低功耗 MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：USB（F5529/F6xx 等）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430 工具与低功耗「USB（F5529/F6xx 等）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430G2553 / F5529 / F6736 / FR5969 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD。
- 边界条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「USB（F5529/F6xx 等）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB（F5529/F6xx 等）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430-tools-periph-002](./r01-msp430-tools-periph-002.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：SYS / 复位 / 中断（MSP-EXP430](./r01-msp430-tools-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗外设/寄存器速查表：JTAG / SBW 调试（MSP-EXP430](./r01-msp430-tools-periph-006.md)
