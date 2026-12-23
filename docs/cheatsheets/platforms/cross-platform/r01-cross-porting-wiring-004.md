---
title: "跨平台移植指南+验证清单模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单模块接线速查表：SPI TFT（ST7789/ILI9341）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台移植指南+验证清单模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI TFT（ST7789/ILI9341）**：推荐接线 VCC→3V3，GND→GND，SCL/MOSI/CS/DC/RST→GPIO；电气要求：3.3V 逻辑；5V 平台需电平转换；背光独立供电/PWM；施工提示：SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台。
2. **电源模块（Buck/Boost/LDO/USB PD）（跨平台）** 接线：输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块；电平/上拉/供电约束：电压/电流额定留余量；输入输出电容；电感/散热；纹波；注意：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片；上电前用万用表核对 VCC-GND 不短路。
3. **Wi-Fi/蓝牙模块（跨平台）** — ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA；边界条件：3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF；易错点：AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰；首次接线先只接电源与地，确认无发热再接入信号线。
4. **FRAM/EEPROM/Flash 存储（跨平台）**：推荐接线 I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置；电气要求：3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚；施工提示：写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移。
5. **PCA9685 16 路 PWM 舵机驱动（跨平台）** 接线：VCC→3.3/5V（逻辑），V+→5V 舵机电源，GND→GND，SDA/SCL→I2C；PWM0–15→舵机/LED；电平/上拉/供电约束：逻辑 3.3V/5V 按模块；舵机电源独立 5V 大电流共地；I2C 上拉；注意：50Hz 舵机/多路 LED；OE 引脚/地址；电流容量/电源跌落；与硬件 PWM 差异；上电前用万用表核对 VCC-GND 不短路。
6. **SSD1306 OLED（跨平台）** — VCC→3V3，GND→GND，SDA/SCL→平台 I2C 默认引脚；边界条件：3.3V 逻辑；I2C 上拉 4.7kΩ；5V 平台需确保上拉电压不超过 3.3V 或用电平转换；易错点：先 I2C 扫描地址 0x3C；不同平台 I2C 设备名/SDK API；长线降速；首次接线先只接电源与地，确认无发热再接入信号线。
7. **VL53L0X 激光测距（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；电气要求：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；施工提示：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响。
8. **Si5351 时钟发生器（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；电平/上拉/供电约束：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；注意：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波；上电前用万用表核对 VCC-GND 不短路。
9. **舵机/电机驱动（跨平台）** — 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；边界条件：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；易错点：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **H桥电机/电磁阀驱动（MOSFET 模块）（跨平台）**：推荐接线控制端→GPIO（经驱动/MOSFET），电源独立；感性负载并联续流二极管；电气要求：GPIO 不能直接驱动；MOSFET 栅极驱动/电平；共地；续流/RC 吸收；施工提示：PWM 频率/占空比；反向电动势；续流二极管极性；发热/散热。
11. **BTS7960/DRV8871 直流电机驱动（跨平台）** 接线：VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；电平/上拉/供电约束：大电流电机电源独立共地；散热；续流/保护；注意：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径；上电前用万用表核对 VCC-GND 不短路。
12. **调试探针（ST-LINK/J-Link/DAPLink）（跨平台）** — SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选；边界条件：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌；易错点：STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（ST7789/ILI9341） | VCC→3V3，GND→GND，SCL/MOSI/CS/DC/RST→GPIO | 3.3V 逻辑；5V 平台需电平转换；背光独立供电/PWM | SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台 |
| 电源模块（Buck/Boost/LDO/USB PD）（跨平台） | 输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块 | 电压/电流额定留余量；输入输出电容；电感/散热；纹波 | 数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片 |
| Wi-Fi/蓝牙模块（跨平台） | ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA | 3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF | AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰 |
| FRAM/EEPROM/Flash 存储（跨平台） | I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置 | 3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚 | 写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移 |
| PCA9685 16 路 PWM 舵机驱动（跨平台） | VCC→3.3/5V（逻辑），V+→5V 舵机电源，GND→GND，SDA/SCL→I2C；PWM0–15→舵机/LED | 逻辑 3.3V/5V 按模块；舵机电源独立 5V 大电流共地；I2C 上拉 | 50Hz 舵机/多路 LED；OE 引脚/地址；电流容量/电源跌落；与硬件 PWM 差异 |
| SSD1306 OLED（跨平台） | VCC→3V3，GND→GND，SDA/SCL→平台 I2C 默认引脚 | 3.3V 逻辑；I2C 上拉 4.7kΩ；5V 平台需确保上拉电压不超过 3.3V 或用电平转换 | 先 I2C 扫描地址 0x3C；不同平台 I2C 设备名/SDK API；长线降速 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：SPI TFT（ST7789/ILI9341）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台移植指南+验证清单「SPI TFT（ST7789/ILI9341）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台。
- 边界条件：电压/电流额定留余量；输入输出电容；电感/散热；纹波。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「SPI TFT（ST7789/ILI9341）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI TFT（ST7789/ILI9341）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-porting-wiring-003](./r01-cross-porting-wiring-003.md)

---

**上一篇**：[跨平台移植指南+验证清单模块接线速查表：RTC DS3231/PCF8563（跨平台）（ESP](./r01-cross-porting-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（](./r01-cross-porting-wiring-005.md)
