---
title: "跨平台 API 对照模块接线速查表：SX1262/LLCC68 LoRa SPI（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照模块接线速查表：SX1262/LLCC68 LoRa SPI（跨平台）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照模块接线速查表：SX1262/LLCC68 LoRa SPI（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SX1262/LLCC68 LoRa SPI（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；电气要求：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；施工提示：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流。
2. **继电器模块（跨平台）** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；注意：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；上电前用万用表核对 VCC-GND 不短路。
3. **RS485/CAN 总线（跨平台）** — 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线；边界条件：逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护；易错点：共地或隔离；终端电阻；DE 切换时序；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器/按键/矩阵键盘（跨平台）**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；电气要求：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；施工提示：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒。
5. **SPI Flash W25Qxx（跨平台）** 接线：VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；注意：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；上电前用万用表核对 VCC-GND 不短路。
6. **舵机/电机驱动（跨平台）** — 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；边界条件：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；易错点：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **蜂鸣器/喇叭/功放（跨平台）**：推荐接线 VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC；电气要求：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配；施工提示：无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音。
8. **W5500/ENC28J60 SPI 以太网（跨平台）** 接线：VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口；电平/上拉/供电约束：3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器；注意：MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈；上电前用万用表核对 VCC-GND 不短路。
9. **INA226/INA219 电流监测（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选；边界条件：高边共模范围/分流电阻功率；3.3V 逻辑；地址可配；易错点：分流电阻压降/功率计算；标定；共模/隔离；被测电压范围；首次接线先只接电源与地，确认无发热再接入信号线。
10. **I2C 多路复用器 TCA9548A（跨平台）**：推荐接线 VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置；电气要求：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意；施工提示：解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容。
11. **OLED/TFT 多屏（跨平台）** 接线：VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；电平/上拉/供电约束：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；注意：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换；上电前用万用表核对 VCC-GND 不短路。
12. **HC-SR04（跨平台）** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；边界条件：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；易错点：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |
| 继电器模块（跨平台） | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规 | 首选光耦隔离模块；上电默认态避免误动作；感性负载吸收 |
| RS485/CAN 总线（跨平台） | 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线 | 逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护 | 共地或隔离；终端电阻；DE 切换时序；长线屏蔽 |
| 旋转编码器/按键/矩阵键盘（跨平台） | A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描 | 3.3V/5V 上拉按平台；机械抖动 RC/软件消抖 | 中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒 |
| SPI Flash W25Qxx（跨平台） | VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V | 3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换 | 写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护 |
| 舵机/电机驱动（跨平台） | 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地 | 大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈 | PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：SX1262/LLCC68 LoRa SPI（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台 API 对照「SX1262/LLCC68 LoRa SPI（跨平台）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流。
- 边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「SX1262/LLCC68 LoRa SPI（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SX1262/LLCC68 LoRa SPI（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台 API 对照模块接线速查表：NFC RC522 模块（跨平台）（ESP32-S3 /](./r01-cross-api-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照模块接线速查表：VL53L0X 激光测距（跨平台）（ESP32-S3 /](./r01-cross-api-wiring-006.md)
