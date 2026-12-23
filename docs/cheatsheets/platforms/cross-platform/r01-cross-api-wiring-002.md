---
title: "跨平台 API 对照模块接线速查表：GPS/GNSS（跨平台 UART）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照模块接线速查表：GPS/GNSS（跨平台 UART）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台 API 对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 / 各平台官方 SDK 2026-12 核验版本"
sources:
  - "各平台官方 SDK 与 API 参考文档（2026-12 核验版）"
  - "Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x"
  - "Linux libgpiod v2.x / MicroPython v1.24+ 文档"
  - "跨平台 API 对照 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台 API 对照模块接线速查表：GPS/GNSS（跨平台 UART）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS/GNSS（跨平台 UART）**：推荐接线 VCC→3.3/5V（模块），GND→GND，TX↔RX 交叉，PPS→GPIO（可选）；电气要求：UART 3.3V TTL；5V 平台 TX 到模块 RX 需分压；有源天线供电；施工提示：UART 设备/引脚映射；波特率；console 占用；室内无定位。
2. **SSD1306 OLED（跨平台）** 接线：VCC→3V3，GND→GND，SDA/SCL→平台 I2C 默认引脚；电平/上拉/供电约束：3.3V 逻辑；I2C 上拉 4.7kΩ；5V 平台需确保上拉电压不超过 3.3V 或用电平转换；注意：先 I2C 扫描地址 0x3C；不同平台 I2C 设备名/SDK API；长线降速；上电前用万用表核对 VCC-GND 不短路。
3. **SX1262/LLCC68 LoRa SPI（跨平台）** — VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；边界条件：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；易错点：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **RS485/CAN 总线（跨平台）**：推荐接线 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线；电气要求：逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护；施工提示：共地或隔离；终端电阻；DE 切换时序；长线屏蔽。
5. **DHT22/DS18B20/模拟传感器** 接线：VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k）；电平/上拉/供电约束：DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致；注意：时序对微秒敏感；长线屏蔽与降速；读取间隔/校准；上电前用万用表核对 VCC-GND 不短路。
6. **继电器模块（跨平台）** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；易错点：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；首次接线先只接电源与地，确认无发热再接入信号线。
7. **I2C 多路复用器 TCA9548A（跨平台）**：推荐接线 VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置；电气要求：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意；施工提示：解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容。
8. **蜂鸣器/喇叭/功放（跨平台）** 接线：VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC；电平/上拉/供电约束：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配；注意：无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音；上电前用万用表核对 VCC-GND 不短路。
9. **SPI Flash W25Qxx（跨平台）** — VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；易错点：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-05/HC-06 蓝牙串口模块（跨平台）**：推荐接线 VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；电气要求：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；施工提示：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地。
11. **EEPROM 24C02/AT24C256（跨平台）** 接线：VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；电平/上拉/供电约束：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；注意：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验；上电前用万用表核对 VCC-GND 不短路。
12. **隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）** — 逻辑侧 VCC/GND 与现场侧 VISO/GNDI 分开；信号经光耦/隔离芯片；边界条件：两侧地必须隔离（不要共地）；隔离耐压/爬电距离；速率匹配；易错点：RS485/CAN/工业 IO 隔离；共模/浪涌；隔离电源功率/纹波；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS/GNSS（跨平台 UART） | VCC→3.3/5V（模块），GND→GND，TX↔RX 交叉，PPS→GPIO（可选） | UART 3.3V TTL；5V 平台 TX 到模块 RX 需分压；有源天线供电 | UART 设备/引脚映射；波特率；console 占用；室内无定位 |
| SSD1306 OLED（跨平台） | VCC→3V3，GND→GND，SDA/SCL→平台 I2C 默认引脚 | 3.3V 逻辑；I2C 上拉 4.7kΩ；5V 平台需确保上拉电压不超过 3.3V 或用电平转换 | 先 I2C 扫描地址 0x3C；不同平台 I2C 设备名/SDK API；长线降速 |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |
| RS485/CAN 总线（跨平台） | 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线 | 逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护 | 共地或隔离；终端电阻；DE 切换时序；长线屏蔽 |
| DHT22/DS18B20/模拟传感器 | VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k） | DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致 | 时序对微秒敏感；长线屏蔽与降速；读取间隔/校准 |
| 继电器模块（跨平台） | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规 | 首选光耦隔离模块；上电默认态避免误动作；感性负载吸收 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：GPS/GNSS（跨平台 UART）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台 API 对照的「GPS/GNSS（跨平台 UART）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：UART 设备/引脚映射；波特率；console 占用；室内无定位。
- 边界条件：3.3V 逻辑；I2C 上拉 4.7kΩ；5V 平台需确保上拉电压不超过 3.3V 或用电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPS/GNSS（跨平台 UART）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS/GNSS（跨平台 UART）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x
- Linux libgpiod v2.x / MicroPython v1.24+ 文档
- 跨平台 API 对照硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-api-wiring-004](./r01-cross-api-wiring-004.md)

---

**上一篇**：[跨平台 API 对照模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ES](./r01-cross-api-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照模块接线速查表：H桥电机/电磁阀驱动（MOSFET 模块）（跨平台）（ES](./r01-cross-api-wiring-003.md)
