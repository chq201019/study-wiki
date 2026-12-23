---
title: "RK3568/RK3566/RK3588 模块接线速查表：旋转编码器/按键（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 模块接线速查表：旋转编码器/按键；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 硬件设计指南与模块数据手册（2026-12 核验）"
---

# RK3568/RK3566/RK3588 模块接线速查表：旋转编码器/按键（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电气要求：3.3V 上拉；机械抖动 RC/软件消抖；施工提示：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断。
2. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；注意：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；上电前用万用表核对 VCC-GND 不短路。
3. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→GPIO1_C3（SPI0_CLK），SDA→GPIO1_C2（SPI0_MOSI），CS→GPIO1_C4（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
4. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电气要求：3.3V；地址可配；I2C 上拉；施工提示：smbus2/Adafruit 库；输入量程/共模；采样率配置。
5. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；电平/上拉/供电约束：堵转电流大独立 5V 供电；3.3V PWM 信号；注意：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；边界条件：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；易错点：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。
7. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V TTL UART；有源天线供电；施工提示：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
8. **HX711 称重** 接线：VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：模块逻辑 3.3V；AVDD 噪声敏感；注意：Python 库 bit-bang GPIO；去抖/校准；实时性；上电前用万用表核对 VCC-GND 不短路。
9. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。
10. **USB 摄像头/CSI 摄像头**：推荐接线 USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电气要求：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；施工提示：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触。
11. **DS18B20 温度** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉 4.7kΩ；注意：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **DHT22/DHT11** — VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；易错点：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND | 3.3V 上拉；机械抖动 RC/软件消抖 | libgpiod edge events；'gpiozero'；注意 Linux 调度延迟用硬件/中断 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO1_C3（SPI0_CLK），SDA→GPIO1_C2（SPI0_MOSI），CS→GPIO1_C4（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立 5V 供电；3.3V PWM 信号 | 启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO | 树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线 | 启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：旋转编码器/按键；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Rock 5B (RK3588) 上落实「旋转编码器/按键」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断。
- 边界条件：3.3V；地址 0x76/0x77。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-rockchip-wiring-012](./r01-rockchip-wiring-012.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：DHT22/DHT11（Orange](./r01-rockchip-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：NRF24L01+/LoRa（SPI）](./r01-rockchip-wiring-008.md)
