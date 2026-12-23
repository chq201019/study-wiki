---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P8_14 / P8_16（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P8_14 / P8_16；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi 5 / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P8_14 / P8_16（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BeagleBone P8_14 / P8_16**：复用/功能为 GPIO0_26/27（按 SRM）/ GPIO；电气与使用约束：P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **BeagleBone P9_14**（PWM1A / GPIO1_18（按 SRM）/ GPIO）：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **启动介质** 支持 microSD / eMMC / NVMe / SPI Flash；边界条件：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **BeagleBone P8_12**：复用/功能为 GPIO1_12 = 44 / GPIO（P8 header）；电气与使用约束：BBB 3.3V 逻辑；`config-pin P8.12 gpio`；GPIO 全局编号 = bank*32+pin。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone P9_23 / P9_24**（GPIO1_17 / UART1 TXD（按 SRM））：复用配置看 config-pin；用户组/udev 权限；排针丝印与 P9/P8 编号核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **BeagleBone P9_21 / P9_22** 支持 UART2 TX/RX（按 SRM）；边界条件：`config-pin P9.21 uart`；3.3V TTL；调试串口为 UART0 另接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Jetson pinmux**：复用/功能为 `jetson-io.py` / device tree overlay 配置；电气与使用约束：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BeagleBone ADC P9_39–P9_33**：复用/功能为 AIN0–AIN7（IIO ADC，1.8V 最大输入）；电气与使用约束：模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Jetson UART/I2C**（40-pin UART1/I2C2 等（按载板））：需 pinmux 选择对应功能；串口 console 在载板调试口；USB-TTL 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电源与去耦（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| BeagleBone P8_14 / P8_16 | GPIO0_26/27（按 SRM）/ GPIO | P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_14 | PWM1A / GPIO1_18（按 SRM）/ GPIO | 'config-pin P9.14 pwm' 切换功能；3.3V 逻辑；与 capemgr 冲突注意 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 启动介质 | microSD / eMMC / NVMe / SPI Flash | 刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V） | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P8_12 | GPIO1_12 = 44 / GPIO（P8 header） | BBB 3.3V 逻辑；'config-pin P8.12 gpio'；GPIO 全局编号 = bank*32+pin | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_23 / P9_24 | GPIO1_17 / UART1 TXD（按 SRM） | 复用配置看 config-pin；用户组/udev 权限；排针丝印与 P9/P8 编号核对 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_21 / P9_22 | UART2 TX/RX（按 SRM） | 'config-pin P9.21 uart'；3.3V TTL；调试串口为 UART0 另接 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：BeagleBone P8_14 / P8_16；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「BeagleBone P8_14 / P8_16」核对：先确认供电/共地与 Orange Pi 5 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突。
- 边界条件：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「BeagleBone P8_14 / P8_16」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BeagleBone P8_14 / P8_16」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-018](./r01-other-sbc-pinout-018.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-003.md)
