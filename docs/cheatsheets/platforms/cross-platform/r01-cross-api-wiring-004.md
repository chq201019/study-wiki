---
title: "跨平台 API 对照模块接线速查表：NFC RC522 模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照模块接线速查表：NFC RC522 模块（跨平台）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照模块接线速查表：NFC RC522 模块（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NFC RC522 模块（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS/SDA→SPI；RST/IRQ→GPIO；电气要求：3.3V 供电与逻辑；5V 平台需电平转换（模块非 5V 容忍）；施工提示：天线线圈/读卡距离；SPI 模式/寄存器；MIFARE 卡片/加密；IRQ 轮询。
2. **蜂鸣器/喇叭/功放（跨平台）** 接线：VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC；电平/上拉/供电约束：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配；注意：无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音；上电前用万用表核对 VCC-GND 不短路。
3. **VL53L0X 激光测距（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；边界条件：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；易错点：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器/按键/矩阵键盘（跨平台）**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；电气要求：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；施工提示：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒。
5. **Si5351 时钟发生器（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；电平/上拉/供电约束：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；注意：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波；上电前用万用表核对 VCC-GND 不短路。
6. **SD 卡模块（跨平台 SPI/SDIO）** — VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；边界条件：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；易错点：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名；首次接线先只接电源与地，确认无发热再接入信号线。
7. **BTS7960/DRV8871 直流电机驱动（跨平台）**：推荐接线 VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；电气要求：大电流电机电源独立共地；散热；续流/保护；施工提示：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径。
8. **WS2812B（跨平台）** 接线：VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换；电平/上拉/供电约束：5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA；注意：RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF；上电前用万用表核对 VCC-GND 不短路。
9. **SPI TFT（ST7789/ILI9341）** — VCC→3V3，GND→GND，SCL/MOSI/CS/DC/RST→GPIO；边界条件：3.3V 逻辑；5V 平台需电平转换；背光独立供电/PWM；易错点：SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HX711 称重（跨平台）**：推荐接线 VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；电气要求：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；施工提示：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰。
11. **HC-05/HC-06 蓝牙串口模块（跨平台）** 接线：VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；电平/上拉/供电约束：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；注意：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地；上电前用万用表核对 VCC-GND 不短路。
12. **EEPROM 24C02/AT24C256（跨平台）** — VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；边界条件：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；易错点：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| NFC RC522 模块（跨平台） | VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS/SDA→SPI；RST/IRQ→GPIO | 3.3V 供电与逻辑；5V 平台需电平转换（模块非 5V 容忍） | 天线线圈/读卡距离；SPI 模式/寄存器；MIFARE 卡片/加密；IRQ 轮询 |
| 蜂鸣器/喇叭/功放（跨平台） | VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC | GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配 | 无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音 |
| VL53L0X 激光测距（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改） | 3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块 | 多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响 |
| 旋转编码器/按键/矩阵键盘（跨平台） | A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描 | 3.3V/5V 上拉按平台；机械抖动 RC/软件消抖 | 中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒 |
| Si5351 时钟发生器（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出 | 3.3V 逻辑；输出电平/驱动配置；I2C 上拉 | 时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波 |
| SD 卡模块（跨平台 SPI/SDIO） | VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI | 3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF | FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：NFC RC522 模块（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台 API 对照的「NFC RC522 模块（跨平台）」问题时，先对照本表确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：天线线圈/读卡距离；SPI 模式/寄存器；MIFARE 卡片/加密；IRQ 轮询。
- 边界条件：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「NFC RC522 模块（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NFC RC522 模块（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-api-wiring-008](./r01-cross-api-wiring-008.md)

---

**上一篇**：[跨平台 API 对照模块接线速查表：H桥电机/电磁阀驱动（MOSFET 模块）（跨平台）（ES](./r01-cross-api-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照模块接线速查表：SX1262/LLCC68 LoRa SPI（跨平台）（E](./r01-cross-api-wiring-005.md)
