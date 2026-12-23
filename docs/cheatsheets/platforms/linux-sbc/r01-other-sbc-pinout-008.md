---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson pinmux**：复用/功能为 `jetson-io.py` / device tree overlay 配置；电气与使用约束：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **NanoPi / Orange Pi 排针**（厂商定义 26-pin/40-pin 排针与 GPIO 编号）：与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **BeagleBone ADC P9_39–P9_33** 支持 AIN0–AIN7（IIO ADC，1.8V 最大输入）；边界条件：模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Jetson Orin Nano 40-pin**：复用/功能为与树莓派兼容的 40-pin 物理排布（3.3V 逻辑）；电气与使用约束：载板不同引脚映射可能不同；用 `Jetson.GPIO` 或 `gpioinfo` 查；不要直接套 Pi overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **LicheeRV Dock (D1)**（RISC-V D1，40-pin GPIO / UART / I2C（按载板））：3.3V 逻辑；Tina Linux/OpenWrt 设备树与主线 Linux 引脚命名可能不同；核对板卡文档；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **NanoPi / Orange Pi 排针** 支持厂商定义 40-pin 或 26-pin 排针；边界条件：与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **BeagleBone P9_12**：复用/功能为 GPIO1_28 = 60（Linux 全局编号）/ GPIO；电气与使用约束：BBB 3.3V 逻辑；默认功能由 pinmux 决定，`config-pin P9.12 gpio` 切换；需先安装 universal-io。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（microSD / eMMC / UART / UART console / SSH）：记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 下载/调试引脚、电平与工具链（Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jet）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚分配与 strapping 检查（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 BeagleBone Black；GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；按 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Jetson GPIO09/GPIO12**：复用/功能为 40-pin 常用 GPIO/I2C/SPI 复用（按载板 pinmux）；电气与使用约束：JetPack/L4T 版本影响 pinmux；`jetson-io.py` 配置；3.3V 逻辑。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 全局编号**（Linux 旧 sysfs 编号 vs libgpiod chip+offset）：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **BeagleBone P8_11** 支持 GPIO1_13 = 45 / 可选 PWM/GPIO；边界条件：BBB 复用：`config-pin P8.11 gpio|pwm`；注意 capemgr 与设备树 overlay 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Jetson pinmux | 'jetson-io.py' / device tree overlay 配置 | 载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| NanoPi / Orange Pi 排针 | 厂商定义 26-pin/40-pin 排针与 GPIO 编号 | 与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC P9_39–P9_33 | AIN0–AIN7（IIO ADC，1.8V 最大输入） | 模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson Orin Nano 40-pin | 与树莓派兼容的 40-pin 物理排布（3.3V 逻辑） | 载板不同引脚映射可能不同；用 'Jetson.GPIO' 或 'gpioinfo' 查；不要直接套 Pi overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| LicheeRV Dock (D1) | RISC-V D1，40-pin GPIO / UART / I2C（按载板） | 3.3V 逻辑；Tina Linux/OpenWrt 设备树与主线 Linux 引脚命名可能不同；核对板卡文档 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| NanoPi / Orange Pi 排针 | 厂商定义 40-pin 或 26-pin 排针 | 与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Jetson pinmux；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson「Jetson pinmux」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 NanoPi R5S 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异。
- 边界条件：与树莓派物理兼容不等于复用兼容；查厂商 pinout 与 dts，先 gpioinfo 确认。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「Jetson pinmux」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Jetson pinmux」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-009](./r01-other-sbc-pinout-009.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-009.md)
