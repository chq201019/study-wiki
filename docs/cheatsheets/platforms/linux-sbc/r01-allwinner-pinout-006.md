---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PA0–PA7（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PA0–PA7；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：PA0–PA7（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PA0–PA7**：复用/功能为 GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset）；电气与使用约束：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PB0–PB7**（GPIOB 组（bank1）/ I2C / SPI / UART（按型号））：H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（全志 H3/H6/A64/D1）** 支持 microSD / eMMC / FEL / UART0 console 115200 8N1；边界条件：记录全志 H3/H6/A64/D1 下载/调试引脚、电平与工具链（Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PH0–PH7 / PL0–PL7（按型号）**：复用/功能为 H6 的 PH / H3 的 PL 等扩展端口；电气与使用约束：PL 组在 H3 上常见；具体编号与 pinctrl 名称查对应 SoC 手册。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **UART0 TX/RX**（调试串口（/dev/ttyS0，115200 8N1 常见））：USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA8–PA15** 支持 GPIOA / UART0 / TWI 等（按 SoC 引脚表）；边界条件：UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PG6 / PG7**：复用/功能为 UART2 TX/RX（按 H3/H6）；电气与使用约束：需在 dts 启用 uart2 与 pinctrl；3.3V 逻辑；注意与 Wi-Fi/蓝牙复用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（全志 H3/H6/A64/D1）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA6 / PA7** 支持 PWM0 / PWM1（按 SoC 复用）；边界条件：需设备树启用 pwm 节点与 pinctrl；输入/输出电平 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **CSI/HDMI/音频引脚**：复用/功能为专用接口引脚（MIPI-CSI/HDMI/音频 codec）；电气与使用约束：非 40-pin 通用 IO；需专用驱动/设备树节点；不要与 GPIO 复用冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PC0–PC7**（GPIOC 组（bank2）/ SPI / SDC / EMAC（按型号））：PC 组复用 SD/SPI 等；引脚复用冲突会表现为外设无法 probe；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（全志 H3/H6/A64/D1）** 支持 Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PA0–PA7 | GPIOA 组（bank0，Linux sunxi 全局编号 bank*32+offset） | 3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PB0–PB7 | GPIOB 组（bank1）/ I2C / SPI / UART（按型号） | H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（全志 H3/H6/A64/D1） | microSD / eMMC / FEL / UART0 console 115200 8N1 | 记录全志 H3/H6/A64/D1 下载/调试引脚、电平与工具链（Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PH0–PH7 / PL0–PL7（按型号） | H6 的 PH / H3 的 PL 等扩展端口 | PL 组在 H3 上常见；具体编号与 pinctrl 名称查对应 SoC 手册 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| UART0 TX/RX | 调试串口（/dev/ttyS0，115200 8N1 常见） | USB-TTL 交叉 TX/RX/GND；控制台占用时需改 cmdline 才能给应用使用 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PA8–PA15 | GPIOA / UART0 / TWI 等（按 SoC 引脚表） | UART0 常作调试 console（PA4/PA5）；不要与 root console 冲突 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PA0–PA7；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作全志 H3/H6/A64/D1 的「PA0–PA7」检查单：硬件上先查 Orange Pi PC (H3) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：3.3V 逻辑；复用功能查 H3/H6/A64/D1 pinctrl；部分引脚上电默认功能需关。
- 边界条件：H3/H6/A64 的 PB 组功能不同；D1 的 PB 组用于外设复用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「PA0–PA7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PA0–PA7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PG0–PG7（Allwinner D1 · R](./r01-allwinner-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PB0–PB7（Orange Pi 3 LTS](./r01-allwinner-pinout-007.md)
