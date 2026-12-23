---
title: "跨平台工具链命令模块接线速查表：BTS7960/DRV8871 直流电机驱动（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令模块接线速查表：BTS7960/DRV8871 直流电机驱动（跨平台）；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台工具链命令模块接线速查表：BTS7960/DRV8871 直流电机驱动（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BTS7960/DRV8871 直流电机驱动（跨平台）**：推荐接线 VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；电气要求：大电流电机电源独立共地；散热；续流/保护；施工提示：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径。
2. **HX711 称重（跨平台）** 接线：VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；电平/上拉/供电约束：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；注意：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR04（跨平台）** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；边界条件：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；易错点：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。
4. **舵机/电机驱动（跨平台）**：推荐接线逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；电气要求：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；施工提示：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位。
5. **DHT22/SHT30/BME680 环境传感器（跨平台）** 接线：VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA；电平/上拉/供电约束：3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动；注意：SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
6. **FRAM/EEPROM/Flash 存储（跨平台）** — I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置；边界条件：3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚；易错点：写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移；首次接线先只接电源与地，确认无发热再接入信号线。
7. **BME280/BMP280（跨平台）**：推荐接线 VCC→3V3，GND→GND，SDA/SCL→I2C；电气要求：3.3V；地址 0x76/0x77；5V 模块 I2C 上拉电平需测；施工提示：跨平台读取寄存器/校准值计算；I2C 时钟 100k/400k；SPI 模式可选。
8. **EEPROM 24C02/AT24C256（跨平台）** 接线：VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；电平/上拉/供电约束：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；注意：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验；上电前用万用表核对 VCC-GND 不短路。
9. **MCP4725 DAC 模块（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放；边界条件：3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67；易错点：12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比；首次接线先只接电源与地，确认无发热再接入信号线。
10. **Si5351 时钟发生器（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；电气要求：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；施工提示：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波。
11. **调试探针（ST-LINK/J-Link/DAPLink）（跨平台）** 接线：SWDIO↔SWDIO，SWCLK↔SWCLK，GND↔GND，VCC 检测/供电；NRST 可选；电平/上拉/供电约束：调试器电平与目标匹配；目标独立供电时只接 GND+信号；避免 VCC 倒灌；注意：STM32/nRF/RP2040 用 SWD；GDB/OpenOCD/probe-rs；RDP/APPROTECT 锁定；上电前用万用表核对 VCC-GND 不短路。
12. **DHT22/DS18B20/模拟传感器** — VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k）；边界条件：DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致；易错点：时序对微秒敏感；长线屏蔽与降速；读取间隔/校准；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BTS7960/DRV8871 直流电机驱动（跨平台） | VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机 | 大电流电机电源独立共地；散热；续流/保护 | PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径 |
| HX711 称重（跨平台） | VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器 | 模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线 | SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰 |
| HC-SR04（跨平台） | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接） | ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对 | 定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms |
| 舵机/电机驱动（跨平台） | 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地 | 大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈 | PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位 |
| DHT22/SHT30/BME680 环境传感器（跨平台） | VCC→3.3V（DHT22 5V 注意电平），GND→GND；SDA/SCL 或 DATA | 3.3V 优先；5V 输出需分压；I2C 4.7kΩ 上拉；地址/驱动 | SHT30/BME680 I2C；BME680 需 BSEC/加热配置；DHT 读间隔；长线屏蔽 |
| FRAM/EEPROM/Flash 存储（跨平台） | I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置 | 3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚 | 写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：BTS7960/DRV8871 直流电机驱动（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台工具链命令的「BTS7960/DRV8871 直流电机驱动（跨平台）」检查单：硬件上先查 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径。
- 边界条件：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「BTS7960/DRV8871 直流电机驱动（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BTS7960/DRV8871 直流电机驱动（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-toolchain-wiring-004](./r01-cross-toolchain-wiring-004.md)

---

**上一篇**：[跨平台工具链命令工具链命令速查表：调试接口对比（ESP-IDF / STM32CubeIDE](./r01-cross-toolchain-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令模块接线速查表：调试器/串口转换（跨平台）（ESP-IDF / STM32Cu](./r01-cross-toolchain-wiring-002.md)
