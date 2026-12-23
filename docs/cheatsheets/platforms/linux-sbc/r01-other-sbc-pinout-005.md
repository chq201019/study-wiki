---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin（Jetson Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin；适用 Jetson Orin Nano 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson Orin Nano 40-pin（Jetson Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson Orin Nano 40-pin**：复用/功能为 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；电气与使用约束：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM / CAN**（PWM sysfs/cdev；CAN 需 MCP2515/SPI 或板载 CAN 控制器）：启用 overlay 与 120Ω 终端；`ip link set can0 up type can bitrate 500000`；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 BeagleBone Black；GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；按 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **3.3V 逻辑与电平**：复用/功能为绝大多数板卡 GPIO 3.3V，非 5V 容忍；电气与使用约束：接 5V 传感器/继电器用 MOSFET/电平转换；共地与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone P9_12**（GPIO1_28 = 60（Linux 全局编号）/ GPIO）：BBB 3.3V 逻辑；默认功能由 pinmux 决定，`config-pin P9.12 gpio` 切换；需先安装 universal-io；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **BeagleBone P9_21 / P9_22** 支持 UART2 TX/RX（按 SRM）；边界条件：`config-pin P9.21 uart`；3.3V TTL；调试串口为 UART0 另接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **LicheeRV Dock D1**：复用/功能为 RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板）；电气与使用约束：3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Jetson GPIO09/GPIO12**（40-pin 常用 GPIO/I2C/SPI 复用（按载板 pinmux））：JetPack/L4T 版本影响 pinmux；`jetson-io.py` 配置；3.3V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **USB/HDMI/CSI 接口** 支持 USB-A/USB-C、HDMI、MIPI-CSI/DSI（按板卡）；边界条件：5V USB 外设电流预算；CSI 排线断电插拔；HDMI 热插拔检测；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与散热**：复用/功能为 5V/12V 供电、主动散热（Jetson/RK3588 等）；电气与使用约束：供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚复用冲突**（一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM）：设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 `gpioinfo` 查已占用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **BeagleBone P8_11** 支持 GPIO1_13 = 45 / 可选 PWM/GPIO；边界条件：BBB 复用：`config-pin P8.11 gpio|pwm`；注意 capemgr 与设备树 overlay 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Jetson Orin Nano 40-pin | 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列） | 载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| PWM / CAN | PWM sysfs/cdev；CAN 需 MCP2515/SPI 或板载 CAN 控制器 | 启用 overlay 与 120Ω 终端；'ip link set can0 up type can bitrate 500000' | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 BeagleBone Black；GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；按 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑与电平 | 绝大多数板卡 GPIO 3.3V，非 5V 容忍 | 接 5V 传感器/继电器用 MOSFET/电平转换；共地与去耦 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_12 | GPIO1_28 = 60（Linux 全局编号）/ GPIO | BBB 3.3V 逻辑；默认功能由 pinmux 决定，'config-pin P9.12 gpio' 切换；需先安装 universal-io | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_21 / P9_22 | UART2 TX/RX（按 SRM） | 'config-pin P9.21 uart'；3.3V TTL；调试串口为 UART0 另接 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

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

本页聚焦 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「Jetson Orin Nano 40-pin」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Jetson Orin Nano 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay。
- 边界条件：启用 overlay 与 120Ω 终端；`ip link set can0 up type can bitrate 500000`。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Jetson Orin Nano 40-pin」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-002](./r01-other-sbc-pinout-002.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-006.md)
