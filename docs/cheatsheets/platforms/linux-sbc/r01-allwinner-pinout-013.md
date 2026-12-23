---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PF0–PF6（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PF0–PF6；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：PF0–PF6（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PF0–PF6**：复用/功能为 GPIOF 组（bank5）/ SDC / 晶振 / 外设；电气与使用约束：PF 组常接晶振/SD 卡/电源管理；作 GPIO 前核对板卡原理图。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **FEL 模式**（sunxi-fel 烧录/Loader（USB OTG））：进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PD10 / PD11** 支持 UART3 TX/RX（按型号与 dts）；边界条件：设备树启用 uart3；3.3V TTL；与调试串口分开；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与去耦（全志 H3/H6/A64/D1）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **LRADC0**（低分辨率 ADC（按键/电压检测，按 SoC））：量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PD0–PD7** 支持 GPIOD 组（bank3）/ UART / I2C / CSI（按型号）；边界条件：上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PH0–PH7 / PL0–PL7（按型号）**：复用/功能为 H6 的 PH / H3 的 PL 等扩展端口；电气与使用约束：PL 组在 H3 上常见；具体编号与 pinctrl 名称查对应 SoC 手册。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（全志 H3/H6/A64/D1）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB0–PB7** 支持 GPIOB 组（bank1）/ I2C / SPI / UART（按型号）；边界条件：H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **TWI1 SDA/SCL**：复用/功能为 I2C1（PA11/PA12 等，按板卡）；电气与使用约束：需 4.7kΩ 上拉；`i2cdetect -y 1` 检查；部分板卡总线号与 SoC 控制器号不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PG0–PG7**（GPIOG 组（bank6）/ 外设（H3/H6 等））：H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **设备树** 支持 `/boot/dtb/...` 或 extlinux.conf 指定 dtb；边界条件：修改 pinctrl 后重新编译 dtb；`dtc -I dtb -O dts` 反编译对照；不同内核版本兼容性；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PF0–PF6 | GPIOF 组（bank5）/ SDC / 晶振 / 外设 | PF 组常接晶振/SD 卡/电源管理；作 GPIO 前核对板卡原理图 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| FEL 模式 | sunxi-fel 烧录/Loader（USB OTG） | 进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PD10 / PD11 | UART3 TX/RX（按型号与 dts） | 设备树启用 uart3；3.3V TTL；与调试串口分开 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（全志 H3/H6/A64/D1） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| LRADC0 | 低分辨率 ADC（按键/电压检测，按 SoC） | 量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PD0–PD7 | GPIOD 组（bank3）/ UART / I2C / CSI（按型号） | 上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PF0–PF6；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于全志 H3/H6/A64/D1 的「PF0–PF6」核对：先确认供电/共地与 Pine64 A64-LTS 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：PF 组常接晶振/SD 卡/电源管理；作 GPIO 前核对板卡原理图。
- 边界条件：进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「PF0–PF6」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PF0–PF6」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-006](./r01-allwinner-pinout-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：GPIO 全局编号（Orange Pi 3 LT](./r01-allwinner-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：UART0 TX/RX（MangoPi MQ-R](./r01-allwinner-pinout-014.md)
