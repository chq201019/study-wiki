---
title: "全志 H3/H6/A64/D1 模块接线速查表：I2C OLED SSD1306（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 模块接线速查表：I2C OLED SSD1306；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi PC (H3) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 模块接线速查表：I2C OLED SSD1306（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C OLED SSD1306**：推荐接线 VCC→3V3（pin 1/17），GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；电气要求：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；施工提示：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组。
2. **DS18B20 温度** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉 4.7kΩ；注意：启用 `dtoverlay=w1-gpio,gpiopin=4`；`/sys/bus/w1/devices/` 读取；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V TTL UART；有源天线供电；易错点：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；首次接线先只接电源与地，确认无发热再接入信号线。
4. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；施工提示：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键。
5. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电平/上拉/供电约束：3.3V 上拉；机械抖动 RC/软件消抖；注意：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+/LoRa（SPI）** — VCC→3V3，GND→GND，SCK→PC2（SPI0_CLK），MOSI→PC0（SPI0_MOSI），MISO→PC1（SPI0_MISO），CSN/CE→GPIO；边界条件：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；易错点：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DHT22/DHT11**：推荐接线 VCC→3V3（或 5V 分压），GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：树莓派 GPIO 3.3V 非 5V 容忍；5V 输出必须分压/电平转换；施工提示：Adafruit Python 库；读间隔；实时性要求 Linux 非硬实时。
8. **I2S 音频 codec/功放** 接线：VCC→3V3/5V（按模块），GND→GND，BCLK/LRCLK/DIN/DOUT→GPIO 复用；功放电源独立；电平/上拉/供电约束：3.3V I2S 逻辑；功放电源大电流；喇叭阻抗匹配；注意：启用 I2S overlay（如 `dtoverlay=hifiberry-dac` 或通用 i2s）；ALSA 设备配置；静音/防爆音；上电前用万用表核对 VCC-GND 不短路。
9. **MPU6050** — VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；INT→GPIO（可选）；边界条件：3.3V；地址 0x68/0x69；易错点：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod；首次接线先只接电源与地，确认无发热再接入信号线。
10. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；电气要求：3.3V；地址可配；I2C 上拉；施工提示：smbus2/Adafruit 库；输入量程/共模；采样率配置。
11. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；注意：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；上电前用万用表核对 VCC-GND 不短路。
12. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→PC2（SPI0_CLK），SDA→PC0（SPI0_MOSI），CS→PC3（SPI0_CS0），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；SPI 电平 3.3V；易错点：启用 SPI overlay/spidev；fbtft/DRM 驱动或用户态 Python 库；核对芯片与分辨率；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED SSD1306 | VCC→3V3（pin 1/17），GND→GND，SDA→PA12（TWI1_SDA，按板卡），SCL→PA11（TWI1_SCL，按板卡） | 3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用 | 先用 'i2cdetect -y 1' 查 0x3C；启用 I2C overlay；用户加入 i2c 组 |
| DS18B20 温度 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 4.7kΩ | 启用 'dtoverlay=w1-gpio,gpiopin=4'；'/sys/bus/w1/devices/' 读取；长线屏蔽 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地 | rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND | 3.3V 上拉；机械抖动 RC/软件消抖 | libgpiod edge events；'gpiozero'；注意 Linux 调度延迟用硬件/中断 |
| NRF24L01+/LoRa（SPI） | VCC→3V3，GND→GND，SCK→PC2（SPI0_CLK），MOSI→PC0（SPI0_MOSI），MISO→PC1（SPI0_MISO），CSN/CE→GPIO | 3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容 | 启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：I2C OLED SSD1306；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查全志 H3/H6/A64/D1 的「I2C OLED SSD1306」问题时，先对照本表确认 Orange Pi PC (H3) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组。
- 边界条件：3.3V；1-Wire 上拉 4.7kΩ。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「I2C OLED SSD1306」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C OLED SSD1306」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-allwinner-wiring-002](./r01-allwinner-wiring-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：镜像写卡（MangoPi MQ-R (D1)](./r01-allwinner-toolchain-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 模块接线速查表：HX711 称重（Orange Pi 3 LTS](./r01-allwinner-wiring-002.md)
