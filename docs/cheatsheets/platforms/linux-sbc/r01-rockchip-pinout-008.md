---
title: "RK3568/RK3566/RK3588 引脚映射速查表：UART3 / UART5（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：UART3 / UART5；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 引脚映射速查表：UART3 / UART5（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART3 / UART5**：复用/功能为扩展串口（GPIO 复用，按 dts）；电气与使用约束：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **I2C1_SDA / SCL**（I2C1 总线（GPIO0_B4/GPIO0_B3 等，按 pinctrl））：需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UART2_TX / RX** 支持调试串口（通常 /dev/ttyS2，1500000 或 115200 8N1，按板卡）；边界条件：USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与去耦（RK3568/RK3566/RK3588）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO0_A0–GPIO0_D7**（GPIO 组 0（bank0，32 脚：A0–A7/B0–B7/C0–C7/D0–D7））：Linux 全局编号 = bank*32 + (A=0,B=8,C=16,D=24)+index；3.3V 逻辑，复用查 pinctrl dtsi；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO 电源域** 支持各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡）；边界条件：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **调试串口 GND**：复用/功能为 UART 必须共地；电气与使用约束：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO3_A0–GPIO3_D7**（GPIO 组 3（bank3，外设/电源控制按板卡））：不同板卡引出不同；40-pin 排针引脚用 `gpiofind` 或设备树 label 查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO3_A0–GPIO3_A7** 支持 GPIO3 组 / 外设/电源控制（按板卡）；边界条件：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **eMMC / SPI NOR**：复用/功能为启动顺序与 bootloader 介质；电气与使用约束：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（RK3568/RK3566/RK3588）**（RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **引脚分配与 strapping 检查（RK3568/RK3566/RK3588）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| UART3 / UART5 | 扩展串口（GPIO 复用，按 dts） | 启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| I2C1_SDA / SCL | I2C1 总线（GPIO0_B4/GPIO0_B3 等，按 pinctrl） | 需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| UART2_TX / RX | 调试串口（通常 /dev/ttyS2，1500000 或 115200 8N1，按板卡） | USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（RK3568/RK3566/RK3588） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO0_A0–GPIO0_D7 | GPIO 组 0（bank0，32 脚：A0–A7/B0–B7/C0–C7/D0–D7） | Linux 全局编号 = bank*32 + (A=0,B=8,C=16,D=24)+index；3.3V 逻辑，复用查 pinctrl dtsi | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO 电源域 | 各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡） | 电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：UART3 / UART5；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Firefly ITX-3568JQ 上落实「UART3 / UART5」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分。
- 边界条件：需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「UART3 / UART5」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART3 / UART5」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-002](./r01-rockchip-pinout-002.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR（Rock](./r01-rockchip-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：PWM0–PWMx（Radxa Roc](./r01-rockchip-pinout-009.md)
