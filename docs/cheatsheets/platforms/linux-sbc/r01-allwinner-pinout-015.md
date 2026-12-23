---
title: "全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Allwinner D1）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）；适用 Allwinner D1 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1 / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Allwinner D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Allwinner D1）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（全志 H3/H6/A64/D1）**：复用/功能为 GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PG6 / PG7**（UART2 TX/RX（按 H3/H6））：需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **FEL 模式** 支持 sunxi-fel 烧录/Loader（USB OTG）；边界条件：进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM**：复用/功能为 PWM 通道（PA6 等，按 SoC/dts）；电气与使用约束：需启用 pwm 节点与 pinctrl；新内核 PWM cdev/sysfs 接口差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA0–PA7**（GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset））：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（全志 H3/H6/A64/D1）** 支持 UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PC0–PC7**：复用/功能为 GPIOC 组（bank2）/ SPI / SDC / EMAC（按型号）；电气与使用约束：PC 组复用 SD/SPI 等；引脚复用冲突会表现为外设无法 probe。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **设备树**（`/boot/dtb/...` 或 extlinux.conf 指定 dtb）：修改 pinctrl 后重新编译 dtb；`dtc -I dtb -O dts` 反编译对照；不同内核版本兼容性；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA6 / PA7** 支持 PWM0 / PWM1（按 SoC 复用）；边界条件：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SPI0**：复用/功能为 SPI0（PC0–PC3 等，按 dts）；电气与使用约束：启用 spidev 节点；SPI 时钟/模式匹配从设备；CS 上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（全志 H3/H6/A64/D1）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Orange Pi PC (H3)；GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；按 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电源与去耦（全志 H3/H6/A64/D1）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（全志 H3/H6/A64/D1） | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PG6 / PG7 | UART2 TX/RX（按 H3/H6） | 需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| FEL 模式 | sunxi-fel 烧录/Loader（USB OTG） | 进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PWM | PWM 通道（PA6 等，按 SoC/dts） | 需启用 pwm 节点与 pinctrl；新内核 PWM cdev/sysfs 接口差异 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA0–PA7 | GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset） | 3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（全志 H3/H6/A64/D1） | UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：低功耗/唤醒（全志 H3/H6/A64/D1）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Allwinner D1 上落实「低功耗/唤醒（全志 H3/H6/A64/D1）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（全志 H3/H6/A64/D1）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（全志 H3/H6/A64/D1）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-allwinner-pinout-010](./r01-allwinner-pinout-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：UART0 TX/RX（MangoPi MQ-R](./r01-allwinner-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PWM/定时器资源（全志 H3/H6/A64/D](./r01-allwinner-pinout-016.md)
