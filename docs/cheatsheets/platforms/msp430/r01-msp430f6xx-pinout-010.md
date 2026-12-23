---
title: "MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）（MSP430F6779）"
description: "MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）；适用 MSP430F6779 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6779）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口/总线默认引脚（MSP430F6xx）**：复用/功能为 UART TX=P1.4（UCA0TXD）、RX=P1.5（UCA0RXD）；I2C SDA=P2.1（UCB0SDA）、SCL=P2.2（UCB0SCL）；SPI MOSI=P1.0（UCB0SIMO）、SCK=P1.2（UCB0CLK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.0–P1.7**（GPIO / Timer_A / USCI / 外部中断）：3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源与去耦（MSP430F6xx）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P2.0–P2.7**：复用/功能为 GPIO / UART / I2C / 中断；电气与使用约束：与 LCD 段码引脚可能复用；启用 LCD 时注意冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源 VCC/GND**（1.8–3.6V）：LCD 与模拟外设对电源纹波敏感；AVCC/REF 去耦，测低功耗时断开调试器与 LED；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（MSP430F6xx）** 支持 128–512 KB Flash / 8–32 KB RAM（按型号）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC/模拟输入（MSP430F6xx）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P9.0–P9.7 扩展口**（GPIO / LCD / 外设（大封装））：F6779 等大封装；引脚映射查 datasheet；LCD 段码冲突注意；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **DMA / 低功耗** 支持 DMACTL0–4、DMAxCTL/SA/DA/SZ；LPM0–LPM4；边界条件：DMA 可在 LPM 下搬运 ADC/UART 数据；唤醒源配置需与时钟域匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（MSP430F6xx）**：复用/功能为 16-bit RISC 25 MHz（含 LCD 控制器与 SD24） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P5.0–P5.7**（GPIO / LCD 段码 / 比较器 / Timer）：LCD 驱动需要偏置/电源配置；注意功耗；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **USCI_A / B** 支持 UCAxCTL/BRW/MCTLW、UCBxCTL / SPI / I2C；边界条件：F6xx 有多个 eUSCI；UART 波特率小数分频配置，I2C 上拉 4.7kΩ；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口/总线默认引脚（MSP430F6xx） | UART TX=P1.4（UCA0TXD）、RX=P1.5（UCA0RXD）；I2C SDA=P2.1（UCB0SDA）、SCL=P2.2（UCB0SCL）；SPI MOSI=P1.0（UCB0SIMO）、SCK=P1.2（UCB0CLK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P1.0–P1.7 | GPIO / Timer_A / USCI / 外部中断 | 3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（MSP430F6xx） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P2.0–P2.7 | GPIO / UART / I2C / 中断 | 与 LCD 段码引脚可能复用；启用 LCD 时注意冲突 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 电源 VCC/GND | 1.8–3.6V | LCD 与模拟外设对电源纹波敏感；AVCC/REF 去耦，测低功耗时断开调试器与 LED | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（MSP430F6xx） | 128–512 KB Flash / 8–32 KB RAM（按型号） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：串口/总线默认引脚（MSP430F6xx）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

用于 MSP430F6xx 项目评审时，可按「串口/总线默认引脚（MSP430F6xx）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP430F6779 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「串口/总线默认引脚（MSP430F6xx）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口/总线默认引脚（MSP430F6xx）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430f6xx-pinout-009](./r01-msp430f6xx-pinout-009.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：DMA / 低功耗（MSP430F6736](./r01-msp430f6xx-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F6638](./r01-msp430f6xx-pinout-011.md)
