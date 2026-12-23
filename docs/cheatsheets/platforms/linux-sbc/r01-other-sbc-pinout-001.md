---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源/复位/按键**：复用/功能为 DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择；电气与使用约束：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（VDD/GND/VDDA/IO 电压域与去耦）：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **3.3V 逻辑与电平** 支持绝大多数板卡 GPIO 3.3V，非 5V 容忍；边界条件：接 5V 传感器/继电器用 MOSFET/电平转换；共地与去耦；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与散热**：复用/功能为 5V/12V 供电、主动散热（Jetson/RK3588 等）；电气与使用约束：供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Jetson pinmux**（`jetson-io.py` / device tree overlay 配置）：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **LicheeRV Dock D1** 支持 RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板）；边界条件：3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs 编号 vs libgpiod chip+offset；电气与使用约束：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **SSH / 串口**（默认用户名/密码或串口 console 按厂商文档）：首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Jetson Orin Nano 40-pin** 支持 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；边界条件：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **NanoPi / Orange Pi 排针**：复用/功能为厂商定义 40-pin 或 26-pin 排针；电气与使用约束：与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **USB/HDMI/CSI 接口**（USB-A/USB-C、HDMI、MIPI-CSI/DSI（按板卡））：5V USB 外设电流预算；CSI 排线断电插拔；HDMI 热插拔检测；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **NanoPi / Orange Pi 排针** 支持厂商定义 26-pin/40-pin 排针与 GPIO 编号；边界条件：与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源/复位/按键 | DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择 | 供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑与电平 | 绝大多数板卡 GPIO 3.3V，非 5V 容忍 | 接 5V 传感器/继电器用 MOSFET/电平转换；共地与去耦 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电源与散热 | 5V/12V 供电、主动散热（Jetson/RK3588 等） | 供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson pinmux | 'jetson-io.py' / device tree overlay 配置 | 载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| LicheeRV Dock D1 | RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板） | 3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：电源/复位/按键；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「电源/复位/按键」往往牵涉时钟、复用与电平三处约束，BeagleBone Black 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像。
- 边界条件：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「电源/复位/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源/复位/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-016](./r01-other-sbc-pinout-016.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-002.md)
