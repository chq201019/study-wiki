---
title: "跨平台移植指南+验证清单模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源模块（Buck/Boost/LDO/USB PD）（跨平台）**：推荐接线输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块；电气要求：电压/电流额定留余量；输入输出电容；电感/散热；纹波；施工提示：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片。
2. **Wi-Fi/蓝牙模块（跨平台）** 接线：ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA；电平/上拉/供电约束：3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF；注意：AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰；上电前用万用表核对 VCC-GND 不短路。
3. **EEPROM 24C02/AT24C256（跨平台）** — VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；边界条件：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；易错点：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验；首次接线先只接电源与地，确认无发热再接入信号线。
4. **OLED/TFT 多屏（跨平台）**：推荐接线 VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；电气要求：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；施工提示：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换。
5. **MPU9250/ICM20948 9轴 IMU（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；INT→GPIO；电平/上拉/供电约束：3.3V 逻辑；地址 0x68/0x69；模块 LDO/电平确认；注意：磁力计校准；DMP/中断；数据融合；长线干扰；上电前用万用表核对 VCC-GND 不短路。
6. **W5500/ENC28J60 SPI 以太网（跨平台）** — VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口；边界条件：3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器；易错点：MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈；首次接线先只接电源与地，确认无发热再接入信号线。
7. **VL53L0X 激光测距（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；电气要求：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；施工提示：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响。
8. **BTS7960/DRV8871 直流电机驱动（跨平台）** 接线：VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；电平/上拉/供电约束：大电流电机电源独立共地；散热；续流/保护；注意：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径；上电前用万用表核对 VCC-GND 不短路。
9. **RS485/CAN 总线（跨平台）** — 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线；边界条件：逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护；易错点：共地或隔离；终端电阻；DE 切换时序；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
10. **旋转编码器/按键/矩阵键盘（跨平台）**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；矩阵键盘行列扫描；电气要求：3.3V/5V 上拉按平台；机械抖动 RC/软件消抖；施工提示：中断/轮询；消抖时间 5–20ms；低功耗平台用中断唤醒。
11. **继电器模块（跨平台）** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：5V 继电器模块在 3.3V 平台上可能需电平转换/MOSFET 驱动；强电隔离/安规；注意：首选光耦隔离模块；上电默认态避免误动作；感性负载吸收；上电前用万用表核对 VCC-GND 不短路。
12. **TMC2209/A4988 步进驱动（跨平台）** — VCC/VIO→3.3/5V，GND→GND，STEP/DIR/EN→GPIO；VM→电机电源；MSx/微步配置；边界条件：电机电源独立（8–45V 按驱动）；逻辑电平按模块；步进电机电流设置；易错点：细分/电流调节/散热片；缓降/静音模式；共地/反电动势保护；加减速曲线；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 电源模块（Buck/Boost/LDO/USB PD）（跨平台） | 输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块 | 电压/电流额定留余量；输入输出电容；电感/散热；纹波 | 数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片 |
| Wi-Fi/蓝牙模块（跨平台） | ESP-01/NRF24L01 等 3.3V 模块；UART/SPI 引脚按平台；VCC 3.3V≥300mA | 3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF | AT 固件/驱动；天线净空；2.4GHz 与板载无线共存/干扰 |
| EEPROM 24C02/AT24C256（跨平台） | VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址 | I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57 | 页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验 |
| OLED/TFT 多屏（跨平台） | VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO | 3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM | 地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换 |
| MPU9250/ICM20948 9轴 IMU（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；INT→GPIO | 3.3V 逻辑；地址 0x68/0x69；模块 LDO/电平确认 | 磁力计校准；DMP/中断；数据融合；长线干扰 |
| W5500/ENC28J60 SPI 以太网（跨平台） | VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口 | 3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器 | MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电源模块（Buck/Boost/LDO/USB PD）（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台移植指南+验证清单项目评审时，可按「电源模块（Buck/Boost/LDO/USB PD）（跨平台）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片。
- 边界条件：3.3V 供电与逻辑；5V 平台信号需电平转换/分压；电源峰值电流大加 470uF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「电源模块（Buck/Boost/LDO/USB PD）（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源模块（Buck/Boost/LDO/USB PD）（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-porting-wiring-005](./r01-cross-porting-wiring-005.md)

---

**上一篇**：[跨平台移植指南+验证清单模块接线速查表：WS2812B（跨平台）（ESP32 ↔ STM32](./r01-cross-porting-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单模块接线速查表：RTC DS3231/PCF8563（跨平台）（ESP](./r01-cross-porting-wiring-003.md)
