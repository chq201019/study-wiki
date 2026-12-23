---
title: "RK3568/RK3566/RK3588 引脚映射速查表：GPIO3_A0–GPIO3_A7（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：GPIO3_A0–GPIO3_A7；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Firefly ITX-3568JQ / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：GPIO3_A0–GPIO3_A7（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO3_A0–GPIO3_A7**：复用/功能为 GPIO3 组 / 外设/电源控制（按板卡）；电气与使用约束：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **40-pin 排针**（Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同）：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **3.3V 逻辑** 支持所有外露 GPIO 3.3V 逻辑；边界条件：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO4_A0–GPIO4_A7**：复用/功能为 GPIO4 组（RK3568 有；RK3588 更多 bank）；电气与使用约束：RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO1_A0–GPIO1_D7**（GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用））：例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **eMMC/SD 启动引脚** 支持 eMMC/SD 控制器专用引脚（非 40-pin 通用 IO）；边界条件：启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）**：复用/功能为 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **UART2_TX / RX**（调试串口（通常 /dev/ttyS2，1500000 或 115200 8N1，按板卡））：USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **调试串口 GND** 支持 UART 必须共地；边界条件：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SARADC_IN0–INx**：复用/功能为 RK3568 内置 12-bit SARADC（按键/电压检测）；电气与使用约束：输入范围通常 0–1.8V（按 datasheet），3.3V 信号需分压；仅部分通道引出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 电源域**（各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡））：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **系统信息** 支持 `cat /proc/device-tree/model`、`dmesg | grep pinctrl`；边界条件：确认板卡 model 与 dts 对应；Rockchip 内核版本差异影响 gpio 编号/驱动绑定；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO3_A0–GPIO3_A7 | GPIO3 组 / 外设/电源控制（按板卡） | 部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 40-pin 排针 | Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同 | 不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 '/sys/kernel/debug/pinctrl' 核对 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑 | 所有外露 GPIO 3.3V 逻辑 | 非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO4_A0–GPIO4_A7 | GPIO4 组（RK3568 有；RK3588 更多 bank） | RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO1_A0–GPIO1_D7 | GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用） | 例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| eMMC/SD 启动引脚 | eMMC/SD 控制器专用引脚（非 40-pin 通用 IO） | 启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO3_A0–GPIO3_A7；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RK3568/RK3566/RK3588「GPIO3_A0–GPIO3_A7」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Firefly ITX-3568JQ 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求。
- 边界条件：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「GPIO3_A0–GPIO3_A7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO3_A0–GPIO3_A7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-018](./r01-rockchip-pinout-018.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：GPIO 电源域（Rock 5B (R](./r01-rockchip-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx（Radx](./r01-rockchip-pinout-005.md)
