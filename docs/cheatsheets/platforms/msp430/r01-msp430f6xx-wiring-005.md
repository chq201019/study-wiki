---
title: "MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6736）"
description: "MSP430F6xx 模块接线速查表：INA219 / ADS1115；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；电气要求：3.3V；地址可配；施工提示：I2C 读写；低功耗采样；输入量程。
2. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485** — VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；易错点：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→P1.3，MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），SCK→P1.2（UCB0CLK）；电气要求：3.3V；SD 卡峰值电流大，加 10uF 去耦；施工提示：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD。
5. **ST7789/ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→P1.2（UCB0CLK），SDA→P1.0（UCB0SIMO），CS→P1.3，DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；背光独立供电/PWM；注意：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代；上电前用万用表核对 VCC-GND 不短路。
6. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；易错点：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电气要求：ECHO 5V 必须分压到 3.3V；施工提示：Timer 捕获/轮询测脉宽；超时；测量间隔。
8. **DHT22/DHT11** 接线：VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；注意：微秒时序；读间隔；中断影响；上电前用万用表核对 VCC-GND 不短路。
9. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P1.3，SCK→P1.2（UCB0CLK），MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI）；边界条件：3.3V 逻辑；VCC 10uF+100nF；易错点：MSP430 SPI；电压检测/电池供电；低功耗唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
10. **LaunchPad 板载 LED/按键**：推荐接线 LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电气要求：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；施工提示：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→P1.3，SCK→P1.2（UCB0CLK），MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射峰值电流大加储能电容；注意：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规；上电前用万用表核对 VCC-GND 不短路。
12. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ；易错点：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL） | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |
| MPU6050 | VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；INT→GPIO | 3.3V；地址 0x68/0x69 | F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认 |
| MAX485 RS485 | VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换 | UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P1.3，MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），SCK→P1.2（UCB0CLK） | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P1.2（UCB0CLK），SDA→P1.0（UCB0SIMO），CS→P1.3，DC/RST→GPIO | 3.3V 逻辑；背光独立供电/PWM | MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换） | 5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电 | 定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮 |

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
    // 备注：INA219 / ADS1115
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430F6xx 的「INA219 / ADS1115」核对：先确认供电/共地与 MSP430F6736 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：I2C 读写；低功耗采样；输入量程。
- 边界条件：3.3V；地址 0x68/0x69。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「INA219 / ADS1115」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「INA219 / ADS1115」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-msp430f6xx-wiring-006](./r01-msp430f6xx-wiring-006.md)

---

**上一篇**：[MSP430F6xx 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP430](./r01-msp430f6xx-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6779](./r01-msp430f6xx-wiring-006.md)
