---
title: "跨平台错误码对照模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22/SHT30/BME680 环境传感器（跨平台）**：推荐接线 VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA；电气要求：3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动；施工提示：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽。
2. **调试探针（ST-LINK/J-Link/DAPLink）（跨平台）** 接线：SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选；电平/上拉/供电约束：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌；注意：STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定；上电前用万用表核对 VCC-GND 不短路。
3. **电平转换模块（TXS0108E/BSS138）（跨平台）** — 低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道；边界条件：VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制；易错点：I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04（跨平台）**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；电气要求：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；施工提示：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms。
5. **电源模块（Buck/Boost/LDO/USB PD）（跨平台）** 接线：输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块；电平/上拉/供电约束：电压/电流额定留余量；输入输出电容；电感/散热；纹波；注意：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片；上电前用万用表核对 VCC-GND 不短路。
6. **ADS1115/ADS1015 高精度 ADC（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；A0–A3 模拟输入；边界条件：3.3V 逻辑；输入 0–VDD（不可超 3.3V）；地址 0x48–0x4B；易错点：PGA 量程/单端差分；采样率；高阻信号缓冲；分压测高压需限幅；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MCP4725 DAC 模块（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放；电气要求：3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67；施工提示：12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比。
8. **RTC DS3231/PCF8563（跨平台）** 接线：VCC→3.3V/5V，GND→GND，SDA/SCL→I2C；CR2032 纽扣电池→VBAT；电平/上拉/供电约束：3.3V/5V 按模块；I2C 上拉；电池供电低功耗；注意：DS3231 内置晶振精度高；地址 0x68/0x51；时间 BCD/闹钟；掉电走时；上电前用万用表核对 VCC-GND 不短路。
9. **继电器模块（跨平台）** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；易错点：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；首次接线先只接电源与地，确认无发热再接入信号线。
10. **舵机/电机驱动（跨平台）**：推荐接线逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；电气要求：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；施工提示：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位。
11. **NFC RC522 模块（跨平台）** 接线：VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS/SDA→SPI；RST/IRQ→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；5V 平台需电平转换（模块非 5V 容忍）；注意：天线线圈/读卡距离；SPI 模式/寄存器；MIFARE 卡片/加密；IRQ 轮询；上电前用万用表核对 VCC-GND 不短路。
12. **隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）** — 逻辑侧 VCC/GND 与现场侧 VISO/GNDI 分开；信号经光耦/隔离芯片；边界条件：两侧地必须隔离（不要共地）；隔离耐压/爬电距离；速率匹配；易错点：RS485/CAN/工业 IO 隔离；共模/浪涌；隔离电源功率/纹波；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22/SHT30/BME680 环境传感器（跨平台） | VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA | 3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动 | SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽 |
| 调试探针（ST-LINK/J-Link/DAPLink）（跨平台） | SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选 | 调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌 | STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定 |
| 电平转换模块（TXS0108E/BSS138）（跨平台） | 低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道 | VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制 | I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉 |
| HC-SR04（跨平台） | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接） | ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对 | 定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms |
| 电源模块（Buck/Boost/LDO/USB PD）（跨平台） | 输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块 | 电压/电流额定留余量；输入输出电容；电感/散热；纹波 | 数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片 |
| ADS1115/ADS1015 高精度 ADC（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；A0–A3 模拟输入 | 3.3V 逻辑；输入 0–VDD（不可超 3.3V）；地址 0x48–0x4B | PGA 量程/单端差分；采样率；高阻信号缓冲；分压测高压需限幅 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：DHT22/SHT30/BME680 环境传感器（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台错误码对照项目评审时，可按「DHT22/SHT30/BME680 环境传感器（跨平台）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽。
- 边界条件：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「DHT22/SHT30/BME680 环境传感器（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22/SHT30/BME680 环境传感器（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-error-wiring-001](./r01-cross-error-wiring-001.md)

---

**上一篇**：[跨平台错误码对照模块接线速查表：GPS/GNSS（跨平台 UART）（ESP32 / STM3](./r01-cross-error-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照模块接线速查表：Wi-Fi/蓝牙模块（跨平台）（ESP32 / STM32 /](./r01-cross-error-wiring-004.md)
