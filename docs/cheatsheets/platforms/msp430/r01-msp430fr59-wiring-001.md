---
title: "MSP430FR59xx 模块接线速查表：MPU6050（MSP430FR5969）"
description: "MSP430FR59xx 模块接线速查表：MPU6050；适用 MSP430FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：MPU6050（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认。
2. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485** — VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；易错点：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序；首次接线先只接电源与地，确认无发热再接入信号线。
4. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→P2.1，SCK→P2.0（UCB0CLK），MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI）；电气要求：3.3V 逻辑；VCC 10uF+100nF；施工提示：MSP430 SPI；电压检测/电池供电；低功耗唤醒。
5. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：3.3V UART；有源天线；注意：UART 中断/DMA；低功耗待机；室内无定位；上电前用万用表核对 VCC-GND 不短路。
6. **HX711 称重** — VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平 3.3V 按模块；AVDD 噪声敏感；易错点：GPIO 位操作；去噪/校准；低功耗称重唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
7. **LaunchPad 板载 LED/按键**：推荐接线 LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电气要求：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；施工提示：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用。
8. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉；长线屏蔽；注意：单总线微秒时序；Timer 定时；多传感器地址扫描；上电前用万用表核对 VCC-GND 不短路。
9. **microSD（SPI）** — VCC→3V3，GND→GND，CS→P2.1，MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI），SCK→P2.0（UCB0CLK）；边界条件：3.3V；SD 卡峰值电流大，加 10uF 去耦；易错点：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电气要求：ECHO 5V 必须分压到 3.3V；施工提示：Timer 捕获/轮询测脉宽；超时；测量间隔。
11. **ST7789/ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→P2.0（UCB0CLK），SDA→P1.6（UCB0SIMO），CS→P2.1，DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；背光独立供电/PWM；注意：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代；上电前用万用表核对 VCC-GND 不短路。
12. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MPU6050 | VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；INT→GPIO | 3.3V；地址 0x68/0x69 | F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意 |
| MAX485 RS485 | VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换 | UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序 |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P2.1，SCK→P2.0（UCB0CLK），MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI） | 3.3V 逻辑；VCC 10uF+100nF | MSP430 SPI；电压检测/电池供电；低功耗唤醒 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平 3.3V 按模块；AVDD 噪声敏感 | GPIO 位操作；去噪/校准；低功耗称重唤醒 |

## 命令 / 代码片段

```c
/* MSP430FR59xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：MPU6050
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430FR59xx「MPU6050」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430FR5969 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认。
- 边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「MPU6050」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MPU6050」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-msp430fr59-wiring-003](./r01-msp430fr59-wiring-003.md)

---

**上一篇**：[MSP430FR59xx 工具链命令速查表：mspdebug 读取/擦除（MSP-EXP430F](./r01-msp430fr59-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 模块接线速查表：SG90/MG996R 舵机（MSP430FR5994](./r01-msp430fr59-wiring-002.md)
