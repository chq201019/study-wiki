---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器输入捕获/编码器引脚（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器输入捕获/编码器引脚；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：定时器输入捕获/编码器引脚（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器输入捕获/编码器引脚 / 适用封装与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 Lichee RV Dock / MangoPi MQ-Pro（D1）；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；Jetson 40-pin 排针（3.3V 逻辑，GPIO 编号与 Jetson.GPIO BOARD/BCM/ CVM 模式映射，兼容树莓派引脚布局但非完全相同）；Orange Pi/NanoPi 40-pin 排针（3.3V）。本篇聚焦「定时器输入捕获/编码器引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制 · 定时器输入捕获/编码器引脚**：Lichee RV：D1 pinctrl-sunxi（不同）、用户态统一 /dev/gpiochipN（libgpiod） 决定引脚方向与复用；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用。本篇焦点资源为 NanoPi 40-pin/24-pin 排针（按板型），需与板载 LED/按键 GPIO 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器输入捕获/编码器引脚）**：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC；定时器资源：Jetson：Tegra 定时器 + PWM 控制器；PWM 资源：BeagleBone Black：EHRPWM0/1/2 多通道（需 config-pin/overlay）。常用向量/通道参考 timerfd（用户态定时）、gpio-keys（DT），输出引脚以复用表与板级图为准。
4. **定时器输入捕获/编码器引脚｜电源、复位与启动边界**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）调试串口 UART TX/RX/GND（3.3V 电平）、I2C/SPI 排针复用引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器输入捕获/编码器引脚」的首要排查项。
5. **定时器输入捕获/编码器引脚 / GPIO 电气与驱动能力**：量产签核前复核 NanoPi 40-pin/24-pin 排针（按板型） 的输入阈值/输出电流/上下拉设置；所有板 3.3V 逻辑，不耐 5V；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器输入捕获/编码器引脚**：调试/烧录接口条件见 gpioset -c gpiochip0 17=1；PWM 排针复用引脚等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设置。
7. **焦点引脚/资源细查（定时器输入捕获/编码器引脚）**：NanoPi 40-pin/24-pin 排针（按板型） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与板载 LED/按键 GPIO 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器输入捕获/编码器引脚｜典型模块引脚选择**：舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **定时器输入捕获/编码器引脚 / 低功耗与定时引脚约束**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；低功耗唤醒引脚需来自 /sys/class/thermal/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器输入捕获/编码器引脚**：同系列不同封装或板卡（NVIDIA Jetson Nano/Orin Nano、Orange Pi Zero 3/Orange Pi 3B）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（定时器输入捕获/编码器引脚）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **定时器输入捕获/编码器引脚｜核验与来源**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器输入捕获/编码器引脚） | Lichee RV Dock 40-pin（D1，3.3V） | 焦点 NanoPi 40-pin/24-pin 排针（按板型） | 按本表 Pin Definitions 比对复用/电平；timerfd（用户态定时）（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| PWM/定时器输出（定时器输入捕获/编码器引脚） | 板载 LED/按键 GPIO | 焦点 NanoPi 40-pin/24-pin 排针（按板型） | 按本表 Pin Definitions 复核复用/电平；I2C/SPI 排针复用引脚（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| 复用通信（定时器输入捕获/编码器引脚） | 调试串口 UART TX/RX/GND（3.3V 电平） | 焦点 NanoPi 40-pin/24-pin 排针（按板型） | 按本表 Pin Definitions 查验复用/电平；libgpiod gpiomon 边沿事件（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| 电源/复位（定时器输入捕获/编码器引脚） | I2C/SPI 排针复用引脚 | 焦点 NanoPi 40-pin/24-pin 排针（按板型） | 按本表 Pin Definitions 复核复用/电平；电源 5V/3.3V/GND 排针（Lichee RV Dock / MangoPi MQ-Pro（D1）） |
| 模拟/调试或扩展（定时器输入捕获/编码器引脚） | PWM 排针复用引脚 | 焦点 NanoPi 40-pin/24-pin 排针（按板型） | 按本篇 Pin Definitions 复核复用/电平；BeagleBone config-pin + DT 中断（Lichee RV Dock / MangoPi MQ-Pro（D1）） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Lichee RV Dock / MangoPi MQ-Pro（D1） ·  | 主题: 定时器输入捕获/编码器引脚
# 焦点: NanoPi 40-pin/24-pin 排针（按板型） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
ls /sys/class/pwm/
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「定时器输入捕获/编码器引脚」，先在实板或仿真中复验 NanoPi 40-pin/24-pin 排针（按板型），再对照板载 LED/按键 GPIO 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「定时器输入捕获/编码器引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「定时器输入捕获/编码器引脚」在 NanoPi 40-pin/24-pin 排针（按板型） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以板载 LED/按键 GPIO 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `PWM 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 定时器输入捕获/编码器引脚 | 焦点: NanoPi 40-pin/24-pin 排针（按板型）
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本页围绕「定时器输入捕获/编码器引脚」整理，焦点 NanoPi 40-pin/24-pin 排针（按板型）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-016.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-016.md)
