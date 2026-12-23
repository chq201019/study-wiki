---
title: "RK3568/RK3566/RK3588 模块接线速查表：MPU6050（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 模块接线速查表：MPU6050；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 模块接线速查表：MPU6050（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；INT→GPIO（可选）；电气要求：3.3V；地址 0x68/0x69；施工提示：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
2. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612；注意：软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V TTL UART；有源天线供电；易错点：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HX711 称重**：推荐接线 VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：模块逻辑 3.3V；AVDD 噪声敏感；施工提示：Python 库 bit-bang GPIO；去抖/校准；实时性。
5. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电平/上拉/供电约束：3.3V；地址可配；I2C 上拉；注意：smbus2/Adafruit 库；输入量程/共模；采样率配置；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+/LoRa（SPI）** — VCC→3V3，GND→GND，SCK→GPIO1_C3（SPI0_CLK），MOSI→GPIO1_C2（SPI0_MOSI），MISO→GPIO1_C1（SPI0_MISO），CSN/CE→GPIO；边界条件：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；易错点：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；首次接线先只接电源与地，确认无发热再接入信号线。
7. **microSD/USB 存储**：推荐接线 microSD 卡槽（板载）；USB 存储→USB-A 口；电气要求：SD 卡 3.3V 供电；USB 5V 外设电流注意电源适配器；施工提示：挂载 `lsblk`/`mount`；不要带电拔卡（先 umount）；卡坏先 `fsck`/换卡测试。
8. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍）；注意：libgpiod 控制触发/读回波；时间测量用 `gpiozero`/Python time；超时处理；上电前用万用表核对 VCC-GND 不短路。
9. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立 5V 供电；3.3V PWM 信号；易错点：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异；首次接线先只接电源与地，确认无发热再接入信号线。
10. **USB 摄像头/CSI 摄像头**：推荐接线 USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；电气要求：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；施工提示：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触。
11. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；注意：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306** — VCC→3V3（pin 1/17），GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；边界条件：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；易错点：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MPU6050 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux）；INT→GPIO（可选） | 3.3V；地址 0x68/0x69 | Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612 | 软件 PWM 或硬件 PWM overlay；电源容量与保护；避免 GPIO 过流 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V TTL UART；有源天线供电 | 释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取 |
| HX711 称重 | VCC→3.3V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑 3.3V；AVDD 噪声敏感 | Python 库 bit-bang GPIO；去抖/校准；实时性 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GPIO0_B4（I2C1_SDA，按板卡 pinmux），SCL→GPIO0_B3（I2C1_SCL，按板卡 pinmux） | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| NRF24L01+/LoRa（SPI） | VCC→3V3，GND→GND，SCK→GPIO1_C3（SPI0_CLK），MOSI→GPIO1_C2（SPI0_MOSI），MISO→GPIO1_C1（SPI0_MISO），CSN/CE→GPIO | 3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容 | 启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：MPU6050；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RK3568/RK3566/RK3588「MPU6050」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Rock 5B (RK3588) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：Linux IIO 驱动或用户态 I2C 读写；中断配置 libgpiod。
- 边界条件：共地；电机噪声与电流隔离；3.3V 逻辑兼容 TB6612。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「MPU6050」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MPU6050」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-rockchip-wiring-008](./r01-rockchip-wiring-008.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：ST7789/ILI9341 SPI](./r01-rockchip-wiring-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：I2S 音频 codec/功放（Fir](./r01-rockchip-wiring-012.md)
