---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO27 (pin 13)**：复用/功能为 GPIO / 通用；电气与使用约束：3.3V；可作为 HAT 自定义信号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO4 (pin 7)**（GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio））：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO7 (pin 26)** 支持 SPI0 CE1 / GPIO；边界条件：SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO17 (pin 11)**：复用/功能为 GPIO / 3.3V 电平；电气与使用约束：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO11 (pin 23)**（SPI0 SCLK / GPIO）：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO16 (pin 36)** 支持 GPIO / UART / SPI 备用；边界条件：通用；3.3V；内部无强上下拉，外接建议 10k；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO15 (pin 10)**：复用/功能为 UART0 RXD / GPIO；电气与使用约束：与 GPIO14 成对；FreeBSD/旧系统串口设备名可能为 /dev/ttyAMA0 或 ttyS0。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电气与驱动能力（树莓派 3/4/5/Zero）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO10 (pin 19)** 支持 SPI0 MOSI / GPIO；边界条件：SPI 主出从入；高速时降低 SPI 时钟并缩短排线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO6 (pin 31)**：复用/功能为 GPIO / I2C / 1-Wire 可选；电气与使用约束：通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO23 (pin 16)**（GPIO / 通用）：3.3V；外接 5V 信号需分压/电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO5 (pin 29)** 支持 GPIO / I2C 按配置；边界条件：通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO27 (pin 13) | GPIO / 通用 | 3.3V；可作为 HAT 自定义信号 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO4 (pin 7) | GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio） | 支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO7 (pin 26) | SPI0 CE1 / GPIO | SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO17 (pin 11) | GPIO / 3.3V 电平 | 通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO11 (pin 23) | SPI0 SCLK / GPIO | SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO16 (pin 36) | GPIO / UART / SPI 备用 | 通用；3.3V；内部无强上下拉，外接建议 10k | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO27 (pin 13)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作树莓派 3/4/5/Zero 的「GPIO27 (pin 13)」检查单：硬件上先查 Raspberry Pi 5 (4/8GB) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：3.3V；可作为 HAT 自定义信号。
- 边界条件：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「GPIO27 (pin 13)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO27 (pin 13)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-010](./r01-rpi-pinout-010.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：下载与调试接口（树莓派 3/4/5/Zero）（R](./r01-rpi-pinout-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO6 (pin 31)（Raspberry](./r01-rpi-pinout-024.md)
