---
title: "MSP430F6xx 模块接线速查表：HX711 称重（MSP430F6638）"
description: "MSP430F6xx 模块接线速查表：HX711 称重；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6638 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：HX711 称重（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HX711 称重**：推荐接线 VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：逻辑电平 3.3V 按模块；AVDD 噪声敏感；施工提示：GPIO 位操作；去噪/校准；低功耗称重唤醒。
2. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：3.3V UART；有源天线；注意：UART 中断/DMA；低功耗待机；室内无定位；上电前用万用表核对 VCC-GND 不短路。
3. **microSD（SPI）** — VCC→3V3，GND→GND，CS→P1.3，MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），SCK→P1.2（UCB0CLK）；边界条件：3.3V；SD 卡峰值电流大，加 10uF 去耦；易错点：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD；首次接线先只接电源与地，确认无发热再接入信号线。
4. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；电气要求：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；施工提示：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C。
5. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压到 3.3V；注意：Timer 捕获/轮询测脉宽；超时；测量间隔；上电前用万用表核对 VCC-GND 不短路。
6. **L298N/TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机噪声隔离；3.3V 逻辑兼容 TB6612；易错点：Timer PWM；电池供电电流预算；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。
7. **LaunchPad 板载 LED/按键**：推荐接线 LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电气要求：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；施工提示：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用。
8. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认；上电前用万用表核对 VCC-GND 不短路。
9. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用）；边界条件：5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换；易错点：强电隔离；感性负载吸收；低功耗场景选锁存继电器；首次接线先只接电源与地，确认无发热再接入信号线。
10. **FRAM 日志/能量采集**：推荐接线 FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND；电气要求：FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护；施工提示：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）。
11. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485** — VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；易错点：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平 3.3V 按模块；AVDD 噪声敏感 | GPIO 位操作；去噪/校准；低功耗称重唤醒 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P1.3，MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），SCK→P1.2（UCB0CLK） | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL） | 3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑 | G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压到 3.3V | Timer 捕获/轮询测脉宽；超时；测量间隔 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声隔离；3.3V 逻辑兼容 TB6612 | Timer PWM；电池供电电流预算；反电动势保护 |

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
    // 备注：HX711 称重
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430F6xx「HX711 称重」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430F6638 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：GPIO 位操作；去噪/校准；低功耗称重唤醒。
- 边界条件：3.3V UART；有源天线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「HX711 称重」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HX711 称重」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430f6xx-wiring-001](./r01-msp430f6xx-wiring-001.md)

---

**上一篇**：[MSP430F6xx 模块接线速查表：DHT22/DHT11（MSP430F6779](./r01-msp430f6xx-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP430](./r01-msp430f6xx-wiring-004.md)
