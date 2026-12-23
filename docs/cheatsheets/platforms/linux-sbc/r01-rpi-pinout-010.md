---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO19 (pin 35)（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO19 (pin 35)；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO19 (pin 35)（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO19 (pin 35)**：复用/功能为 PCM_FS / PWM1 / SPI1 MISO / GPIO；电气与使用约束：SPI1 或 PWM；配置前查 pinmux/overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO9 (pin 21)**（SPI0 MISO / GPIO）：SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Pi 5 特有** 支持 RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名；边界条件：Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO24 (pin 18)**：复用/功能为 GPIO / 通用；电气与使用约束：3.3V；注意启动时状态可能受 config.txt 影响。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO23 (pin 16)**（GPIO / 通用）：3.3V；外接 5V 信号需分压/电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO12 (pin 32)** 支持 PWM0 / GPIO / PCM（按配置）；边界条件：PWM 需 dtoverlay=pwm（或 pwm-2chan）并可能改变 GPIO 功能；3.3V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO18 (pin 12)**：复用/功能为 PCM_CLK / PWM0 / SPI1 CE0 / GPIO；电气与使用约束：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash/PSRAM/存储占用（树莓派 3/4/5/Zero）**（512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（树莓派 3/4/5/Zero）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO21 (pin 40)**：复用/功能为 PCM_DOUT / SPI1 SCLK / GPIO；电气与使用约束：SPI1 时钟；同为 3.3V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO26 (pin 37)**（GPIO / 通用 / SPI1（按型号））：Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO11 (pin 23)** 支持 SPI0 SCLK / GPIO；边界条件：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO19 (pin 35) | PCM_FS / PWM1 / SPI1 MISO / GPIO | SPI1 或 PWM；配置前查 pinmux/overlay | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO9 (pin 21) | SPI0 MISO / GPIO | SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| Pi 5 特有 | RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名 | Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO24 (pin 18) | GPIO / 通用 | 3.3V；注意启动时状态可能受 config.txt 影响 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO23 (pin 16) | GPIO / 通用 | 3.3V；外接 5V 信号需分压/电平转换 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO12 (pin 32) | PWM0 / GPIO / PCM（按配置） | PWM 需 dtoverlay=pwm（或 pwm-2chan）并可能改变 GPIO 功能；3.3V 逻辑 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO19 (pin 35)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于树莓派 3/4/5/Zero 项目评审时，可按「GPIO19 (pin 35)」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Raspberry Pi Zero W 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：SPI1 或 PWM；配置前查 pinmux/overlay。
- 边界条件：SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO19 (pin 35)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO19 (pin 35)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-017](./r01-rpi-pinout-017.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO14 (pin 8)（Raspberry](./r01-rpi-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：ADC/模拟输入（树莓派 3/4/5/Zero）（](./r01-rpi-pinout-011.md)
