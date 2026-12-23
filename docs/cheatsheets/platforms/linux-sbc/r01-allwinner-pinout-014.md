---
title: "全志 H3/H6/A64/D1 引脚映射速查表：UART0 TX/RX（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：UART0 TX/RX；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：UART0 TX/RX（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART0 TX/RX**：复用/功能为调试串口（/dev/ttyS0，115200 8N1 常见）；电气与使用约束：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PF0–PF6**（GPIOF 组（bank5）/ SDC / 晶振 / 外设）：PF 组常接晶振/SD 卡/电源管理；作 GPIO 前核对板卡原理图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PE0–PE7** 支持 GPIOE 组（bank4）/ 外设（H3/H6 等）；边界条件：不同 SoC 端口数量不同；D1/A64 封装差异查用户手册；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **microSD / eMMC**：复用/功能为启动介质（按板卡）；电气与使用约束：写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；`sync` 后拔卡。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PG0–PG7**（GPIOG 组（bank6）/ 外设（H3/H6 等））：H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA4 / PA5** 支持 UART0 TX/RX（调试串口 /dev/ttyS0 常见）；边界条件：控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（全志 H3/H6/A64/D1）**：复用/功能为 microSD / eMMC / FEL / UART0 console 115200 8N1；电气与使用约束：记录全志 H3/H6/A64/D1 下载/调试引脚、电平与工具链（Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM**（PWM 通道（PA6 等，按 SoC/dts））：需启用 pwm 节点与 pinctrl；新内核 PWM cdev/sysfs 接口差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（全志 H3/H6/A64/D1）** 支持 512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PE1 / PE2**：复用/功能为 TWI2/外设复用（按 H3/H6）；电气与使用约束：H3/H6/A64 的 PE 组功能不同；查对应 SoC 用户手册 pinctrl 表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA8–PA15**（GPIOA / UART0 / TWI 等（按 SoC 引脚表））：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA11 / PA12** 支持 TWI1 SCL/SDA（常用 I2C1）；边界条件：需 4.7kΩ 上拉；`i2cdetect -y 1` 验证；部分板卡已有上拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| UART0 TX/RX | 调试串口（/dev/ttyS0，115200 8N1 常见） | USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PF0–PF6 | GPIOF 组（bank5）/ SDC / 晶振 / 外设 | PF 组常接晶振/SD 卡/电源管理；作 GPIO 前核对板卡原理图 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PE0–PE7 | GPIOE 组（bank4）/ 外设（H3/H6 等） | 不同 SoC 端口数量不同；D1/A64 封装差异查用户手册 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| microSD / eMMC | 启动介质（按板卡） | 写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；'sync' 后拔卡 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PG0–PG7 | GPIOG 组（bank6）/ 外设（H3/H6 等） | H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA4 / PA5 | UART0 TX/RX（调试串口 /dev/ttyS0 常见） | 控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：UART0 TX/RX；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作全志 H3/H6/A64/D1 的「UART0 TX/RX」检查单：硬件上先查 MangoPi MQ-R (D1) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用。
- 边界条件：PF 组常接晶振/SD 卡/电源管理；作 GPIO 前核对板卡原理图。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「UART0 TX/RX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART0 TX/RX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-008](./r01-allwinner-pinout-008.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PF0–PF6（Pine64 A64-LTS](./r01-allwinner-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（](./r01-allwinner-pinout-015.md)
