---
title: "全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（Allwinner D1）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑；适用 Allwinner D1 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（Allwinner D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Allwinner D1）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **3.3V 逻辑**：复用/功能为 GPIO 3.3V 逻辑（部分电源域 1.8V）；电气与使用约束：非 5V 容忍；接 5V 模块需电平转换；板载排针可能只引出部分端口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PA0–PA7**（GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset））：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UART0 TX/RX** 支持调试串口（/dev/ttyS0，115200 8N1 常见）；边界条件：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA11 / PA12**：复用/功能为 TWI1 SCL/SDA（常用 I2C1）；电气与使用约束：需 4.7kΩ 上拉；`i2cdetect -y 1` 验证；部分板卡已有上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源与去耦（全志 H3/H6/A64/D1）**（VDD/GND/VDDA/IO 电压域与去耦）：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（全志 H3/H6/A64/D1）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **LRADC0**：复用/功能为低分辨率 ADC（按键/电压检测，按 SoC）；电气与使用约束：量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PG6 / PG7**（UART2 TX/RX（按 H3/H6））：需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PD10 / PD11** 支持 UART3 TX/RX（按型号与 dts）；边界条件：设备树启用 uart3；3.3V TTL；与调试串口分开；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PA8–PA15**：复用/功能为 GPIOA / UART0 / TWI 等（按 SoC 引脚表）；电气与使用约束：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA6 / PA7**（PWM0 / PWM1（按 SoC 复用））：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM** 支持 PWM 通道（PA6 等，按 SoC/dts）；边界条件：需启用 pwm 节点与 pinctrl；新内核 PWM cdev/sysfs 接口差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 3.3V 逻辑 | GPIO 3.3V 逻辑（部分电源域 1.8V） | 非 5V 容忍；接 5V 模块需电平转换；板载排针可能只引出部分端口 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA0–PA7 | GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset） | 3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| UART0 TX/RX | 调试串口（/dev/ttyS0，115200 8N1 常见） | USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA11 / PA12 | TWI1 SCL/SDA（常用 I2C1） | 需 4.7kΩ 上拉；'i2cdetect -y 1' 验证；部分板卡已有上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（全志 H3/H6/A64/D1） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（全志 H3/H6/A64/D1） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：3.3V 逻辑；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查全志 H3/H6/A64/D1 的「3.3V 逻辑」问题时，先对照本表确认 Allwinner D1 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：非 5V 容忍；接 5V 模块需电平转换；板载排针可能只引出部分端口。
- 边界条件：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「3.3V 逻辑」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「3.3V 逻辑」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-020](./r01-allwinner-pinout-020.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（MangoPi MQ-R (D1](./r01-allwinner-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：电气与驱动能力（全志 H3/H6/A64/D1）](./r01-allwinner-pinout-011.md)
