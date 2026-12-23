---
title: "全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Pine64 A64-LTS / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（全志 H3/H6/A64/D1）**：复用/功能为 GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA11 / PA12**（TWI1 SCL/SDA（常用 I2C1））：需 4.7kΩ 上拉；`i2cdetect -y 1` 验证；部分板卡已有上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **串口/总线默认引脚（全志 H3/H6/A64/D1）** 支持 UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PF2 / PF4**：复用/功能为 SDC0 数据/时钟（SD 卡）；电气与使用约束：SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PE0–PE7**（GPIOE 组（bank4）/ 外设（H3/H6 等））：不同 SoC 端口数量不同；D1/A64 封装差异查用户手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PC0–PC7** 支持 GPIOC 组（bank2）/ SPI / SDC / EMAC（按型号）；边界条件：PC 组复用 SD/SPI 等；引脚复用冲突会表现为外设无法 probe；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA4 / PA5**：复用/功能为 UART0 TX/RX（调试串口 /dev/ttyS0 常见）；电气与使用约束：控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PD0–PD7**（GPIOD 组（bank3）/ UART / I2C / CSI（按型号））：上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA6 / PA7** 支持 PWM0 / PWM1（按 SoC 复用）；边界条件：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（全志 H3/H6/A64/D1）**：复用/功能为 Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **设备树**（`/boot/dtb/...` 或 extlinux.conf 指定 dtb）：修改 pinctrl 后重新编译 dtb；`dtc -I dtb -O dts` 反编译对照；不同内核版本兼容性；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **UART0 TX/RX** 支持调试串口（/dev/ttyS0，115200 8N1 常见）；边界条件：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（全志 H3/H6/A64/D1） | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA11 / PA12 | TWI1 SCL/SDA（常用 I2C1） | 需 4.7kΩ 上拉；'i2cdetect -y 1' 验证；部分板卡已有上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（全志 H3/H6/A64/D1） | UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PF2 / PF4 | SDC0 数据/时钟（SD 卡） | SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PE0–PE7 | GPIOE 组（bank4）/ 外设（H3/H6 等） | 不同 SoC 端口数量不同；D1/A64 封装差异查用户手册 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PC0–PC7 | GPIOC 组（bank2）/ SPI / SDC / EMAC（按型号） | PC 组复用 SD/SPI 等；引脚复用冲突会表现为外设无法 probe | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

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

排查全志 H3/H6/A64/D1 的「低功耗/唤醒（全志 H3/H6/A64/D1）」问题时，先对照本表确认 Pine64 A64-LTS 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：需 4.7kΩ 上拉；`i2cdetect -y 1` 验证；部分板卡已有上拉。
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
- [相关速查表：引脚映射 / r01-allwinner-pinout-016](./r01-allwinner-pinout-016.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：Flash/PSRAM/存储占用（全志 H3/H](./r01-allwinner-pinout-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（](./r01-allwinner-pinout-019.md)
