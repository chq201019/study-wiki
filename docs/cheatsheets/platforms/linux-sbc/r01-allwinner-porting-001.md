---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi PC (H3) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与逻辑电平**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
2. **烧录与调试** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：`gpioget gpiochip0 17`；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpioget gpiochip0 17`；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
3. **低功耗与唤醒**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
4. **串口与总线引脚** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：I2C P9_20（I2C1_SDA, BBB）/P9_19（I2C1_SCL, BBB），SPI P9_30（SPI1_MOSI, BBB）/P9_31（SPI1_SCLK, BBB），UART P9_24（UART1_TXD, BBB）/P9_26（UART1_RXD, BBB）；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **GPIO 上电默认态与输出驱动**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
6. **引脚/排针映射** — 全志 H3/H6/A64/D1 侧：源全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 代表引脚：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 复核。
7. **RTC/低功耗时钟**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
8. **引脚复用表与原理图核对** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚示例：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
9. **UART/I2C/SPI 外设参数**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
10. **工具链构建** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：`gpiodetect && gpioinfo`；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpiodetect && gpioinfo`；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
11. **ADC/PWM/定时器精度**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
12. **错误码与诊断** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。

## 对照表

| 迁移项 | 源平台：全志 H3/H6/A64/D1 | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 迁移动作/验收 |
| --- | --- | --- | --- |
| 电气与逻辑电平 | 全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 烧录与调试 | 全志 H3/H6/A64/D1：'gpioget gpiochip0 17' | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：'gpioget gpiochip0 17' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 低功耗与唤醒 | 全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 串口与总线引脚 | 全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：I2C P9_20（I2C1_SDA, BBB）/P9_19（I2C1_SCL, BBB），SPI P9_30（SPI1_MOSI, BBB）/P9_31（SPI1_SCLK, BBB），UART P9_24（UART1_TXD, BBB）/P9_26（UART1_RXD, BBB） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| GPIO 上电默认态与输出驱动 | 全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 引脚/排针映射 | 源全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7 | 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 代表引脚：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 复核 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射
# GPIO 总览（libgpiod v2.x）
gpiodetect && gpioinfo
# 读取 GPIO（libgpiod v2.x（较新语法））
gpioget gpiochip0 17
# 设置 GPIO 输出（libgpiod v2.x）
gpioset gpiochip0 17=1
# 查找 GPIO 名（libgpiod v2.x）
gpiofind GPIO17
```

## 使用与核验建议

本表用于全志 H3/H6/A64/D1 的「从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 与引脚映射」核对：先确认供电/共地与 Orange Pi PC (H3) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**电气与逻辑电平**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/Liche。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-allwinner-porting-004](./r01-allwinner-porting-004.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：引脚分配与 strapping 检查（全志 H3](./r01-allwinner-pinout-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 Be](./r01-allwinner-porting-002.md)
