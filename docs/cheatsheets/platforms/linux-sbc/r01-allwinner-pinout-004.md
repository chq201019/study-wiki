---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PC0–PC3（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PC0–PC3；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：PC0–PC3（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PC0–PC3**：复用/功能为 SPI0 MOSI/MISO/CLK/CS；电气与使用约束：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PF2 / PF4**（SDC0 数据/时钟（SD 卡））：SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **串口/总线默认引脚（全志 H3/H6/A64/D1）** 支持 UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA8–PA15**：复用/功能为 GPIOA / UART0 / TWI 等（按 SoC 引脚表）；电气与使用约束：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **LRADC / ADC**（H3/H6 等内置 LRADC（按键/电压检测，按 SoC））：输入电压范围远低于 3.3V（通常 0–1.8V/按 datasheet），不可直连 3.3V 传感器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PE1 / PE2** 支持 TWI2/外设复用（按 H3/H6）；边界条件：H3/H6/A64 的 PE 组功能不同；查对应 SoC 用户手册 pinctrl 表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PD0–PD7**：复用/功能为 GPIOD 组（bank3）/ UART / I2C / CSI（按型号）；电气与使用约束：上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **CSI/HDMI/音频引脚**（专用接口引脚（MIPI-CSI/HDMI/音频 codec））：非 40-pin 通用 IO；需专用驱动/设备树节点；不要与 GPIO 复用冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（全志 H3/H6/A64/D1）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PH0–PH7 / PL0–PL7（按型号）**：复用/功能为 H6 的 PH / H3 的 PL 等扩展端口；电气与使用约束：PL 组在 H3 上常见；具体编号与 pinctrl 名称查对应 SoC 手册。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash/PSRAM/存储占用（全志 H3/H6/A64/D1）**（512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PD10 / PD11** 支持 UART3 TX/RX（按型号与 dts）；边界条件：设备树启用 uart3；3.3V TTL；与调试串口分开；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PC0–PC3 | SPI0 MOSI/MISO/CLK/CS | 启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PF2 / PF4 | SDC0 数据/时钟（SD 卡） | SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（全志 H3/H6/A64/D1） | UART TX=PA4（UART0_TX）、RX=PA5（UART0_RX）；I2C SDA=PA12（TWI1_SDA，按板卡）、SCL=PA11（TWI1_SCL，按板卡）；SPI MOSI=PC0（SPI0_MOSI）、SCK=PC2（SPI0_CLK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA8–PA15 | GPIOA / UART0 / TWI 等（按 SoC 引脚表） | UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| LRADC / ADC | H3/H6 等内置 LRADC（按键/电压检测，按 SoC） | 输入电压范围远低于 3.3V（通常 0–1.8V/按 datasheet），不可直连 3.3V 传感器 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PE1 / PE2 | TWI2/外设复用（按 H3/H6） | H3/H6/A64 的 PE 组功能不同；查对应 SoC 用户手册 pinctrl 表 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PC0–PC3；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：全志 H3/H6/A64/D1 的「PC0–PC3」往往牵涉时钟、复用与电平三处约束，MangoPi MQ-R (D1) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉。
- 边界条件：SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「PC0–PC3」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PC0–PC3」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：FEL / USB OTG（Pine64 A64](./r01-allwinner-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PG0–PG7（Allwinner D1 · R](./r01-allwinner-pinout-005.md)
