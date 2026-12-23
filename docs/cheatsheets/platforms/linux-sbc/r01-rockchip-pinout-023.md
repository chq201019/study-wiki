---
title: "RK3568/RK3566/RK3588 引脚映射速查表：I2C2_SDA / I2C2_SCL（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：I2C2_SDA / I2C2_SCL；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 引脚映射速查表：I2C2_SDA / I2C2_SCL（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C2_SDA / I2C2_SCL**：复用/功能为 I2C2 控制器（pinctrl 可映射多组引脚）；电气与使用约束：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **3.3V 逻辑**（所有外露 GPIO 3.3V 逻辑）：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO2_A0–GPIO2_A7** 支持 GPIO2 组低 8 位 / UART/SPI（按板卡）；边界条件：不同板卡 40-pin 引出不同；调试 UART2 通常在此组，注意与 root console 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO4_A0–GPIO4_A7**：复用/功能为 GPIO4 组（RK3568 有；RK3588 更多 bank）；电气与使用约束：RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **eMMC / SPI NOR**（启动顺序与 bootloader 介质）：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）** 支持 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC**：复用/功能为 RK3568 内置 SARADC（按键/电压检测，按板卡）或外接 I2C ADC；电气与使用约束：内部 ADC 输入范围通常 0–1.8V（按 SoC datasheet），外接 3.3V 信号需分压；确认通道节点。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **SPI0**（SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts））：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO 电源域** 支持各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡）；边界条件：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（RK3568/RK3566/RK3588）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO2_A0–GPIO2_D7**（GPIO 组 2（bank2，UART/SPI/调试串口））：调试 UART2 常用 GPIO2_B5/B6 等，具体以板卡 dts 为准；不要与 root console 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **串口/总线默认引脚（RK3568/RK3566/RK3588）** 支持 UART TX=GPIO2_B5（UART2_TX）、RX=GPIO2_B6（UART2_RX）；I2C SDA=GPIO0_B4（I2C1_SDA，按板卡 pinmux）、SCL=GPIO0_B3（I2C1_SCL，按板卡 pinmux）；SPI MOSI=GPIO1_C2（SPI0_MOSI）、SCK=GPIO1_C3（SPI0_CLK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| I2C2_SDA / I2C2_SCL | I2C2 控制器（pinctrl 可映射多组引脚） | 设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑 | 所有外露 GPIO 3.3V 逻辑 | 非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO2_A0–GPIO2_A7 | GPIO2 组低 8 位 / UART/SPI（按板卡） | 不同板卡 40-pin 引出不同；调试 UART2 通常在此组，注意与 root console 冲突 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO4_A0–GPIO4_A7 | GPIO4 组（RK3568 有；RK3588 更多 bank） | RK3588 电压域/封装差异大，必须按 SoC TRM 与板卡 dts 核对 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| eMMC / SPI NOR | 启动顺序与 bootloader 介质 | 刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（RK3568/RK3566/RK3588） | 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：I2C2_SDA / I2C2_SCL；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 RK3568/RK3566/RK3588 的「I2C2_SDA / I2C2_SCL」检查单：硬件上先查 Rock 5B (RK3588) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查。
- 边界条件：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「I2C2_SDA / I2C2_SCL」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C2_SDA / I2C2_SCL」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-009](./r01-rockchip-pinout-009.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：ADC/模拟输入（RK3568/RK3](./r01-rockchip-pinout-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：电源与复位（Firefly ITX-3](./r01-rockchip-pinout-024.md)
