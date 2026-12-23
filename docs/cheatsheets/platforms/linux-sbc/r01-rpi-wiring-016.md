---
title: "树莓派 3/4/5/Zero 模块接线速查表：SG90/MG996R 舵机（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 模块接线速查表：SG90/MG996R 舵机；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：SG90/MG996R 舵机（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立 5V 供电；3.3V PWM 信号；施工提示：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异。
2. **USB 摄像头/CSI 摄像头** 接线：USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电平/上拉/供电约束：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；注意：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触；上电前用万用表核对 VCC-GND 不短路。
3. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→GPIO11 (pin 23, SPI0 SCLK)，SDA→GPIO10 (pin 19, SPI0 MOSI)，CS→GPIO8 (pin 24, SPI0 CE0)，DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；电气要求：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；施工提示：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态。
5. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：3.3V TTL UART；有源天线供电；注意：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050** — VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；INT→GPIO（可选）；边界条件：3.3V；地址 0x68/0x69；易错点：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS18B20 温度**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：3.3V；1-Wire 上拉 4.7kΩ；施工提示：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽。
8. **MCP2515/2518 CAN HAT** 接线：SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电平/上拉/供电约束：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；注意：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重** — VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：模块逻辑 3.3V；AVDD 噪声敏感；易错点：Python 库 bit-bang GPIO；去抖/校准；实时性；首次接线先只接电源与地，确认无发热再接入信号线。
10. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；施工提示：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流。
11. **HDMI/DSI 显示屏** 接线：HDMI 线；DSI 排线（断电插拔）；电平/上拉/供电约束：HDMI 5V/热插拔检测；DSI 供电与排线方向；注意：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立 5V 供电；3.3V PWM 信号 | 启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异 |
| USB 摄像头/CSI 摄像头 | USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔） | CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流 | libcamera/V4L2；'v4l2-ctl --list-devices'；权限 video 组；CSI 排线方向/接触 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO11 (pin 23, SPI0 SCLK)，SDA→GPIO10 (pin 19, SPI0 MOSI)，CS→GPIO8 (pin 24, SPI0 CE0)，DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发） | 继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换 | 绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| MPU6050 | VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；INT→GPIO（可选） | 3.3V；地址 0x68/0x69 | Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SG90/MG996R 舵机；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦树莓派 3/4/5/Zero 的「SG90/MG996R 舵机」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi 3B+ 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异。
- 边界条件：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-rpi-wiring-006](./r01-rpi-wiring-006.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：I2C OLED SSD1306（Raspberr](./r01-rpi-wiring-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 API 对照速查表：低功耗进入与唤醒 API（Allwinner](./r02-allwinner-api-001.md)
