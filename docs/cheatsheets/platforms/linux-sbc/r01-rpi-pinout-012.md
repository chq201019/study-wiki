---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO7 (pin 26)（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO7 (pin 26)**：复用/功能为 SPI0 CE1 / GPIO；电气与使用约束：SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO26 (pin 37)**（GPIO / 通用 / SPI1（按型号））：Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（树莓派 3/4/5/Zero）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO14 (pin 8)**：复用/功能为 UART0 TXD / GPIO；电气与使用约束：默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO21 (pin 40)**（PCM_DOUT / SPI1 SCLK / GPIO）：SPI1 时钟；同为 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO27 (pin 13)** 支持 GPIO / 通用；边界条件：3.3V；可作为 HAT 自定义信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（树莓派 3/4/5/Zero）**：复用/功能为 BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（树莓派 3/4/5/Zero）**（GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO10 (pin 19)** 支持 SPI0 MOSI / GPIO；边界条件：SPI 主出从入；高速时降低 SPI 时钟并缩短排线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO6 (pin 31)**：复用/功能为 GPIO / I2C / 1-Wire 可选；电气与使用约束：通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO13 (pin 33)**（PWM1 / GPIO）：PWM1；同样需设备树 overlay 配置；非 5V 容忍；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO25 (pin 22)** 支持 GPIO / 通用；边界条件：3.3V；可驱动 LED 串 330Ω；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO7 (pin 26) | SPI0 CE1 / GPIO | SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO26 (pin 37) | GPIO / 通用 / SPI1（按型号） | Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（树莓派 3/4/5/Zero） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO14 (pin 8) | UART0 TXD / GPIO | 默认串口控制台可能占用；要作普通 UART 需在 config.txt 启用 enable_uart=1 并移除 console=serial0 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO21 (pin 40) | PCM_DOUT / SPI1 SCLK / GPIO | SPI1 时钟；同为 3.3V | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO27 (pin 13) | GPIO / 通用 | 3.3V；可作为 HAT 自定义信号 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO7 (pin 26)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立树莓派 3/4/5/Zero「GPIO7 (pin 26)」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi 4B (4/8GB) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：SPI 片选 1；与 CE0 同总线；配置 dtoverlay=spi0-1cs/2cs 时注意占用。
- 边界条件：Pi 4/Pi 5 均可作 GPIO；Pi 5 RP1 引脚复用表不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「GPIO7 (pin 26)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO7 (pin 26)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-021](./r01-rpi-pinout-021.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：ADC/模拟输入（树莓派 3/4/5/Zero）（](./r01-rpi-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM/存储占用（树莓派 3/4/](./r01-rpi-pinout-013.md)
