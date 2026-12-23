---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO14 (pin 8)（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO14 (pin 8)；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO14 (pin 8)（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO14 (pin 8)**：复用/功能为 UART0 TXD / GPIO；电气与使用约束：默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（树莓派 3/4/5/Zero）**（BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Pi 5 特有** 支持 RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名；边界条件：Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **3V3 / 5V / GND**：复用/功能为电源与地（pin 1/2/4/6/9/14/17/20/25/30/34/39 等）；电气与使用约束：3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **串口/总线默认引脚（树莓派 3/4/5/Zero）**（UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK)）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO18 (pin 12)** 支持 PCM_CLK / PWM0 / SPI1 CE0 / GPIO；边界条件：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO26 (pin 37)**：复用/功能为 GPIO / 通用 / SPI1（按型号）；电气与使用约束：Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO27 (pin 13)**（GPIO / 通用）：3.3V；可作为 HAT 自定义信号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO0/GPIO1 (pin 27/28)** 支持 ID_SD / ID_SC（HAT EEPROM I2C）；边界条件：保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（树莓派 3/4/5/Zero）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO4 (pin 7)**（GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio））：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **引脚分配与 strapping 检查（树莓派 3/4/5/Zero）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 Raspberry Pi 3B+；GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；按 Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO14 (pin 8) | UART0 TXD / GPIO | 默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（树莓派 3/4/5/Zero） | BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| Pi 5 特有 | RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名 | Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 3V3 / 5V / GND | 电源与地（pin 1/2/4/6/9/14/17/20/25/30/34/39 等） | 3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（树莓派 3/4/5/Zero） | UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO18 (pin 12) | PCM_CLK / PWM0 / SPI1 CE0 / GPIO | 复用功能多；按设备树 overlay 选择，不能同时启用冲突功能 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO14 (pin 8)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦树莓派 3/4/5/Zero 的「GPIO14 (pin 8)」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Zero 2 W 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO14 (pin 8)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO14 (pin 8)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-015](./r01-rpi-pinout-015.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（R](./r01-rpi-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO19 (pin 35)（Raspberry](./r01-rpi-pinout-010.md)
