---
title: "树莓派 3/4/5/Zero 模块接线速查表：旋转编码器/按键（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero 模块接线速查表：旋转编码器/按键；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 模块接线速查表：旋转编码器/按键（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：模块接线（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND；电气要求：3.3V 上拉；机械抖动 RC/软件消抖；施工提示：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断。
2. **MCP2515/2518 CAN HAT** 接线：SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线；电平/上拉/供电约束：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω；注意：启用 `dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25`；`ip link set can0 up`；dmesg 查 probe；上电前用万用表核对 VCC-GND 不短路。
3. **NRF24L01+/LoRa（SPI）** — VCC→3V3，GND→GND，SCK→GPIO11 (pin 23, SPI0 SCLK)，MOSI→GPIO10 (pin 19, SPI0 MOSI)，MISO→GPIO9 (pin 21, SPI0 MISO)，CSN/CE→GPIO；边界条件：3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容；易错点：启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规；首次接线先只接电源与地，确认无发热再接入信号线。
4. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；电气要求：3.3V；地址可配；I2C 上拉；施工提示：smbus2/Adafruit 库；输入量程/共模；采样率配置。
5. **WS2812B 灯带** 接线：VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地；注意：rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键；上电前用万用表核对 VCC-GND 不短路。
6. **USB 摄像头/CSI 摄像头** — USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔）；边界条件：CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流；易错点：libcamera/V4L2；`v4l2-ctl --list-devices`；权限 video 组；CSI 排线方向/接触；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立 5V 供电；3.3V PWM 信号；施工提示：启用 PWM overlay（如 dtoverlay=pwm-2chan）；sysfs PWM 配置 50Hz；注意 Pi 5 差异。
8. **I2C OLED SSD1306** 接线：VCC→3V3（pin 1/17），GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；电平/上拉/供电约束：3.3V；I2C 上拉 1.8k–4.7kΩ（板载常有）；确认 /dev/i2c-1 可用；注意：先用 `i2cdetect -y 1` 查 0x3C；启用 I2C overlay；用户加入 i2c 组；上电前用万用表核对 VCC-GND 不短路。
9. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL)；边界条件：3.3V；地址 0x76/0x77；易错点：i2c-tools 扫描；Python smbus2/Adafruit 库；5V 模块 I2C 上拉电平需确认；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V TTL UART；有源天线供电；施工提示：释放 UART console（移除 console=serial0）；用 /dev/serial0 或专用 UART overlay；gpsd/串口读取。
11. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压到 3.3V（树莓派 GPIO 非 5V 容忍）；注意：libgpiod 控制触发/读回波；时间测量用 `gpiozero`/Python time；超时处理；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI/RO→UART TX/RX，DE/RE→GPIO；边界条件：树莓派 UART 3.3V TTL，建议 MAX3485 或用电平转换；差分 A/B 双绞线；易错点：启用 UART overlay 并释放 console；DE 切换时序；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（外部 10k 如需），公共端→GND | 3.3V 上拉；机械抖动 RC/软件消抖 | libgpiod edge events；'gpiozero'；注意 Linux 调度延迟用硬件/中断 |
| MCP2515/2518 CAN HAT | SPI0 连接（pin 19/21/23/24）与 INT 引脚；CANH/CANL 总线 | SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω | 启用 'dtoverlay=mcp2515-can0,oscillator=16000000,interrupt=25'；'ip link set can0 up'；dmesg 查 probe |
| NRF24L01+/LoRa（SPI） | VCC→3V3，GND→GND，SCK→GPIO11 (pin 23, SPI0 SCLK)，MOSI→GPIO10 (pin 19, SPI0 MOSI)，MISO→GPIO9 (pin 21, SPI0 MISO)，CSN/CE→GPIO | 3.3V 逻辑；模块电流峰值加去耦；树莓派 SPI 3.3V 兼容 | 启用 SPI；spidev 或 Python 库；CS 引脚与 GPIO 控制；天线法规 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GPIO2 (pin 3, I2C1 SDA)，SCL→GPIO3 (pin 5, I2C1 SCL) | 3.3V；地址可配；I2C 上拉 | smbus2/Adafruit 库；输入量程/共模；采样率配置 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（与开发板共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电；3.3V GPIO 数据需电平转换；大电流独立供电共地 | rpi_ws281x 库（注意 PWM/DMA 占用）；Pi 5 RP1 需新库/GPIO 驱动；共地关键 |
| USB 摄像头/CSI 摄像头 | USB 摄像头→USB-A；CSI 摄像头→MIPI 排线（断电插拔） | CSI 排线 3.3V/1.8V 按板卡；USB 摄像头 5V 电流 | libcamera/V4L2；'v4l2-ctl --list-devices'；权限 video 组；CSI 排线方向/接触 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：旋转编码器/按键；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查树莓派 3/4/5/Zero 的「旋转编码器/按键」问题时，先对照本表确认 Raspberry Pi Zero W 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：libgpiod edge events；`gpiozero`；注意 Linux 调度延迟用硬件/中断。
- 边界条件：SPI 3.3V 逻辑；CAN 收发器 5V/3.3V 按 HAT；总线 120Ω。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-rpi-wiring-009](./r01-rpi-wiring-009.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：GPS NEO-6M（Raspberry Pi Z](./r01-rpi-wiring-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：MCP2515/2518 CAN HAT（Rasp](./r01-rpi-wiring-011.md)
