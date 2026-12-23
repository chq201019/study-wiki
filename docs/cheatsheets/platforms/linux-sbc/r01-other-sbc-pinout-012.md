---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 全局编号（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 全局编号；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：GPIO 全局编号（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs 编号 vs libgpiod chip+offset；电气与使用约束：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚复用冲突** 支持一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM；边界条件：设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 `gpioinfo` 查已占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与散热**：复用/功能为 5V/12V 供电、主动散热（Jetson/RK3588 等）；电气与使用约束：供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone P9_21 / P9_22**（UART2 TX/RX（按 SRM））：`config-pin P9.21 uart`；3.3V TTL；调试串口为 UART0 另接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SPI / I2C / UART 设备节点**：复用/功能为 /dev/spidevX.Y、/dev/i2c-X、/dev/ttySX；电气与使用约束：先在设备树启用对应控制器并应用 overlay；用 `ls /dev` 与 `dmesg` 验证。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 BeagleBone Black；GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；按 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Jetson Orin Nano 40-pin** 支持与树莓派兼容的 40-pin 物理排布（3.3V 逻辑）；边界条件：载板不同引脚映射可能不同；用 `Jetson.GPIO` 或 `gpioinfo` 查；不要直接套 Pi overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Jetson Orin Nano 40-pin**：复用/功能为 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；电气与使用约束：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **启动介质** 支持 microSD / eMMC / NVMe / SPI Flash；边界条件：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO 全局编号 | Linux 旧 sysfs 编号 vs libgpiod chip+offset | 现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 引脚复用冲突 | 一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM | 设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 'gpioinfo' 查已占用 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电源与散热 | 5V/12V 供电、主动散热（Jetson/RK3588 等） | 供电不足会导致降频/重启/掉 USB；Jetson 需足够散热与足额电源适配器 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P9_21 / P9_22 | UART2 TX/RX（按 SRM） | 'config-pin P9.21 uart'；3.3V TTL；调试串口为 UART0 另接 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 全局编号；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Orange Pi 5 上落实「GPIO 全局编号」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变。
- 边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 全局编号」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 全局编号」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-017](./r01-other-sbc-pinout-017.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-013.md)
