---
title: "RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V TTL UART；有源天线供电；施工提示：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电平/上拉/供电约束：3.3V；地址可配；I2C 上拉；注意：smbus2/Adafruit 库；输入量程/共模；采样率配置；上电前用万用表核对 VCC-GND 不短路。
3. **HDMI/DSI 显示屏** — HDMI 线；DSI 排线（断电插拔）；边界条件：HDMI 5V/热插拔检测；DSI 供电与排线方向；易错点：`dmesg`/`vcgencmd display_power`（Pi）；分辨率/刷新率配置；DSI overlay；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电气要求：3.3V 上拉；机械抖动 RC/软件消抖；施工提示：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断。
5. **DS18B20 温度** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉 4.7kΩ；注意：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
6. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；易错点：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DHT22/DHT11**：推荐接线 VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；施工提示：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时。
8. **I2S 音频 codec/功放** 接线：VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；电平/上拉/供电约束：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；注意：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重** — VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：模块逻辑 3.3V；AVDD 噪声敏感；易错点：Python 库 bit-bang GPIO；去抖/校准；实时性；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO1_C3（SPI0_CLK），SDA→GPIO1_C2（SPI0_MOSI），CS→GPIO1_C4（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光电流大；SPI 电平 3.3V；施工提示：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率。
11. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；边界条件：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；易错点：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| HDMI/DSI 显示屏 | HDMI 线；DSI 排线（断电插拔） | HDMI 5V/热插拔检测；DSI 供电与排线方向 | 'dmesg'/'vcgencmd display_power'（Pi）；分辨率/刷新率配置；DSI overlay |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND | 3.3V 上拉；机械抖动 RC/软件消抖 | libgpiod edge events；'gpiozero'；注意 Linux 调度延迟用硬件/中断 |
| DS18B20 温度 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 4.7kΩ | 启用 'dtoverlay=w1-gpio,gpiopin=4'；'/sys/bus/w1/devices/' 读取；长线屏蔽 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地 | rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPS NEO-6M；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RK3568/RK3566/RK3588「GPS NEO-6M」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Rock 5B (RK3588) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
- 边界条件：3.3V；地址可配；I2C 上拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：GPS NEO-6M（Orange P](./r01-rockchip-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：MCP2515/2518 CAN HA](./r01-rockchip-wiring-004.md)
