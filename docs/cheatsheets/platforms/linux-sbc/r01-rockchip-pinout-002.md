---
title: "RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK3566/RK3588）（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK3566/RK3588）；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK3566/RK3588）（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（RK3568/RK3566/RK3588）**：复用/功能为 GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（RK3568/RK3566/RK3588）**（VDD/GND/VDDA/IO 电压域与去耦）：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO3_A0–GPIO3_A7** 支持 GPIO3 组 / 外设/电源控制（按板卡）；边界条件：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SARADC_IN0–INx**：复用/功能为 RK3568 内置 12-bit SARADC（按键/电压检测）；电气与使用约束：输入范围通常 0–1.8V（按 datasheet），3.3V 信号需分压；仅部分通道引出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO 电源域**（各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡））：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **3.3V 逻辑** 支持所有外露 GPIO 3.3V 逻辑；边界条件：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC**：复用/功能为 RK3568 内置 SARADC（按键/电压检测，按板卡）或外接 I2C ADC；电气与使用约束：内部 ADC 输入范围通常 0–1.8V（按 SoC datasheet），外接 3.3V 信号需分压；确认通道节点。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **40-pin 排针**（Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同）：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM0–PWMx** 支持 PWM 通道（GPIO0_C0 等，按 SoC 与 dts）；边界条件：需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO3_A0–GPIO3_D7**：复用/功能为 GPIO 组 3（bank3，外设/电源控制按板卡）；电气与使用约束：不同板卡引出不同；40-pin 排针引脚用 `gpiofind` 或设备树 label 查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO2_A0–GPIO2_D7**（GPIO 组 2（bank2，UART/SPI/调试串口））：调试 UART2 常用 GPIO2_B5/B6 等，具体以板卡 dts 为准；不要与 root console 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **SPI0** 支持 SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts）；边界条件：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（RK3568/RK3566/RK3588） | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（RK3568/RK3566/RK3588） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO3_A0–GPIO3_A7 | GPIO3 组 / 外设/电源控制（按板卡） | 部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| SARADC_IN0–INx | RK3568 内置 12-bit SARADC（按键/电压检测） | 输入范围通常 0–1.8V（按 datasheet），3.3V 信号需分压；仅部分通道引出 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO 电源域 | 各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡） | 电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑 | 所有外露 GPIO 3.3V 逻辑 | 非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：低功耗/唤醒（RK3568/RK3566/RK3588）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 RK3568/RK3566/RK3588 项目评审时，可按「低功耗/唤醒（RK3568/RK3566/RK3588）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Orange Pi 3B (RK3566) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（RK3568/RK3566/RK3588）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（RK3568/RK3566/RK3588）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-014](./r01-rockchip-pinout-014.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：PWM/定时器资源（RK3568/RK](./r01-rockchip-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：GPIO 电源域（Rock 5B (R](./r01-rockchip-pinout-003.md)
