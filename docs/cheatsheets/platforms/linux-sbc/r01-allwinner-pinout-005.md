---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PG0–PG7（Allwinner D1）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PG0–PG7；适用 Allwinner D1 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：PG0–PG7（Allwinner D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Allwinner D1）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PG0–PG7**：复用/功能为 GPIOG 组（bank6）/ 外设（H3/H6 等）；电气与使用约束：H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **microSD / eMMC**（启动介质（按板卡））：写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；`sync` 后拔卡；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA4 / PA5** 支持 UART0 TX/RX（调试串口 /dev/ttyS0 常见）；边界条件：控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PC0–PC3**：复用/功能为 SPI0 MOSI/MISO/CLK/CS；电气与使用约束：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PB0–PB7**（GPIOB 组（bank1）/ I2C / SPI / UART（按型号））：H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PF2 / PF4** 支持 SDC0 数据/时钟（SD 卡）；边界条件：SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PE1 / PE2**：复用/功能为 TWI2/外设复用（按 H3/H6）；电气与使用约束：H3/H6/A64 的 PE 组功能不同；查对应 SoC 用户手册 pinctrl 表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **UART0 TX/RX**（调试串口（/dev/ttyS0，115200 8N1 常见））：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA6 / PA7** 支持 PWM0 / PWM1（按 SoC 复用）；边界条件：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **FEL 模式**：复用/功能为 sunxi-fel 烧录/Loader（USB OTG）；电气与使用约束：进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **SPI0**（SPI0（PC0–PC3 等，按 dts））：启用 spidev 节点；SPI 时钟/模式匹配从设备；CS 上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA8–PA15** 支持 GPIOA / UART0 / TWI 等（按 SoC 引脚表）；边界条件：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PG0–PG7 | GPIOG 组（bank6）/ 外设（H3/H6 等） | H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| microSD / eMMC | 启动介质（按板卡） | 写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；'sync' 后拔卡 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA4 / PA5 | UART0 TX/RX（调试串口 /dev/ttyS0 常见） | 控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PC0–PC3 | SPI0 MOSI/MISO/CLK/CS | 启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PB0–PB7 | GPIOB 组（bank1）/ I2C / SPI / UART（按型号） | H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PF2 / PF4 | SDC0 数据/时钟（SD 卡） | SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PG0–PG7；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于全志 H3/H6/A64/D1 的「PG0–PG7」核对：先确认供电/共地与 Allwinner D1 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算。
- 边界条件：写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；`sync` 后拔卡。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「PG0–PG7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PG0–PG7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PC0–PC3（MangoPi MQ-R (D1](./r01-allwinner-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PA0–PA7（Orange Pi PC (H3](./r01-allwinner-pinout-006.md)
