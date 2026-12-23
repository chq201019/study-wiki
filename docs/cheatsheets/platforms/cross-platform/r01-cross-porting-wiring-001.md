---
title: "跨平台移植指南+验证清单模块接线速查表：WS2812B（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单模块接线速查表：WS2812B（跨平台）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单模块接线速查表：WS2812B（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WS2812B（跨平台）**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换；电气要求：5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA；施工提示：RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF。
2. **microSD（跨平台 SPI）** 接线：VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI；电平/上拉/供电约束：3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF；注意：FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护；上电前用万用表核对 VCC-GND 不短路。
3. **FRAM/EEPROM/Flash 存储（跨平台）** — I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置；边界条件：3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚；易错点：写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移；首次接线先只接电源与地，确认无发热再接入信号线。
4. **电流/电压/ADC 模块（跨平台）**：推荐接线 INA219/ADS1115→I2C；HX711→2 GPIO；模拟传感器→ADC 引脚（注意量程）；电气要求：ADS1115/INA219 3.3V 逻辑；模拟输入不可超 ADC 量程（BBB 1.8V、ESP/STM32/RP 3.3V、AVR 5V）；施工提示：分压/钳位/运放缓冲；参考电压；共模范围；软件校准。
5. **HX711 称重（跨平台）** 接线：VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；电平/上拉/供电约束：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；注意：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰；上电前用万用表核对 VCC-GND 不短路。
6. **BTS7960/DRV8871 直流电机驱动（跨平台）** — VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；边界条件：大电流电机电源独立共地；散热；续流/保护；易错点：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU6050（跨平台）**：推荐接线 VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；5V 平台需电平转换；施工提示：软件/硬件 I2C；中断唤醒；校准与滤波。
8. **SD 卡模块（跨平台 SPI/SDIO）** 接线：VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；电平/上拉/供电约束：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；注意：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名；上电前用万用表核对 VCC-GND 不短路。
9. **HC-05/HC-06 蓝牙串口模块（跨平台）** — VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；边界条件：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；易错点：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地；首次接线先只接电源与地，确认无发热再接入信号线。
10. **PCF8574 I2C IO 扩展（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，SDA/SCL→I2C；P0–P7→按键/LED/继电器驱动输入；电气要求：逻辑电平按 VCC；地址 0x20–0x27；P 端口弱上拉/准双向；施工提示：适合 LCD1602 I2C 背板/按键扩展；驱动大电流需三极管；中断脚 INT 可选。
11. **BME280/BMP280（跨平台）** 接线：VCC→3V3，GND→GND，SDA/SCL→I2C；电平/上拉/供电约束：3.3V；地址 0x76/0x77；5V 模块 I2C 上拉电平需测；注意：跨平台读取寄存器/校准值计算；I2C 时钟 100k/400k；SPI 模式可选；上电前用万用表核对 VCC-GND 不短路。
12. **旋转编码器/按键/矩阵键盘（跨平台）** — A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；边界条件：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；易错点：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| WS2812B（跨平台） | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换 | 5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA | RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF |
| microSD（跨平台 SPI） | VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI | 3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF | FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护 |
| FRAM/EEPROM/Flash 存储（跨平台） | I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置 | 3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚 | 写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移 |
| 电流/电压/ADC 模块（跨平台） | INA219/ADS1115→I2C；HX711→2 GPIO；模拟传感器→ADC 引脚（注意量程） | ADS1115/INA219 3.3V 逻辑；模拟输入不可超 ADC 量程（BBB 1.8V、ESP/STM32/RP 3.3V、AVR 5V） | 分压/钳位/运放缓冲；参考电压；共模范围；软件校准 |
| HX711 称重（跨平台） | VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器 | 模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线 | SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰 |
| BTS7960/DRV8871 直流电机驱动（跨平台） | VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机 | 大电流电机电源独立共地；散热；续流/保护 | PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：WS2812B（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台移植指南+验证清单的「WS2812B（跨平台）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF。
- 边界条件：3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「WS2812B（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「WS2812B（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台移植指南+验证清单工具链命令速查表：nRF Connect SDK 构建/烧录（ESP3](./r01-cross-porting-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）](./r01-cross-porting-wiring-002.md)
