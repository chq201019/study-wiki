---
title: "跨平台 API 对照模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照模块接线速查表：EEPROM 24C02/AT24C256（跨平台）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EEPROM 24C02/AT24C256（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；电气要求：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；施工提示：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验。
2. **DHT22/DS18B20/模拟传感器** 接线：VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k）；电平/上拉/供电约束：DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致；注意：时序对微秒敏感；长线屏蔽与降速；读取间隔/校准；上电前用万用表核对 VCC-GND 不短路。
3. **OLED/TFT 多屏（跨平台）** — VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；边界条件：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；易错点：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD（跨平台 SPI）**：推荐接线 VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI；电气要求：3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF；施工提示：FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护。
5. **INA226/INA219 电流监测（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选；电平/上拉/供电约束：高边共模范围/分流电阻功率；3.3V 逻辑；地址可配；注意：分流电阻压降/功率计算；标定；共模/隔离；被测电压范围；上电前用万用表核对 VCC-GND 不短路。
6. **SX1262/LLCC68 LoRa SPI（跨平台）** — VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；边界条件：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；易错点：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-05/HC-06 蓝牙串口模块（跨平台）**：推荐接线 VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；电气要求：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；施工提示：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地。
8. **FRAM/EEPROM/Flash 存储（跨平台）** 接线：I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置；电平/上拉/供电约束：3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚；注意：写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移；上电前用万用表核对 VCC-GND 不短路。
9. **调试探针（ST-LINK/J-Link/DAPLink）（跨平台）** — SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选；边界条件：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌；易错点：STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MPU6050（跨平台）**：推荐接线 VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；5V 平台需电平转换；施工提示：软件/硬件 I2C；中断唤醒；校准与滤波。
11. **SD 卡模块（跨平台 SPI/SDIO）** 接线：VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；电平/上拉/供电约束：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；注意：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名；上电前用万用表核对 VCC-GND 不短路。
12. **继电器模块（跨平台）** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；易错点：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| EEPROM 24C02/AT24C256（跨平台） | VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址 | I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57 | 页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验 |
| DHT22/DS18B20/模拟传感器 | VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k） | DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致 | 时序对微秒敏感；长线屏蔽与降速；读取间隔/校准 |
| OLED/TFT 多屏（跨平台） | VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO | 3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM | 地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换 |
| microSD（跨平台 SPI） | VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI | 3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF | FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护 |
| INA226/INA219 电流监测（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选 | 高边共模范围/分流电阻功率；3.3V 逻辑；地址可配 | 分流电阻压降/功率计算；标定；共模/隔离；被测电压范围 |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：EEPROM 24C02/AT24C256（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派上落实「EEPROM 24C02/AT24C256（跨平台）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验。
- 边界条件：DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「EEPROM 24C02/AT24C256（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EEPROM 24C02/AT24C256（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-api-wiring-002](./r01-cross-api-wiring-002.md)

---

**上一篇**：[跨平台 API 对照工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照模块接线速查表：GPS/GNSS（跨平台 UART）（ESP32-S3 /](./r01-cross-api-wiring-002.md)
