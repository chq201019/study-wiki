---
title: "跨平台外设/寄存器对照模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照模块接线速查表：SPI TFT（ST7789/ILI9341）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台外设/寄存器对照模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI TFT（ST7789/ILI9341）**：推荐接线 VCC→3V3，GND→GND，SCL/MOSI/CS/DC/RST→GPIO；电气要求：3.3V 逻辑；5V 平台需电平转换；背光独立供电/PWM；施工提示：SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台。
2. **WS2812B（跨平台）** 接线：VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换；电平/上拉/供电约束：5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA；注意：RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF；上电前用万用表核对 VCC-GND 不短路。
3. **HC-05/HC-06 蓝牙串口模块（跨平台）** — VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；边界条件：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；易错点：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DHT22/SHT30/BME680 环境传感器（跨平台）**：推荐接线 VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA；电气要求：3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动；施工提示：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽。
5. **SD 卡模块（跨平台 SPI/SDIO）** 接线：VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；电平/上拉/供电约束：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；注意：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名；上电前用万用表核对 VCC-GND 不短路。
6. **继电器模块（跨平台）** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；易错点：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；首次接线先只接电源与地，确认无发热再接入信号线。
7. **TMC2209/A4988 步进驱动（跨平台）**：推荐接线 VCC/VIO→3.3/5V，GND→GND，STEP/DIR/EN→GPIO；VM→电机电源；MSx/微步配置；电气要求：电机电源独立（8–45V 按驱动）；逻辑电平按模块；步进电机电流设置；施工提示：细分/电流调节/散热片；缓降/静音模式；共地/反电动势保护；加减速曲线。
8. **PCF8574 I2C IO 扩展（跨平台）** 接线：VCC→3.3V/5V，GND→GND，SDA/SCL→I2C；P0–P7→按键/LED/继电器驱动输入；电平/上拉/供电约束：逻辑电平按 VCC；地址 0x20–0x27；P 端口弱上拉/准双向；注意：适合 LCD1602 I2C 背板/按键扩展；驱动大电流需三极管；中断脚 INT 可选；上电前用万用表核对 VCC-GND 不短路。
9. **旋转编码器/按键/矩阵键盘（跨平台）** — A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；边界条件：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；易错点：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1262/LLCC68 LoRa SPI（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；电气要求：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；施工提示：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流。
11. **MPU6050（跨平台）** 接线：VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；5V 平台需电平转换；注意：软件/硬件 I2C；中断唤醒；校准与滤波；上电前用万用表核对 VCC-GND 不短路。
12. **SSD1306 OLED（跨平台）** — VCC→3V3，GND→GND，SDA/SCL→平台 I2C 默认引脚；边界条件：3.3V 逻辑；I2C 上拉 4.7kΩ；5V 平台需确保上拉电压不超过 3.3V 或用电平转换；易错点：先 I2C 扫描地址 0x3C；不同平台 I2C 设备名/SDK API；长线降速；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（ST7789/ILI9341） | VCC→3V3，GND→GND，SCL/MOSI/CS/DC/RST→GPIO | 3.3V 逻辑；5V 平台需电平转换；背光独立供电/PWM | SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台 |
| WS2812B（跨平台） | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换 | 5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA | RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF |
| HC-05/HC-06 蓝牙串口模块（跨平台） | VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选 | 模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V） | AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地 |
| DHT22/SHT30/BME680 环境传感器（跨平台） | VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA | 3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动 | SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽 |
| SD 卡模块（跨平台 SPI/SDIO） | VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI | 3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF | FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名 |
| 继电器模块（跨平台） | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规 | 首选光耦隔离模块；上电默认态避免误动作；感性负载吸收 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：SPI TFT（ST7789/ILI9341）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台外设/寄存器对照的「SPI TFT（ST7789/ILI9341）」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台。
- 边界条件：5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「SPI TFT（ST7789/ILI9341）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI TFT（ST7789/ILI9341）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-peripheral-wiring-006](./r01-cross-peripheral-wiring-006.md)

---

**上一篇**：[跨平台外设/寄存器对照模块接线速查表：触摸屏/矩阵键盘（跨平台）（ESP32-S3 / STM](./r01-cross-peripheral-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照模块接线速查表：HC-05/HC-06 蓝牙串口模块（跨平台）（ESP3](./r01-cross-peripheral-wiring-006.md)
