---
title: "跨平台外设/寄存器对照模块接线速查表：DHT22/DS18B20/模拟传感器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照模块接线速查表：DHT22/DS18B20/模拟传感器；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台外设/寄存器对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 / 官方 TRM / Reference Manual 2026-12 核验版"
sources:
  - "ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet"
  - "nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet"
  - "MSP430F5xx User's Guide SLAU208Q / RK3568 TRM"
  - "跨平台外设/寄存器对照 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台外设/寄存器对照模块接线速查表：DHT22/DS18B20/模拟传感器（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22/DS18B20/模拟传感器**：推荐接线 VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k）；电气要求：DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致；施工提示：时序对微秒敏感；长线屏蔽与降速；读取间隔/校准。
2. **HC-05/HC-06 蓝牙串口模块（跨平台）** 接线：VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；电平/上拉/供电约束：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；注意：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块（跨平台）** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；易错点：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04（跨平台）**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；电气要求：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；施工提示：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms。
5. **SX1262/LLCC68 LoRa SPI（跨平台）** 接线：VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；注意：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；上电前用万用表核对 VCC-GND 不短路。
6. **Wi-Fi/蓝牙模块（跨平台）** — ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA；边界条件：3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF；易错点：AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DHT22/SHT30/BME680 环境传感器（跨平台）**：推荐接线 VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA；电气要求：3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动；施工提示：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽。
8. **OLED/TFT 多屏（跨平台）** 接线：VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；电平/上拉/供电约束：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；注意：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换；上电前用万用表核对 VCC-GND 不短路。
9. **舵机/电机驱动（跨平台）** — 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；边界条件：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；易错点：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS/GNSS（跨平台 UART）**：推荐接线 VCC→3.3/5V（模块），GND→GND，TX↔RX 交叉，PPS→GPIO（可选）；电气要求：UART 3.3V TTL；5V 平台 TX 到模块 RX 需分压；有源天线供电；施工提示：UART 设备/引脚映射；波特率；console 占用；室内无定位。
11. **蜂鸣器/喇叭/功放（跨平台）** 接线：VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC；电平/上拉/供电约束：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配；注意：无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音；上电前用万用表核对 VCC-GND 不短路。
12. **MCP4725 DAC 模块（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放；边界条件：3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67；易错点：12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22/DS18B20/模拟传感器 | VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k） | DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致 | 时序对微秒敏感；长线屏蔽与降速；读取间隔/校准 |
| HC-05/HC-06 蓝牙串口模块（跨平台） | VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选 | 模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V） | AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地 |
| 继电器模块（跨平台） | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规 | 首选光耦隔离模块；上电默认态避免误动作；感性负载吸收 |
| HC-SR04（跨平台） | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接） | ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对 | 定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |
| Wi-Fi/蓝牙模块（跨平台） | ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA | 3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF | AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：DHT22/DS18B20/模拟传感器
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台外设/寄存器对照项目评审时，可按「DHT22/DS18B20/模拟传感器」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：时序对微秒敏感；长线屏蔽与降速；读取间隔/校准。
- 边界条件：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「DHT22/DS18B20/模拟传感器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22/DS18B20/模拟传感器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet
- MSP430F5xx User's Guide SLAU208Q / RK3568 TRM
- 跨平台外设/寄存器对照硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-peripheral-wiring-003](./r01-cross-peripheral-wiring-003.md)

---

**上一篇**：[跨平台外设/寄存器对照工具链命令速查表：版本固定/CI（ESP32-S3 / STM32F4](./r01-cross-peripheral-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照模块接线速查表：隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）](./r01-cross-peripheral-wiring-002.md)
