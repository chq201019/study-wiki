---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HX711 称重（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HX711 称重；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：HX711 称重（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HX711 称重**：推荐接线 VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：模块逻辑 3.3V；AVDD 噪声敏感；施工提示：Python 库 bit-bang GPIO；去抖/校准；实时性。
2. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍）；注意：libgpiod 控制触发/读回波；时间测量用 `gpiozero`/Python time；超时处理；上电前用万用表核对 VCC-GND 不短路。
3. **L298N/TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；易错点：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **I2S 音频 codec/功放**：推荐接线 VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；电气要求：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；施工提示：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音。
5. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→P9_31（SPI1_SCLK, BBB），SDA→P9_30（SPI1_MOSI, BBB），CS→P9_28（SPI1_CS0, BBB），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MCP2515/2518 CAN HAT**：推荐接线 SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电气要求：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；施工提示：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe。
8. **NRF24L01+/LoRa（SPI）** 接线：VCC→3V3，GND→GND，SCK→P9_31（SPI1_SCLK, BBB），MOSI→P9_30（SPI1_MOSI, BBB），MISO→P9_29（SPI1_MISO, BBB），CSN/CE→GPIO；电平/上拉/供电约束：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；注意：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；上电前用万用表核对 VCC-GND 不短路。
9. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（触发确认；部分 3.3V 可触发）；边界条件：继电器模块 5V；3.3V GPIO 可能不足以触发 5V 高电平输入模块，用 MOSFET/逻辑电平转换；易错点：绝对不要用 3.3V GPIO 直接驱动继电器线圈；强电隔离；上电默认态；首次接线先只接电源与地，确认无发热再接入信号线。
10. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；电气要求：3.3V；地址可配；I2C 上拉；施工提示：smbus2/Adafruit 库；输入量程/共模；采样率配置。
11. **WS2812B 灯带** 接线：VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；注意：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑 3.3V；AVDD 噪声敏感 | Python 库 bit-bang GPIO；去抖/校准；实时性 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍） | libgpiod 控制触发/读回波；时间测量用 'gpiozero'/Python time；超时处理 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612 | 软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流 |
| I2S 音频 codec/功放 | VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立 | 3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配 | 启用 I2S overlay（如 'dtoverlay=hifiberry-dac' 或通用 i2s）；ALSA 设备配置；静音/防爆音 |
| MPU6050 | VCC→3V3，GND→GND，SDA→P9_20（I2C1_SDA, BBB），SCL→P9_19（I2C1_SCL, BBB）；INT→GPIO（可选） | 3.3V；地址 0x68/0x69 | Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P9_31（SPI1_SCLK, BBB），SDA→P9_30（SPI1_MOSI, BBB），CS→P9_28（SPI1_CS0, BBB），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大；SPI 电平 3.3V | 启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：HX711 称重；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「HX711 称重」核对：先确认供电/共地与 LicheeRV Dock (D1) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：Python 库 bit-bang GPIO；去抖/校准；实时性。
- 边界条件：ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「HX711 称重」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HX711 称重」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-other-sbc-wiring-007](./r01-other-sbc-wiring-007.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r01-other-sbc-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速](./r01-other-sbc-wiring-010.md)
