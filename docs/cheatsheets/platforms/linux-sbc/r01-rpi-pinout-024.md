---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO6 (pin 31)（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO6 (pin 31)；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO6 (pin 31)（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO6 (pin 31)**：复用/功能为 GPIO / I2C / 1-Wire 可选；电气与使用约束：通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电气与驱动能力（树莓派 3/4/5/Zero）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **串口/总线默认引脚（树莓派 3/4/5/Zero）** 支持 UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（树莓派 3/4/5/Zero）**：复用/功能为 512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（树莓派 3/4/5/Zero）**（GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO27 (pin 13)** 支持 GPIO / 通用；边界条件：3.3V；可作为 HAT 自定义信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO16 (pin 36)**：复用/功能为 GPIO / UART / SPI 备用；电气与使用约束：通用；3.3V；内部无强上下拉，外接建议 10k。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO18 (pin 12)**（PCM_CLK / PWM0 / SPI1 CE0 / GPIO）：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO22 (pin 15)** 支持 GPIO / 通用；边界条件：常用普通 IO；可接按键/传感器（3.3V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **3V3 / 5V / GND**：复用/功能为电源与地（pin 1/2/4/6/9/14/17/20/25/30/34/39 等）；电气与使用约束：3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO4 (pin 7)**（GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio））：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO17 (pin 11)** 支持 GPIO / 3.3V 电平；边界条件：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO6 (pin 31) | GPIO / I2C / 1-Wire 可选 | 通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（树莓派 3/4/5/Zero） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（树莓派 3/4/5/Zero） | UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（树莓派 3/4/5/Zero） | 512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（树莓派 3/4/5/Zero） | GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO27 (pin 13) | GPIO / 通用 | 3.3V；可作为 HAT 自定义信号 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO6 (pin 31)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Raspberry Pi Zero 2 W 上落实「GPIO6 (pin 31)」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同。
- 边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「GPIO6 (pin 31)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO6 (pin 31)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-012](./r01-rpi-pinout-012.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO27 (pin 13)（Raspberry](./r01-rpi-pinout-023.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：Pi 5 特有（Raspberry Pi Zero](./r01-rpi-pinout-025.md)
