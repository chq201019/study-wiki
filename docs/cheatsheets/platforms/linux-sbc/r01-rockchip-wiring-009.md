---
title: "RK3568/RK3566/RK3588 模块接线速查表：BME280/BMP280（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 模块接线速查表：BME280/BMP280；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 硬件设计指南与模块数据手册（2026-12 核验）"
---

# RK3568/RK3566/RK3588 模块接线速查表：BME280/BMP280（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电气要求：3.3V；地址 0x76/0x77；施工提示：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
2. **I2C OLED SSD1306** 接线：VCC→3V3（pin 1/17），GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电平/上拉/供电约束：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；注意：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；上电前用万用表核对 VCC-GND 不短路。
3. **DHT22/DHT11** — VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；易错点：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时；首次接线先只接电源与地，确认无发热再接入信号线。
4. **USB 摄像头/CSI 摄像头**：推荐接线 USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电气要求：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；施工提示：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触。
5. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电平/上拉/供电约束：3.3V；地址可配；I2C 上拉；注意：smbus2/Adafruit 库；输入量程/共模；采样率配置；上电前用万用表核对 VCC-GND 不短路。
6. **I2S 音频 codec/功放** — VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；边界条件：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；易错点：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO1_C3（SPI0_CLK），SDA→GPIO1_C2（SPI0_MOSI），CS→GPIO1_C4（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光电流大；SPI 电平 3.3V；施工提示：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率。
8. **HX711 称重** 接线：VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：模块逻辑 3.3V；AVDD 噪声敏感；注意：Python 库 bit-bang GPIO；去抖/校准；实时性；上电前用万用表核对 VCC-GND 不短路。
9. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V TTL UART；有源天线供电；易错点：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；INT→GPIO（可选）；电气要求：3.3V；地址 0x68/0x69；施工提示：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
11. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
12. **microSD/USB 存储** — microSD 卡槽（板载）；USB 存储→USB-A 口；边界条件：SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器；易错点：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；地址 0x76/0x77 | i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认 |
| I2C OLED SSD1306 | VCC→3V3（pin 1/17），GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用 | 先用 'i2cdetect -y 1' 查 0x3C；启用 I2C overlay；用户加入 i2c 组 |
| DHT22/DHT11 | VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换 | Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时 |
| USB 摄像头/CSI 摄像头 | USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔） | CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流 | libcamera/V4L2；'v4l2-ctl --list-devices'；权限 video 组；CSI 排线方向/接触 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| I2S 音频 codec/功放 | VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立 | 3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配 | 启用 I2S overlay（如 'dtoverlay=hifiberry-dac' 或通用 i2s）；ALSA 设备配置；静音/防爆音 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：BME280/BMP280；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 RK3568/RK3566/RK3588 项目评审时，可按「BME280/BMP280」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Radxa Rock 3A (RK3568) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认。
- 边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-rockchip-wiring-004](./r01-rockchip-wiring-004.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：NRF24L01+/LoRa（SPI）](./r01-rockchip-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：ST7789/ILI9341 SPI](./r01-rockchip-wiring-010.md)
