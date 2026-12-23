---
title: "MSP430G2 LaunchPad 模块接线速查表：NRF24L01+（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 模块接线速查表：NRF24L01+；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430G2 LaunchPad 模块接线速查表：NRF24L01+（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0（GPIO 片选），SCK→P1.5（UCB0CLK），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI）；电气要求：3.3V 逻辑；VCC 10uF+100nF；施工提示：MSP430 SPI；电压检测/电池供电；低功耗唤醒。
2. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：3.3V UART；有源天线；注意：UART 中断/DMA；低功耗待机；室内无定位；上电前用万用表核对 VCC-GND 不短路。
3. **HX711 称重** — VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平 3.3V 按模块；AVDD 噪声敏感；易错点：GPIO 位操作；去噪/校准；低功耗称重唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认。
5. **DHT22/DHT11** 接线：VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；注意：微秒时序；读间隔；中断影响；上电前用万用表核对 VCC-GND 不短路。
6. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；边界条件：3.3V；地址可配；易错点：I2C 读写；低功耗采样；输入量程；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；施工提示：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序。
8. **SG90/MG996R 舵机** 接线：5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电平/上拉/供电约束：堵转电流大独立供电；3.3V PWM 信号兼容多数舵机；注意：Timer_A 50Hz PWM；注意低功耗与电源跌落；上电前用万用表核对 VCC-GND 不短路。
9. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 上拉；长线屏蔽；易错点：单总线微秒时序；Timer 定时；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
10. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机噪声隔离；3.3V 逻辑兼容 TB6612；施工提示：Timer PWM；电池供电电流预算；反电动势保护。
11. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压到 3.3V；注意：Timer 捕获/轮询测脉宽；超时；测量间隔；上电前用万用表核对 VCC-GND 不短路。
12. **FRAM 日志/能量采集** — FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND；边界条件：FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护；易错点：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0（GPIO 片选），SCK→P1.5（UCB0CLK），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI） | 3.3V 逻辑；VCC 10uF+100nF | MSP430 SPI；电压检测/电池供电；低功耗唤醒 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平 3.3V 按模块；AVDD 噪声敏感 | GPIO 位操作；去噪/校准；低功耗称重唤醒 |
| MPU6050 | VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；INT→GPIO | 3.3V；地址 0x68/0x69 | F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认 |
| DHT22/DHT11 | VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V | 微秒时序；读间隔；中断影响 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL） | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |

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
    // 备注：NRF24L01+
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430G2 LaunchPad 的「NRF24L01+」检查单：硬件上先查 MSP-EXP430G2ET (MSP430G2553) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：MSP430 SPI；电压检测/电池供电；低功耗唤醒。
- 边界条件：3.3V UART；有源天线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「NRF24L01+」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NRF24L01+」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-msp430g2-wiring-006](./r01-msp430g2-wiring-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：查看复位/中断（MSP430G2553I](./r01-msp430g2-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：继电器模块（MSP430G2452 · R](./r01-msp430g2-wiring-002.md)
