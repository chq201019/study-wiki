---
title: "MSP430FR59xx 模块接线速查表：I2C OLED SSD1306（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 模块接线速查表：I2C OLED SSD1306；适用 MSP-EXP430FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：I2C OLED SSD1306（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；电气要求：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；施工提示：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL）；电平/上拉/供电约束：3.3V；地址可配；注意：I2C 读写；低功耗采样；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；易错点：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮；首次接线先只接电源与地，确认无发热再接入信号线。
4. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→P2.1，SCK→P2.0（UCB0CLK），MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI）；电气要求：3.3V 逻辑；VCC 10uF+100nF；施工提示：MSP430 SPI；电压检测/电池供电；低功耗唤醒。
5. **FRAM 日志/能量采集** 接线：FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND；电平/上拉/供电约束：FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护；注意：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UART 中断/DMA；低功耗待机；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→P2.0（UCB0CLK），SDA→P1.6（UCB0SIMO），CS→P2.1，DC/RST→GPIO；电气要求：3.3V 逻辑；背光独立供电/PWM；施工提示：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代。
8. **DHT22/DHT11** 接线：VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；注意：微秒时序；读间隔；中断影响；上电前用万用表核对 VCC-GND 不短路。
9. **L298N/TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机噪声隔离；3.3V 逻辑兼容 TB6612；易错点：Timer PWM；电池供电电流预算；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。
10. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：3.3V 上拉；RC 消抖；施工提示：P1/P2 端口中断（G2）；F5xx 端口中断；低功耗唤醒。
11. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用）；电平/上拉/供电约束：5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换；注意：强电隔离；感性负载吸收；低功耗场景选锁存继电器；上电前用万用表核对 VCC-GND 不短路。
12. **LaunchPad 板载 LED/按键** — LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；边界条件：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；易错点：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL） | 3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑 | G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P1.6（UCB0SDA），SCL→P1.7（UCB0SCL） | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换） | 5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电 | 定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮 |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P2.1，SCK→P2.0（UCB0CLK），MOSI→P1.6（UCB0SIMO），MISO→P1.7（UCB0SOMI） | 3.3V 逻辑；VCC 10uF+100nF | MSP430 SPI；电压检测/电池供电；低功耗唤醒 |
| FRAM 日志/能量采集 | FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND | FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护 | FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC） |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |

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
    // 备注：I2C OLED SSD1306
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430FR59xx 的「I2C OLED SSD1306」核对：先确认供电/共地与 MSP-EXP430FR5969 LaunchPad 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C。
- 边界条件：3.3V；地址可配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「I2C OLED SSD1306」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C OLED SSD1306」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430fr59-wiring-002](./r01-msp430fr59-wiring-002.md)

---

**上一篇**：[MSP430FR59xx 模块接线速查表：SG90/MG996R 舵机（MSP430FR5994](./r01-msp430fr59-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad API 对照速查表：USB（F5529/F6xx）（MSP](./r01-msp430g2-api-001.md)
