---
title: "MSP430G2 LaunchPad 模块接线速查表：FRAM 日志/能量采集（MSP430G2231）"
description: "MSP430G2 LaunchPad 模块接线速查表：FRAM 日志/能量采集；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 模块接线速查表：FRAM 日志/能量采集（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **FRAM 日志/能量采集**：推荐接线 FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND；电气要求：FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护；施工提示：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；电平/上拉/供电约束：3.3V；地址可配；注意：I2C 读写；低功耗采样；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 上拉；长线屏蔽；易错点：单总线微秒时序；Timer 定时；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
4. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；施工提示：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮。
5. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；注意：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
6. **microSD（SPI）** — VCC→3V3，GND→GND，CS→P2.0（GPIO 片选），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI），SCK→P1.5（UCB0CLK）；边界条件：3.3V；SD 卡峰值电流大，加 10uF 去耦；易错点：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DHT22/DHT11**：推荐接线 VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；施工提示：微秒时序；读间隔；中断影响。
8. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意；上电前用万用表核对 VCC-GND 不短路。
9. **MPU6050** — VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：F5529/FR5969 I2C；中断唤醒低功耗；模块上拉电平确认；首次接线先只接电源与地，确认无发热再接入信号线。
10. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用）；电气要求：5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换；施工提示：强电隔离；感性负载吸收；低功耗场景选锁存继电器。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→P2.0（GPIO 片选），SCK→P1.5（UCB0CLK），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射峰值电流大加储能电容；注意：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规；上电前用万用表核对 VCC-GND 不短路。
12. **L298N/TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机噪声隔离；3.3V 逻辑兼容 TB6612；易错点：Timer PWM；电池供电电流预算；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| FRAM 日志/能量采集 | FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND | FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护 | FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC） |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL） | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉；长线屏蔽 | 单总线微秒时序；Timer 定时；多传感器地址扫描 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换） | 5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电 | 定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮 |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL） | 3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑 | G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P2.0（GPIO 片选），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI），SCK→P1.5（UCB0CLK） | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD |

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
    // 备注：FRAM 日志/能量采集
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430G2 LaunchPad 的「FRAM 日志/能量采集」往往牵涉时钟、复用与电平三处约束，MSP430G2231 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）。
- 边界条件：3.3V；地址可配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「FRAM 日志/能量采集」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「FRAM 日志/能量采集」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430g2-wiring-005](./r01-msp430g2-wiring-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：DS18B20（MSP430G2452](./r01-msp430g2-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗 API 对照速查表：低功耗进入与唤醒 API（MSP430 GCC](./r02-msp430-tools-api-001.md)
