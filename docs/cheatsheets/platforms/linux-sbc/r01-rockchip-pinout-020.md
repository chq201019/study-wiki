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
2. **GPIO1_A0–GPIO1_A7**（GPIO1 组低 8 位 / 外设复用（按 pinctrl））：3.3V 逻辑；RK3568 bank1 常用作 I2C/SPI/UART 复用；复用需在设备树 pinctrl 配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **I2C2_SDA / I2C2_SCL** 支持 I2C2 控制器（pinctrl 可映射多组引脚）；边界条件：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SPI0**：复用/功能为 SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts）；电气与使用约束：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **I2C1_SDA / SCL**（I2C1 总线（GPIO0_B4/GPIO0_B3 等，按 pinctrl））：需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO2_A0–GPIO2_D7** 支持 GPIO 组 2（bank2，UART/SPI/调试串口）；边界条件：调试 UART2 常用 GPIO2_B5/B6 等，具体以板卡 dts 为准；不要与 root console 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（RK3568/RK3566/RK3588）**：复用/功能为 Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1；电气与使用约束：记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（RK3568/RK3566/RK3588）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（RK3568/RK3566/RK3588）** 支持 GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与复位**：复用/功能为 12V DC / USB-C PD（按板卡）；RESET/Recovery 按键；电气与使用约束：供电不足会导致掉盘/重启；RK3588 峰值电流大，使用足额电源/PD。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **eMMC / SPI NOR**（启动顺序与 bootloader 介质）：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（RK3568/RK3566/RK3588）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（RK3568/RK3566/RK3588） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO1_A0–GPIO1_A7 | GPIO1 组低 8 位 / 外设复用（按 pinctrl） | 3.3V 逻辑；RK3568 bank1 常用作 I2C/SPI/UART 复用；复用需在设备树 pinctrl 配置 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| I2C2_SDA / I2C2_SCL | I2C2 控制器（pinctrl 可映射多组引脚） | 设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| SPI0 | SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts） | 启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| I2C1_SDA / SCL | I2C1 总线（GPIO0_B4/GPIO0_B3 等，按 pinctrl） | 需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO2_A0–GPIO2_D7 | GPIO 组 2（bank2，UART/SPI/调试串口） | 调试 UART2 常用 GPIO2_B5/B6 等，具体以板卡 dts 为准；不要与 root console 冲突 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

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
- 边界条件：3.3V 逻辑；RK3568 bank1 常用作 I2C/SPI/UART 复用；复用需在设备树 pinctrl 配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（RK3568/RK3566/RK3588）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-rockchip-pinout-003](./r01-rockchip-pinout-003.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：SARADC_IN0–INx（Rock](./r01-rockchip-pinout-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：GPIO1_A0–GPIO1_D7（R](./r01-rockchip-pinout-021.md)
