---
title: "RK3568/RK3566/RK3588 引脚映射速查表：PWM0–PWMx（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：PWM0–PWMx；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：PWM0–PWMx（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM0–PWMx**：复用/功能为 PWM 通道（GPIO0_C0 等，按 SoC 与 dts）；电气与使用约束：需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **调试串口 GND**（UART 必须共地）：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO1_A0–GPIO1_A7** 支持 GPIO1 组低 8 位 / 外设复用（按 pinctrl）；边界条件：3.3V 逻辑；RK3568 bank1 常用作 I2C/SPI/UART 复用；复用需在设备树 pinctrl 配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（RK3568/RK3566/RK3588）**：复用/功能为 RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（RK3568/RK3566/RK3588）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（RK3568/RK3566/RK3588）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（RK3568/RK3566/RK3588）**：复用/功能为 Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1；电气与使用约束：记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电源与复位**（12V DC / USB-C PD（按板卡）；RESET/Recovery 按键）：供电不足会导致掉盘/重启；RK3588 峰值电流大，使用足额电源/PD；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **UART3 / UART5** 支持扩展串口（GPIO 复用，按 dts）；边界条件：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM1–PWMx**：复用/功能为 PWM 通道（RK3568 多路 PWM，按 dts 映射）；电气与使用约束：需启用 pwm 节点与 pinctrl；sysfs/PWM cdev 接口按内核版本；占空比单位 ns。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO3_A0–GPIO3_D7**（GPIO 组 3（bank3，外设/电源控制按板卡））：不同板卡引出不同；40-pin 排针引脚用 `gpiofind` 或设备树 label 查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（RK3568/RK3566/RK3588）** 支持 GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PWM0–PWMx | PWM 通道（GPIO0_C0 等，按 SoC 与 dts） | 需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 调试串口 GND | UART 必须共地 | 仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO1_A0–GPIO1_A7 | GPIO1 组低 8 位 / 外设复用（按 pinctrl） | 3.3V 逻辑；RK3568 bank1 常用作 I2C/SPI/UART 复用；复用需在设备树 pinctrl 配置 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（RK3568/RK3566/RK3588） | RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（RK3568/RK3566/RK3588） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（RK3568/RK3566/RK3588） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PWM0–PWMx；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 RK3568/RK3566/RK3588 的「PWM0–PWMx」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Radxa Rock 3A (RK3568) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本。
- 边界条件：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「PWM0–PWMx」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM0–PWMx」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-004](./r01-rockchip-pinout-004.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：UART3 / UART5（Firef](./r01-rockchip-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK356](./r01-rockchip-pinout-010.md)
