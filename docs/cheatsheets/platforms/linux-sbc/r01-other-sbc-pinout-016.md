---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Jetson pinmux（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson pinmux**：复用/功能为 `jetson-io.py` / device tree overlay 配置；电气与使用约束：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **BeagleBone P9_14**（PWM1A / GPIO1_18（按 SRM）/ GPIO）：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Jetson Orin Nano 40-pin** 支持 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；边界条件：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与散热**：复用/功能为 5V/12V 供电、主动散热（Jetson/RK3588 等）；电气与使用约束：供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone P8_14 / P8_16**（GPIO0_26/27（按 SRM）/ GPIO）：P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **NanoPi / Orange Pi 排针** 支持厂商定义 40-pin 或 26-pin 排针；边界条件：与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **3.3V 逻辑与电平**：复用/功能为绝大多数板卡 GPIO 3.3V，非 5V 容忍；电气与使用约束：接 5V 传感器/继电器用 MOSFET/电平转换；共地与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM / CAN**（PWM sysfs/cdev；CAN 需 MCP2515/SPI 或板载 CAN 控制器）：启用 overlay 与 120Ω 终端；`ip link set can0 up type can bitrate 500000`；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Jetson GPIO09/GPIO12**：复用/功能为 40-pin 常用 GPIO/I2C/SPI 复用（按载板 pinmux）；电气与使用约束：JetPack/L4T 版本影响 pinmux；`jetson-io.py` 配置；3.3V 逻辑。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **BeagleBone P9_23 / P9_24** 支持 GPIO1_17 / UART1 TXD（按 SRM）；边界条件：复用配置看 config-pin；用户组/udev 权限；排针丝印与 P9/P8 编号核对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Jetson pinmux | 'jetson-io.py' / device tree overlay 配置 | 载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_14 | PWM1A / GPIO1_18（按 SRM）/ GPIO | 'config-pin P9.14 pwm' 切换功能；3.3V 逻辑；与 capemgr 冲突注意 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson Orin Nano 40-pin | 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列） | 载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电源与散热 | 5V/12V 供电、主动散热（Jetson/RK3588 等） | 供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P8_14 / P8_16 | GPIO0_26/27（按 SRM）/ GPIO | P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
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

阅读顺序建议：先看 12 个核心要点建立 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson「Jetson pinmux」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 BeagleBone Black 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异。
- 边界条件：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Jetson pinmux」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-003](./r01-other-sbc-pinout-003.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-017.md)
