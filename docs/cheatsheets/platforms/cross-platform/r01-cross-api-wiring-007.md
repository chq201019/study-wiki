---
title: "跨平台 API 对照模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源模块（Buck/Boost/LDO/USB PD）（跨平台）**：推荐接线输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块；电气要求：电压/电流额定留余量；输入输出电容；电感/散热；纹波；施工提示：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片。
2. **WS2812B（跨平台）** 接线：VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换；电平/上拉/供电约束：5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA；注意：RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF；上电前用万用表核对 VCC-GND 不短路。
3. **电平转换模块（TXS0108E/BSS138）（跨平台）** — 低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道；边界条件：VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制；易错点：I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉；首次接线先只接电源与地，确认无发热再接入信号线。
4. **EEPROM 24C02/AT24C256（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；电气要求：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；施工提示：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验。
5. **ADS1115/ADS1015 高精度 ADC（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；A0–A3 模拟输入；电平/上拉/供电约束：3.3V 逻辑；输入 0–VDD（不可超 3.3V）；地址 0x48–0x4B；注意：PGA 量程/单端差分；采样率；高阻信号缓冲；分压测高压需限幅；上电前用万用表核对 VCC-GND 不短路。
6. **继电器模块（跨平台）** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；易错点：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-05/HC-06 蓝牙串口模块（跨平台）**：推荐接线 VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；电气要求：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；施工提示：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地。
8. **调试探针（ST-LINK/J-Link/DAPLink）（跨平台）** 接线：SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选；电平/上拉/供电约束：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌；注意：STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重（跨平台）** — VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；边界条件：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；易错点：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰；首次接线先只接电源与地，确认无发热再接入信号线。
10. **Si5351 时钟发生器（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；电气要求：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；施工提示：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波。
11. **microSD（跨平台 SPI）** 接线：VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI；电平/上拉/供电约束：3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF；注意：FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护；上电前用万用表核对 VCC-GND 不短路。
12. **VL53L0X 激光测距（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；边界条件：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；易错点：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 电源模块（Buck/Boost/LDO/USB PD）（跨平台） | 输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块 | 电压/电流额定留余量；输入输出电容；电感/散热；纹波 | 数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片 |
| WS2812B（跨平台） | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO 经 330Ω/电平转换 | 5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA | RMT/LEDC/PIO/PWM+DMA/SPI 各平台方案不同；大电流独立供电与共地；电源端 470uF |
| 电平转换模块（TXS0108E/BSS138）（跨平台） | 低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道 | VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制 | I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉 |
| EEPROM 24C02/AT24C256（跨平台） | VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址 | I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57 | 页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验 |
| ADS1115/ADS1015 高精度 ADC（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；A0–A3 模拟输入 | 3.3V 逻辑；输入 0–VDD（不可超 3.3V）；地址 0x48–0x4B | PGA 量程/单端差分；采样率；高阻信号缓冲；分压测高压需限幅 |
| 继电器模块（跨平台） | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规 | 首选光耦隔离模块；上电默认态避免误动作；感性负载吸收 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电源模块（Buck/Boost/LDO/USB PD）（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台 API 对照的「电源模块（Buck/Boost/LDO/USB PD）（跨平台）」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片。
- 边界条件：5V 供电；3.3V GPIO 数据电平需转换（74HCT245/BSS138 等）；每灯 60mA。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「电源模块（Buck/Boost/LDO/USB PD）（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源模块（Buck/Boost/LDO/USB PD）（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-api-wiring-006](./r01-cross-api-wiring-006.md)

---

**上一篇**：[跨平台 API 对照模块接线速查表：VL53L0X 激光测距（跨平台）（ESP32-S3 /](./r01-cross-api-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照模块接线速查表：RS485/CAN 总线（跨平台）（ESP32-S3 /](./r01-cross-api-wiring-008.md)
