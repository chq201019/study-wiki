---
title: "RK3568/RK3566/RK3588 引脚映射速查表：PWM/定时器资源（RK3568/RK3566/RK3588）（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：PWM/定时器资源（RK3568/RK3566/RK3588）；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：PWM/定时器资源（RK3568/RK3566/RK3588）（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM/定时器资源（RK3568/RK3566/RK3588）**：复用/功能为 RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **低功耗/唤醒（RK3568/RK3566/RK3588）**（GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）** 支持 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **40-pin 排针**：复用/功能为 Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同；电气与使用约束：不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 `/sys/kernel/debug/pinctrl` 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO3_A0–GPIO3_D7**（GPIO 组 3（bank3，外设/电源控制按板卡））：不同板卡引出不同；40-pin 排针引脚用 `gpiofind` 或设备树 label 查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO 电源域** 支持各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡）；边界条件：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **I2C2_SDA / I2C2_SCL**：复用/功能为 I2C2 控制器（pinctrl 可映射多组引脚）；电气与使用约束：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **SPI0**（SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts））：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC** 支持 RK3568 内置 SARADC（按键/电压检测，按板卡）或外接 I2C ADC；边界条件：内部 ADC 输入范围通常 0–1.8V（按 SoC datasheet），外接 3.3V 信号需分压；确认通道节点；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **调试串口 GND**：复用/功能为 UART 必须共地；电气与使用约束：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **USB OTG / Maskrom**（RK3568/RK3588 Maskrom 模式（按住 recovery 上电））：rkdeveloptool 需 USB 连接与 udev 权限；Loader/镜像与板卡 DDR 配置需匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电源与复位** 支持 12V DC / USB-C PD（按板卡）；RESET/Recovery 按键；边界条件：供电不足会导致掉盘/重启；RK3588 峰值电流大，使用足额电源/PD；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PWM/定时器资源（RK3568/RK3566/RK3588） | RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（RK3568/RK3566/RK3588） | GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（RK3568/RK3566/RK3588） | 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 40-pin 排针 | Radxa/Orange Pi/Firefly 各自定义与 Raspberry Pi 兼容性不同 | 不要直接套用树莓派引脚表；必须用板卡官方 pinout 与 '/sys/kernel/debug/pinctrl' 核对 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO3_A0–GPIO3_D7 | GPIO 组 3（bank3，外设/电源控制按板卡） | 不同板卡引出不同；40-pin 排针引脚用 'gpiofind' 或设备树 label 查 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| GPIO 电源域 | 各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡） | 电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PWM/定时器资源（RK3568/RK3566/RK3588）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 RK3568/RK3566/RK3588 的「PWM/定时器资源（RK3568/RK3566/RK3588）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Radxa Rock 3A (RK3568) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「PWM/定时器资源（RK3568/RK3566/RK3588）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM/定时器资源（RK3568/RK3566/RK3588）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rockchip-pinout-012](./r01-rockchip-pinout-012.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：系统服务 / 日志（Orange](./r01-rockchip-periph-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK356](./r01-rockchip-pinout-002.md)
