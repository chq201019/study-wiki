---
title: "跨平台引脚复用与电气模块接线速查表：HC-SR04（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气模块接线速查表：HC-SR04（跨平台）；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台引脚复用与电气模块接线速查表：HC-SR04（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR04（跨平台）**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；电气要求：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；施工提示：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms。
2. **USB-TTL 模块（CP2102/CH340/FT232）（跨平台）** 接线：TXD↔目标 RX，RXD↔目标 TX，GND↔GND；VCC 按需（3.3V/5V 跳线）；电平/上拉/供电约束：逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装；注意：调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用；上电前用万用表核对 VCC-GND 不短路。
3. **SPI Flash W25Qxx（跨平台）** — VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；易错点：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；首次接线先只接电源与地，确认无发热再接入信号线。
4. **电平转换模块（TXS0108E/BSS138）（跨平台）**：推荐接线低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道；电气要求：VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制；施工提示：I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉。
5. **INA226/INA219 电流监测（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选；电平/上拉/供电约束：高边共模范围/分流电阻功率；3.3V 逻辑；地址可配；注意：分流电阻压降/功率计算；标定；共模/隔离；被测电压范围；上电前用万用表核对 VCC-GND 不短路。
6. **HX711 称重（跨平台）** — VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；边界条件：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；易错点：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰；首次接线先只接电源与地，确认无发热再接入信号线。
7. **FRAM/EEPROM/Flash 存储（跨平台）**：推荐接线 I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置；电气要求：3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚；施工提示：写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移。
8. **Wi-Fi/蓝牙模块（跨平台）** 接线：ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA；电平/上拉/供电约束：3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF；注意：AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰；上电前用万用表核对 VCC-GND 不短路。
9. **MCP4725 DAC 模块（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放；边界条件：3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67；易错点：12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比；首次接线先只接电源与地，确认无发热再接入信号线。
10. **舵机/电机驱动（跨平台）**：推荐接线逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；电气要求：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；施工提示：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位。
11. **OLED/TFT 多屏（跨平台）** 接线：VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；电平/上拉/供电约束：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；注意：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换；上电前用万用表核对 VCC-GND 不短路。
12. **GPS/GNSS（跨平台 UART）** — VCC→3.3/5V（模块），GND→GND，TX↔RX 交叉，PPS→GPIO（可选）；边界条件：UART 3.3V TTL；5V 平台 TX 到模块 RX 需分压；有源天线供电；易错点：UART 设备/引脚映射；波特率；console 占用；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR04（跨平台） | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接） | ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对 | 定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms |
| USB-TTL 模块（CP2102/CH340/FT232）（跨平台） | TXD↔目标 RX，RXD↔目标 TX，GND↔GND；VCC 按需（3.3V/5V 跳线） | 逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装 | 调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用 |
| SPI Flash W25Qxx（跨平台） | VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V | 3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换 | 写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护 |
| 电平转换模块（TXS0108E/BSS138）（跨平台） | 低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道 | VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制 | I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉 |
| INA226/INA219 电流监测（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选 | 高边共模范围/分流电阻功率；3.3V 逻辑；地址可配 | 分流电阻压降/功率计算；标定；共模/隔离；被测电压范围 |
| HX711 称重（跨平台） | VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器 | 模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线 | SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：HC-SR04（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台引脚复用与电气项目评审时，可按「HC-SR04（跨平台）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms。
- 边界条件：逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR04（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-SR04（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-pin-wiring-002](./r01-cross-pin-wiring-002.md)

---

**上一篇**：[跨平台引脚复用与电气模块接线速查表：隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）（](./r01-cross-pin-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单 API 对照速查表：定时器/延时（ESP32 ↔ STM32 / RP](./r01-cross-porting-api-001.md)
