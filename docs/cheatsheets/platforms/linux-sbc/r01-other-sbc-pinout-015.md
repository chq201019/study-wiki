---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：NanoPi / Orange Pi 排针（Jetson Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：NanoPi / Orange Pi 排针；适用 Jetson Orin Nano 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Jetson Orin Nano / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：NanoPi / Orange Pi 排针（Jetson Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NanoPi / Orange Pi 排针**：复用/功能为厂商定义 26-pin/40-pin 排针与 GPIO 编号；电气与使用约束：与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **启动介质**（microSD / eMMC / NVMe / SPI Flash）：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PWM / CAN** 支持 PWM sysfs/cdev；CAN 需 MCP2515/SPI 或板载 CAN 控制器；边界条件：启用 overlay 与 120Ω 终端；`ip link set can0 up type can bitrate 500000`；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **NanoPi / Orange Pi 排针**：复用/功能为厂商定义 40-pin 或 26-pin 排针；电气与使用约束：与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **调试**（`dmesg -w`、`journalctl -k`、`gpioinfo`、`i2cdetect`）：先确认驱动 probe 成功，再查引脚复用/电源/上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **摄像头/显示接口** 支持 MIPI-CSI / DSI / HDMI（按板卡）；边界条件：排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **BeagleBone P8_14 / P8_16**：复用/功能为 GPIO0_26/27（按 SRM）/ GPIO；电气与使用约束：P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 全局编号**（Linux 旧 sysfs 编号 vs libgpiod chip+offset）：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Jetson pinmux** 支持 `jetson-io.py` / device tree overlay 配置；边界条件：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Jetson Orin Nano 40-pin**：复用/功能为与树莓派兼容的 40-pin 物理排布（3.3V 逻辑）；电气与使用约束：载板不同引脚映射可能不同；用 `Jetson.GPIO` 或 `gpioinfo` 查；不要直接套 Pi overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| NanoPi / Orange Pi 排针 | 厂商定义 26-pin/40-pin 排针与 GPIO 编号 | 与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 启动介质 | microSD / eMMC / NVMe / SPI Flash | 刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V） | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| PWM / CAN | PWM sysfs/cdev；CAN 需 MCP2515/SPI 或板载 CAN 控制器 | 启用 overlay 与 120Ω 终端；'ip link set can0 up type can bitrate 500000' | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| NanoPi / Orange Pi 排针 | 厂商定义 40-pin 或 26-pin 排针 | 与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 调试 | 'dmesg -w'、'journalctl -k'、'gpioinfo'、'i2cdetect' | 先确认驱动 probe 成功，再查引脚复用/电源/上拉 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 摄像头/显示接口 | MIPI-CSI / DSI / HDMI（按板卡） | 排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：NanoPi / Orange Pi 排针；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「NanoPi / Orange Pi 排针」问题时，先对照本表确认 Jetson Orin Nano 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认。
- 边界条件：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「NanoPi / Orange Pi 排针」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NanoPi / Orange Pi 排针」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-001](./r01-other-sbc-pinout-001.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-016.md)
