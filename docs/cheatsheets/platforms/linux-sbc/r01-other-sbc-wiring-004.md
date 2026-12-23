---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：BME280/BMP280（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：BME280/BMP280；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 硬件设计指南与模块数据手册（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：BME280/BMP280（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；电气要求：3.3V；地址 0x76/0x77；施工提示：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
2. **DS18B20 温度** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉 4.7kΩ；注意：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
3. **DHT22/DHT11** — VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；易错点：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V TTL UART；有源天线供电；施工提示：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
5. **MAX485 RS485** 接线：VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；电平/上拉/供电约束：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；注意：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→P9_31（SPI1_SCLK, BBB），SDA→P9_30（SPI1_MOSI, BBB），CS→P9_28（SPI1_CS0, BBB），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
7. **microSD/USB 存储**：推荐接线 microSD 卡槽（板载）；USB 存储→USB-A 口；电气要求：SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器；施工提示：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试。
8. **WS2812B 灯带** 接线：VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；注意：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键；上电前用万用表核对 VCC-GND 不短路。
9. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；边界条件：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；易错点：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MCP2515/2518 CAN HAT**：推荐接线 SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电气要求：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；施工提示：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe。
11. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
12. **旋转编码器/按键** — A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；边界条件：3.3V 上拉；机械抖动 RC/软件消抖；易错点：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| DS18B20 温度 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 4.7kΩ | 启用 'dtoverlay=w1-gpio,gpiopin=4'；'/sys/bus/w1/devices/' 读取；长线屏蔽 |
| DHT22/DHT11 | VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换 | Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO | 树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线 | 启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P9_31（SPI1_SCLK, BBB），SDA→P9_30（SPI1_MOSI, BBB），CS→P9_28（SPI1_CS0, BBB），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：BME280/BMP280；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「BME280/BMP280」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 LicheeRV Dock (D1) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
- 边界条件：3.3V；1-Wire 上拉 4.7kΩ。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-other-sbc-wiring-008](./r01-other-sbc-wiring-008.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r01-other-sbc-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r01-other-sbc-wiring-005.md)
