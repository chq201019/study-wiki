---
title: "Linux pinmux/设备树/工具模块接线速查表：SG90/MG996R 舵机（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具模块接线速查表：SG90/MG996R 舵机；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi 4B/5 / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 硬件设计指南与模块数据手册（2026-12 核验）"
---

# Linux pinmux/设备树/工具模块接线速查表：SG90/MG996R 舵机（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立 5V 供电；3.3V PWM 信号；施工提示：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异。
2. **MCP2515/2518 CAN HAT** 接线：SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电平/上拉/供电约束：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；注意：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe；上电前用万用表核对 VCC-GND 不短路。
3. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V TTL UART；有源天线供电；施工提示：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
5. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→SPI0 SCLK，SDA→SPI0 MOSI，CS→SPI0 CE0，DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HDMI/DSI 显示屏**：推荐接线 HDMI 线；DSI 排线（断电插拔）；电气要求：HDMI 5V/热插拔检测；DSI 供电与排线方向；施工提示：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay。
8. **DHT22/DHT11** 接线：VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；注意：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；易错点：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键；首次接线先只接电源与地，确认无发热再接入信号线。
10. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1）；电气要求：3.3V；地址 0x76/0x77；施工提示：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
11. **microSD/USB 存储** 接线：microSD 卡槽（板载）；USB 存储→USB-A 口；电平/上拉/供电约束：SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器；注意：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试；上电前用万用表核对 VCC-GND 不短路。
12. **DS18B20 温度** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 上拉 4.7kΩ；易错点：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立 5V 供电；3.3V PWM 信号 | 启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异 |
| MCP2515/2518 CAN HAT | SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线 | SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω | 启用 'dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25'；'ip link set can0 up'；dmesg 查 probe |
| I2C OLED SSD1306 | VCC→3V3（pin 1/17），GND→GND，SDA→I2C1（/dev/i2c-1），SCL→I2C1（/dev/i2c-1） | 3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用 | 先用 'i2cdetect -y 1' 查 0x3C；启用 I2C overlay；用户加入 i2c 组 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612 | 软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→SPI0 SCLK，SDA→SPI0 MOSI，CS→SPI0 CE0，DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SG90/MG996R 舵机；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：Linux pinmux/设备树/工具的「SG90/MG996R 舵机」往往牵涉时钟、复用与电平三处约束，Raspberry Pi 4B/5 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异。
- 边界条件：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-linux-tools-wiring-002](./r01-linux-tools-wiring-002.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：查看系统/CPU 温度（Orange](./r01-linux-tools-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具模块接线速查表：HC-SR04（Radxa Rock 3](./r01-linux-tools-wiring-002.md)
