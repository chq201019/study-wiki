---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO18 (pin 12)（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO18 (pin 12)；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO18 (pin 12)（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO18 (pin 12)**：复用/功能为 PCM_CLK / PWM0 / SPI1 CE0 / GPIO；电气与使用约束：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO3 (pin 5)**（I2C1 SCL / GPIO）：与 GPIO2 成对；I2C 模式下启动时可能被 HAT EEPROM 检测占用（ID_SD/ID_SC 是 GPIO0/1）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO23 (pin 16)** 支持 GPIO / 通用；边界条件：3.3V；外接 5V 信号需分压/电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO14 (pin 8)**：复用/功能为 UART0 TXD / GPIO；电气与使用约束：默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM/定时器资源（树莓派 3/4/5/Zero）**（BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/唤醒（树莓派 3/4/5/Zero）** 支持 GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO7 (pin 26)**：复用/功能为 SPI0 CE1 / GPIO；电气与使用约束：SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（树莓派 3/4/5/Zero）**（/boot/firmware/config.txt / 无 SWD；SSH / UART console）：记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO10 (pin 19)** 支持 SPI0 MOSI / GPIO；边界条件：SPI 主出从入；高速时降低 SPI 时钟并缩短排线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO5 (pin 29)**：复用/功能为 GPIO / I2C 按配置；电气与使用约束：通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO9 (pin 21)**（SPI0 MISO / GPIO）：SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO13 (pin 33)** 支持 PWM1 / GPIO；边界条件：PWM1；同样需设备树 overlay 配置；非 5V 容忍；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO18 (pin 12) | PCM_CLK / PWM0 / SPI1 CE0 / GPIO | 复用功能多；按设备树 overlay 选择，不能同时启用冲突功能 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO3 (pin 5) | I2C1 SCL / GPIO | 与 GPIO2 成对；I2C 模式下启动时可能被 HAT EEPROM 检测占用（ID_SD/ID_SC 是 GPIO0/1） | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO23 (pin 16) | GPIO / 通用 | 3.3V；外接 5V 信号需分压/电平转换 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO14 (pin 8) | UART0 TXD / GPIO | 默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（树莓派 3/4/5/Zero） | BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（树莓派 3/4/5/Zero） | GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO18 (pin 12)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查树莓派 3/4/5/Zero 的「GPIO18 (pin 12)」问题时，先对照本表确认 Raspberry Pi 4B (4/8GB) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能。
- 边界条件：与 GPIO2 成对；I2C 模式下启动时可能被 HAT EEPROM 检测占用（ID_SD/ID_SC 是 GPIO0/1）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO18 (pin 12)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO18 (pin 12)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-018](./r01-rpi-pinout-018.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO9 (pin 21)（Raspberry](./r01-rpi-pinout-026.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：3V3 / 5V / GND（Raspberry](./r01-rpi-pinout-028.md)
