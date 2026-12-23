---
title: "跨平台工具链命令模块接线速查表：W5500/ENC28J60 SPI 以太网（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令模块接线速查表：W5500/ENC28J60 SPI 以太网（跨平台）；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令模块接线速查表：W5500/ENC28J60 SPI 以太网（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **W5500/ENC28J60 SPI 以太网（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口；电气要求：3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器；施工提示：MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈。
2. **PCF8574 I2C IO 扩展（跨平台）** 接线：VCC→3.3V/5V，GND→GND，SDA/SCL→I2C；P0–P7→按键/LED/继电器驱动输入；电平/上拉/供电约束：逻辑电平按 VCC；地址 0x20–0x27；P 端口弱上拉/准双向；注意：适合 LCD1602 I2C 背板/按键扩展；驱动大电流需三极管；中断脚 INT 可选；上电前用万用表核对 VCC-GND 不短路。
3. **INA226/INA219 电流监测（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选；边界条件：高边共模范围/分流电阻功率；3.3V 逻辑；地址可配；易错点：分流电阻压降/功率计算；标定；共模/隔离；被测电压范围；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MPU9250/ICM20948 9轴 IMU（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SDA/SCL→I2C；INT→GPIO；电气要求：3.3V 逻辑；地址 0x68/0x69；模块 LDO/电平确认；施工提示：磁力计校准；DMP/中断；数据融合；长线干扰。
5. **SX1262/LLCC68 LoRa SPI（跨平台）** 接线：VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；注意：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050（跨平台）** — VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；5V 平台需电平转换；易错点：软件/硬件 I2C；中断唤醒；校准与滤波；首次接线先只接电源与地，确认无发热再接入信号线。
7. **NFC RC522 模块（跨平台）**：推荐接线 VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS/SDA→SPI；RST/IRQ→GPIO；电气要求：3.3V 供电与逻辑；5V 平台需电平转换（模块非 5V 容忍）；施工提示：天线线圈/读卡距离；SPI 模式/寄存器；MIFARE 卡片/加密；IRQ 轮询。
8. **舵机/电机驱动（跨平台）** 接线：逻辑 VCC→3.3/5V，GND→GND，PWM/IN→GPIO；电机/舵机电源独立 5V/12V 共地；电平/上拉/供电约束：大电流独立供电；感性负载续流二极管；GPIO 不直接驱动线圈；注意：PWM 频率（舵机 50Hz/电机 1–20kHz）；加减速/限位；电源跌落导致 MCU 复位；上电前用万用表核对 VCC-GND 不短路。
9. **Si5351 时钟发生器（跨平台）** — VCC→3.3V，GND→GND，SDA/SCL→I2C；CLK0–2→输出；边界条件：3.3V 逻辑；输出电平/驱动配置；I2C 上拉；易错点：时钟精度/漂移；PLL/分频计算；用于 SDR/时钟合成；输出端滤波；首次接线先只接电源与地，确认无发热再接入信号线。
10. **BME280/BMP280（跨平台）**：推荐接线 VCC→3V3，GND→GND，SDA/SCL→I2C；电气要求：3.3V；地址 0x76/0x77；5V 模块 I2C 上拉电平需测；施工提示：跨平台读取寄存器/校准值计算；I2C 时钟 100k/400k；SPI 模式可选。
11. **BTS7960/DRV8871 直流电机驱动（跨平台）** 接线：VCC→3.3/5V 逻辑，GND→GND，PWM/IN→GPIO，VM→电机电源；M+/M-→电机；电平/上拉/供电约束：大电流电机电源独立共地；散热；续流/保护；注意：PWM 频率/方向控制；电流采样；堵转保护；电源容量/线径；上电前用万用表核对 VCC-GND 不短路。
12. **OLED/TFT 多屏（跨平台）** — VCC→3.3V，GND→GND，I2C/SPI 接线；片选/DC/RST 独立 GPIO；边界条件：3.3V 逻辑；I2C 上拉；SPI 屏背光供电/PWM；易错点：地址/CS 冲突；刷新率/内存；长排线干扰；5V 平台电平转换；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| W5500/ENC28J60 SPI 以太网（跨平台） | VCC→3.3V，GND→GND，SCK/MOSI/MISO/CS→SPI；INT/RST→GPIO；RJ45 网口 | 3.3V 逻辑；W5500 电流较大加去耦；网口差分走线/变压器 | MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈 |
| PCF8574 I2C IO 扩展（跨平台） | VCC→3.3V/5V，GND→GND，SDA/SCL→I2C；P0–P7→按键/LED/继电器驱动输入 | 逻辑电平按 VCC；地址 0x20–0x27；P 端口弱上拉/准双向 | 适合 LCD1602 I2C 背板/按键扩展；驱动大电流需三极管；中断脚 INT 可选 |
| INA226/INA219 电流监测（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；IN+/IN- 串入负载；ALERT 可选 | 高边共模范围/分流电阻功率；3.3V 逻辑；地址可配 | 分流电阻压降/功率计算；标定；共模/隔离；被测电压范围 |
| MPU9250/ICM20948 9轴 IMU（跨平台） | VCC→3.3V，GND→GND，SDA/SCL→I2C；INT→GPIO | 3.3V 逻辑；地址 0x68/0x69；模块 LDO/电平确认 | 磁力计校准；DMP/中断；数据融合；长线干扰 |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |
| MPU6050（跨平台） | VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO | 3.3V；地址 0x68/0x69；5V 平台需电平转换 | 软件/硬件 I2C；中断唤醒；校准与滤波 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：W5500/ENC28J60 SPI 以太网（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台工具链命令的「W5500/ENC28J60 SPI 以太网（跨平台）」问题时，先对照本表确认 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：MAC/PHY 配置/PHY 地址；SPI 速率；中断/DMA 无；网络库/协议栈。
- 边界条件：逻辑电平按 VCC；地址 0x20–0x27；P 端口弱上拉/准双向。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「W5500/ENC28J60 SPI 以太网（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「W5500/ENC28J60 SPI 以太网（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-cross-toolchain-wiring-003](./r01-cross-toolchain-wiring-003.md)

---

**上一篇**：[跨平台工具链命令模块接线速查表：电源模块（Buck/Boost/LDO/USB PD）（跨平台](./r01-cross-toolchain-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线 API 对照速查表：PWM 电机/舵机控制（ESP32-S3 / STM32F4](./r01-cross-wiring-api-001.md)
