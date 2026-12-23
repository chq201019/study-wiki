---
title: "跨平台错误码对照模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照模块接线速查表：电流/电压/ADC 模块（跨平台）；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台错误码对照模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电流/电压/ADC 模块（跨平台）**：推荐接线 INA219/ADS1115→I2C；HX711→2 GPIO；模拟传感器→ADC 引脚（注意量程）；电气要求：ADS1115/INA219 3.3V 逻辑；模拟输入不可超 ADC 量程（BBB 1.8V、ESP/STM32/RP 3.3V、AVR 5V）；施工提示：分压/钳位/运放缓冲；参考电压；共模范围；软件校准。
2. **HC-SR04（跨平台）** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；电平/上拉/供电约束：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；注意：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms；上电前用万用表核对 VCC-GND 不短路。
3. **I2C 多路复用器 TCA9548A（跨平台）** — VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置；边界条件：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意；易错点：解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容；首次接线先只接电源与地，确认无发热再接入信号线。
4. **W5500/ENC28J60 SPI 以太网（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口；电气要求：3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器；施工提示：MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈。
5. **SPI Flash W25Qxx（跨平台）** 接线：VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；注意：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；上电前用万用表核对 VCC-GND 不短路。
6. **BTS7960/DRV8871 直流电机驱动（跨平台）** — VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；边界条件：大电流电机电源独立共地；散热；续流/保护；易错点：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径；首次接线先只接电源与地，确认无发热再接入信号线。
7. **舵机/电机驱动（跨平台）**：推荐接线逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；电气要求：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；施工提示：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位。
8. **RS485/CAN 总线（跨平台）** 接线：3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线；电平/上拉/供电约束：逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护；注意：共地或隔离；终端电阻；DE 切换时序；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）** — 逻辑侧 VCC/GND 与现场侧 VISO/GNDI 分开；信号经光耦/隔离芯片；边界条件：两侧地必须隔离（不要共地）；隔离耐压/爬电距离；速率匹配；易错点：RS485/CAN/工业 IO 隔离；共模/浪涌；隔离电源功率/纹波；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SD 卡模块（跨平台 SPI/SDIO）**：推荐接线 VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；电气要求：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；施工提示：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名。
11. **PCF8574 I2C IO 扩展（跨平台）** 接线：VCC→3.3V/5V，GND→GND，SDA/SCL→I2C；P0–P7→按键/LED/继电器驱动输入；电平/上拉/供电约束：逻辑电平按 VCC；地址 0x20–0x27；P 端口弱上拉/准双向；注意：适合 LCD1602 I2C 背板/按键扩展；驱动大电流需三极管；中断脚 INT 可选；上电前用万用表核对 VCC-GND 不短路。
12. **SX1262/LLCC68 LoRa SPI（跨平台）** — VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；边界条件：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；易错点：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 电流/电压/ADC 模块（跨平台） | INA219/ADS1115→I2C；HX711→2 GPIO；模拟传感器→ADC 引脚（注意量程） | ADS1115/INA219 3.3V 逻辑；模拟输入不可超 ADC 量程（BBB 1.8V、ESP/STM32/RP 3.3V、AVR 5V） | 分压/钳位/运放缓冲；参考电压；共模范围；软件校准 |
| HC-SR04（跨平台） | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接） | ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对 | 定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms |
| I2C 多路复用器 TCA9548A（跨平台） | VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置 | 3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意 | 解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容 |
| W5500/ENC28J60 SPI 以太网（跨平台） | VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口 | 3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器 | MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈 |
| SPI Flash W25Qxx（跨平台） | VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V | 3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换 | 写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护 |
| BTS7960/DRV8871 直流电机驱动（跨平台） | VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机 | 大电流电机电源独立共地；散热；续流/保护 | PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电流/电压/ADC 模块（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台错误码对照的「电流/电压/ADC 模块（跨平台）」往往牵涉时钟、复用与电平三处约束，ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：分压/钳位/运放缓冲；参考电压；共模范围；软件校准。
- 边界条件：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「电流/电压/ADC 模块（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电流/电压/ADC 模块（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-error-wiring-002](./r01-cross-error-wiring-002.md)

---

**上一篇**：[跨平台错误码对照模块接线速查表：FRAM/EEPROM/Flash 存储（跨平台）（ESP32](./r01-cross-error-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照 API 对照速查表：DMA 传输（ESP32-S3 / STM32F4](./r01-cross-peripheral-api-001.md)
