---
title: "树莓派 3/4/5/Zero 模块接线速查表：HC-SR04（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero 模块接线速查表：HC-SR04；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：HC-SR04（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电气要求：ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍）；施工提示：libgpiod 控制触发/读回波；时间测量用 `gpiozero`/Python time；超时处理。
2. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；边界条件：3.3V；地址 0x76/0x77；易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；首次接线先只接电源与地，确认无发热再接入信号线。
4. **I2S 音频 codec/功放**：推荐接线 VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；电气要求：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；施工提示：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音。
5. **HX711 称重** 接线：VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：模块逻辑 3.3V；AVDD 噪声敏感；注意：Python 库 bit-bang GPIO；去抖/校准；实时性；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V TTL UART；有源天线供电；易错点：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MAX485 RS485**：推荐接线 VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；电气要求：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；施工提示：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端。
8. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电平/上拉/供电约束：3.3V 上拉；机械抖动 RC/软件消抖；注意：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；易错点：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；INT→GPIO（可选）；电气要求：3.3V；地址 0x68/0x69；施工提示：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
11. **USB 摄像头/CSI 摄像头** 接线：USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电平/上拉/供电约束：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；注意：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍） | libgpiod 控制触发/读回波；时间测量用 'gpiozero'/Python time；超时处理 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612 | 软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL) | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| I2S 音频 codec/功放 | VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立 | 3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配 | 启用 I2S overlay（如 'dtoverlay=hifiberry-dac' 或通用 i2s）；ALSA 设备配置；静音/防爆音 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑 3.3V；AVDD 噪声敏感 | Python 库 bit-bang GPIO；去抖/校准；实时性 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：HC-SR04；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于树莓派 3/4/5/Zero 的「HC-SR04」核对：先确认供电/共地与 Raspberry Pi Zero W 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：libgpiod 控制触发/读回波；时间测量用 `gpiozero`/Python time；超时处理。
- 边界条件：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR04」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-SR04」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-rpi-wiring-015](./r01-rpi-wiring-015.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：HC-SR04（Raspberry Pi Zero](./r01-rpi-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：继电器模块（Raspberry Pi 3B+](./r01-rpi-wiring-006.md)
