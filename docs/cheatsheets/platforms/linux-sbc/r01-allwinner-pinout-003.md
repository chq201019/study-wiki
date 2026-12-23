---
title: "全志 H3/H6/A64/D1 引脚映射速查表：FEL / USB OTG（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：FEL / USB OTG；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：FEL / USB OTG（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **FEL / USB OTG**：复用/功能为 USB0 OTG/FEL 烧录模式；电气与使用约束：FEL 上电按键/UBOOT 键；sunxi-fel 需 OTG 数据线与驱动权限；D1 用不同工具链。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（全志 H3/H6/A64/D1）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Orange Pi PC (H3)；GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；按 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **设备树** 支持 `/boot/dtb/...` 或 extlinux.conf 指定 dtb；边界条件：修改 pinctrl 后重新编译 dtb；`dtc -I dtb -O dts` 反编译对照；不同内核版本兼容性；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset；电气与使用约束：sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **LRADC0**（低分辨率 ADC（按键/电压检测，按 SoC））：量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PH0–PH7 / PL0–PL7（按型号）** 支持 H6 的 PH / H3 的 PL 等扩展端口；边界条件：PL 组在 H3 上常见；具体编号与 pinctrl 名称查对应 SoC 手册；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PF2 / PF4**：复用/功能为 SDC0 数据/时钟（SD 卡）；电气与使用约束：SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **FEL 模式**（sunxi-fel 烧录/Loader（USB OTG））：进入 FEL 需按住 FEL/UBOOT 键上电；需要正确 USB 驱动与权限；D1 可能用不同烧录工具；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（全志 H3/H6/A64/D1）** 支持 512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **microSD / eMMC**：复用/功能为启动介质（按板卡）；电气与使用约束：写卡用 dd 时确认 /dev/sdX 设备名，避免覆盖系统盘；`sync` 后拔卡。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PC0–PC7**（GPIOC 组（bank2）/ SPI / SDC / EMAC（按型号））：PC 组复用 SD/SPI 等；引脚复用冲突会表现为外设无法 probe；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PA6 / PA7** 支持 PWM0 / PWM1（按 SoC 复用）；边界条件：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| FEL / USB OTG | USB0 OTG/FEL 烧录模式 | FEL 上电按键/UBOOT 键；sunxi-fel 需 OTG 数据线与驱动权限；D1 用不同工具链 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（全志 H3/H6/A64/D1） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Orange Pi PC (H3)；GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；按 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 设备树 | '/boot/dtb/...' 或 extlinux.conf 指定 dtb | 修改 pinctrl 后重新编译 dtb；'dtc -I dtb -O dts' 反编译对照；不同内核版本兼容性 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| GPIO 全局编号 | Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset | sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11） | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| LRADC0 | 低分辨率 ADC（按键/电压检测，按 SoC） | 量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PH0–PH7 / PL0–PL7（按型号） | H6 的 PH / H3 的 PL 等扩展端口 | PL 组在 H3 上常见；具体编号与 pinctrl 名称查对应 SoC 手册 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：FEL / USB OTG；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立全志 H3/H6/A64/D1「FEL / USB OTG」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Pine64 A64-LTS 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：FEL 上电按键/UBOOT 键；sunxi-fel 需 OTG 数据线与驱动权限；D1 用不同工具链。
- 边界条件：适用 Orange Pi PC (H3)；GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；按 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「FEL / USB OTG」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「FEL / USB OTG」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：SPI0（Orange Pi 3 LTS (H6](./r01-allwinner-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PC0–PC3（MangoPi MQ-R (D1](./r01-allwinner-pinout-004.md)
