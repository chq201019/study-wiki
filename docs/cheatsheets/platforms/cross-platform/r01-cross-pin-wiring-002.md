---
title: "跨平台引脚复用与电气模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气模块接线速查表：DHT22/SHT30/BME680 环境传感器（跨平台）（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22/SHT30/BME680 环境传感器（跨平台）**：推荐接线 VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA；电气要求：3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动；施工提示：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽。
2. **USB-TTL 模块（CP2102/CH340/FT232）（跨平台）** 接线：TXD↔目标 RX，RXD↔目标 TX，GND↔GND；VCC 按需（3.3V/5V 跳线）；电平/上拉/供电约束：逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装；注意：调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用；上电前用万用表核对 VCC-GND 不短路。
3. **调试探针（ST-LINK/J-Link/DAPLink）（跨平台）** — SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选；边界条件：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌；易错点：STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器/按键/矩阵键盘（跨平台）**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；电气要求：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；施工提示：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒。
5. **SX1262/LLCC68 LoRa SPI（跨平台）** 接线：VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；注意：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050（跨平台）** — VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；5V 平台需电平转换；易错点：软件/硬件 I2C；中断唤醒；校准与滤波；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SD 卡模块（跨平台 SPI/SDIO）**：推荐接线 VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；电气要求：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；施工提示：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名。
8. **Si5351 时钟发生器（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；电平/上拉/供电约束：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；注意：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波；上电前用万用表核对 VCC-GND 不短路。
9. **SPI TFT（ST7789/ILI9341）** — VCC→3V3，GND→GND，SCL/MOSI/CS/DC/RST→GPIO；边界条件：3.3V 逻辑；5V 平台需电平转换；背光独立供电/PWM；易错点：SPI 模式/时钟；初始化序列按驱动芯片；DMA/双缓冲视平台；首次接线先只接电源与地，确认无发热再接入信号线。
10. **触摸屏/矩阵键盘（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→SPI 或行列 GPIO；电气要求：逻辑电平按模块；上拉 10k；触摸屏 3.3V 常见；施工提示：XPT2046/FT6236 驱动；坐标校准；消抖/扫描；中断/轮询。
11. **INA226/INA219 电流监测（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选；电平/上拉/供电约束：高边共模范围/分流电阻功率；3.3V 逻辑；地址可配；注意：分流电阻压降/功率计算；标定；共模/隔离；被测电压范围；上电前用万用表核对 VCC-GND 不短路。
12. **舵机/电机驱动（跨平台）** — 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；边界条件：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；易错点：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22/SHT30/BME680 环境传感器（跨平台） | VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA | 3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动 | SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽 |
| USB-TTL 模块（CP2102/CH340/FT232）（跨平台） | TXD↔目标 RX，RXD↔目标 TX，GND↔GND；VCC 按需（3.3V/5V 跳线） | 逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装 | 调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用 |
| 调试探针（ST-LINK/J-Link/DAPLink）（跨平台） | SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选 | 调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌 | STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定 |
| 旋转编码器/按键/矩阵键盘（跨平台） | A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描 | 3.3V/5V 上拉按平台；机械抖动 RC/软件消抖 | 中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒 |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |
| MPU6050（跨平台） | VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO | 3.3V；地址 0x68/0x69；5V 平台需电平转换 | 软件/硬件 I2C；中断唤醒；校准与滤波 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：DHT22/SHT30/BME680 环境传感器（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台引脚复用与电气的「DHT22/SHT30/BME680 环境传感器（跨平台）」核对：先确认供电/共地与 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽。
- 边界条件：逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「DHT22/SHT30/BME680 环境传感器（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22/SHT30/BME680 环境传感器（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-pin-wiring-005](./r01-cross-pin-wiring-005.md)

---

**上一篇**：[跨平台引脚复用与电气模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32-S3 /](./r01-cross-pin-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气模块接线速查表：HX711 称重（跨平台）（ESP32-S3 / STM3](./r01-cross-pin-wiring-003.md)
