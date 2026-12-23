---
title: "RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SARADC_IN0–INx**：复用/功能为 RK3568 内置 12-bit SARADC（按键/电压检测）；电气与使用约束：输入范围通常 0–1.8V（按 datasheet），3.3V 信号需分压；仅部分通道引出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **串口/总线默认引脚（RK3568/RK3566/RK3588）**（UART TX=GPIO2_B5（UART2_TX）、RX=GPIO2_B6（UART2_RX）；I2C SDA=GPIO0_B4（I2C1_SDA，按板卡 pinmux）、SCL=GPIO0_B3（I2C1_SCL，按板卡 pinmux）；SPI MOSI=GPIO1_C2（SPI0_MOSI）、SCK=GPIO1_C3（SPI0_CLK））：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **I2C2_SDA / I2C2_SCL** 支持 I2C2 控制器（pinctrl 可映射多组引脚）；边界条件：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO1_A0–GPIO1_D7**：复用/功能为 GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用）；电气与使用约束：例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚分配与 strapping 检查（RK3568/RK3566/RK3588）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO0_A0–GPIO0_D7** 支持 GPIO 组 0（bank0，32 脚：A0–A7/B0–B7/C0–C7/D0–D7）；边界条件：Linux 全局编号 = bank*32 + (A=0,B=8,C=16,D=24)+index；3.3V 逻辑，复用查 pinctrl dtsi；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO4_A0–GPIO4_A7**：复用/功能为 GPIO4 组（RK3568 有；RK3588 更多 bank）；电气与使用约束：RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（RK3568/RK3566/RK3588）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电气与驱动能力（RK3568/RK3566/RK3588）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **40-pin 排针**：复用/功能为 Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同；电气与使用约束：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电源与复位**（12V DC / USB-C PD（按板卡）；RESET/Recovery 按键）：供电不足会导致掉盘/重启；RK3588 峰值电流大，使用足额电源/PD；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO3_A0–GPIO3_A7** 支持 GPIO3 组 / 外设/电源控制（按板卡）；边界条件：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| SARADC_IN0–INx | RK3568 内置 12-bit SARADC（按键/电压检测） | 输入范围通常 0–1.8V（按 datasheet），3.3V 信号需分压；仅部分通道引出 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（RK3568/RK3566/RK3588） | UART TX=GPIO2_B5（UART2_TX）、RX=GPIO2_B6（UART2_RX）；I2C SDA=GPIO0_B4（I2C1_SDA，按板卡 pinmux）、SCL=GPIO0_B3（I2C1_SCL，按板卡 pinmux）；SPI MOSI=GPIO1_C2（SPI0_MOSI）、SCK=GPIO1_C3（SPI0_CLK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| I2C2_SDA / I2C2_SCL | I2C2 控制器（pinctrl 可映射多组引脚） | 设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO1_A0–GPIO1_D7 | GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用） | 例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（RK3568/RK3566/RK3588） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO0_A0–GPIO0_D7 | GPIO 组 0（bank0，32 脚：A0–A7/B0–B7/C0–C7/D0–D7） | Linux 全局编号 = bank*32 + (A=0,B=8,C=16,D=24)+index；3.3V 逻辑，复用查 pinctrl dtsi | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SARADC_IN0–INx；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RK3568/RK3566/RK3588 的「SARADC_IN0–INx」往往牵涉时钟、复用与电平三处约束，Radxa Rock 3A (RK3568) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：输入范围通常 0–1.8V（按 datasheet），3.3V 信号需分压；仅部分通道引出。
- 边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「SARADC_IN0–INx」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SARADC_IN0–INx」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-020](./r01-rockchip-pinout-020.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：GPIO3_A0–GPIO3_A7（F](./r01-rockchip-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：40-pin 排针（Orange Pi](./r01-rockchip-pinout-006.md)
