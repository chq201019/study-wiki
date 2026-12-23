---
title: "MSP430F6xx 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP430F67791）"
description: "MSP430F6xx 模块接线速查表：ST7789/ILI9341 SPI TFT；适用 MSP430F67791 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67791 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP430F67791）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F67791）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67791（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→P1.2（UCB0CLK），SDA→P1.0（UCB0SIMO），CS→P1.3，DC/RST→GPIO；电气要求：3.3V 逻辑；背光独立供电/PWM；施工提示：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；电平/上拉/供电约束：3.3V；地址可配；注意：I2C 读写；低功耗采样；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **MPU6050** — VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：3.3V 上拉；RC 消抖；施工提示：P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒。
5. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→P1.3，MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），SCK→P1.2（UCB0CLK）；电平/上拉/供电约束：3.3V；SD 卡峰值电流大，加 10uF 去耦；注意：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD；上电前用万用表核对 VCC-GND 不短路。
6. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；易错点：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→P1.3，SCK→P1.2（UCB0CLK），MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），DIO0/RESET→GPIO；电气要求：3.3V；发射峰值电流大加储能电容；施工提示：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用）；电平/上拉/供电约束：5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换；注意：强电隔离；感性负载吸收；低功耗场景选锁存继电器；上电前用万用表核对 VCC-GND 不短路。
9. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UART 中断/DMA；低功耗待机；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机噪声隔离；3.3V 逻辑兼容 TB6612；施工提示：Timer PWM；电池供电电流预算；反电动势保护。
11. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；注意：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
12. **SG90/MG996R 舵机** — 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立供电；3.3V PWM 信号兼容多数舵机；易错点：Timer_A 50Hz PWM；注意低功耗与电源跌落；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P1.2（UCB0CLK），SDA→P1.0（UCB0SIMO），CS→P1.3，DC/RST→GPIO | 3.3V 逻辑；背光独立供电/PWM | MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL） | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |
| MPU6050 | VCC→3V3，GND→GND，SDA→P2.1（UCB0SDA），SCL→P2.2（UCB0SCL）；INT→GPIO | 3.3V；地址 0x68/0x69 | F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 3.3V 上拉；RC 消抖 | P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P1.3，MOSI→P1.0（UCB0SIMO），MISO→P1.1（UCB0SOMI），SCK→P1.2（UCB0CLK） | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD |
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
    // 备注：ST7789/ILI9341 SPI TFT
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430F6xx 的「ST7789/ILI9341 SPI TFT」往往牵涉时钟、复用与电平三处约束，MSP430F67791 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代。
- 边界条件：3.3V；地址可配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「ST7789/ILI9341 SPI TFT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ST7789/ILI9341 SPI TFT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430f6xx-wiring-003](./r01-msp430f6xx-wiring-003.md)

---

**上一篇**：[MSP430F6xx 模块接线速查表：HX711 称重（MSP430F6638](./r01-msp430f6xx-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6736](./r01-msp430f6xx-wiring-005.md)
