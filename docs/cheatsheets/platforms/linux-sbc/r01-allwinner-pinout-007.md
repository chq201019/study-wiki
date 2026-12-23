---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PB0–PB7（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PB0–PB7；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：PB0–PB7（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB0–PB7**：复用/功能为 GPIOB 组（bank1）/ I2C / SPI / UART（按型号）；电气与使用约束：H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（全志 H3/H6/A64/D1）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **CSI/HDMI/音频引脚** 支持专用接口引脚（MIPI-CSI/HDMI/音频 codec）；边界条件：非 40-pin 通用 IO；需专用驱动/设备树节点；不要与 GPIO 复用冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA11 / PA12**：复用/功能为 TWI1 SCL/SDA（常用 I2C1）；电气与使用约束：需 4.7kΩ 上拉；`i2cdetect -y 1` 验证；部分板卡已有上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（全志 H3/H6/A64/D1）**（512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PWM/定时器资源（全志 H3/H6/A64/D1）** 支持 Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset；电气与使用约束：sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PD0–PD7**（GPIOD 组（bank3）/ UART / I2C / CSI（按型号））：上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PC0–PC3** 支持 SPI0 MOSI/MISO/CLK/CS；边界条件：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **LRADC0**：复用/功能为低分辨率 ADC（按键/电压检测，按 SoC）；电气与使用约束：量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PE0–PE7**（GPIOE 组（bank4）/ 外设（H3/H6 等））：不同 SoC 端口数量不同；D1/A64 封装差异查用户手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **FEL / USB OTG** 支持 USB0 OTG/FEL 烧录模式；边界条件：FEL 上电按键/UBOOT 键；sunxi-fel 需 OTG 数据线与驱动权限；D1 用不同工具链；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB0–PB7 | GPIOB 组（bank1）/ I2C / SPI / UART（按型号） | H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（全志 H3/H6/A64/D1） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| CSI/HDMI/音频引脚 | 专用接口引脚（MIPI-CSI/HDMI/音频 codec） | 非 40-pin 通用 IO；需专用驱动/设备树节点；不要与 GPIO 复用冲突 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA11 / PA12 | TWI1 SCL/SDA（常用 I2C1） | 需 4.7kΩ 上拉；'i2cdetect -y 1' 验证；部分板卡已有上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（全志 H3/H6/A64/D1） | 512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（全志 H3/H6/A64/D1） | Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PB0–PB7；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Orange Pi 3 LTS (H6) 上落实「PB0–PB7」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「PB0–PB7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB0–PB7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-014](./r01-allwinner-pinout-014.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PA0–PA7（Orange Pi PC (H3](./r01-allwinner-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：低功耗/唤醒（全志 H3/H6/A64/D1）（](./r01-allwinner-pinout-008.md)
