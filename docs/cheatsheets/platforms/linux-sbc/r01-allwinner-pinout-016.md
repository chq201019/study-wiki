---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PWM/定时器资源（全志 H3/H6/A64/D1）（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PWM/定时器资源（全志 H3/H6/A64/D1）；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：PWM/定时器资源（全志 H3/H6/A64/D1）（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM/定时器资源（全志 H3/H6/A64/D1）**：复用/功能为 Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PC0–PC3**（SPI0 MOSI/MISO/CLK/CS）：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PG6 / PG7** 支持 UART2 TX/RX（按 H3/H6）；边界条件：需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA4 / PA5**：复用/功能为 UART0 TX/RX（调试串口 /dev/ttyS0 常见）；电气与使用约束：控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **microSD / eMMC**（启动介质（按板卡））：写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；`sync` 后拔卡；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **UART0 TX/RX** 支持调试串口（/dev/ttyS0，115200 8N1 常见）；边界条件：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM**：复用/功能为 PWM 通道（PA6 等，按 SoC/dts）；电气与使用约束：需启用 pwm 节点与 pinctrl；新内核 PWM cdev/sysfs 接口差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **FEL 模式**（sunxi-fel 烧录/Loader（USB OTG））：进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA0–PA7** 支持 GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset）；边界条件：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA8–PA15**：复用/功能为 GPIOA / UART0 / TWI 等（按 SoC 引脚表）；电气与使用约束：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **设备树**（`/boot/dtb/...` 或 extlinux.conf 指定 dtb）：修改 pinctrl 后重新编译 dtb；`dtc -I dtb -O dts` 反编译对照；不同内核版本兼容性；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 全局编号** 支持 Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset；边界条件：sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PWM/定时器资源（全志 H3/H6/A64/D1） | Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PC0–PC3 | SPI0 MOSI/MISO/CLK/CS | 启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PG6 / PG7 | UART2 TX/RX（按 H3/H6） | 需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA4 / PA5 | UART0 TX/RX（调试串口 /dev/ttyS0 常见） | 控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| microSD / eMMC | 启动介质（按板卡） | 写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；'sync' 后拔卡 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| UART0 TX/RX | 调试串口（/dev/ttyS0，115200 8N1 常见） | USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PWM/定时器资源（全志 H3/H6/A64/D1）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦全志 H3/H6/A64/D1 的「PWM/定时器资源（全志 H3/H6/A64/D1）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Orange Pi PC (H3) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「PWM/定时器资源（全志 H3/H6/A64/D1）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM/定时器资源（全志 H3/H6/A64/D1）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-012](./r01-allwinner-pinout-012.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（](./r01-allwinner-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：Flash/PSRAM/存储占用（全志 H3/H](./r01-allwinner-pinout-017.md)
