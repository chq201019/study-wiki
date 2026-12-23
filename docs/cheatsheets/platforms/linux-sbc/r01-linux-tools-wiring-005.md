---
title: "Linux pinmux/设备树/工具模块接线速查表：BME280/BMP280（Jetson Orin Nano）"
description: "Linux pinmux/设备树/工具模块接线速查表：BME280/BMP280；适用 Jetson Orin Nano 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Jetson Orin Nano / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 硬件设计指南与模块数据手册（2026-12 核验）"
---

# Linux pinmux/设备树/工具模块接线速查表：BME280/BMP280（Jetson Orin Nano）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；电气要求：3.3V；地址 0x76/0x77；施工提示：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
2. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod；上电前用万用表核对 VCC-GND 不短路。
3. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；边界条件：3.3V；地址可配；I2C 上拉；易错点：smbus2/Adafruit 库；输入量程/共模；采样率配置；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→SPI0 SCLK，SDA→SPI0 MOSI，CS→SPI0 CE0，DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光电流大；SPI 电平 3.3V；施工提示：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率。
5. **NRF24L01+/LoRa（SPI）** 接线：VCC→3V3，GND→GND，SCK→SPI0 SCLK，MOSI→SPI0 MOSI，MISO→SPI0 MISO，CSN/CE→GPIO；电平/上拉/供电约束：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；注意：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；上电前用万用表核对 VCC-GND 不短路。
6. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MAX485 RS485**：推荐接线 VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；电气要求：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；施工提示：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端。
8. **HX711 称重** 接线：VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：模块逻辑 3.3V；AVDD 噪声敏感；注意：Python 库 bit-bang GPIO；去抖/校准；实时性；上电前用万用表核对 VCC-GND 不短路。
9. **MCP2515/2518 CAN HAT** — SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；边界条件：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；易错点：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe；首次接线先只接电源与地，确认无发热再接入信号线。
10. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；电气要求：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；施工提示：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态。
11. **DS18B20 温度** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉 4.7kΩ；注意：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **HDMI/DSI 显示屏** — HDMI 线；DSI 排线（断电插拔）；边界条件：HDMI 5V/热插拔检测；DSI 供电与排线方向；易错点：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| MPU6050 | VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；INT→GPIO（可选） | 3.3V；地址 0x68/0x69 | Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1） | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→SPI0 SCLK，SDA→SPI0 MOSI，CS→SPI0 CE0，DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |
| NRF24L01+/LoRa（SPI） | VCC→3V3，GND→GND，SCK→SPI0 SCLK，MOSI→SPI0 MOSI，MISO→SPI0 MISO，CSN/CE→GPIO | 3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容 | 启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规 |
| I2C OLED SSD1306 | VCC→3V3（pin 1/17），GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1） | 3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用 | 先用 'i2cdetect -y 1' 查 0x3C；启用 I2C overlay；用户加入 i2c 组 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：BME280/BMP280；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 Linux pinmux/设备树/工具的「BME280/BMP280」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Jetson Orin Nano 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
- 边界条件：3.3V；地址 0x68/0x69。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-linux-tools-wiring-004](./r01-linux-tools-wiring-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具模块接线速查表：HX711 称重（BeagleBone](./r01-linux-tools-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具模块接线速查表：L298N/TB6612 电机驱动（Ra](./r01-linux-tools-wiring-006.md)
