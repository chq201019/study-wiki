---
title: "全志 H3/H6/A64/D1 引脚映射速查表：GPIO 全局编号（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：GPIO 全局编号；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：GPIO 全局编号（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset；电气与使用约束：sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（全志 H3/H6/A64/D1）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA8–PA15** 支持 GPIOA / UART0 / TWI 等（按 SoC 引脚表）；边界条件：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **LRADC / ADC**：复用/功能为 H3/H6 等内置 LRADC（按键/电压检测，按 SoC）；电气与使用约束：输入电压范围远低于 3.3V（通常 0–1.8V/按 datasheet），不可直连 3.3V 传感器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PD0–PD7**（GPIOD 组（bank3）/ UART / I2C / CSI（按型号））：上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PE0–PE7** 支持 GPIOE 组（bank4）/ 外设（H3/H6 等）；边界条件：不同 SoC 端口数量不同；D1/A64 封装差异查用户手册；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA0–PA7**：复用/功能为 GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset）；电气与使用约束：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PC0–PC3**（SPI0 MOSI/MISO/CLK/CS）：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（全志 H3/H6/A64/D1）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（全志 H3/H6/A64/D1）**：复用/功能为 microSD / eMMC / FEL / UART0 console 115200 8N1；电气与使用约束：记录全志 H3/H6/A64/D1 下载/调试引脚、电平与工具链（Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA6 / PA7**（PWM0 / PWM1（按 SoC 复用））：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（全志 H3/H6/A64/D1）** 支持 Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO 全局编号 | Linux 旧 sysfs：bank*32 + offset；libgpiod 使用 chip+offset | sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11） | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（全志 H3/H6/A64/D1） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA8–PA15 | GPIOA / UART0 / TWI 等（按 SoC 引脚表） | UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| LRADC / ADC | H3/H6 等内置 LRADC（按键/电压检测，按 SoC） | 输入电压范围远低于 3.3V（通常 0–1.8V/按 datasheet），不可直连 3.3V 传感器 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PD0–PD7 | GPIOD 组（bank3）/ UART / I2C / CSI（按型号） | 上电默认功能可能是调试/外设；通过设备树 pinctrl 设为 gpio 后才能用 libgpiod | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PE0–PE7 | GPIOE 组（bank4）/ 外设（H3/H6 等） | 不同 SoC 端口数量不同；D1/A64 封装差异查用户手册 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 全局编号；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：全志 H3/H6/A64/D1 的「GPIO 全局编号」往往牵涉时钟、复用与电平三处约束，Orange Pi 3 LTS (H6) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：sunxi 端口顺序（PA=0, PB=1, PC=2, PD=3, PE=4, PF=5, PG=6, PH=7, PI=8, PJ=9, PK=10, PL=11）。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 全局编号」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 全局编号」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-allwinner-pinout-004](./r01-allwinner-pinout-004.md)

---

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：电气与驱动能力（全志 H3/H6/A64/D1）](./r01-allwinner-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PF0–PF6（Pine64 A64-LTS](./r01-allwinner-pinout-013.md)
