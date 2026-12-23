---
title: "MSP430 工具与低功耗模块接线速查表：继电器模块（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗模块接线速查表：继电器模块；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430 工具与低功耗模块接线速查表：继电器模块（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：模块接线（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用）；电气要求：5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换；施工提示：强电隔离；感性负载吸收；低功耗场景选锁存继电器。
2. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→P2.0，MOSI→P1.5，MISO→P1.6，SCK→P1.7；电平/上拉/供电约束：3.3V；SD 卡峰值电流大，加 10uF 去耦；注意：F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD；上电前用万用表核对 VCC-GND 不短路。
3. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0，SCK→P1.7，MOSI→P1.5，MISO→P1.6；边界条件：3.3V 逻辑；VCC 10uF+100nF；易错点：MSP430 SPI；电压检测/电池供电；低功耗唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换；施工提示：UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序。
5. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声隔离；3.3V 逻辑兼容 TB6612；注意：Timer PWM；电池供电电流预算；反电动势保护；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UART 中断/DMA；低功耗待机；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM 信号兼容多数舵机；施工提示：Timer_A 50Hz PWM；注意低功耗与电源跌落。
8. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P1.7，SCL→P1.6；电平/上拉/供电约束：3.3V；地址可配；注意：I2C 读写；低功耗采样；输入量程；上电前用万用表核对 VCC-GND 不短路。
9. **DHT22/DHT11** — VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：3.3V 供电避免 5V 输出；否则 DATA 分压到 3.3V；易错点：微秒时序；读间隔；中断影响；首次接线先只接电源与地，确认无发热再接入信号线。
10. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→P1.7，SCL→P1.6；电气要求：3.3V；地址 0x76/0x77；上拉 4.7kΩ；施工提示：LaunchPad 3.3V 供电；eUSCI_B I2C 配置；低功耗采样需注意。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→P2.0，SCK→P1.7，MOSI→P1.5，MISO→P1.6，DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射峰值电流大加储能电容；注意：FR59/F5529 SPI；超低功耗传感节点常用；天线/法规；上电前用万用表核对 VCC-GND 不短路。
12. **HX711 称重** — VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平 3.3V 按模块；AVDD 噪声敏感；易错点：GPIO 位操作；去噪/校准；低功耗称重唤醒；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可用） | 5V 继电器模块；3.3V GPIO 可能无法可靠触发 5V 高电平输入模块，需 MOSFET/电平转换 | 强电隔离；感性负载吸收；低功耗场景选锁存继电器 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P2.0，MOSI→P1.5，MISO→P1.6，SCK→P1.7 | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | F5xx/FR59 有 SPI/USCI；G2 SPI 需 UCB0；FRAM 记录可替代大容量 SD |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P2.0，SCK→P1.7，MOSI→P1.5，MISO→P1.6 | 3.3V 逻辑；VCC 10uF+100nF | MSP430 SPI；电压检测/电池供电；低功耗唤醒 |
| MAX485 RS485 | VCC→5V/3.3V（选 MAX3485），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MSP430 3.3V 逻辑，建议用 MAX3485 或电平转换 | UART 波特率与 SMCLK 精度；120Ω 终端；DE 时序 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声隔离；3.3V 逻辑兼容 TB6612 | Timer PWM；电池供电电流预算；反电动势保护 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UART 中断/DMA；低功耗待机；室内无定位 |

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
    // 备注：继电器模块
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430 工具与低功耗的「继电器模块」核对：先确认供电/共地与 MSP430G2553 / F5529 / F6736 / FR5969 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：强电隔离；感性负载吸收；低功耗场景选锁存继电器。
- 边界条件：3.3V；SD 卡峰值电流大，加 10uF 去耦。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「继电器模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「继电器模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-msp430-tools-wiring-001](./r01-msp430-tools-wiring-001.md)

---

**上一篇**：[MSP430 工具与低功耗模块接线速查表：MAX485 RS485（MSP-EXP430G2E](./r01-msp430-tools-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx API 对照速查表：DMA 传输（MSP430F6736](./r01-msp430f6xx-api-001.md)
