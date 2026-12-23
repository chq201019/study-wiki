---
title: "MSP430 工具与低功耗模块接线速查表：GPS NEO-6M（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗模块接线速查表：GPS NEO-6M；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 硬件设计指南与模块数据手册（2026-12 核验）"
---

# MSP430 工具与低功耗模块接线速查表：GPS NEO-6M（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V UART；有源天线；施工提示：UART 中断/DMA；低功耗待机；室内无定位。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P1.7，SCL→P1.6；电平/上拉/供电约束：3.3V；地址可配；注意：I2C 读写；低功耗采样；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **DHT22/DHT11** — VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；易错点：微秒时序；读间隔；中断影响；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HX711 称重**：推荐接线 VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：逻辑电平 3.3V 按模块；AVDD 噪声敏感；施工提示：GPIO 位操作；去噪/校准；低功耗称重唤醒。
5. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→P1.7，SCL→P1.6；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑；注意：G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0，SCK→P1.7，MOSI→P1.5，MISO→P1.6；边界条件：3.3V 逻辑；VCC 10uF+100nF；易错点：MSP430 SPI；电压检测/电池供电；低功耗唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→P1.7，SDA→P1.5，CS→P2.0，DC/RST→GPIO；电气要求：3.3V 逻辑；背光独立供电/PWM；施工提示：MSP430 主频/RAM 有限，刷新率低；可用小尺寸 OLED 替代。
8. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→P2.0，MOSI→P1.5，MISO→P1.6，SCK→P1.7；电平/上拉/供电约束：3.3V；SD 卡峰值电流大，加 10uF 去耦；注意：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 数据高电平≥3.5V，3.3V MSP430 可能需电平转换；大电流独立供电；易错点：定时器/PWM+中断生成时序；MSP430 低功耗不适合大灯带常亮；首次接线先只接电源与地，确认无发热再接入信号线。
10. **LaunchPad 板载 LED/按键**：推荐接线 LED→P1.0/P1.6（G2）等；按键→P1.3/P1.1 等（按板卡）；电气要求：3.3V；LED 串联限流电阻（部分板载已焊）；按键接地内部上拉；施工提示：先查 LaunchPad 用户指南与跳帽；部分引脚被调试器/串口占用。
11. **FRAM 日志/能量采集** 接线：FR59xx 内部 FRAM；超级电容/能量采集电源→VCC/GND；电平/上拉/供电约束：FRAM 低功耗可写；能量采集需 BOR/掉电检测与写入保护；注意：FRAM 写入等待周期/MPU；能量不足时防数据损坏（双份+CRC）；上电前用万用表核对 VCC-GND 不短路。
12. **SX1278 LoRa** — VCC→3V3，GND→GND，NSS→P2.0，SCK→P1.7，MOSI→P1.5，MISO→P1.6，DIO0/RESET→GPIO；边界条件：3.3V；发射峰值电流大加储能电容；易错点：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P1.7，SCL→P1.6 | 3.3V；地址可配 | I2C 读写；低功耗采样；输入量程 |
| DHT22/DHT11 | VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V | 微秒时序；读间隔；中断影响 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平 3.3V 按模块；AVDD 噪声敏感 | GPIO 位操作；去噪/校准；低功耗称重唤醒 |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P1.7，SCL→P1.6 | 3.3V；4.7kΩ 上拉；MSP430 3.3V 逻辑 | G2/F5529/FR5969 均可用；软件或 USCI/eUSCI I2C；地址 0x3C |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0，SCK→P1.7，MOSI→P1.5，MISO→P1.6 | 3.3V 逻辑；VCC 10uF+100nF | MSP430 SPI；电压检测/电池供电；低功耗唤醒 |

## 命令 / 代码片段

```c
/* MSP430 工具与低功耗 MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：GPS NEO-6M
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430 工具与低功耗「GPS NEO-6M」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430G2553 / F5529 / F6736 / FR5969 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：UART 中断/DMA；低功耗待机；室内无定位。
- 边界条件：3.3V；地址可配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-msp430-tools-wiring-002](./r01-msp430-tools-wiring-002.md)

---

**上一篇**：[MSP430 工具与低功耗工具链命令速查表：BSL 恢复（MSP430G2553 / F552](./r01-msp430-tools-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗模块接线速查表：MAX485 RS485（MSP-EXP430G2E](./r01-msp430-tools-wiring-002.md)
