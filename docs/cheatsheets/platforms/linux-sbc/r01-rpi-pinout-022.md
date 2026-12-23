---
title: "树莓派 3/4/5/Zero 引脚映射速查表：下载与调试接口（树莓派 3/4/5/Zero）（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：下载与调试接口（树莓派 3/4/5/Zero）；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：下载与调试接口（树莓派 3/4/5/Zero）（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（树莓派 3/4/5/Zero）**：复用/功能为 /boot/firmware/config.txt / 无 SWD；SSH / UART console；电气与使用约束：记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO2 (pin 3)**（I2C1 SDA / GPIO / 1-Wire 禁用后可用）：3.3V 逻辑非 5V 容忍；需 1.8k–4.7kΩ 上拉；配置 dtoverlay=i2c1 或 raspi-config；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO4 (pin 7)** 支持 GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio）；边界条件：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（树莓派 3/4/5/Zero）**：复用/功能为 BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO26 (pin 37)**（GPIO / 通用 / SPI1（按型号））：Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO25 (pin 22)** 支持 GPIO / 通用；边界条件：3.3V；可驱动 LED 串 330Ω；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO27 (pin 13)**：复用/功能为 GPIO / 通用；电气与使用约束：3.3V；可作为 HAT 自定义信号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO11 (pin 23)**（SPI0 SCLK / GPIO）：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO3 (pin 5)** 支持 I2C1 SCL / GPIO；边界条件：与 GPIO2 成对；I2C 模式下启动时可能被 HAT EEPROM 检测占用（ID_SD/ID_SC 是 GPIO0/1）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **串口/总线默认引脚（树莓派 3/4/5/Zero）**：复用/功能为 UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK)；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO0/GPIO1 (pin 27/28)**（ID_SD / ID_SC（HAT EEPROM I2C））：保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO15 (pin 10)** 支持 UART0 RXD / GPIO；边界条件：与 GPIO14 成对；FreeBSD/旧系统串口设备名可能为 /dev/ttyAMA0 或 ttyS0；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（树莓派 3/4/5/Zero） | /boot/firmware/config.txt / 无 SWD；SSH / UART console | 记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO2 (pin 3) | I2C1 SDA / GPIO / 1-Wire 禁用后可用 | 3.3V 逻辑非 5V 容忍；需 1.8k–4.7kΩ 上拉；配置 dtoverlay=i2c1 或 raspi-config | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO4 (pin 7) | GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio） | 支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（树莓派 3/4/5/Zero） | BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO26 (pin 37) | GPIO / 通用 / SPI1（按型号） | Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO25 (pin 22) | GPIO / 通用 | 3.3V；可驱动 LED 串 330Ω | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：下载与调试接口（树莓派 3/4/5/Zero）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于树莓派 3/4/5/Zero 的「下载与调试接口（树莓派 3/4/5/Zero）」核对：先确认供电/共地与 Raspberry Pi 4B (4/8GB) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：3.3V 逻辑非 5V 容忍；需 1.8k–4.7kΩ 上拉；配置 dtoverlay=i2c1 或 raspi-config。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（树莓派 3/4/5/Zero）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（树莓派 3/4/5/Zero）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rpi-pinout-008](./r01-rpi-pinout-008.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO5 (pin 29)（Raspberry](./r01-rpi-pinout-021.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry](./r01-rpi-pinout-023.md)
