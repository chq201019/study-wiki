---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO17 (pin 11)（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO17 (pin 11)；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO17 (pin 11)（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO17 (pin 11)**：复用/功能为 GPIO / 3.3V 电平；电气与使用约束：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO5 (pin 29)**（GPIO / I2C 按配置）：通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO14 (pin 8)** 支持 UART0 TXD / GPIO；边界条件：默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO20 (pin 38)**：复用/功能为 PCM_DIN / SPI1 MOSI / GPIO；电气与使用约束：SPI1 MOSI；3.3V 逻辑。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO11 (pin 23)**（SPI0 SCLK / GPIO）：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **下载与调试接口（树莓派 3/4/5/Zero）** 支持 /boot/firmware/config.txt / 无 SWD；SSH / UART console；边界条件：记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（树莓派 3/4/5/Zero）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 Raspberry Pi 3B+；GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；按 Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO19 (pin 35)**（PCM_FS / PWM1 / SPI1 MISO / GPIO）：SPI1 或 PWM；配置前查 pinmux/overlay；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO23 (pin 16)** 支持 GPIO / 通用；边界条件：3.3V；外接 5V 信号需分压/电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（树莓派 3/4/5/Zero）**：复用/功能为 GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Pi 5 特有**（RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名）：Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO27 (pin 13)** 支持 GPIO / 通用；边界条件：3.3V；可作为 HAT 自定义信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO17 (pin 11) | GPIO / 3.3V 电平 | 通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO5 (pin 29) | GPIO / I2C 按配置 | 通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO14 (pin 8) | UART0 TXD / GPIO | 默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO20 (pin 38) | PCM_DIN / SPI1 MOSI / GPIO | SPI1 MOSI；3.3V 逻辑 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO11 (pin 23) | SPI0 SCLK / GPIO | SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（树莓派 3/4/5/Zero） | /boot/firmware/config.txt / 无 SWD；SSH / UART console | 记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO17 (pin 11)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于树莓派 3/4/5/Zero 的「GPIO17 (pin 11)」核对：先确认供电/共地与 Raspberry Pi Zero 2 W 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制。
- 边界条件：通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO17 (pin 11)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO17 (pin 11)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-025](./r01-rpi-pinout-025.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM/存储占用（树莓派 3/4/](./r01-rpi-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)（Raspberry](./r01-rpi-pinout-015.md)
