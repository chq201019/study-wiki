---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：启动介质（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：启动介质；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：启动介质（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **启动介质**：复用/功能为 microSD / eMMC / NVMe / SPI Flash；电气与使用约束：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **NanoPi / Orange Pi 排针** 支持厂商定义 40-pin 或 26-pin 排针；边界条件：与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**：复用/功能为 GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Jetson pinmux** 支持 `jetson-io.py` / device tree overlay 配置；边界条件：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **BeagleBone I2C/UART/SPI**：复用/功能为 P9_19/P9_20 I2C、P9_24/P9_26 UART1、P9_28–P9_31 SPI1；电气与使用约束：复用密集；使用 `config-pin -q` 查当前功能；同一引脚不能同时给多个外设。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **USB/HDMI/CSI 接口**（USB-A/USB-C、HDMI、MIPI-CSI/DSI（按板卡））：5V USB 外设电流预算；CSI 排线断电插拔；HDMI 热插拔检测；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚分配与 strapping 检查（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 BeagleBone Black；GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；按 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SPI / I2C / UART 设备节点**：复用/功能为 /dev/spidevX.Y、/dev/i2c-X、/dev/ttySX；电气与使用约束：先在设备树启用对应控制器并应用 overlay；用 `ls /dev` 与 `dmesg` 验证。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电源/复位/按键**（DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择）：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **下载与调试接口（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 microSD / eMMC / UART / UART console / SSH；边界条件：记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 下载/调试引脚、电平与工具链（Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jet）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 启动介质 | microSD / eMMC / NVMe / SPI Flash | 刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V） | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| NanoPi / Orange Pi 排针 | 厂商定义 40-pin 或 26-pin 排针 | 与树莓派物理兼容 ≠ 电气/复用兼容；查厂商 pinout 与 dts | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson pinmux | 'jetson-io.py' / device tree overlay 配置 | 载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：启动介质；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「启动介质」检查单：硬件上先查 BeagleBone Black 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「启动介质」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「启动介质」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-015](./r01-other-sbc-pinout-015.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-012.md)
