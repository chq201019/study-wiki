---
title: "跨平台外设/寄存器对照模块接线速查表：HC-05/HC-06 蓝牙串口模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照模块接线速查表：HC-05/HC-06 蓝牙串口模块（跨平台）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台外设/寄存器对照模块接线速查表：HC-05/HC-06 蓝牙串口模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-05/HC-06 蓝牙串口模块（跨平台）**：推荐接线 VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；电气要求：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；施工提示：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地。
2. **I2C 多路复用器 TCA9548A（跨平台）** 接线：VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置；电平/上拉/供电约束：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意；注意：解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容；上电前用万用表核对 VCC-GND 不短路。
3. **PCA9685 16 路 PWM 舵机驱动（跨平台）** — VCC→3.3/5V（逻辑），V+→5V 舵机电源，GND→GND，SDA/SCL→I2C；PWM0–15→舵机/LED；边界条件：逻辑 3.3V/5V 按模块；舵机电源独立 5V 大电流共地；I2C 上拉；易错点：50Hz 舵机/多路 LED；OE 引脚/地址；电流容量/电源跌落；与硬件 PWM 差异；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MCP4725 DAC 模块（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放；电气要求：3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67；施工提示：12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比。
5. **SPI Flash W25Qxx（跨平台）** 接线：VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；注意：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；上电前用万用表核对 VCC-GND 不短路。
6. **Wi-Fi/蓝牙模块（跨平台）** — ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA；边界条件：3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF；易错点：AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰；首次接线先只接电源与地，确认无发热再接入信号线。
7. **电流/电压/ADC 模块（跨平台）**：推荐接线 INA219/ADS1115→I2C；HX711→2 GPIO；模拟传感器→ADC 引脚（注意量程）；电气要求：ADS1115/INA219 3.3V 逻辑；模拟输入不可超 ADC 量程（BBB 1.8V、ESP/STM32/RP 3.3V、AVR 5V）；施工提示：分压/钳位/运放缓冲；参考电压；共模范围；软件校准。
8. **蜂鸣器/喇叭/功放（跨平台）** 接线：VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC；电平/上拉/供电约束：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配；注意：无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音；上电前用万用表核对 VCC-GND 不短路。
9. **BME280/BMP280（跨平台）** — VCC→3V3，GND→GND，SDA/SCL→I2C；边界条件：3.3V；地址 0x76/0x77；5V 模块 I2C 上拉电平需测；易错点：跨平台读取寄存器/校准值计算；I2C 时钟 100k/400k；SPI 模式可选；首次接线先只接电源与地，确认无发热再接入信号线。
10. **W5500/ENC28J60 SPI 以太网（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口；电气要求：3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器；施工提示：MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈。
11. **Si5351 时钟发生器（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；电平/上拉/供电约束：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；注意：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波；上电前用万用表核对 VCC-GND 不短路。
12. **RS485/CAN 总线（跨平台）** — 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线；边界条件：逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护；易错点：共地或隔离；终端电阻；DE 切换时序；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-05/HC-06 蓝牙串口模块（跨平台） | VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选 | 模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V） | AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地 |
| I2C 多路复用器 TCA9548A（跨平台） | VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置 | 3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意 | 解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容 |
| PCA9685 16 路 PWM 舵机驱动（跨平台） | VCC→3.3/5V（逻辑），V+→5V 舵机电源，GND→GND，SDA/SCL→I2C；PWM0–15→舵机/LED | 逻辑 3.3V/5V 按模块；舵机电源独立 5V 大电流共地；I2C 上拉 | 50Hz 舵机/多路 LED；OE 引脚/地址；电流容量/电源跌落；与硬件 PWM 差异 |
| MCP4725 DAC 模块（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放 | 3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67 | 12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比 |
| SPI Flash W25Qxx（跨平台） | VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V | 3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换 | 写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护 |
| Wi-Fi/蓝牙模块（跨平台） | ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA | 3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF | AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：HC-05/HC-06 蓝牙串口模块（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台外设/寄存器对照的「HC-05/HC-06 蓝牙串口模块（跨平台）」检查单：硬件上先查 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地。
- 边界条件：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「HC-05/HC-06 蓝牙串口模块（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-05/HC-06 蓝牙串口模块（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-peripheral-wiring-002](./r01-cross-peripheral-wiring-002.md)

---

**上一篇**：[跨平台外设/寄存器对照模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP3](./r01-cross-peripheral-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气 API 对照速查表：ADC 采样（ESP32-S3 / STM32 / R](./r01-cross-pin-api-001.md)
