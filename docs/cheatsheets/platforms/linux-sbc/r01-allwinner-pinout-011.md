---
title: "全志 H3/H6/A64/D1 引脚映射速查表：电气与驱动能力（全志 H3/H6/A64/D1）（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：电气与驱动能力（全志 H3/H6/A64/D1）；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi PC (H3) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：电气与驱动能力（全志 H3/H6/A64/D1）（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（全志 H3/H6/A64/D1）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（全志 H3/H6/A64/D1）**（VDD/GND/VDDA/IO 电压域与去耦）：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（全志 H3/H6/A64/D1）** 支持 GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PG0–PG7**：复用/功能为 GPIOG 组（bank6）/ 外设（H3/H6 等）；电气与使用约束：H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA11 / PA12**（TWI1 SCL/SDA（常用 I2C1））：需 4.7kΩ 上拉；`i2cdetect -y 1` 验证；部分板卡已有上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **SPI0** 支持 SPI0（PC0–PC3 等，按 dts）；边界条件：启用 spidev 节点；SPI 时钟/模式匹配从设备；CS 上拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（全志 H3/H6/A64/D1）**：复用/功能为 UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA6 / PA7**（PWM0 / PWM1（按 SoC 复用））：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **设备树** 支持 `/boot/dtb/...` 或 extlinux.conf 指定 dtb；边界条件：修改 pinctrl 后重新编译 dtb；`dtc -I dtb -O dts` 反编译对照；不同内核版本兼容性；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset；电气与使用约束：sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **LRADC / ADC**（H3/H6 等内置 LRADC（按键/电压检测，按 SoC））：输入电压范围远低于 3.3V（通常 0–1.8V/按 datasheet），不可直连 3.3V 传感器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PC0–PC3** 支持 SPI0 MOSI/MISO/CLK/CS；边界条件：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（全志 H3/H6/A64/D1） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（全志 H3/H6/A64/D1） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（全志 H3/H6/A64/D1） | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PG0–PG7 | GPIOG 组（bank6）/ 外设（H3/H6 等） | H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA11 / PA12 | TWI1 SCL/SDA（常用 I2C1） | 需 4.7kΩ 上拉；'i2cdetect -y 1' 验证；部分板卡已有上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| SPI0 | SPI0（PC0–PC3 等，按 dts） | 启用 spidev 节点；SPI 时钟/模式匹配从设备；CS 上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：电气与驱动能力（全志 H3/H6/A64/D1）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立全志 H3/H6/A64/D1「电气与驱动能力（全志 H3/H6/A64/D1）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Orange Pi PC (H3) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（全志 H3/H6/A64/D1）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（全志 H3/H6/A64/D1）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-002](./r01-allwinner-pinout-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（Allwinner D1 · R](./r01-allwinner-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：GPIO 全局编号（Orange Pi 3 LT](./r01-allwinner-pinout-012.md)
