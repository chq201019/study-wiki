---
title: "树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（树莓派 3/4/5/Zero）**：复用/功能为 GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（树莓派 3/4/5/Zero）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Raspberry Pi 3B+；GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；按 Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO20 (pin 38)** 支持 PCM_DIN / SPI1 MOSI / GPIO；边界条件：SPI1 MOSI；3.3V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO25 (pin 22)**：复用/功能为 GPIO / 通用；电气与使用约束：3.3V；可驱动 LED 串 330Ω。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO22 (pin 15)**（GPIO / 通用）：常用普通 IO；可接按键/传感器（3.3V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO11 (pin 23)** 支持 SPI0 SCLK / GPIO；边界条件：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO18 (pin 12)**：复用/功能为 PCM_CLK / PWM0 / SPI1 CE0 / GPIO；电气与使用约束：复用功能多；按设备树 overlay 选择，不能同时启用冲突功能。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（树莓派 3/4/5/Zero）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO8 (pin 24)** 支持 SPI0 CE0 / GPIO；边界条件：SPI 片选 0；SPI 默认 CE0；上拉 10k 防误选；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO17 (pin 11)**：复用/功能为 GPIO / 3.3V 电平；电气与使用约束：通用；Pi 4/Pi 5 均可通过 gpiozero/libgpiod 控制。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO6 (pin 31)**（GPIO / I2C / 1-Wire 可选）：通用；Pi 5 由 RP1 管理，gpiochip 名称与 Pi 4 不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO23 (pin 16)** 支持 GPIO / 通用；边界条件：3.3V；外接 5V 信号需分压/电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（树莓派 3/4/5/Zero） | GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（树莓派 3/4/5/Zero） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Raspberry Pi 3B+；GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；按 Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO20 (pin 38) | PCM_DIN / SPI1 MOSI / GPIO | SPI1 MOSI；3.3V 逻辑 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO25 (pin 22) | GPIO / 通用 | 3.3V；可驱动 LED 串 330Ω | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO22 (pin 15) | GPIO / 通用 | 常用普通 IO；可接按键/传感器（3.3V） | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO11 (pin 23) | SPI0 SCLK / GPIO | SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：低功耗/唤醒（树莓派 3/4/5/Zero）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦树莓派 3/4/5/Zero 的「低功耗/唤醒（树莓派 3/4/5/Zero）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi 3B+ 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：适用 Raspberry Pi 3B+；GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；按 Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（树莓派 3/4/5/Zero）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（树莓派 3/4/5/Zero）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rpi-pinout-031](./r01-rpi-pinout-031.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：CAN / SocketCAN（Raspber](./r01-rpi-periph-024.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：Flash/PSRAM/存储占用（树莓派 3/4/](./r01-rpi-pinout-002.md)
