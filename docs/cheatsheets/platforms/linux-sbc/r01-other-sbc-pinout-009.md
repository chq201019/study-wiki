---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson GPIO09/GPIO12（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson GPIO09/GPIO12；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson GPIO09/GPIO12（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson GPIO09/GPIO12**：复用/功能为 40-pin 常用 GPIO/I2C/SPI 复用（按载板 pinmux）；电气与使用约束：JetPack/L4T 版本影响 pinmux；`jetson-io.py` 配置；3.3V 逻辑。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **SPI / I2C / UART 设备节点**（/dev/spidevX.Y、/dev/i2c-X、/dev/ttySX）：先在设备树启用对应控制器并应用 overlay；用 `ls /dev` 与 `dmesg` 验证；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚复用冲突**（一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM）：设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 `gpioinfo` 查已占用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Jetson Orin Nano 40-pin** 支持 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；边界条件：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **调试**：复用/功能为 `dmesg -w`、`journalctl -k`、`gpioinfo`、`i2cdetect`；电气与使用约束：先确认驱动 probe 成功，再查引脚复用/电源/上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **串口/总线默认引脚（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（UART TX=P9_24（UART1_TXD, BBB）、RX=P9_26（UART1_RXD, BBB）；I2C SDA=P9_20（I2C1_SDA, BBB）、SCL=P9_19（I2C1_SCL, BBB）；SPI MOSI=P9_30（SPI1_MOSI, BBB）、SCK=P9_31（SPI1_SCLK, BBB））：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **BeagleBone P9_21 / P9_22** 支持 UART2 TX/RX（按 SRM）；边界条件：`config-pin P9.21 uart`；3.3V TTL；调试串口为 UART0 另接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **NanoPi / Orange Pi 排针**：复用/功能为厂商定义 26-pin/40-pin 排针与 GPIO 编号；电气与使用约束：与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **摄像头/显示接口**（MIPI-CSI / DSI / HDMI（按板卡））：排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **启动介质** 支持 microSD / eMMC / NVMe / SPI Flash；边界条件：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Jetson GPIO09/GPIO12 | 40-pin 常用 GPIO/I2C/SPI 复用（按载板 pinmux） | JetPack/L4T 版本影响 pinmux；'jetson-io.py' 配置；3.3V 逻辑 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| SPI / I2C / UART 设备节点 | /dev/spidevX.Y、/dev/i2c-X、/dev/ttySX | 先在设备树启用对应控制器并应用 overlay；用 'ls /dev' 与 'dmesg' 验证 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 引脚复用冲突 | 一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM | 设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 'gpioinfo' 查已占用 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson Orin Nano 40-pin | 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列） | 载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Jetson GPIO09/GPIO12；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「Jetson GPIO09/GPIO12」往往牵涉时钟、复用与电平三处约束，LicheeRV Dock (D1) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：JetPack/L4T 版本影响 pinmux；`jetson-io.py` 配置；3.3V 逻辑。
- 边界条件：先在设备树启用对应控制器并应用 overlay；用 `ls /dev` 与 `dmesg` 验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「Jetson GPIO09/GPIO12」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Jetson GPIO09/GPIO12」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-011](./r01-other-sbc-pinout-011.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-010.md)
