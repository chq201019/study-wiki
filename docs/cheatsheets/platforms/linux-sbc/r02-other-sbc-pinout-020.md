---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：跨封装引脚兼容性（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：跨封装引脚兼容性；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：跨封装引脚兼容性（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨封装引脚兼容性｜适用封装与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 Lichee RV Dock / MangoPi MQ-Pro（D1）；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；Lichee RV Dock 40-pin（D1，3.3V）；具体引脚映射务必查各板原理图与官方 pinout，不能套用树莓派 BCM 编号。本篇聚焦「跨封装引脚兼容性」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **跨封装引脚兼容性 / 复用与方向设定机制**：Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Lichee RV：D1 pinctrl-sunxi（不同） 决定引脚方向与复用；所有板 3.3V 逻辑，不耐 5V；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请。本表焦点资源为 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同），需与 Lichee RV Dock 40-pin（D1，3.3V） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 跨封装引脚兼容性**：Jetson 上可用 Jetson.GPIO add_event_detect 或 libgpiod；定时器资源：Lichee RV：D1 PWM；PWM 资源：Orange Pi/NanoPi：SoC PWM 通道（sunxi/rockchip）。常用向量/通道参考 PWM 中断、I2C/SPI/UART 中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（跨封装引脚兼容性）**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）板载 LED/按键 GPIO、调试串口 UART TX/RX/GND（3.3V 电平）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「跨封装引脚兼容性」的首要排查项。
5. **跨封装引脚兼容性｜GPIO 电气与驱动能力**：写代码前先锁定 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 的输入阈值/输出电流/上下拉设定；切勿硬编码 sysfs 编号；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **跨封装引脚兼容性 / 调试、烧录与启动复用**：调试/烧录接口条件见 dtc -I fs -O dts /proc/device-tree > board.dts；I2C/SPI 排针复用引脚等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设置。
7. **焦点引脚/资源细查 · 跨封装引脚兼容性**：Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 Lichee RV Dock 40-pin（D1，3.3V） 组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（跨封装引脚兼容性）**：超声波 HC-SR04（GPIO + 分压）、BeagleBone ADC 光敏（1.8V ADC 域，分压）、Jetson 风扇 PWM 温控优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **跨封装引脚兼容性｜低功耗与定时引脚约束**：Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；低功耗唤醒引脚需来自 /sys/power/state 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **跨封装引脚兼容性 / 封装/板卡/版本差异**：同系列不同封装或板卡（NanoPi NEO3/R6S、Lichee RV Dock / MangoPi MQ-Pro（D1））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · 跨封装引脚兼容性**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（跨封装引脚兼容性）**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（跨封装引脚兼容性） | NanoPi 40-pin/24-pin 排针（按板型） | 焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 按本篇 Pin Definitions 查验复用/电平；PWM 中断（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| PWM/定时器输出（跨封装引脚兼容性） | Lichee RV Dock 40-pin（D1，3.3V） | 焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 按本篇 Pin Definitions 复核复用/电平；调试串口 UART TX/RX/GND（3.3V 电平）（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| 复用通信（跨封装引脚兼容性） | 板载 LED/按键 GPIO | 焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 按本篇 Pin Definitions 查验复用/电平；watchdog（/dev/watchdog）（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| 电源/复位（跨封装引脚兼容性） | 调试串口 UART TX/RX/GND（3.3V 电平） | 焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 按本表 Pin Definitions 查验复用/电平；PWM 排针复用引脚（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| 模拟/调试或扩展（跨封装引脚兼容性） | I2C/SPI 排针复用引脚 | 焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 按本表 Pin Definitions 查验复用/电平；gpio-keys（DT）（Lichee RV Dock / MangoPi MQ-Pro（D1）） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Lichee RV Dock / MangoPi MQ-Pro（D1） ·  | 主题: 跨封装引脚兼容性
# 焦点: Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））的「跨封装引脚兼容性」场景，先锁定焦点资源 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 与 Lichee RV Dock 40-pin（D1，3.3V），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- 边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「跨封装引脚兼容性」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「跨封装引脚兼容性」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「跨封装引脚兼容性」在 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 上搭建最小测试，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并比对 `Lichee RV：D1 pinctrl-sunxi（不同）` 的读回值。
- 任务 B：以 Lichee RV Dock 40-pin（D1，3.3V） 作交叉排查，对照 `/dev/watchdog` 与 `libgpiod gpiomon 边沿事件` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「3.3V GPIO 接入 5V 信号损坏 SoC」边界场景，按本页定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 跨封装引脚兼容性 | 焦点: Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 与 Lichee RV Dock 40-pin（D1，3.3V） 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-021.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-021.md)
