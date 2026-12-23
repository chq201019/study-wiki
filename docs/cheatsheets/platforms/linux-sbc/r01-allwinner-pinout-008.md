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
2. **LRADC0**（低分辨率 ADC（按键/电压检测，按 SoC））：量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **SPI0** 支持 SPI0（PC0–PC3 等，按 dts）；边界条件：启用 spidev 节点；SPI 时钟/模式匹配从设备；CS 上拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PF2 / PF4**：复用/功能为 SDC0 数据/时钟（SD 卡）；电气与使用约束：SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PG0–PG7**（GPIOG 组（bank6）/ 外设（H3/H6 等））：H3/H6 有 PG 组；D1 端口表不同；全局编号按 bank 顺序计算；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA4 / PA5** 支持 UART0 TX/RX（调试串口 /dev/ttyS0 常见）；边界条件：控制台默认占用；要作普通 UART 需改 cmdline 去掉 console；3.3V TTL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（全志 H3/H6/A64/D1）**：复用/功能为 Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PE1 / PE2**（TWI2/外设复用（按 H3/H6））：H3/H6/A64 的 PE 组功能不同；查对应 SoC 用户手册 pinctrl 表；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PE0–PE7** 支持 GPIOE 组（bank4）/ 外设（H3/H6 等）；边界条件：不同 SoC 端口数量不同；D1/A64 封装差异查用户手册；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PC0–PC3**：复用/功能为 SPI0 MOSI/MISO/CLK/CS；电气与使用约束：启用 spidev 节点；SPI 模式/速率匹配从机；CS 上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电气与驱动能力（全志 H3/H6/A64/D1）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PC0–PC7** 支持 GPIOC 组（bank2）/ SPI / SDC / EMAC（按型号）；边界条件：PC 组复用 SD/SPI 等；引脚复用冲突会表现为外设无法 probe；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（全志 H3/H6/A64/D1） | GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| LRADC0 | 低分辨率 ADC（按键/电压检测，按 SoC） | 量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| SPI0 | SPI0（PC0–PC3 等，按 dts） | 启用 spidev 节点；SPI 时钟/模式匹配从设备；CS 上拉 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
| PF2 / PF4 | SDC0 数据/时钟（SD 卡） | SD 卡启动介质；使用 SDIO 时不可作 GPIO；上拉/走线按 SoC 设计指南 | 按全志 H3/H6/A64/D1 数据手册确认默认功能/上下拉后使用 |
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
# 备注：低功耗/唤醒（全志 H3/H6/A64/D1）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦全志 H3/H6/A64/D1 的「低功耗/唤醒（全志 H3/H6/A64/D1）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Pine64 A64-LTS 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：量程通常约 0–1.8V（按 datasheet），不可直接接 3.3V/5V；电阻分压按键。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（全志 H3/H6/A64/D1）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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

**上一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：PB0–PB7（Orange Pi 3 LTS](./r01-allwinner-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：3.3V 逻辑（MangoPi MQ-R (D1](./r01-allwinner-pinout-009.md)
