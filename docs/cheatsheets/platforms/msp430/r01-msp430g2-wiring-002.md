---
title: "MSP430G2 LaunchPad 模块接线速查表：继电器模块（MSP430G2452）"
description: "MSP430G2 LaunchPad 模块接线速查表：继电器模块；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430G2 LaunchPad 模块接线速查表：继电器模块（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用）；电气要求：5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换；施工提示：强电隔离；感性负载吸收；低功耗场景选锁存继电器。
2. **HX711 称重** 接线：VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：逻辑电平 3.3V 按模块；AVDD 噪声敏感；注意：GPIO 位操作；去噪/校准；低功耗称重唤醒；上电前用万用表核对 VCC-GND 不短路。
3. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；边界条件：3.3V；地址可配；易错点：I2C 读写；低功耗采样；输入量程；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V UART；有源天线；施工提示：UART 中断/DMA；低功耗待机；室内无定位。
5. **LaunchPad 板载 LED/按键** 接线：LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电平/上拉/供电约束：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；注意：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0（GPIO 片选），SCK→P1.5（UCB0CLK），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI）；边界条件：3.3V 逻辑；VCC 10uF+100nF；易错点：MSP430 SPI；电压检测/电池供电；低功耗唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
7. **FRAM 日志/能量采集**：推荐接线 FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND；电气要求：FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护；施工提示：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）。
8. **ST7789/ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→P1.5（UCB0CLK），SDA→P1.7（UCB0SIMO），CS→P2.0（GPIO 片选），DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；背光独立供电/PWM；注意：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；易错点：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；施工提示：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序。
11. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意；上电前用万用表核对 VCC-GND 不短路。
12. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 上拉；长线屏蔽；易错点：单总线微秒时序；Timer 定时；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用） | 5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换 | 强电隔离；感性负载吸收；低功耗场景选锁存继电器 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平 3.3V 按模块；AVDD 噪声敏感 | GPIO 位操作；去噪/校准；低功耗称重唤醒 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P1.7（USCI_B0 SDA），SCL→P1.6（USCI_B0 SCL） | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |
| LaunchPad 板载 LED/按键 | LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡） | 3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉 | 先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用 |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0（GPIO 片选），SCK→P1.5（UCB0CLK），MOSI→P1.7（UCB0SIMO），MISO→P1.6（UCB0SOMI） | 3.3V 逻辑；VCC 10uF+100nF | MSP430 SPI；电压检测/电池供电；低功耗唤醒 |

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
    // 备注：继电器模块
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

在 MSP430G2452 上落实「继电器模块」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：强电隔离；感性负载吸收；低功耗场景选锁存继电器。
- 边界条件：逻辑电平 3.3V 按模块；AVDD 噪声敏感。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「继电器模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「继电器模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430g2-wiring-001](./r01-msp430g2-wiring-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：NRF24L01+（MSP-EXP430G](./r01-msp430g2-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：旋转编码器/按键（MSP430G2231](./r01-msp430g2-wiring-003.md)
