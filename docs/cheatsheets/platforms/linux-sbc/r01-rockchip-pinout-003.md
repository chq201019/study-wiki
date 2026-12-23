---
title: "RK3568/RK3566/RK3588 引脚映射速查表：GPIO 电源域（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：GPIO 电源域；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：GPIO 电源域（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 电源域**：复用/功能为各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡）；电气与使用约束：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **低功耗/唤醒（RK3568/RK3566/RK3588）**（GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（RK3568/RK3566/RK3588）** 支持 Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1；边界条件：记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **设备树 pinmux**：复用/功能为 pinctrl 节点：`rockchip,pins = <bank pin mux &pcfg_pull_up>`；电气与使用约束：修改 dts 后重新编译 dtb 并更新 /boot；用 `gpioinfo` 验证引脚请求成功。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **UART3 / UART5**（扩展串口（GPIO 复用，按 dts））：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（RK3568/RK3566/RK3588）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **3.3V 逻辑**：复用/功能为所有外露 GPIO 3.3V 逻辑；电气与使用约束：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM1–PWMx**（PWM 通道（RK3568 多路 PWM，按 dts 映射））：需启用 pwm 节点与 pinctrl；sysfs/PWM cdev 接口按内核版本；占空比单位 ns；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **SPI1 / SPI2** 支持额外 SPI 控制器（按 SoC 与 dts）；边界条件：spidev 节点、CS 数量与 max_speed_hz；片选上拉 10k；长线降频；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **UART2_TX / RX**：复用/功能为调试串口（通常 /dev/ttyS2，1500000 或 115200 8N1，按板卡）；电气与使用约束：USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **eMMC / SPI NOR**（启动顺序与 bootloader 介质）：刷机前备份；错误 u-boot 可能无法启动，需 Maskrom 救砖；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **eMMC/SD 启动引脚** 支持 eMMC/SD 控制器专用引脚（非 40-pin 通用 IO）；边界条件：启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO 电源域 | 各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡） | 电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（RK3568/RK3566/RK3588） | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（RK3568/RK3566/RK3588） | Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1 | 记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 设备树 pinmux | pinctrl 节点：'rockchip,pins = <bank pin mux &pcfg_pull_up>' | 修改 dts 后重新编译 dtb 并更新 /boot；用 'gpioinfo' 验证引脚请求成功 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| UART3 / UART5 | 扩展串口（GPIO 复用，按 dts） | 启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（RK3568/RK3566/RK3588） | VDD/GND/VDDA/IO 电压域与去耦 | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 电源域；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「GPIO 电源域」问题时，先对照本表确认 Rock 5B (RK3588) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平。
- 边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 电源域」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 电源域」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rockchip-pinout-016](./r01-rockchip-pinout-016.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK356](./r01-rockchip-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：GPIO3_A0–GPIO3_A7（F](./r01-rockchip-pinout-004.md)
