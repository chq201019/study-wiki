---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO27 (pin 13)**：复用/功能为 GPIO / 通用；电气与使用约束：3.3V；可作为 HAT 自定义信号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO21 (pin 40)**（PCM_DOUT / SPI1 SCLK / GPIO）：SPI1 时钟；同为 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO19 (pin 35)** 支持 PCM_FS / PWM1 / SPI1 MISO / GPIO；边界条件：SPI1 或 PWM；配置前查 pinmux/overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO9 (pin 21)**：复用/功能为 SPI0 MISO / GPIO；电气与使用约束：SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO0/GPIO1 (pin 27/28)**（ID_SD / ID_SC（HAT EEPROM I2C））：保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO24 (pin 18)** 支持 GPIO / 通用；边界条件：3.3V；注意启动时状态可能受 config.txt 影响；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（树莓派 3/4/5/Zero）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 Raspberry Pi 3B+；GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；按 Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO18 (pin 12)**（PCM_CLK / PWM0 / SPI1 CE0 / GPIO）：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（树莓派 3/4/5/Zero）** 支持 UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO4 (pin 7)**：复用/功能为 GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio）；电气与使用约束：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO6 (pin 31)**（GPIO / I2C / 1-Wire 可选）：通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO7 (pin 26)** 支持 SPI0 CE1 / GPIO；边界条件：SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO27 (pin 13) | GPIO / 通用 | 3.3V；可作为 HAT 自定义信号 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO21 (pin 40) | PCM_DOUT / SPI1 SCLK / GPIO | SPI1 时钟；同为 3.3V | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO19 (pin 35) | PCM_FS / PWM1 / SPI1 MISO / GPIO | SPI1 或 PWM；配置前查 pinmux/overlay | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO9 (pin 21) | SPI0 MISO / GPIO | SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO0/GPIO1 (pin 27/28) | ID_SD / ID_SC（HAT EEPROM I2C） | 保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO24 (pin 18) | GPIO / 通用 | 3.3V；注意启动时状态可能受 config.txt 影响 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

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

阅读顺序建议：先看 12 个核心要点建立树莓派 3/4/5/Zero「GPIO27 (pin 13)」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi Zero 2 W 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：3.3V；可作为 HAT 自定义信号。
- 边界条件：SPI1 时钟；同为 3.3V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「GPIO27 (pin 13)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-rpi-pinout-005](./r01-rpi-pinout-005.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO18 (pin 12)（Raspberry](./r01-rpi-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（R](./r01-rpi-pinout-005.md)
