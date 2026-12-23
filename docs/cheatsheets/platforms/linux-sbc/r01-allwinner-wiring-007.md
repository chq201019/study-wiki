---
title: "全志 H3/H6/A64/D1 模块接线速查表：DHT22/DHT11（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 模块接线速查表：DHT22/DHT11；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 模块接线速查表：DHT22/DHT11（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22/DHT11**：推荐接线 VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；施工提示：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时。
2. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；注意：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；边界条件：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；易错点：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。
4. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；电气要求：3.3V；地址可配；I2C 上拉；施工提示：smbus2/Adafruit 库；输入量程/共模；采样率配置。
5. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；电平/上拉/供电约束：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；注意：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+/LoRa（SPI）** — VCC→3V3，GND→GND，SCK→PC2（SPI0_CLK），MOSI→PC0（SPI0_MOSI），MISO→PC1（SPI0_MISO），CSN/CE→GPIO；边界条件：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；易错点：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；首次接线先只接电源与地，确认无发热再接入信号线。
7. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；施工提示：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键。
8. **HDMI/DSI 显示屏** 接线：HDMI 线；DSI 排线（断电插拔）；电平/上拉/供电约束：HDMI 5V/热插拔检测；DSI 供电与排线方向；注意：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay；上电前用万用表核对 VCC-GND 不短路。
9. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立 5V 供电；3.3V PWM 信号；易错点：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V TTL UART；有源天线供电；施工提示：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
11. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22/DHT11 | VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换 | Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO | 树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线 | 启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡） | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发） | 继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换 | 绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态 |
| NRF24L01+/LoRa（SPI） | VCC→3V3，GND→GND，SCK→PC2（SPI0_CLK），MOSI→PC0（SPI0_MOSI），MISO→PC1（SPI0_MISO），CSN/CE→GPIO | 3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容 | 启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：DHT22/DHT11；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦全志 H3/H6/A64/D1 的「DHT22/DHT11」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Orange Pi 3 LTS (H6) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时。
- 边界条件：3.3V；地址 0x76/0x77。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「DHT22/DHT11」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22/DHT11」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-allwinner-wiring-004](./r01-allwinner-wiring-004.md)

---

**上一篇**：[全志 H3/H6/A64/D1 模块接线速查表：HC-SR04（Orange Pi PC (H3](./r01-allwinner-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：SG90/MG996R 舵机（Pine64 A6](./r01-allwinner-wiring-008.md)
