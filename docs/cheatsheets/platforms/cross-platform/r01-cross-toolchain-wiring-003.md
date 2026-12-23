---
title: "跨平台工具链命令模块接线速查表：SD 卡模块（跨平台 SPI/SDIO）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令模块接线速查表：SD 卡模块（跨平台 SPI/SDIO）；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令模块接线速查表：SD 卡模块（跨平台 SPI/SDIO）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SD 卡模块（跨平台 SPI/SDIO）**：推荐接线 VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI；电气要求：3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF；施工提示：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名。
2. **microSD（跨平台 SPI）** 接线：VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI；电平/上拉/供电约束：3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF；注意：FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护；上电前用万用表核对 VCC-GND 不短路。
3. **MPU6050（跨平台）** — VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；5V 平台需电平转换；易错点：软件/硬件 I2C；中断唤醒；校准与滤波；首次接线先只接电源与地，确认无发热再接入信号线。
4. **FRAM/EEPROM/Flash 存储（跨平台）**：推荐接线 I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置；电气要求：3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚；施工提示：写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移。
5. **VL53L0X 激光测距（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；电平/上拉/供电约束：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；注意：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响；上电前用万用表核对 VCC-GND 不短路。
6. **GPS/GNSS（跨平台 UART）** — VCC→3.3/5V（模块），GND→GND，TX↔RX 交叉，PPS→GPIO（可选）；边界条件：UART 3.3V TTL；5V 平台 TX 到模块 RX 需分压；有源天线供电；易错点：UART 设备/引脚映射；波特率；console 占用；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU9250/ICM20948 9轴 IMU（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；INT→GPIO；电气要求：3.3V 逻辑；地址 0x68/0x69；模块 LDO/电平确认；施工提示：磁力计校准；DMP/中断；数据融合；长线干扰。
8. **SPI Flash W25Qxx（跨平台）** 接线：VCC→3.3V，GND→GND，CS/CLK/MOSI/MISO→SPI；WP/HOLD→3.3V；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；5V 平台需电平转换；注意：写前擦除/页编程；QSPI 模式；文件系统（LittleFS/FAT）；寿命/掉电保护；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重（跨平台）** — VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；边界条件：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；易错点：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰；首次接线先只接电源与地，确认无发热再接入信号线。
10. **EEPROM 24C02/AT24C256（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，SDA/SCL→I2C（4.7kΩ 上拉）；A0–A2→地址；电气要求：I2C 上拉电压必须与主控逻辑一致；地址 0x50–0x57；施工提示：页写大小/写周期 5ms；地址宽度（AT24C256 16-bit）；掉电保护/校验。
11. **DHT22/DS18B20/模拟传感器** 接线：VCC→3.3/5V，GND→GND，DATA→GPIO + 上拉（DHT 4.7k–10k，DS18B20 4.7k）；电平/上拉/供电约束：DHT 5V 输出在 3.3V 平台需分压或 3.3V 供电；DS18B20 上拉电压与逻辑一致；注意：时序对微秒敏感；长线屏蔽与降速；读取间隔/校准；上电前用万用表核对 VCC-GND 不短路。
12. **RS485/CAN 总线（跨平台）** — 3.3V 或 5V 收发器按平台选型；DE/RE、TX/RX 或 CTX/CRX→GPIO；A/B 或 CANH/L 双绞线；边界条件：逻辑电平与收发器匹配（3.3V 用 MAX3485/SN65HVD230）；总线两端 120Ω；隔离/浪涌保护；易错点：共地或隔离；终端电阻；DE 切换时序；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SD 卡模块（跨平台 SPI/SDIO） | VCC→3.3V（或模块 LDO 5V），GND→GND，CS/MOSI/MISO/SCK→SPI | 3.3V SD 逻辑；5V 平台必须电平转换/模块带 LDO；峰值电流加 10uF+100nF | FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名 |
| microSD（跨平台 SPI） | VCC→3V3，GND→GND，CS/MOSI/MISO/SCK→SPI | 3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF | FATFS/LittleFS 选择；SPI 速率降频测试；热插拔保护 |
| MPU6050（跨平台） | VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO | 3.3V；地址 0x68/0x69；5V 平台需电平转换 | 软件/硬件 I2C；中断唤醒；校准与滤波 |
| FRAM/EEPROM/Flash 存储（跨平台） | I2C EEPROM/SPI Flash→对应总线；FRAM 内置/外置 | 3.3V/5V 逻辑按器件；I2C 上拉；SPI CS 上拉；写保护 WP 引脚 | 写周期/擦除粒度；掉电保护/CRC；寿命评估；数据版本迁移 |
| VL53L0X 激光测距（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改） | 3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块 | 多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响 |
| GPS/GNSS（跨平台 UART） | VCC→3.3/5V（模块），GND→GND，TX↔RX 交叉，PPS→GPIO（可选） | UART 3.3V TTL；5V 平台 TX 到模块 RX 需分压；有源天线供电 | UART 设备/引脚映射；波特率；console 占用；室内无定位 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：SD 卡模块（跨平台 SPI/SDIO）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台工具链命令的「SD 卡模块（跨平台 SPI/SDIO）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：FAT32 格式化；SPI 降速初始化；CS 上拉；热插拔保护；长文件名。
- 边界条件：3.3V SD 逻辑；5V 平台需带 LDO+电平转换模块；峰值电流加 10uF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「SD 卡模块（跨平台 SPI/SDIO）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SD 卡模块（跨平台 SPI/SDIO）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台工具链命令模块接线速查表：调试器/串口转换（跨平台）（ESP-IDF / STM32Cu](./r01-cross-toolchain-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台](./r01-cross-toolchain-wiring-004.md)
