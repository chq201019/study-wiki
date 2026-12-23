---
title: "RK3568/RK3566/RK3588 引脚映射速查表：引脚分配与 strapping 检查（RK3568/RK3566/RK3588）（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：引脚分配与 strapping 检查（RK3568/RK3566/RK3588）；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 引脚映射速查表：引脚分配与 strapping 检查（RK3568/RK3566/RK3588）（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（RK3568/RK3566/RK3588）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **调试串口 GND**（UART 必须共地）：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO2_A0–GPIO2_A7** 支持 GPIO2 组低 8 位 / UART/SPI（按板卡）；边界条件：不同板卡 40-pin 引出不同；调试 UART2 通常在此组，注意与 root console 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO0_A0–GPIO0_D7**：复用/功能为 GPIO 组 0（bank0，32 脚：A0–A7/B0–B7/C0–C7/D0–D7）；电气与使用约束：Linux 全局编号 = bank*32 + (A=0,B=8,C=16,D=24)+index；3.3V 逻辑，复用查 pinctrl dtsi。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（RK3568/RK3566/RK3588）**（Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1）：记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO4_A0–GPIO4_A7** 支持 GPIO4 组（RK3568 有；RK3588 更多 bank）；边界条件：RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SPI1 / SPI2**：复用/功能为额外 SPI 控制器（按 SoC 与 dts）；电气与使用约束：spidev 节点、CS 数量与 max_speed_hz；片选上拉 10k；长线降频。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **3.3V 逻辑**（所有外露 GPIO 3.3V 逻辑）：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO3_A0–GPIO3_A7** 支持 GPIO3 组 / 外设/电源控制（按板卡）；边界条件：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（RK3568/RK3566/RK3588）**：复用/功能为 GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **eMMC / SPI NOR**（启动顺序与 bootloader 介质）：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO1_A0–GPIO1_D7** 支持 GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用）；边界条件：例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（RK3568/RK3566/RK3588） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 调试串口 GND | UART 必须共地 | 仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO2_A0–GPIO2_A7 | GPIO2 组低 8 位 / UART/SPI（按板卡） | 不同板卡 40-pin 引出不同；调试 UART2 通常在此组，注意与 root console 冲突 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO0_A0–GPIO0_D7 | GPIO 组 0（bank0，32 脚：A0–A7/B0–B7/C0–C7/D0–D7） | Linux 全局编号 = bank*32 + (A=0,B=8,C=16,D=24)+index；3.3V 逻辑，复用查 pinctrl dtsi | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（RK3568/RK3566/RK3588） | Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1 | 记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO4_A0–GPIO4_A7 | GPIO4 组（RK3568 有；RK3588 更多 bank） | RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：引脚分配与 strapping 检查（RK3568/RK3566/RK3588）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RK3568/RK3566/RK3588「引脚分配与 strapping 检查（RK3568/RK3566/RK3588）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Firefly ITX-3568JQ 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（RK3568/RK3566/RK3588）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（RK3568/RK3566/RK3588）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-010](./r01-rockchip-pinout-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM/存储占用（RK](./r01-rockchip-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：3.3V 逻辑（Radxa Rock](./r01-rockchip-pinout-013.md)
