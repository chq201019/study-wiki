---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO0/GPIO1 (pin 27/28)**：复用/功能为 ID_SD / ID_SC（HAT EEPROM I2C）；电气与使用约束：保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO17 (pin 11)**（GPIO / 3.3V 电平）：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（树莓派 3/4/5/Zero）** 支持 512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC/模拟输入（树莓派 3/4/5/Zero）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO15 (pin 10)**（UART0 RXD / GPIO）：与 GPIO14 成对；FreeBSD/旧系统串口设备名可能为 /dev/ttyAMA0 或 ttyS0；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO27 (pin 13)** 支持 GPIO / 通用；边界条件：3.3V；可作为 HAT 自定义信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO13 (pin 33)**：复用/功能为 PWM1 / GPIO；电气与使用约束：PWM1；同样需设备树 overlay 配置；非 5V 容忍。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO24 (pin 18)**（GPIO / 通用）：3.3V；注意启动时状态可能受 config.txt 影响；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO11 (pin 23)** 支持 SPI0 SCLK / GPIO；边界条件：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（树莓派 3/4/5/Zero）**：复用/功能为 BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO3 (pin 5)**（I2C1 SCL / GPIO）：与 GPIO2 成对；I2C 模式下启动时可能被 HAT EEPROM 检测占用（ID_SD/ID_SC 是 GPIO0/1）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO23 (pin 16)** 支持 GPIO / 通用；边界条件：3.3V；外接 5V 信号需分压/电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO0/GPIO1 (pin 27/28) | ID_SD / ID_SC（HAT EEPROM I2C） | 保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO17 (pin 11) | GPIO / 3.3V 电平 | 通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（树莓派 3/4/5/Zero） | 512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（树莓派 3/4/5/Zero） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO15 (pin 10) | UART0 RXD / GPIO | 与 GPIO14 成对；FreeBSD/旧系统串口设备名可能为 /dev/ttyAMA0 或 ttyS0 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO27 (pin 13) | GPIO / 通用 | 3.3V；可作为 HAT 自定义信号 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO0/GPIO1 (pin 27/28)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：树莓派 3/4/5/Zero 的「GPIO0/GPIO1 (pin 27/28)」往往牵涉时钟、复用与电平三处约束，Raspberry Pi Zero W 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：保留给 HAT ID EEPROM；不建议普通项目占用，除非确认无 HAT。
- 边界条件：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「GPIO0/GPIO1 (pin 27/28)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO0/GPIO1 (pin 27/28)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-007](./r01-rpi-pinout-007.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry](./r01-rpi-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）（Ra](./r01-rpi-pinout-006.md)
