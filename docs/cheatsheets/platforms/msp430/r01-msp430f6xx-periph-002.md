---
title: "MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F6779）"
description: "MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）；适用 MSP430F6779 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6779）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB（F5529/F6xx 等）**：关键寄存器/接口 USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x；配置与用法：USB 2.0 Full-Speed；端点/缓冲区描述符；易错/边界：仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD。
2. **FRAM（FR59xx）** 寄存器组：FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；使用要点：铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；限制条件：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC10（G2）** — 配置入口 ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；边界条件：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA 控制器**：关键寄存器/接口 DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；配置与用法：可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；易错/边界：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置。
5. **比较器 / 运放** 寄存器组：CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；使用要点：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；限制条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；初始化前先确认外设时钟/引脚复用与复位值。
6. **Timer_A / Timer_B** — 配置入口 TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx；16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式；边界条件：Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 中断**：关键寄存器/接口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；配置与用法：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；易错/边界：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表。
8. **USCI / eUSCI SPI** 寄存器组：UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；使用要点：SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；限制条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **Timer_A / Timer_B** — 配置入口 TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；边界条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **定时器 / RTC（F5xx）**：关键寄存器/接口 RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；配置与用法：日历时钟；闹钟/校准；低功耗保持；易错/边界：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电。
11. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
12. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USB（F5529/F6xx 等） | USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x | USB 2.0 Full-Speed；端点/缓冲区描述符 | 仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD |
| FRAM（FR59xx） | FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU | 铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH | 写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同 |
| ADC10（G2） | ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1 | 10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运 | ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定 |
| DMA 控制器 | DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ | 可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择 | DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置 |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |
| Timer_A / Timer_B | TAxCTL / TAxCCTLx / TAxCCRx / TAxR / TAxEXx；TBxCTL / TBxCCTLx / TBxCCRx | 16-bit 定时器；捕获/比较/PWM；时钟源 ACLK/SMCLK/TACLK；输出模式 | Timer_B 通道数/寄存器与 Timer_A 差异；输出比较模式配置错误无 PWM；清中断标志 |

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
    // 备注：USB（F5529/F6xx 等）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430F6xx 的「USB（F5529/F6xx 等）」检查单：硬件上先查 MSP430F6779 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD。
- 边界条件：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「USB（F5529/F6xx 等）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB（F5529/F6xx 等）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-003](./r01-msp430f6xx-periph-003.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：USCI / eUSCI I2C（MSP430F673](./r01-msp430f6xx-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：JTAG / SBW 调试（MSP430F6638](./r01-msp430f6xx-periph-003.md)
