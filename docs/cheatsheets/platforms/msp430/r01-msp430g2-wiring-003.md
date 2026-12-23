---
title: "MSP430G2 LaunchPad 模块接线速查表：旋转编码器/按键（MSP430G2231）"
description: "MSP430G2 LaunchPad 模块接线速查表：旋转编码器/按键；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430G2 LaunchPad 模块接线速查表：旋转编码器/按键（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：3.3V 上拉；RC 消抖；施工提示：P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒。
2. **MAX485 RS485** 接线：VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；注意：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ；易错点：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HX711 称重**：推荐接线 VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：逻辑电平 3.3V 按模块；AVDD 噪声敏感；施工提示：GPIO 位操作；去噪/校准；低功耗称重唤醒。
5. **LaunchPad 板载 LED/按键** 接线：LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电平/上拉/供电约束：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；注意：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→P1.5（UCB0CLK），SDA→P1.7（UCB0SIMO），CS→P2.0（GPIO 片选），DC/RST→GPIO；边界条件：3.3V 逻辑；背光独立供电/PWM；易错点：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认。
8. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；电平/上拉/供电约束：3.3V；地址可配；注意：I2C 读写；低功耗采样；输入量程；上电前用万用表核对 VCC-GND 不短路。
9. **I2C OLED SSD1306** — VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；边界条件：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；易错点：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM 信号兼容多数舵机；施工提示：Timer_A 50Hz PWM；注意低功耗与电源跌落。
11. **WS2812B 灯带** 接线：VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；注意：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮；上电前用万用表核对 VCC-GND 不短路。
12. **SX1278 LoRa** — VCC→3V3，GND→GND，NSS→P2.0（GPIO 片选），SCK→P1.5（UCB0CLK），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI），DIO0/RESET→GPIO；边界条件：3.3V；发射峰值电流大加储能电容；易错点：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 3.3V 上拉；RC 消抖 | P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒 |
| MAX485 RS485 | VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换 | UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平 3.3V 按模块；AVDD 噪声敏感 | GPIO 位操作；去噪/校准；低功耗称重唤醒 |
| LaunchPad 板载 LED/按键 | LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡） | 3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉 | 先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P1.5（UCB0CLK），SDA→P1.7（UCB0SIMO），CS→P2.0（GPIO 片选），DC/RST→GPIO | 3.3V 逻辑；背光独立供电/PWM | MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代 |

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
    // 备注：旋转编码器/按键
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430G2 LaunchPad 的「旋转编码器/按键」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430G2231 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒。
- 边界条件：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430g2-wiring-004](./r01-msp430g2-wiring-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：继电器模块（MSP430G2452 · R](./r01-msp430g2-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：DHT22/DHT11（MSP430G25](./r01-msp430g2-wiring-004.md)
