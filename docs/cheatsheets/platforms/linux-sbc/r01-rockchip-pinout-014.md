---
title: "RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：UART2_TX / RX（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART2_TX / RX**：复用/功能为调试串口（通常 /dev/ttyS2，1500000 或 115200 8N1，按板卡）；电气与使用约束：USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **设备树 pinmux**（pinctrl 节点：`rockchip,pins = <bank pin mux &pcfg_pull_up>`）：修改 dts 后重新编译 dtb 并更新 /boot；用 `gpioinfo` 验证引脚请求成功；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **eMMC/SD 启动引脚** 支持 eMMC/SD 控制器专用引脚（非 40-pin 通用 IO）；边界条件：启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **3.3V 逻辑**：复用/功能为所有外露 GPIO 3.3V 逻辑；电气与使用约束：非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **40-pin 排针**（Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同）：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（RK3568/RK3566/RK3588）** 支持 UART TX=GPIO2_B5（UART2_TX）、RX=GPIO2_B6（UART2_RX）；I2C SDA=GPIO0_B4（I2C1_SDA，按板卡 pinmux）、SCL=GPIO0_B3（I2C1_SCL，按板卡 pinmux）；SPI MOSI=GPIO1_C2（SPI0_MOSI）、SCK=GPIO1_C3（SPI0_CLK）；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM0–PWMx**：复用/功能为 PWM 通道（GPIO0_C0 等，按 SoC 与 dts）；电气与使用约束：需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（RK3568/RK3566/RK3588）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Radxa Rock 3A (RK3568)；GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；按 Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC/模拟输入（RK3568/RK3566/RK3588）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（RK3568/RK3566/RK3588）**：复用/功能为 RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **SPI0**（SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts））：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **UART3 / UART5** 支持扩展串口（GPIO 复用，按 dts）；边界条件：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| UART2_TX / RX | 调试串口（通常 /dev/ttyS2，1500000 或 115200 8N1，按板卡） | USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 设备树 pinmux | pinctrl 节点：'rockchip,pins = <bank pin mux &pcfg_pull_up>' | 修改 dts 后重新编译 dtb 并更新 /boot；用 'gpioinfo' 验证引脚请求成功 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| eMMC/SD 启动引脚 | eMMC/SD 控制器专用引脚（非 40-pin 通用 IO） | 启动介质引脚不可随意复用；刷机/启动异常先核对 dts 与 boot 介质 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑 | 所有外露 GPIO 3.3V 逻辑 | 非 5V 容忍；外接 5V 传感器需电平转换；排针 5V 引脚不要与 GPIO 混接 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 40-pin 排针 | Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同 | 不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 '/sys/kernel/debug/pinctrl' 核对 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（RK3568/RK3566/RK3588） | UART TX=GPIO2_B5（UART2_TX）、RX=GPIO2_B6（UART2_RX）；I2C SDA=GPIO0_B4（I2C1_SDA，按板卡 pinmux）、SCL=GPIO0_B3（I2C1_SCL，按板卡 pinmux）；SPI MOSI=GPIO1_C2（SPI0_MOSI）、SCK=GPIO1_C3（SPI0_CLK） | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：UART2_TX / RX；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 RK3568/RK3566/RK3588 的「UART2_TX / RX」核对：先确认供电/共地与 Orange Pi 3B (RK3566) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：USB-TTL 交叉连接；控制台波特率看启动日志/board dts；不要给 TX 加 5V。
- 边界条件：修改 dts 后重新编译 dtb 并更新 /boot；用 `gpioinfo` 验证引脚请求成功。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「UART2_TX / RX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART2_TX / RX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-015](./r01-rockchip-pinout-015.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：3.3V 逻辑（Radxa Rock](./r01-rockchip-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：eMMC / SPI NOR（Rock](./r01-rockchip-pinout-015.md)
