---
title: "跨平台移植指南+验证清单模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单模块接线速查表：EEPROM 24C02/AT24C256（跨平台）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EEPROM 24C02/AT24C256（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；电气要求：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；施工提示：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验。
2. **SPI Flash W25Qxx（跨平台）** 接线：VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；注意：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；上电前用万用表核对 VCC-GND 不短路。
3. **旋转编码器/按键/矩阵键盘（跨平台）** — A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；边界条件：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；易错点：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
4. **OLED/TFT 多屏（跨平台）**：推荐接线 VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；电气要求：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；施工提示：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换。
5. **继电器模块（跨平台）** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；注意：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；上电前用万用表核对 VCC-GND 不短路。
6. **VL53L0X 激光测距（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；边界条件：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；易错点：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响；首次接线先只接电源与地，确认无发热再接入信号线。
7. **电源模块（Buck/Boost/LDO/USB PD）（跨平台）**：推荐接线输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块；电气要求：电压/电流额定留余量；输入输出电容；电感/散热；纹波；施工提示：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片。
8. **MCP4725 DAC 模块（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；VOUT→负载/运放；电平/上拉/供电约束：3.3V 逻辑；VOUT 带载能力弱；地址 0x60–0x67；注意：12-bit DAC；I2C 写序列；输出缓冲/滤波；与 PWM RC 对比；上电前用万用表核对 VCC-GND 不短路。
9. **舵机/电机驱动（跨平台）** — 逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；边界条件：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；易错点：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR04（跨平台）**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；电气要求：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；施工提示：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms。
11. **调试器/串口转换（跨平台）** 接线：USB-TTL：TX↔RX、GND 共地、VCC 按需；SWD/JTAG/SBW/ISP 调试器按目标接口；电平/上拉/供电约束：3.3V vs 5V TTL 选择；调试器 VCC 检测/供电倒灌；SWD 上拉；注意：先共地再接信号；避免 5V 倒灌 3.3V 器件；驱动/udev 权限；目标板独立供电；上电前用万用表核对 VCC-GND 不短路。
12. **蜂鸣器/喇叭/功放（跨平台）** — VCC→3.3/5V（功放独立电源），GND→GND，信号→GPIO/PWM/I2S/DAC；边界条件：GPIO 经三极管/MOSFET 驱动；功放电源大电流；喇叭阻抗匹配；易错点：无源/有源蜂鸣器区别；PWM 频率；I2S 音频时钟；爆音/静音；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| EEPROM 24C02/AT24C256（跨平台） | VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址 | I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57 | 页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验 |
| SPI Flash W25Qxx（跨平台） | VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V | 3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换 | 写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护 |
| 旋转编码器/按键/矩阵键盘（跨平台） | A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描 | 3.3V/5V 上拉按平台；机械抖动 RC/软件消抖 | 中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒 |
| OLED/TFT 多屏（跨平台） | VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO | 3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM | 地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换 |
| 继电器模块（跨平台） | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规 | 首选光耦隔离模块；上电默认态避免误动作；感性负载吸收 |
| VL53L0X 激光测距（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改） | 3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块 | 多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：EEPROM 24C02/AT24C256（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台移植指南+验证清单的「EEPROM 24C02/AT24C256（跨平台）」往往牵涉时钟、复用与电平三处约束，ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验。
- 边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「EEPROM 24C02/AT24C256（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EEPROM 24C02/AT24C256（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-porting-wiring-006](./r01-cross-porting-wiring-006.md)

---

**上一篇**：[跨平台移植指南+验证清单模块接线速查表：SPI TFT（ST7789/ILI9341）（ESP](./r01-cross-porting-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单模块接线速查表：USB-TTL 模块（CP2102/CH340/FT2](./r01-cross-porting-wiring-006.md)
