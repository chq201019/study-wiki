---
title: "RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **eMMC / SPI NOR**：复用/功能为启动顺序与 bootloader 介质；电气与使用约束：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **USB OTG / Maskrom**（RK3568/RK3588 Maskrom 模式（按住 recovery 上电））：rkdeveloptool 需 USB 连接与 udev 权限；Loader/镜像与板卡 DDR 配置需匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **eMMC/SD 启动引脚** 支持 eMMC/SD 控制器专用引脚（非 40-pin 通用 IO）；边界条件：启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与复位**：复用/功能为 12V DC / USB-C PD（按板卡）；RESET/Recovery 按键；电气与使用约束：供电不足会导致掉盘/重启；RK3588 峰值电流大，使用足额电源/PD。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电气与驱动能力（RK3568/RK3566/RK3588）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **SPI0** 支持 SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts）；边界条件：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **40-pin 排针**：复用/功能为 Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同；电气与使用约束：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（RK3568/RK3566/RK3588）**（GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO3_A0–GPIO3_D7** 支持 GPIO 组 3（bank3，外设/电源控制按板卡）；边界条件：不同板卡引出不同；40-pin 排针引脚用 `gpiofind` 或设备树 label 查；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **UART3 / UART5**：复用/功能为扩展串口（GPIO 复用，按 dts）；电气与使用约束：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO1_A0–GPIO1_A7**（GPIO1 组低 8 位 / 外设复用（按 pinctrl））：3.3V 逻辑；RK3568 bank1 常用作 I2C/SPI/UART 复用；复用需在设备树 pinctrl 配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO4_A0–GPIO4_D7（按型号）** 支持 GPIO 组 4（RK3568 有 GPIO0–GPIO4；RK3588 GPIO 更多）；边界条件：RK3588 引脚域/电压域更多，注意 1.8V/3.3V 电源域与 IO 电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| eMMC / SPI NOR | 启动顺序与 bootloader 介质 | 刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| USB OTG / Maskrom | RK3568/RK3588 Maskrom 模式（按住 recovery 上电） | rkdeveloptool 需 USB 连接与 udev 权限；Loader/镜像与板卡 DDR 配置需匹配 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| eMMC/SD 启动引脚 | eMMC/SD 控制器专用引脚（非 40-pin 通用 IO） | 启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 电源与复位 | 12V DC / USB-C PD（按板卡）；RESET/Recovery 按键 | 供电不足会导致掉盘/重启；RK3588 峰值电流大，使用足额电源/PD | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（RK3568/RK3566/RK3588） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| SPI0 | SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts） | 启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：eMMC / SPI NOR；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 RK3568/RK3566/RK3588 的「eMMC / SPI NOR」检查单：硬件上先查 Rock 5B (RK3588) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖。
- 边界条件：rkdeveloptool 需 USB 连接与 udev 权限；Loader/镜像与板卡 DDR 配置需匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「eMMC / SPI NOR」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「eMMC / SPI NOR」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rockchip-pinout-024](./r01-rockchip-pinout-024.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：40-pin 排针（Orange Pi](./r01-rockchip-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：UART3 / UART5（Firef](./r01-rockchip-pinout-008.md)
