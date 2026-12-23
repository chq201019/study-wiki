---
title: "MSP430FR59xx 模块接线速查表：SG90/MG996R 舵机（MSP430FR5994）"
description: "MSP430FR59xx 模块接线速查表：SG90/MG996R 舵机；适用 MSP430FR5994 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：SG90/MG996R 舵机（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5994）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM 信号兼容多数舵机；施工提示：Timer_A 50Hz PWM；注意低功耗与电源跌落。
2. **DHT22/DHT11** 接线：VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；注意：微秒时序；读间隔；中断影响；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UART 中断/DMA；低功耗待机；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→P2.1，MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI），SCK→P2.0（UCB0CLK）；电气要求：3.3V；SD 卡峰值电流大，加 10uF 去耦；施工提示：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD。
5. **LaunchPad 板载 LED/按键** 接线：LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电平/上拉/供电约束：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；注意：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用；上电前用万用表核对 VCC-GND 不短路。
6. **I2C OLED SSD1306** — VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；边界条件：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；易错点：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认。
8. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉；长线屏蔽；注意：单总线微秒时序；Timer 定时；多传感器地址扫描；上电前用万用表核对 VCC-GND 不短路。
9. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
10. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；电气要求：3.3V；地址 0x76/0x77；上拉 4.7kΩ；施工提示：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→P2.1，SCK→P2.0（UCB0CLK），MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射峰值电流大加储能电容；注意：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485** — VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；易错点：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立供电；3.3V PWM 信号兼容多数舵机 | Timer_A 50Hz PWM；注意低功耗与电源跌落 |
| DHT22/DHT11 | VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V | 微秒时序；读间隔；中断影响 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P2.1，MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI），SCK→P2.0（UCB0CLK） | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD |
| LaunchPad 板载 LED/按键 | LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡） | 3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉 | 先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用 |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL） | 3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑 | G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C |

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
    // 备注：SG90/MG996R 舵机
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430FR59xx 的「SG90/MG996R 舵机」往往牵涉时钟、复用与电平三处约束，MSP430FR5994 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Timer_A 50Hz PWM；注意低功耗与电源跌落。
- 边界条件：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430FR59xx 模块接线速查表：MPU6050（MSP430FR5969 ·](./r01-msp430fr59-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 模块接线速查表：I2C OLED SSD1306（MSP-EXP430](./r01-msp430fr59-wiring-003.md)
