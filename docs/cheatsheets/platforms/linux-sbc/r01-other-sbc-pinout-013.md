---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi R5S / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson Orin Nano 40-pin**：复用/功能为 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；电气与使用约束：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源/复位/按键**（DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择）：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SSH / 串口**：复用/功能为默认用户名/密码或串口 console 按厂商文档；电气与使用约束：首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone I2C/UART/SPI**（P9_19/P9_20 I2C、P9_24/P9_26 UART1、P9_28–P9_31 SPI1）：复用密集；使用 `config-pin -q` 查当前功能；同一引脚不能同时给多个外设；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Jetson UART/I2C** 支持 40-pin UART1/I2C2 等（按载板）；边界条件：需 pinmux 选择对应功能；串口 console 在载板调试口；USB-TTL 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **USB/HDMI/CSI 接口**：复用/功能为 USB-A/USB-C、HDMI、MIPI-CSI/DSI（按板卡）；电气与使用约束：5V USB 外设电流预算；CSI 排线断电插拔；HDMI 热插拔检测。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **调试**（`dmesg -w`、`journalctl -k`、`gpioinfo`、`i2cdetect`）：先确认驱动 probe 成功，再查引脚复用/电源/上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚复用冲突** 支持一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM；边界条件：设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 `gpioinfo` 查已占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BeagleBone P9_23 / P9_24**：复用/功能为 GPIO1_17 / UART1 TXD（按 SRM）；电气与使用约束：复用配置看 config-pin；用户组/udev 权限；排针丝印与 P9/P8 编号核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Jetson Orin Nano 40-pin**（与树莓派兼容的 40-pin 物理排布（3.3V 逻辑））：载板不同引脚映射可能不同；用 `Jetson.GPIO` 或 `gpioinfo` 查；不要直接套 Pi overlay；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **NanoPi / Orange Pi 排针** 支持厂商定义 40-pin 或 26-pin 排针；边界条件：与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Jetson Orin Nano 40-pin | 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列） | 载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电源/复位/按键 | DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择 | 供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| SSH / 串口 | 默认用户名/密码或串口 console 按厂商文档 | 首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone I2C/UART/SPI | P9_19/P9_20 I2C、P9_24/P9_26 UART1、P9_28–P9_31 SPI1 | 复用密集；使用 'config-pin -q' 查当前功能；同一引脚不能同时给多个外设 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson UART/I2C | 40-pin UART1/I2C2 等（按载板） | 需 pinmux 选择对应功能；串口 console 在载板调试口；USB-TTL 3.3V | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Jetson Orin Nano 40-pin；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「Jetson Orin Nano 40-pin」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 NanoPi R5S 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay。
- 边界条件：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「Jetson Orin Nano 40-pin」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Jetson Orin Nano 40-pin」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-other-sbc-pinout-019](./r01-other-sbc-pinout-019.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-014.md)
