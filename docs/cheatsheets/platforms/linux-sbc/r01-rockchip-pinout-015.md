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
2. **I2C2_SDA / I2C2_SCL**（I2C2 控制器（pinctrl 可映射多组引脚））：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO 电源域** 支持各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡）；边界条件：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **下载与调试接口（RK3568/RK3566/RK3588）**：复用/功能为 Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1；电气与使用约束：记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（RK3568/RK3566/RK3588）**（GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **I2C1_SDA / SCL** 支持 I2C1 总线（GPIO0_B4/GPIO0_B3 等，按 pinctrl）；边界条件：需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO3_A0–GPIO3_A7**：复用/功能为 GPIO3 组 / 外设/电源控制（按板卡）；电气与使用约束：部分引脚上电默认功能为外设，需在设备树显式设为 gpio 后再由 libgpiod 请求。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）**（2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **设备树 pinmux** 支持 pinctrl 节点：`rockchip,pins = <bank pin mux &pcfg_pull_up>`；边界条件：修改 dts 后重新编译 dtb 并更新 /boot；用 `gpioinfo` 验证引脚请求成功；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC/模拟输入（RK3568/RK3566/RK3588）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（RK3568/RK3566/RK3588）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO1_A0–GPIO1_D7** 支持 GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用）；边界条件：例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| eMMC / SPI NOR | 启动顺序与 bootloader 介质 | 刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| I2C2_SDA / I2C2_SCL | I2C2 控制器（pinctrl 可映射多组引脚） | 设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO 电源域 | 各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡） | 电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（RK3568/RK3566/RK3588） | Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1 | 记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（RK3568/RK3566/RK3588） | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| I2C1_SDA / SCL | I2C1 总线（GPIO0_B4/GPIO0_B3 等，按 pinctrl） | 需外部 4.7kΩ 上拉（部分板卡已焊）；i2cdetect -y 1 验证；不要与 PMIC I2C 冲突 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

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
- 边界条件：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「eMMC / SPI NOR」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-rockchip-pinout-017](./r01-rockchip-pinout-017.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX（Orang](./r01-rockchip-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX（Firef](./r01-rockchip-pinout-016.md)
