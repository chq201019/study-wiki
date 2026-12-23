---
title: "树莓派 3/4/5/Zero 引脚映射速查表：3V3 / 5V / GND（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：3V3 / 5V / GND；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：3V3 / 5V / GND（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **3V3 / 5V / GND**：复用/功能为电源与地（pin 1/2/4/6/9/14/17/20/25/30/34/39 等）；电气与使用约束：3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO23 (pin 16)**（GPIO / 通用）：3.3V；外接 5V 信号需分压/电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（树莓派 3/4/5/Zero）** 支持 GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO12 (pin 32)**：复用/功能为 PWM0 / GPIO / PCM（按配置）；电气与使用约束：PWM 需 dtoverlay=pwm（或 pwm-2chan）并可能改变 GPIO 功能；3.3V 逻辑。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO20 (pin 38)**（PCM_DIN / SPI1 MOSI / GPIO）：SPI1 MOSI；3.3V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO5 (pin 29)** 支持 GPIO / I2C 按配置；边界条件：通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO11 (pin 23)**：复用/功能为 SPI0 SCLK / GPIO；电气与使用约束：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO4 (pin 7)**（GP1010 GPCLK0 / GPIO / 1-Wire（dtoverlay=w1-gpio））：支持 PWM/GPCLK；非 5V 容忍；默认启动日志可能拉低，可用 dtoverlay 禁用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（树莓派 3/4/5/Zero）** 支持 UART TX=GPIO14 (pin 8, UART0 TXD)、RX=GPIO15 (pin 10, UART0 RXD)；I2C SDA=GPIO2 (pin 3, I2C1 SDA)、SCL=GPIO3 (pin 5, I2C1 SCL)；SPI MOSI=GPIO10 (pin 19, SPI0 MOSI)、SCK=GPIO11 (pin 23, SPI0 SCLK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO2 (pin 3)**：复用/功能为 I2C1 SDA / GPIO / 1-Wire 禁用后可用；电气与使用约束：3.3V 逻辑非 5V 容忍；需 1.8k–4.7kΩ 上拉；配置 dtoverlay=i2c1 或 raspi-config。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO9 (pin 21)**（SPI0 MISO / GPIO）：SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC/模拟输入（树莓派 3/4/5/Zero）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 3V3 / 5V / GND | 电源与地（pin 1/2/4/6/9/14/17/20/25/30/34/39 等） | 3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO23 (pin 16) | GPIO / 通用 | 3.3V；外接 5V 信号需分压/电平转换 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（树莓派 3/4/5/Zero） | GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO12 (pin 32) | PWM0 / GPIO / PCM（按配置） | PWM 需 dtoverlay=pwm（或 pwm-2chan）并可能改变 GPIO 功能；3.3V 逻辑 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO20 (pin 38) | PCM_DIN / SPI1 MOSI / GPIO | SPI1 MOSI；3.3V 逻辑 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO5 (pin 29) | GPIO / I2C 按配置 | 通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：3V3 / 5V / GND；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Raspberry Pi 3B+ 上落实「3V3 / 5V / GND」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地。
- 边界条件：3.3V；外接 5V 信号需分压/电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「3V3 / 5V / GND」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「3V3 / 5V / GND」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-029](./r01-rpi-pinout-029.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)（Raspberry](./r01-rpi-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO10 (pin 19)（Raspberry](./r01-rpi-pinout-017.md)
