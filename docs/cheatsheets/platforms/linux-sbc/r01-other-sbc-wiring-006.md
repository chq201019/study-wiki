---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：microSD/USB 存储（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：microSD/USB 存储；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 硬件设计指南与模块数据手册（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：microSD/USB 存储（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **microSD/USB 存储**：推荐接线 microSD 卡槽（板载）；USB 存储→USB-A 口；电气要求：SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器；施工提示：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试。
2. **NRF24L01+/LoRa（SPI）** 接线：VCC→3V3，GND→GND，SCK→P9_31（SPI1_SCLK, BBB），MOSI→P9_30（SPI1_MOSI, BBB），MISO→P9_29（SPI1_MISO, BBB），CSN/CE→GPIO；电平/上拉/供电约束：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；注意：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；边界条件：3.3V；地址 0x76/0x77；易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HDMI/DSI 显示屏**：推荐接线 HDMI 线；DSI 排线（断电插拔）；电气要求：HDMI 5V/热插拔检测；DSI 供电与排线方向；施工提示：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay。
5. **ST7789/ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→P9_31（SPI1_SCLK, BBB），SDA→P9_30（SPI1_MOSI, BBB），CS→P9_28（SPI1_CS0, BBB），DC/RST→GPIO，BL→3V3/PWM；电平/上拉/供电约束：3.3V 逻辑；背光电流大；SPI 电平 3.3V；注意：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；上电前用万用表核对 VCC-GND 不短路。
6. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立 5V 供电；3.3V PWM 信号；易错点：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异；首次接线先只接电源与地，确认无发热再接入信号线。
7. **I2C OLED SSD1306**：推荐接线 VCC→3V3（pin 1/17），GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；电气要求：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；施工提示：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；电平/上拉/供电约束：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；注意：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态；上电前用万用表核对 VCC-GND 不短路。
9. **USB 摄像头/CSI 摄像头** — USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；边界条件：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；易错点：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；INT→GPIO（可选）；电气要求：3.3V；地址 0x68/0x69；施工提示：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
11. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：3.3V TTL UART；有源天线供电；注意：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；上电前用万用表核对 VCC-GND 不短路。
12. **I2S 音频 codec/功放** — VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；边界条件：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；易错点：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| microSD/USB 存储 | microSD 卡槽（板载）；USB 存储→USB-A 口 | SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器 | 挂载 'lsblk'/'mount'；不要带电拔卡（先 umount）；卡坏先 'fsck'/换卡测试 |
| NRF24L01+/LoRa（SPI） | VCC→3V3，GND→GND，SCK→P9_31（SPI1_SCLK, BBB），MOSI→P9_30（SPI1_MOSI, BBB），MISO→P9_29（SPI1_MISO, BBB），CSN/CE→GPIO | 3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容 | 启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| HDMI/DSI 显示屏 | HDMI 线；DSI 排线（断电插拔） | HDMI 5V/热插拔检测；DSI 供电与排线方向 | 'dmesg'/'vcgencmd display_power'（Pi）；分辨率/刷新率配置；DSI overlay |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P9_31（SPI1_SCLK, BBB），SDA→P9_30（SPI1_MOSI, BBB），CS→P9_28（SPI1_CS0, BBB），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立 5V 供电；3.3V PWM 信号 | 启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：microSD/USB 存储；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「microSD/USB 存储」问题时，先对照本表确认 BeagleBone Black 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试。
- 边界条件：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「microSD/USB 存储」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「microSD/USB 存储」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-other-sbc-wiring-001](./r01-other-sbc-wiring-001.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r01-other-sbc-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r01-other-sbc-wiring-007.md)
