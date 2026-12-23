---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Jetson Orin Nano 40-pin** 支持 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；边界条件：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**：复用/功能为 Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone I2C/UART/SPI**（P9_19/P9_20 I2C、P9_24/P9_26 UART1、P9_28–P9_31 SPI1）：复用密集；使用 `config-pin -q` 查当前功能；同一引脚不能同时给多个外设；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SSH / 串口**：复用/功能为默认用户名/密码或串口 console 按厂商文档；电气与使用约束：首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 BeagleBone Black；GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；按 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BeagleBone P9_14**：复用/功能为 PWM1A / GPIO1_18（按 SRM）/ GPIO；电气与使用约束：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **3.3V 逻辑与电平**（绝大多数板卡 GPIO 3.3V，非 5V 容忍）：接 5V 传感器/继电器用 MOSFET/电平转换；共地与去耦；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **启动介质** 支持 microSD / eMMC / NVMe / SPI Flash；边界条件：刷机前备份重要数据；区分板卡型号与镜像（ARM64 vs RISC-V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson Orin Nano 40-pin | 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列） | 载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone I2C/UART/SPI | P9_19/P9_20 I2C、P9_24/P9_26 UART1、P9_28–P9_31 SPI1 | 复用密集；使用 'config-pin -q' 查当前功能；同一引脚不能同时给多个外设 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）」检查单：硬件上先查 NanoPi R5S 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-020](./r01-other-sbc-pinout-020.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-004.md)
